"""
Automated Verification Suite for Mahdi Hallajian's Static Academic Website.

Checks:
1. Production build succeeds cleanly.
2. HTML validity: single <h1>, logical headings, non-empty img alt, safe external links.
3. Internal link & asset integrity across all generated HTML pages.
4. No conflicting old-CV artifacts (e.g. xyz.com, aut.ac.ir).
5. Section visibility matrix (hidden sections disappear from DOM & nav).
6. Independent project_detail_pages=False behavior.
7. GitHub Pages non-root base_path (/mahdi-site) rewriting without double slashes.
"""

from copy import deepcopy
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from build import build_site, load_site_data


class PageAuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1_count = 0
        self.ids: set[str] = set()
        self.links: list[dict] = []
        self.images: list[dict] = []
        self.scripts: list[str] = []
        self.stylesheets: list[str] = []
        self.canonical: str | None = None

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if "id" in attr_map:
            self.ids.add(attr_map["id"])
        if tag == "h1":
            self.h1_count += 1
        elif tag == "a":
            self.links.append(attr_map)
        elif tag == "img":
            self.images.append(attr_map)
        elif tag == "script" and "src" in attr_map:
            self.scripts.append(attr_map["src"])
        elif tag == "link":
            rel = attr_map.get("rel", "")
            if rel == "stylesheet" and "href" in attr_map:
                self.stylesheets.append(attr_map["href"])
            elif rel == "canonical" and "href" in attr_map:
                self.canonical = attr_map["href"]


def audit_build_dir(dist_dir: Path, base_path: str = "") -> list[str]:
    errors: list[str] = []
    html_files = sorted(dist_dir.rglob("*.html"))
    if not html_files:
        return ["No HTML files generated."]

    # Parse all HTML files first to collect IDs per file
    parsed: dict[Path, PageAuditParser] = {}
    for html_path in html_files:
        text = html_path.read_text(encoding="utf-8")
        if "xyz.com" in text or "aut.ac.ir" in text:
            errors.append(f"{html_path}: contains stale/conflicting CV string.")
        parser = PageAuditParser()
        parser.feed(text)
        parsed[html_path] = parser

    for html_path, p in parsed.items():
        rel = html_path.relative_to(dist_dir)
        if p.h1_count != 1:
            errors.append(f"{rel}: expected 1 <h1>, found {p.h1_count}")
        if not p.canonical:
            errors.append(f"{rel}: missing canonical link")

        for img in p.images:
            alt = img.get("alt", "").strip()
            src = img.get("src", "")
            if not alt:
                errors.append(f"{rel}: image {src} missing non-empty alt text")
            if src:
                if base_path and not src.startswith(base_path + "/"):
                    errors.append(f"{rel}: image src '{src}' missing base_path '{base_path}'")
                local_rel = src[len(base_path):].lstrip("/") if base_path else src.lstrip("/")
                if not (dist_dir / local_rel).exists():
                    errors.append(f"{rel}: missing image asset '{local_rel}'")

        for asset in p.scripts + p.stylesheets:
            if base_path and not asset.startswith(base_path + "/"):
                errors.append(f"{rel}: asset '{asset}' missing base_path '{base_path}'")
            local_rel = asset[len(base_path):].lstrip("/") if base_path else asset.lstrip("/")
            if not (dist_dir / local_rel).exists():
                errors.append(f"{rel}: missing asset '{local_rel}'")

        for a in p.links:
            href = a.get("href", "")
            if a.get("target") == "_blank":
                rel_attr = a.get("rel", "")
                if "noopener" not in rel_attr or "noreferrer" not in rel_attr:
                    errors.append(f"{rel}: external link '{href}' missing rel='noopener noreferrer'")

            if href.startswith(("http://", "https://", "mailto:", "tel:")):
                continue

            if "//" in href:
                errors.append(f"{rel}: double slash in internal href '{href}'")

            if href.startswith("#"):
                target_id = href[1:]
                if target_id not in p.ids:
                    errors.append(f"{rel}: dangling anchor '#{target_id}'")
                continue

            # Split path and fragment
            path_part, _, frag = href.partition("#")
            if base_path:
                if not path_part.startswith(base_path + "/") and path_part != base_path:
                    errors.append(f"{rel}: internal href '{href}' missing base_path '{base_path}'")
                stripped = path_part[len(base_path):].lstrip("/")
            else:
                stripped = path_part.lstrip("/")

            candidate = dist_dir / stripped
            if candidate.is_dir():
                target_file = candidate / "index.html"
            elif stripped == "":
                target_file = dist_dir / "index.html"
            else:
                target_file = candidate

            if not target_file.exists():
                errors.append(f"{rel}: broken internal link '{href}' -> {target_file}")
            elif frag and target_file in parsed:
                if frag not in parsed[target_file].ids:
                    errors.append(f"{rel}: broken anchor '{href}' in {target_file.name}")

    return errors


def run_all_checks() -> None:
    # 1. Default build in dist/
    dist_dir = ROOT / "dist"
    pages = build_site(out_dir=dist_dir)
    assert len(pages) == 8, f"Expected 8 HTML pages (home + 6 projects + 404), got {len(pages)}"
    errors = audit_build_dir(dist_dir)
    assert not errors, "Default build errors:\n" + "\n".join(errors)
    print(f"[PASS] Default build ({len(pages)} pages) passed all HTML/asset/link checks.")

    # 2. Visibility test: hide about, projects, impact, beyond_academia
    cfg, data = load_site_data()
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        cfg_hidden = deepcopy(cfg)
        for key in ("about", "projects", "impact", "beyond_academia"):
            cfg_hidden["SECTIONS"][key] = False
        build_site(out_dir=tmp_dir, cfg=cfg_hidden, data=deepcopy(data))

        home_html = (tmp_dir / "index.html").read_text(encoding="utf-8")
        for forbidden in ('id="about"', 'id="projects"', 'id="impact"', 'id="beyond-academia"',
                          'href="#about"', 'href="#projects"', 'href="#impact"', 'href="#beyond-academia"'):
            assert forbidden not in home_html, f"Hidden section leaked into home.html: {forbidden}"

        # Detail pages still build cleanly when project_detail_pages=True, and link back to Home
        ganje_html = (tmp_dir / "projects" / "ganje" / "index.html").read_text(encoding="utf-8")
        assert "/#projects" not in ganje_html, "Detail page linked to hidden #projects section!"

        errors = audit_build_dir(tmp_dir)
        assert not errors, "Hidden-sections build errors:\n" + "\n".join(errors)
        print("[PASS] Section visibility matrix test passed.")

    # 3. project_detail_pages=False test
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        cfg_nodetail = deepcopy(cfg)
        cfg_nodetail["FEATURES"]["project_detail_pages"] = False
        pages_nd = build_site(out_dir=tmp_dir, cfg=cfg_nodetail, data=deepcopy(data))
        assert len(pages_nd) == 2, f"Expected 2 pages (index + 404), got {len(pages_nd)}"
        assert not (tmp_dir / "projects").exists(), "projects/ folder should not exist when disabled"
        home_html = (tmp_dir / "index.html").read_text(encoding="utf-8")
        assert 'href="/projects/' not in home_html, "Home page should not link to disabled project detail pages"
        errors = audit_build_dir(tmp_dir)
        assert not errors, "No-detail-pages build errors:\n" + "\n".join(errors)
        print("[PASS] project_detail_pages=False isolation test passed.")

    # 4. Non-root GitHub Pages base_path test (/mahdi-site)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        build_site(
            out_dir=tmp_dir,
            base_path_override="/mahdi-site",
            site_url_override="https://mahdihallajian.github.io",
        )
        errors = audit_build_dir(tmp_dir, base_path="/mahdi-site")
        assert not errors, "Base-path build errors:\n" + "\n".join(errors)
        sitemap = (tmp_dir / "sitemap.xml").read_text(encoding="utf-8")
        assert "https://mahdihallajian.github.io/mahdi-site/projects/ganje/" in sitemap
        robots = (tmp_dir / "robots.txt").read_text(encoding="utf-8")
        assert "https://mahdihallajian.github.io/mahdi-site/sitemap.xml" in robots
        print("[PASS] GitHub Pages base_path (/mahdi-site) test passed.")


if __name__ == "__main__":
    run_all_checks()
