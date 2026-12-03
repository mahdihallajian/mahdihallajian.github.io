"""
Zero-Dependency Static Site Generator for Mahdi Hallajian's Academic Website.

Usage:
    python build.py
    python build.py --out dist --base-path /website --site-url https://mahdihallajian.github.io
"""

import argparse
from copy import deepcopy
from datetime import date
import importlib
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.templates.html_utils import abs_url, esc
from src.templates.layout import render_page
from src.templates.not_found import render_not_found
from src.templates.project_page import render_project_detail
from src.templates.sections import SECTION_RENDERERS


CSS_FILES = [
    "tokens.css",
    "base.css",
    "layout.css",
    "sections.css",
]


def load_site_data(reload_modules: bool = False) -> tuple[dict, dict]:
    """Load configuration and all content modules, optionally reloading them."""
    module_names = [
        "src.data.site_config",
        "src.data.profile",
        "src.data.about",
        "src.data.research_interests",
        "src.data.projects",
        "src.data.publications",
        "src.data.education",
        "src.data.impact",
        "src.data.experience",
        "src.data.skills",
        "src.data.interests",
        "src.data.contact",
    ]
    modules = {}
    for name in module_names:
        mod = importlib.import_module(name)
        if reload_modules:
            mod = importlib.reload(mod)
        modules[name] = mod

    sc = modules["src.data.site_config"]
    cfg = {
        "SITE": deepcopy(sc.SITE),
        "SECTIONS": deepcopy(sc.SECTIONS),
        "SECTION_ORDER": list(sc.SECTION_ORDER),
        "SECTION_NAV_LABELS": deepcopy(sc.SECTION_NAV_LABELS),
        "FEATURES": deepcopy(sc.FEATURES),
    }

    data = {
        "profile": deepcopy(modules["src.data.profile"].PROFILE),
        "about": deepcopy(modules["src.data.about"].ABOUT),
        "research_interests": deepcopy(modules["src.data.research_interests"].RESEARCH_INTERESTS),
        "projects": deepcopy(modules["src.data.projects"].PROJECTS),
        "publications": deepcopy(modules["src.data.publications"].PUBLICATIONS),
        "education": deepcopy(modules["src.data.education"].EDUCATION),
        "impact": deepcopy(modules["src.data.impact"].IMPACT),
        "experience": deepcopy(modules["src.data.experience"].EXPERIENCE),
        "skills": deepcopy(modules["src.data.skills"].SKILLS),
        "interests": deepcopy(modules["src.data.interests"].INTERESTS),
        "contact": deepcopy(modules["src.data.contact"].CONTACT),
    }
    return cfg, data


def build_site(
    out_dir: Path,
    cfg: dict | None = None,
    data: dict | None = None,
    base_path_override: str | None = None,
    site_url_override: str | None = None,
    reload_modules: bool = False,
) -> list[Path]:
    """Build the entire static website into `out_dir` and return generated files."""
    if cfg is None or data is None:
        cfg, data = load_site_data(reload_modules=reload_modules)

    if base_path_override is not None:
        cfg["SITE"]["base_path"] = base_path_override.rstrip("/")
    if site_url_override is not None:
        cfg["SITE"]["site_url"] = site_url_override.rstrip("/")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Copy public static assets (images, favicon, CV PDF, etc.)
    public_dir = ROOT / "public"
    if public_dir.exists():
        shutil.copytree(public_dir, out_dir, dirs_exist_ok=True)

    # 2. Bundle modular CSS into a single stylesheet
    assets_dir = out_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    css_parts = []
    for filename in CSS_FILES:
        css_path = ROOT / "src" / "styles" / filename
        css_parts.append(css_path.read_text(encoding="utf-8"))
    (assets_dir / "style.css").write_text("\n\n".join(css_parts), encoding="utf-8")

    # 3. Copy lightweight JS
    js_src = ROOT / "src" / "scripts" / "main.js"
    (assets_dir / "main.js").write_text(js_src.read_text(encoding="utf-8"), encoding="utf-8")

    generated: list[Path] = []
    site = cfg["SITE"]

    # 4. Render Home Page (only enabled sections in configured order)
    section_blocks = []
    for key in cfg["SECTION_ORDER"]:
        if cfg["SECTIONS"].get(key, False):
            renderer = SECTION_RENDERERS.get(key)
            if renderer:
                section_blocks.append(renderer(cfg, data))

    home_html = render_page(
        cfg=cfg,
        title=site["title"],
        description=site["description"],
        canonical_path="/",
        body_html="\n\n".join(section_blocks),
        is_home_page=True,
        profile=data["profile"],
        contact=data["contact"],
        education=data["education"],
    )
    index_path = out_dir / "index.html"
    index_path.write_text(home_html, encoding="utf-8")
    generated.append(index_path)

    # 5. Render Project Detail Pages (independent of SECTIONS["projects"])
    detail_urls: list[str] = ["/"]
    if cfg["FEATURES"].get("project_detail_pages", True):
        active_projects = [
            p
            for p in data["projects"]["items"]
            if p.get("visible", True) and p.get("detail_page", True)
        ]
        for idx, project in enumerate(active_projects):
            prev_p = active_projects[idx - 1] if idx > 0 else None
            next_p = active_projects[idx + 1] if idx + 1 < len(active_projects) else None

            detail_body = render_project_detail(
                cfg=cfg,
                project=project,
                prev_project=prev_p,
                next_project=next_p,
            )
            canonical_path = f"/projects/{project['slug']}/"
            detail_urls.append(canonical_path)
            detail_html = render_page(
                cfg=cfg,
                title=f"{project['title']} — {site['name']}",
                description=project["short_description"],
                canonical_path=canonical_path,
                body_html=detail_body,
                is_home_page=False,
            )
            proj_dir = out_dir / "projects" / project["slug"]
            proj_dir.mkdir(parents=True, exist_ok=True)
            proj_file = proj_dir / "index.html"
            proj_file.write_text(detail_html, encoding="utf-8")
            generated.append(proj_file)

    # 6. Render 404.html
    not_found_html = render_page(
        cfg=cfg,
        title=f"Page Not Found — {site['name']}",
        description=site["description"],
        canonical_path="/404.html",
        body_html=render_not_found(cfg),
        is_home_page=False,
    )
    not_found_path = out_dir / "404.html"
    not_found_path.write_text(not_found_html, encoding="utf-8")
    generated.append(not_found_path)

    # 7. Generate sitemap.xml, robots.txt, and .nojekyll
    today = date.today().isoformat()
    url_entries = "\n".join(
        f"  <url>\n    <loc>{esc(abs_url(u, site['site_url'], site['base_path']))}</loc>\n"
        f"    <lastmod>{today}</lastmod>\n  </url>"
        for u in detail_urls
    )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{url_entries}\n"
        "</urlset>\n"
    )
    (out_dir / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    sitemap_loc = abs_url("/sitemap.xml", site["site_url"], site["base_path"])
    robots_txt = f"User-agent: *\nAllow: /\n\nSitemap: {sitemap_loc}\n"
    (out_dir / "robots.txt").write_text(robots_txt, encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    return generated


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Mahdi Hallajian's static website.")
    parser.add_argument("--out", default="dist", help="Output directory (default: dist)")
    parser.add_argument("--base-path", default=None, help="Override base path (e.g. /website)")
    parser.add_argument("--site-url", default=None, help="Override site URL")
    args = parser.parse_args()

    out_dir = (ROOT / args.out).resolve()
    pages = build_site(
        out_dir=out_dir,
        base_path_override=args.base_path,
        site_url_override=args.site_url,
    )
    print(f"Built {len(pages)} HTML pages into {out_dir}")
    for p in pages:
        print(f"  - {p.relative_to(out_dir)}")


if __name__ == "__main__":
    main()
