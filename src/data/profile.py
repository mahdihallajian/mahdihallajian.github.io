"""
Home / Introduction Profile Data.

Edit this file to update your headline, introduction, portrait image path,
CV download link, or external profile links.
"""

PROFILE = {
    "name": "Mahdi Hallajian",
    "kicker": "M.Sc. in Computer Science · Sharif University of Technology",
    "headline": (
        "Bridging computer science, optimization, and real-world logistics "
        "and intelligent systems."
    ),
    "intro": (
        "Trained in Mechanical Engineering at the University of Tehran and "
        "Computer Science at Sharif University of Technology, I have also "
        "spent the past several years co-founding and scaling Ganje, a "
        "nationwide smart locker and PUDO logistics network. My academic "
        "focus sits at the intersection of combinatorial optimization, "
        "operations research, routing, and applied machine learning."
    ),
    "research_direction_label": "Research Focus",
    "research_direction": (
        "Discrete & Combinatorial Optimization · Operations Research · "
        "Last-Mile Logistics & Routing · Applied Machine Learning"
    ),
    # Replace with your portrait photo (recommended: 4:5 aspect ratio, e.g.
    # 800x1000 px WebP or JPEG) inside `public/images/`, then update `src`
    # and set `"is_placeholder": False`.
    "photo": {
        "src": "/images/mahdi-photo.JPG",
        "alt": "Portrait placeholder for Mahdi Hallajian",
        "is_placeholder": False,
        "caption": "",
    },
    # Place your final PDF CV at `public/documents/Mahdi-Hallajian-CV.pdf`.
    "cv": {
        "label": "Download CV (PDF)",
        "url": "/documents/Mahdi-Hallajian-CV.pdf",
    },
    "links": [
        {
            "label": "Email",
            "url": "mailto:mahdihallajian975@gmail.com",
            "icon": "mail",
            "external": False,
        },
        {
            "label": "LinkedIn",
            "url": "https://www.linkedin.com/in/mahdi-hallajian-686785150/",
            "icon": "linkedin",
            "external": True,
        },
        # Uncomment and fill in when ready to display additional academic profiles:
        # {
        #     "label": "Google Scholar",
        #     "url": "https://scholar.google.com/citations?user=YOUR_ID",
        #     "icon": "scholar",
        #     "external": True,
        # },
        # {
        #     "label": "GitHub",
        #     "url": "https://github.com/YOUR_USERNAME",
        #     "icon": "github",
        #     "external": True,
        # },
        # {
        #     "label": "ORCID",
        #     "url": "https://orcid.org/0000-0000-0000-0000",
        #     "icon": "external",
        #     "external": True,
        # },
    ],
}
