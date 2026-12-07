"""
Shared Page Shell: SEO metadata, Open Graph, Schema.org Person JSON-LD,
accessible header navigation, mobile drawer, and footer.
"""

import json

from src.templates.html_utils import abs_url, esc, icon, slug_to_id, url_for


def _active_nav_items(cfg: dict, is_home_page: bool) -> list[dict]:
    """Return navigation items strictly filtered to enabled sections."""
    sections = cfg["SECTIONS"]
    labels = cfg["SECTION_NAV_LABELS"]
    base_path = cfg["SITE"]["base_path"]
    items = []

    for key in cfg["SECTION_ORDER"]:
        if not sections.get(key, False):
            continue
        if key == "home":
            continue
        sec_id = slug_to_id(key)
        href = f"#{sec_id}" if is_home_page else url_for(f"/#{sec_id}", base_path)
        items.append(
            {
                "id": sec_id,
                "label": labels.get(key, key.replace("_", " ").title()),
                "href": href,
            }
        )
    return items


def _person_json_ld(cfg: dict, profile: dict, contact: dict, education: dict) -> str:
    """Structured Schema.org Person metadata for academic search engines."""
    site = cfg["SITE"]
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": profile["name"],
        "url": abs_url("/", site["site_url"], site["base_path"]),
        "email": f"mailto:{contact['email']}",
        "sameAs": [contact["linkedin"]["url"]],
        "alumniOf": [
            {
                "@type": "CollegeOrUniversity",
                "name": d["institution"],
            }
            for d in education["degrees"]
        ],
        "knowsAbout": [
            "Combinatorial Optimization",
            "Operations Research",
            "Last-Mile Logistics",
            "Supply Chain Analytics",
            "Applied Machine Learning",
            "Robotics",
        ],
    }
    return json.dumps(data, ensure_ascii=False)


def render_page(
    *,
    cfg: dict,
    title: str,
    description: str,
    canonical_path: str,
    body_html: str,
    is_home_page: bool = False,
    profile: dict | None = None,
    contact: dict | None = None,
    education: dict | None = None,
) -> str:
    """Wrap page content in the complete semantic HTML5 document shell."""
    site = cfg["SITE"]
    features = cfg["FEATURES"]
    base_path = site["base_path"]
    site_url = site["site_url"]

    canonical = abs_url(canonical_path, site_url, base_path)
    og_img = abs_url(site["og_image"], site_url, base_path)
    favicon_url = url_for(site["favicon"], base_path)
    css_url = url_for("/assets/style.css", base_path)
    js_url = url_for("/assets/main.js", base_path)
    home_url = url_for("/", base_path)

    nav_items = _active_nav_items(cfg, is_home_page)
    nav_links_html = "\n          ".join(
        f'<a class="site-nav__link" data-nav-link="{esc(item["id"])}" href="{esc(item["href"])}">{esc(item["label"])}</a>'
        for item in nav_items
    )
    drawer_links_html = "\n        ".join(
        f'<li><a class="mobile-drawer__link" data-nav-link="{esc(item["id"])}" href="{esc(item["href"])}">{esc(item["label"])}</a></li>'
        for item in nav_items
    )

    dark_mode_enabled = features.get("dark_mode", True)
    animations_enabled = features.get("animations", True)

    theme_init_script = ""
    if dark_mode_enabled:
        theme_init_script = (
            "<script>(function(){try{var s=localStorage.getItem('theme');"
            "var d=window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches;"
            "document.documentElement.setAttribute('data-theme',s||(d?'dark':'light'));}"
            "catch(e){}})();</script>"
        )

    theme_btn_html = ""
    if dark_mode_enabled:
        theme_btn_html = (
            '<button type="button" class="icon-btn theme-toggle" data-theme-toggle '
            'aria-label="Switch to dark mode" aria-pressed="false">'
            f'<span class="theme-toggle__moon">{icon("moon")}</span>'
            f'<span class="theme-toggle__sun">{icon("sun")}</span>'
            "</button>"
        )

    mobile_toggle_html = ""
    mobile_drawer_html = ""
    if nav_items:
        mobile_toggle_html = (
            '<button type="button" class="icon-btn nav-toggle" data-nav-toggle '
            'aria-expanded="false" aria-controls="mobile-drawer" aria-label="Open navigation menu">'
            f'<span class="nav-toggle__menu">{icon("menu")}</span>'
            f'<span class="nav-toggle__close">{icon("close")}</span>'
            "</button>"
        )
        mobile_drawer_html = (
            '<div id="mobile-drawer" class="mobile-drawer" hidden>\n'
            '    <nav aria-label="Mobile navigation">\n'
            '      <ul class="mobile-drawer__list">\n'
            f"        {drawer_links_html}\n"
            "      </ul>\n"
            "    </nav>\n"
            "  </div>"
        )

    json_ld_block = ""
    if is_home_page and profile and contact and education:
        json_ld = _person_json_ld(cfg, profile, contact, education)
        json_ld_block = f'\n  <script type="application/ld+json">{json_ld}</script>'

    top_href = "#top" if not is_home_page or cfg["SECTIONS"].get("home", True) else "#main-content"

    return f"""<!DOCTYPE html>
<html lang="{esc(site['language'])}" data-animations="{'true' if animations_enabled else 'false'}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(site['author'])}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:type" content="{'profile' if is_home_page else 'article'}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(og_img)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{esc(og_img)}">
  <link rel="icon" type="image/svg+xml" href="{esc(favicon_url)}">
  {theme_init_script}
  <link rel="stylesheet" href="{esc(css_url)}">{json_ld_block}
</head>
<body id="top">
  <a class="skip-link" href="#main-content">Skip to main content</a>

  <header class="site-header">
    <div class="container site-header__inner">
      <a class="site-brand" href="{esc(home_url)}" aria-label="{esc(site['name'])} — Home">{esc(site.get('brand', site['name']))}</a>
      <div class="site-header__controls">
        <nav class="site-nav" aria-label="Primary navigation">
          {nav_links_html}
        </nav>
        {theme_btn_html}
        {mobile_toggle_html}
      </div>
    </div>
  </header>

  {mobile_drawer_html}

  <main id="main-content">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="container site-footer__inner">
      <span>&copy; 2026 {esc(site['name'])}. Built as a lightweight static academic site.</span>
      <a class="site-footer__top" href="{esc(top_href)}">Back to top</a>
    </div>
  </footer>

  <div id="aria-status" class="sr-only" aria-live="polite"></div>
  <script src="{esc(js_url)}" defer></script>
</body>
</html>
"""
