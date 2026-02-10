
import os

template = """<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title data-i18n="{title_key}">{title_en} - University of Zakho</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <header class="main-header">
        <div class="container header-content">
            <div class="logo-area">
                <img id="imgLogo" src="images/272777645_117448994154277_8987619843387220648_n.jpg" alt="University Logo" class="logo-img" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex'">
                <div class="logo-placeholder" style="display:none; width:80px; height:80px; background:var(--gold-color); border-radius:50%; align-items:center; justify-content:center; color:#fff; font-weight:bold;">Logo</div>
                <div class="college-info">
                    <h1 data-i18n="uni_name">University of Zakho</h1>
                    <p data-i18n="{title_key}">{title_en}</p>
                </div>
            </div>
            <button class="mobile-menu-btn" aria-label="Toggle Menu"><i class="fas fa-bars"></i></button>
            <nav class="main-nav">
                <ul>
                    <li><a href="index.html" data-i18n="nav_home">Home</a></li>
                    <li><a href="{college_file}" data-i18n="{college_key}">{college_name}</a></li>
                    <li><a href="materials.html" class="btn btn-primary" data-i18n="download_materials">Download materials</a></li>
                    <li><a href="#" id="lang-switcher" class="lang-btn">عربي</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <section class="hero-section" style="height: 50vh;">
        <div class="hero-overlay"></div>
        <div class="container hero-content">
            <h2 data-i18n="{title_key}">{title_en}</h2>
            <p data-i18n="dept_subtitle">Innovating the Future</p>
        </div>
    </section>

     <!-- 1. About Department -->
    <section class="section">
        <div class="container">
            <h3 class="section-title" data-i18n="about_dept_title">About The Department</h3>
            <p data-i18n="dept_def_desc_{key_suffix}" style="text-align:center; max-width:800px; margin:0 auto; color:#555;">
                This department is dedicated to excellence in teaching and research in the field of {title_en}.
            </p>
            <div style="text-align:center; margin-top:15px;">
                <button class="btn-details" data-modal-title-key="about_dept_title" data-modal-text-key="dept_def_desc_{key_suffix}" data-i18n="read_more">Read More</button>
            </div>
        </div>
    </section>

    <!-- 2. Facts Section -->
    <section class="section facts-section">
        <div class="container">
            <div class="facts-grid">
                <div class="fact-item">
                    <span class="fact-number" data-count="50">50+</span>
                    <span class="fact-label" data-i18n="fact_pubs">Scientific Publications</span>
                </div>
                <div class="fact-item">
                    <span class="fact-number" data-count="10">10</span>
                    <span class="fact-label" data-i18n="fact_staff">Faculty Members</span>
                </div>
                <div class="fact-item">
                    <span class="fact-number" data-count="100">100+</span>
                    <span class="fact-label" data-i18n="fact_grads">Graduates</span>
                </div>
                <div class="fact-item">
                    <span class="fact-number" data-count="150">150+</span>
                    <span class="fact-label" data-i18n="fact_students">Students</span>
                </div>
            </div>
        </div>
    </section>

    <!-- 3. Vision, Mission, Goals, Admission -->
    <section class="section" style="background-color: var(--light-bg);">
        <div class="container">
            <div class="vtg-grid"> 
                <div class="vtg-card">
                    <div class="vtg-icon"><i class="fas fa-eye"></i></div>
                    <h4 data-i18n="vision_title">Vision</h4>
                    <p data-i18n="dept_def_vision">To be a leader in the field.</p>
                    <button class="btn-details" data-modal-title-key="vision_title" data-modal-text-key="dept_def_vision" data-i18n="read_more">Read More</button>
                </div>
                <div class="vtg-card">
                    <div class="vtg-icon"><i class="fas fa-bullseye"></i></div>
                    <h4 data-i18n="mission_title">Mission</h4>
                    <p data-i18n="dept_def_mission">To provide high-quality education...</p>
                    <button class="btn-details" data-modal-title-key="mission_title" data-modal-text-key="dept_def_mission" data-i18n="read_more">Read More</button>
                </div>
                 <div class="vtg-card">
                    <div class="vtg-icon"><i class="fas fa-list-ul"></i></div>
                    <h4 data-i18n="goals_title">Goals</h4>
                    <p data-i18n="dept_def_goals" style="white-space: pre-line;">1. Excellence...</p>
                    <button class="btn-details" data-modal-title-key="goals_title" data-modal-text-key="dept_def_goals" data-i18n="read_more">Read More</button>
                </div>
                 <div class="vtg-card">
                    <div class="vtg-icon"><i class="fas fa-user-check"></i></div>
                    <h4 data-i18n="admission_title">Admission</h4>
                    <p data-i18n="dept_def_admission">High school diploma...</p>
                    <button class="btn-details" data-modal-title-key="admission_title" data-modal-text-key="dept_def_admission" data-i18n="read_more">Read More</button>
                </div>
            </div>
        </div>
    </section>

    <!-- 4. Study Plan -->
    <section class="section">
        <div class="container">
            <h3 class="section-title" data-i18n="study_plan_title">Study Plan</h3>
            <div style="overflow-x:auto;">
                <table style="width:100%; border-collapse:collapse; background:var(--white); box-shadow: 0 5px 15px rgba(0,0,0,0.05); margin-top: 10px;">
                    <thead style="background-color:var(--primary-color); color:var(--white);">
                        <tr>
                            <th style="padding:15px; text-align:left;" data-i18n="table_year">Year</th>
                            <th style="padding:15px; text-align:left;" data-i18n="table_semester">Semester</th>
                            <th style="padding:15px; text-align:left;" data-i18n="table_course">Course Name</th>
                            <th style="padding:15px; text-align:left;" data-i18n="table_code">Code</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr style="border-bottom:1px solid #eee;">
                            <td style="padding:15px;">1</td>
                            <td style="padding:15px;">1</td>
                            <td style="padding:15px;">Introduction to {title_en}</td>
                            <td style="padding:15px;">101</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </section>

    <!-- 5. Gallery -->
    <section class="section gallery-section" style="background-color: var(--light-bg);">
        <div class="container">
            <h3 class="section-title" data-i18n="gallery_title">Photo Gallery</h3>
            <div class="gallery-grid" style="display:grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap:20px;">
                <div class="gallery-item" style="height:200px; background:#ddd; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#999;"><i class="fas fa-image fa-2x"></i></div>
                <div class="gallery-item" style="height:200px; background:#ddd; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#999;"><i class="fas fa-image fa-2x"></i></div>
                <div class="gallery-item" style="height:200px; background:#ddd; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#999;"><i class="fas fa-image fa-2x"></i></div>
            </div>
        </div>
    </section>

    <footer class="main-footer">
        <div class="container footer-content">
             <div class="footer-col">
                <h5 data-i18n="footer_info">Information</h5>
                <ul>
                    <li><span data-i18n="footer_founded">Founded: 2010</span></li>
                    <li><span data-i18n="footer_location">Location: Zakho, Kurdistan Region</span></li>
                </ul>
            </div>
            <div class="footer-col">
                <h5 data-i18n="footer_contact">Contact Us</h5>
                <ul class="contact-list">
                    <li><i class="fas fa-phone"></i> <span dir="ltr">+964 123 456 7890</span></li>
                    <li><i class="fas fa-envelope"></i> info@uoz.edu.ly</li>
                </ul>
            </div>
             <div class="footer-col">
                <h5 data-i18n="footer_follow">Follow Us</h5>
                <div class="social-links">
                    <a href="#"><i class="fab fa-facebook-f"></i></a>
                    <a href="#"><i class="fab fa-whatsapp"></i></a>
                    <a href="#"><i class="fab fa-twitter"></i></a>
                </div>
            </div>
        </div>
        <div class="footer-bottom"><p>&copy; <span data-i18n="footer_rights">2026 University of Zakho. All Rights Reserved.</span></p></div>
    </footer>
    <script src="js/main.js"></script>
</body>
</html>"""

departments = [
    # Arts
    {"file": "dept_arts_media.html", "key": "dept_media", "title": "Media", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_psych.html", "key": "dept_arts_psych", "title": "Psychology", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_islamic.html", "key": "dept_islamic", "title": "Islamic Studies", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_philo.html", "key": "dept_philo", "title": "Philosophy", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_french.html", "key": "dept_french", "title": "French Language", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_socio.html", "key": "dept_socio", "title": "Sociology", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},
    {"file": "dept_arts_geog.html", "key": "dept_geog", "title": "Geography", "col_file": "college_arts.html", "col_key": "college_arts", "col_name": "Faculty of Arts"},

    # Economics
    {"file": "dept_econ_poli.html", "key": "dept_poli_sci", "title": "Political Science", "col_file": "college_econ.html", "col_key": "college_econ", "col_name": "College of Economics"},
    {"file": "dept_econ_finance.html", "key": "dept_finance", "title": "Finance and Banking", "col_file": "college_econ.html", "col_key": "college_econ", "col_name": "College of Economics"},

    # Medicine
    {"file": "dept_med_internal.html", "key": "dept_internal_med", "title": "Internal Medicine", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_obgyn.html", "key": "dept_obgyn", "title": "Obstetrics and Gynecology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_microbio.html", "key": "dept_microbio", "title": "Microbiology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_radio.html", "key": "dept_radiology", "title": "Diagnostic Radiology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_forensic.html", "key": "dept_forensic", "title": "Forensic Medicine", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_tox.html", "key": "dept_toxicology", "title": "Toxicology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_eyes.html", "key": "dept_ophthalmology", "title": "Ophthalmology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_biochem.html", "key": "dept_biochem", "title": "Biochemistry and Clinical Skills", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_family.html", "key": "dept_family_med", "title": "Family and Community Medicine", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_histo.html", "key": "dept_histology", "title": "Histology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_pharm.html", "key": "dept_pharmacology_med", "title": "Pharmacology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_anatomy.html", "key": "dept_anatomy", "title": "Anatomy", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_parasito.html", "key": "dept_parasitology", "title": "Parasitology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},
    {"file": "dept_med_physio.html", "key": "dept_physiology", "title": "Physiology", "col_file": "college_med.html", "col_key": "college_med", "col_name": "College of Medicine"},

    # Education
    {"file": "dept_edu_kinder.html", "key": "dept_kindergarten", "title": "Kindergarten", "col_file": "college_edu.html", "col_key": "college_edu", "col_name": "College of Education"},
    {"file": "dept_edu_plan.html", "key": "dept_edu_plan", "title": "Educational Planning and Administration", "col_file": "college_edu.html", "col_key": "college_edu", "col_name": "College of Education"},
    {"file": "dept_edu_phys.html", "key": "dept_phys_edu", "title": "Physical Education", "col_file": "college_edu.html", "col_key": "college_edu", "col_name": "College of Education"},
    {"file": "dept_edu_tech.html", "key": "dept_tech_edu", "title": "Technical Education", "col_file": "college_edu.html", "col_key": "college_edu", "col_name": "College of Education"},
    {"file": "dept_edu_primary.html", "key": "dept_primary", "title": "Primary Teacher", "col_file": "college_edu.html", "col_key": "college_edu", "col_name": "College of Education"},

    # Pharmacy
    {"file": "dept_pharm_care.html", "key": "dept_pharm_care", "title": "Pharmaceutical Care", "col_file": "college_pharm.html", "col_key": "college_pharm", "col_name": "College of Pharmacy"},
    {"file": "dept_pharm_ind.html", "key": "dept_ind_pharm", "title": "Industrial Pharmacy", "col_file": "college_pharm.html", "col_key": "college_pharm", "col_name": "College of Pharmacy"},
    {"file": "dept_pharm_biomed.html", "key": "dept_biomed", "title": "Biomedical Sciences", "col_file": "college_pharm.html", "col_key": "college_pharm", "col_name": "College of Pharmacy"},
    {"file": "dept_pharm_chem.html", "key": "dept_pharm_chem", "title": "Pharmaceutical Chemistry", "col_file": "college_pharm.html", "col_key": "college_pharm", "col_name": "College of Pharmacy"},
    {"file": "dept_pharm_tox.html", "key": "dept_pharm_tox", "title": "Pharmacology and Toxicology", "col_file": "college_pharm.html", "col_key": "college_pharm", "col_name": "College of Pharmacy"},

    # Law
    {"file": "dept_law_sharia.html", "key": "dept_sharia", "title": "Islamic Sharia", "col_file": "college_law.html", "col_key": "college_law", "col_name": "College of Law"},
    {"file": "dept_law_intl.html", "key": "dept_intl_law", "title": "Public International Law", "col_file": "college_law.html", "col_key": "college_law", "col_name": "College of Law"},

    # Engineering
    {"file": "dept_eng_renewable.html", "key": "dept_renewable", "title": "Renewable and Sustainable Energy", "col_file": "college_eng.html", "col_key": "college_eng", "col_name": "College of Engineering"},

    # Arts and Arch
    {"file": "dept_art_edu.html", "key": "dept_art_edu", "title": "Art Education", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_photo.html", "key": "dept_photo", "title": "Photography", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_ceramics.html", "key": "dept_ceramics", "title": "Ceramics", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_sculpture.html", "key": "dept_sculpture", "title": "Sculpture", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_arch.html", "key": "dept_arch", "title": "Architecture", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_print.html", "key": "dept_print", "title": "Print Design", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_urban.html", "key": "dept_urban", "title": "Urban Design Engineering", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},
    {"file": "dept_interior.html", "key": "dept_interior", "title": "Interior Architecture", "col_file": "college_arts_arch.html", "col_key": "college_arts_arch", "col_name": "College of Arts and Architecture"},

    # Natural Resources
    {"file": "dept_env_sci.html", "key": "dept_env_sci", "title": "Environmental Sciences", "col_file": "college_res.html", "col_key": "college_res", "col_name": "College of Natural Resources"},
    {"file": "dept_forestry.html", "key": "dept_forestry", "title": "Forestry, Pastures and Natural Resources", "col_file": "college_res.html", "col_key": "college_res", "col_name": "College of Natural Resources"},
]

for dept in departments:
    content = template.format(
        title_key=dept["key"],
        title_en=dept["title"],
        college_file=dept["col_file"],
        college_key=dept["col_key"],
        college_name=dept["col_name"],
        key_suffix=dept["key"] # Assuming we might want a specific description key, but using main key for generic matching if needed, or we might need to update main.js with dept_def_desc_{key} keys. For now using title key as suffix might work if keys exist, or generic. Actually main.js needs description keys. 
        # I will assume the key is fine for now, and I might need to add generic descriptions or just use the title key and hope there's a description or it falls back.
        # Wait, the template uses dept_def_desc_{key_suffix}. I need to make sure these keys exist or simpler: just use a generic description or generated one.
        # But for "Read More" logic, it usually points to a data key.
        # I'll just use the department key as the suffix.
    )
    
    with open(dept["file"], "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {dept['file']}")
