
import os

# Create the directory if it doesn't exist
os.makedirs('/mnt/data', exist_ok=True)

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Anupam - Combustion Research & Optical Diagnostics Expert</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f4f4f4;
        }

        /* Navigation */
        nav {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            padding: 1rem 0;
            position: fixed;
            width: 100%;
            top: 0;
            z-index: 1000;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }

        nav ul {
            list-style: none;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        nav ul li {
            margin: 0 20px;
        }

        nav ul li a {
            color: white;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s;
        }

        nav ul li a:hover {
            color: #ffd700;
        }

        /* Hero Section */
        .hero {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 150px 20px 100px;
            text-align: center;
            margin-top: 60px;
        }

        .hero h1 {
            font-size: 3em;
            margin-bottom: 20px;
            animation: fadeInUp 1s ease-out;
        }

        .hero p {
            font-size: 1.3em;
            max-width: 800px;
            margin: 0 auto 30px;
            animation: fadeInUp 1s ease-out 0.3s both;
        }

        .cta-button {
            display: inline-block;
            background: #ffd700;
            color: #1e3c72;
            padding: 15px 40px;
            text-decoration: none;
            border-radius: 50px;
            font-weight: bold;
            transition: transform 0.3s, box-shadow 0.3s;
            animation: fadeInUp 1s ease-out 0.6s both;
        }

        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        }

        /* Sections */
        section {
            padding: 80px 20px;
            max-width: 1200px;
            margin: 0 auto;
        }

        .section-title {
            text-align: center;
            font-size: 2.5em;
            margin-bottom: 50px;
            color: #1e3c72;
            position: relative;
        }

        .section-title::after {
            content: '';
            display: block;
            width: 80px;
            height: 4px;
            background: #ffd700;
            margin: 15px auto;
        }

        /* About Section */
        .about {
            background: white;
        }

        .about-content {
            display: grid;
            grid-template-columns: 1fr 2fr;
            gap: 40px;
            align-items: center;
        }

        .profile-placeholder {
            width: 300px;
            height: 300px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 4em;
            margin: 0 auto;
        }

        .about-text h3 {
            color: #1e3c72;
            margin-bottom: 15px;
            font-size: 1.8em;
        }

        .about-text p {
            margin-bottom: 15px;
            font-size: 1.1em;
            line-height: 1.8;
        }

        /* Expertise Cards */
        .expertise-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 40px;
        }

        .expertise-card {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
        }

        .expertise-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 30px rgba(0,0,0,0.2);
        }

        .expertise-card h3 {
            color: #1e3c72;
            margin-bottom: 15px;
            font-size: 1.5em;
        }

        .expertise-card ul {
            list-style: none;
            padding-left: 0;
        }

        .expertise-card ul li {
            padding: 8px 0;
            padding-left: 25px;
            position: relative;
        }

        .expertise-card ul li::before {
            content: '✓';
            position: absolute;
            left: 0;
            color: #ffd700;
            font-weight: bold;
        }

        /* Services Section */
        .services {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .services .section-title {
            color: white;
        }

        .services-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 30px;
        }

        .service-card {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            padding: 30px;
            border-radius: 10px;
            border: 2px solid rgba(255,255,255,0.2);
            transition: all 0.3s;
        }

        .service-card:hover {
            background: rgba(255,255,255,0.2);
            transform: scale(1.05);
        }

        .service-card h3 {
            font-size: 1.5em;
            margin-bottom: 15px;
            color: #ffd700;
        }

        /* Achievements */
        .achievements {
            background: white;
        }

        .achievement-list {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }

        .achievement-item {
            background: #f9f9f9;
            padding: 25px;
            border-left: 4px solid #ffd700;
            border-radius: 5px;
        }

        .achievement-item h4 {
            color: #1e3c72;
            margin-bottom: 10px;
        }

        /* Contact Section */
        .contact {
            background: #1e3c72;
            color: white;
            text-align: center;
        }

        .contact .section-title {
            color: white;
        }

        .contact-info {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 30px;
            margin-top: 40px;
        }

        .contact-item {
            padding: 20px;
        }

        .contact-item h3 {
            color: #ffd700;
            margin-bottom: 10px;
        }

        .contact-item a {
            color: white;
            text-decoration: none;
            font-size: 1.1em;
        }

        .contact-item a:hover {
            color: #ffd700;
        }

        /* Footer */
        footer {
            background: #0f1f3d;
            color: white;
            text-align: center;
            padding: 30px 20px;
        }

        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* Responsive */
        @media (max-width: 768px) {
            .hero h1 {
                font-size: 2em;
            }
            
            .about-content {
                grid-template-columns: 1fr;
            }
            
            nav ul {
                flex-direction: column;
            }
            
            nav ul li {
                margin: 5px 0;
            }
        }
    </style>
</head>
<body>
    <!-- Navigation -->
    <nav>
        <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#expertise">Expertise</a></li>
            <li><a href="#services">Services</a></li>
            <li><a href="#achievements">Achievements</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
    </nav>

    <!-- Hero Section -->
    <section class="hero" id="home">
        <h1>Dr. Anupam</h1>
        <p>Combustion Research Scientist | Optical Diagnostics Expert | PhD in Alternative Fuels & Hydrogen Combustion</p>
        <a href="#contact" class="cta-button">Get In Touch</a>
    </section>

    <!-- About Section -->
    <section class="about" id="about">
        <h2 class="section-title">About Me</h2>
        <div class="about-content">
            <div class="profile-placeholder">A</div>
            <div class="about-text">
                <h3>Research Scientist & Consultant</h3>
                <p>I am a combustion researcher with extensive expertise in optical diagnostics, alternative fuels, and hydrogen combustion at low temperatures. My work focuses on real-time optical measurement techniques in high-pressure environments and the correlation of chemiluminescence signals with combustion diagnostics.</p>
                <p>With a PhD in combustion science and experience in multi-species excited state quantitative measurements, I bring deep technical knowledge to research projects, consulting engagements, and educational initiatives.</p>
                <p>I am passionate about advancing clean energy solutions through innovative diagnostic techniques and collaborative research.</p>
            </div>
        </div>
    </section>

    <!-- Expertise Section -->
    <section id="expertise">
        <h2 class="section-title">Core Expertise</h2>
        <div class="expertise-grid">
            <div class="expertise-card">
                <h3>🔬 Optical Diagnostics</h3>
                <ul>
                    <li>Real-time optical measurement techniques</li>
                    <li>High-pressure environment diagnostics</li>
                    <li>Chemiluminescence analysis</li>
                    <li>Laser-based measurement systems</li>
                    <li>Multi-species excited state detection</li>
                </ul>
            </div>
            <div class="expertise-card">
                <h3>⚡ Combustion Science</h3>
                <ul>
                    <li>Hydrogen combustion at low temperatures</li>
                    <li>Alternative fuel research</li>
                    <li>Ammonia flame characterization</li>
                    <li>Reaction zone analysis</li>
                    <li>Turbulent flow combustion</li>
                </ul>
            </div>
            <div class="expertise-card">
                <h3>📊 Data Analysis</h3>
                <ul>
                    <li>Local heat release rate correlation</li>
                    <li>Equivalence ratio determination</li>
                    <li>Species concentration mapping</li>
                    <li>Quantitative measurement techniques</li>
                    <li>Statistical analysis of combustion data</li>
                </ul>
            </div>
        </div>
    </section>

    <!-- Services Section -->
    <section class="services" id="services">
        <h2 class="section-title">Services Offered</h2>
        <div class="services-grid">
            <div class="service-card">
                <h3>🎯 Technical Consulting</h3>
                <p>Expert consultation on combustion systems, optical diagnostics setup, hydrogen fuel applications, and emission reduction strategies for industry and research institutions.</p>
            </div>
            <div class="service-card">
                <h3>📝 Proposal & Grant Writing</h3>
                <p>Assistance with research proposal development, grant applications, methodology design, and technical documentation for academic and industrial projects.</p>
            </div>
            <div class="service-card">
                <h3>📚 Training & Education</h3>
                <p>Specialized courses and workshops on combustion diagnostics, optical measurement techniques, and advanced research methodologies for students and professionals.</p>
            </div>
            <div class="service-card">
                <h3>✍️ Technical Writing</h3>
                <p>Scientific manuscript preparation, peer review services, white paper development, and technical content creation for publications and industry reports.</p>
            </div>
            <div class="service-card">
                <h3>🔍 Research Collaboration</h3>
                <p>Remote collaboration on multi-institutional research projects, experimental design consultation, and data interpretation support.</p>
            </div>
            <div class="service-card">
                <h3>💻 Data Analysis Tools</h3>
                <p>Development of custom analysis tools for chemiluminescence data, optical diagnostics processing, and automated combustion parameter extraction.</p>
            </div>
        </div>
    </section>

    <!-- Achievements Section -->
    <section class="achievements" id="achievements">
        <h2 class="section-title">Recent Achievements</h2>
        <div class="achievement-list">
            <div class="achievement-item">
                <h4>Invited Talk - University of Duisburg-Essen</h4>
                <p>Delivered invited presentation at the Institute for Combustion and Gasdynamics, Germany (2026)</p>
            </div>
            <div class="achievement-item">
                <h4>Invited Talk - Beihang University</h4>
                <p>Presented research findings at Beihang University, China (2026)</p>
            </div>
            <div class="achievement-item">
                <h4>PhD in Combustion Science</h4>
                <p>Specialized in alternative fuels, hydrogen combustion, and optical diagnostics</p>
            </div>
            <div class="achievement-item">
                <h4>Advanced Research Projects</h4>
                <p>Led multiple research initiatives in chemiluminescence correlation and multi-species measurement techniques</p>
            </div>
        </div>
    </section>

    <!-- Contact Section -->
    <section class="contact" id="contact">
        <h2 class="section-title">Let's Work Together</h2>
        <p style="font-size: 1.2em; margin-bottom: 30px;">Interested in consulting, collaboration, or training? Reach out to discuss how I can contribute to your project.</p>
        <div class="contact-info">
            <div class="contact-item">
                <h3>📧 Email</h3>
                <a href="mailto:your.email@example.com">your.email@example.com</a>
            </div>
            <div class="contact-item">
                <h3>💼 LinkedIn</h3>
                <a href="#">linkedin.com/in/anupam-combustion</a>
            </div>
            <div class="contact-item">
                <h3>📱 Availability</h3>
                <p>Open for consulting, remote collaboration, and speaking engagements</p>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer>
        <p>&copy; 2026 Dr. Anupam. All rights reserved. | Combustion Research & Optical Diagnostics</p>
    </footer>

    <script>
        // Smooth scrolling for navigation links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });

        // Add scroll effect to navigation
        window.addEventListener('scroll', function() {
            const nav = document.querySelector('nav');
            if (window.scrollY > 100) {
                nav.style.background = 'rgba(30, 60, 114, 0.95)';
            } else {
                nav.style.background = 'linear-gradient(135deg, #1e3c72 0%, #2a5298 100%)';
            }
        });
    </script>
</body>
</html>'''

# Save the HTML file
with open('portfolio_website.html', 'w') as f:
    f.write(html_content)

print("✅ Portfolio website created successfully!")
print("\nFile saved as: portfolio_website.html")
print("\nNext steps:")
print("1. Download the HTML file from the file browser")
print("2. Replace placeholder email and LinkedIn URL with your actual details")
print("3. Optionally add a professional photo by replacing the profile placeholder")
print("4. Upload to a web hosting service (GitHub Pages, Netlify, or similar)")
print("\nThe website includes:")
print("- Professional hero section")
print("- About section highlighting your expertise")
print("- Core expertise areas (Optical Diagnostics, Combustion Science, Data Analysis)")
print("- Services offered (Consulting, Writing, Training, etc.)")
print("- Recent achievements (invited talks)")
print("- Contact section")
print("- Responsive design for mobile devices")
print("- Smooth animations and modern styling")

 # Result 
✅ Portfolio website created successfully!

File saved as: portfolio_website.html

Next steps:
1. Download the HTML file from the file browser
2. Replace placeholder email and LinkedIn URL with your actual details
3. Optionally add a professional photo by replacing the profile placeholder
4. Upload to a web hosting service (GitHub Pages, Netlify, or similar)

The website includes:
- Professional hero section
- About section highlighting your expertise
- Core expertise areas (Optical Diagnostics, Combustion Science, Data Analysis)
- Services offered (Consulting, Writing, Training, etc.)
- Recent achievements (invited talks)
- Contact section
- Responsive design for mobile devices
- Smooth animations and modern styling
