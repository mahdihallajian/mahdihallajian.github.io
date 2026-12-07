"""
Centralized Website Configuration & Section Visibility Controls.

HOW TO USE THIS FILE:
- To hide any section on the main page, change its value in `SECTIONS` from
  `True` to `False` and save the file. Hidden sections disappear cleanly from
  both the page and the navigation bar without deleting any content.
- To reorder sections on the main page, adjust `SECTION_ORDER`.
- To disable individual project detail pages (`/projects/<slug>/`), set
  `"project_detail_pages": False` in `FEATURES`.
- When connecting a custom domain later, update `SITE["site_url"]` (and set
  `SITE["base_path"] = ""`).
"""

import os


SITE = {
    "name": "Mahdi Hallajian",
    "brand": "MH",
    "title": "Mahdi Hallajian — Computer Science, Optimization & Intelligent Systems",
    "description": (
        "Personal academic website of Mahdi Hallajian — M.Sc. in Computer Science "
        "(Sharif University of Technology), B.Sc. in Mechanical Engineering "
        "(University of Tehran), co-founder of Ganje, exploring optimization, "
        "operations research, last-mile logistics, and applied AI."
    ),
    "author": "Mahdi Hallajian",
    "language": "en",
    # Single centralized production URL. Replace when moving to a custom domain
    # (for example: "https://mahdihallajian.com").
    # Can also be overridden at build time via the SITE_URL environment variable.
    "site_url": os.environ.get("SITE_URL", "https://mahdihallajian.github.io").rstrip("/"),
    # Empty string ("") for local preview, user site (<user>.github.io), or custom
    # domain. For a GitHub Pages project repo (<user>.github.io/<repo>), GitHub
    # Actions sets BASE_PATH automatically, or you can set "/<repo>" here.
    "base_path": os.environ.get("BASE_PATH", "").rstrip("/"),
    "og_image": "/images/og-card.svg",
    "favicon": "/favicon.svg",
}


# ---------------------------------------------------------------------------
# SECTION VISIBILITY MANAGEMENT
# Set any key to `False` to completely hide that section and remove it from
# navigation. Your content files remain intact.
# ---------------------------------------------------------------------------
SECTIONS = {
    "home": True,
    "about": True,
    "research_interests": True,
    "projects": True,
    "publications": True,
    "education": True,
    "impact": True,
    "experience": True,
    "skills": True,
    "beyond_academia": True,
    "contact": False,
}


# Controls the vertical order of sections on the single-page website and in
# the navigation bar. Keep keys matching `SECTIONS` above.
SECTION_ORDER = [
    "home",
    "about",
    "research_interests",
    "projects",
    "publications",
    "education",
    "impact",
    "experience",
    "skills",
    "beyond_academia",
    "contact",
]


# Human-readable labels used in the navigation bar and footer.
SECTION_NAV_LABELS = {
    "home": "Home",
    "about": "About",
    "research_interests": "Research",
    "projects": "Projects",
    "publications": "Publications",
    "education": "Education",
    "impact": "Impact",
    "experience": "Experience",
    "skills": "Skills",
    "beyond_academia": "Beyond Academia",
    "contact": "Contact",
}


# ---------------------------------------------------------------------------
# FEATURE TOGGLES
# ---------------------------------------------------------------------------
FEATURES = {
    # Show an accessible light/dark theme toggle in the header.
    "dark_mode": True,
    # Generate dedicated /projects/<slug>/ detail pages independently of the
    # main Projects section visibility.
    "project_detail_pages": True,
    # Subtle CSS reveal transitions (always disabled automatically if the visitor
    # prefers reduced motion in their OS/browser settings).
    "animations": True,
    # Display phone number in the Contact section (False keeps it private).
    "show_phone": False,
    # Show Teaching Experience alongside Professional Experience.
    "show_teaching": True,
    # Show Selected Coursework inside the Education section.
    "show_coursework": True,
}
