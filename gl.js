(() => {
  const canvas = document.getElementById('gl');
  if (!canvas || typeof THREE === 'undefined') return;

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: false });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
  renderer.setSize(window.innerWidth, window.innerHeight);

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

  const uniforms = {
    uTime: { value: 0 },
    uResolution: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) },
    uMouse: { value: new THREE.Vector2(0.5, 0.5) },
    uScroll: { value: 0 }
  };

  const vert = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position,1.0); }`;

  const frag = `
    precision highp float;
    varying vec2 vUv;
    uniform float uTime;
    uniform vec2 uResolution;
    uniform vec2 uMouse;
    uniform float uScroll;

    float bayer8(vec2 p){
      ivec2 ip = ivec2(mod(p,8.0));
      int m[64] = int[64](
         0,32, 8,40, 2,34,10,42,
        48,16,56,24,50,18,58,26,
        12,44, 4,36,14,46, 6,38,
        60,28,52,20,62,30,54,22,
         3,35,11,43, 1,33, 9,41,
        51,19,59,27,49,17,57,25,
        15,47, 7,39,13,45, 5,37,
        63,31,55,23,61,29,53,21);
      return float(m[ip.y*8+ip.x])/64.0;
    }
    float hash(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
    float noise(vec2 p){
      vec2 i=floor(p); vec2 f=fract(p);
      float a=hash(i), b=hash(i+vec2(1,0)), c=hash(i+vec2(0,1)), d=hash(i+vec2(1,1));
      vec2 u=f*f*(3.0-2.0*f);
      return mix(a,b,u.x)+(c-a)*u.y*(1.0-u.x)+(d-b)*u.x*u.y;
    }
    float fbm(vec2 p){ float v=0.0,a=0.5; for(int i=0;i<5;i++){ v+=a*noise(p); p*=2.02; a*=0.5; } return v; }

    float field(vec2 p){
      float t = uTime*0.06;
      vec2 q = p + 0.3*vec2(fbm(p*1.1+vec2(t,-t)), fbm(p*1.1-vec2(t,t)));
      vec2 m = uMouse*2.0-1.0; m.y=-m.y;
      float f = 0.55/(0.6+length(q-m)*2.2)
              + 0.35/(0.8+length(q-vec2(sin(t*0.7)*0.6,cos(t*0.5)*0.4))*2.0)
              + 0.28/(0.9+length(q-vec2(-cos(t*0.6)*0.7,sin(t*0.8)*0.5))*2.0);
      float fringe = 0.5+0.5*cos((p.x+p.y)*28.0+t*1.5);
      f += 0.05*fringe*smoothstep(1.2,0.0,length(p));
      f += 0.3*(0.5+0.5*sin(p.x*1.2+p.y*0.8+t));
      f += 0.12*fbm(p*0.8+t);
      return clamp(f,0.0,1.0);
    }

    void main(){
      vec2 uv = (gl_FragCoord.xy-0.5*uResolution)/min(uResolution.x,uResolution.y);
      float f = clamp(field(uv)+uScroll*0.2, 0.0, 1.0);
      float thr = bayer8(gl_FragCoord.xy)-0.5;
      float q = clamp(floor(f*7.0+thr*0.9)/7.0, 0.0, 1.0);
      vec3 paper=vec3(0.92,0.90,0.85), mid=vec3(0.52,0.50,0.46), ink=vec3(0.05,0.055,0.065);
      vec3 col = q<0.5 ? mix(paper,mid,q*2.0) : mix(mid,ink,(q-0.5)*2.0);
      col *= mix(0.78,1.0,smoothstep(1.3,0.3,length(uv)));
      gl_FragColor = vec4(col,1.0);
    }
  `;

  const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: vert, fragmentShader: frag });
  scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat));

  const mouse = { x: 0.5, y: 0.5, tx: 0.5, ty: 0.5 };
  window.addEventListener('pointermove', e => {
    mouse.tx = e.clientX / window.innerWidth;
    mouse.ty = e.clientY / window.innerHeight;
  });
  window.addEventListener('scroll', () => {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    uniforms.uScroll.value = h > 0 ? window.scrollY / h : 0;
  });
  window.addEventListener('resize', () => {
    renderer.setSize(window.innerWidth, window.innerHeight);
    uniforms.uResolution.value.set(
      window.innerWidth * renderer.getPixelRatio(),
      window.innerHeight * renderer.getPixelRatio()
    );
  });
  uniforms.uResolution.value.set(
    window.innerWidth * renderer.getPixelRatio(),
    window.innerHeight * renderer.getPixelRatio()
  );

  const clock = new THREE.Clock();
  (function tick() {
    uniforms.uTime.value += clock.getDelta();
    mouse.x += (mouse.tx - mouse.x) * 0.05;
    mouse.y += (mouse.ty - mouse.y) * 0.05;
    uniforms.uMouse.value.set(mouse.x, mouse.y);
    renderer.render(scene, camera);
    requestAnimationFrame(tick);
  })();
})();
