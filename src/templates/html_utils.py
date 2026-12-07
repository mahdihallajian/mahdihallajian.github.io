"""
Small HTML escaping, URL resolution, and inline SVG icon helpers.
Zero external dependencies.
"""

from html import escape
import re


def esc(value) -> str:
    """Escape text safely for HTML bodies and quoted attributes."""
    if value is None:
        return ""
    return escape(str(value), quote=True)


def slug_to_id(section_key: str) -> str:
    """Convert config keys like 'research_interests' into clean HTML IDs."""
    return section_key.replace("_", "-")


def url_for(path: str, base_path: str = "") -> str:
    """Prefix internal paths cleanly with base_path without double slashes."""
    if not path:
        return base_path or "/"
    if re.match(r"^(https?://|mailto:|tel:|#)", path):
        return path
    clean_base = base_path.rstrip("/")
    clean_path = "/" + path.lstrip("/")
    if clean_path == "//":
        clean_path = "/"
    return f"{clean_base}{clean_path}" if clean_base else clean_path


def abs_url(path: str, site_url: str, base_path: str = "") -> str:
    """Build an absolute URL for canonical tags, Open Graph, and sitemap.xml."""
    clean_site = site_url.rstrip("/")
    rel = url_for(path, base_path)
    return f"{clean_site}{rel}"


_ICONS = {
    "mail": (
        '<rect x="2" y="4" width="20" height="16" rx="2"/>'
        '<path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'
    ),
    "linkedin": (
        '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/>'
        '<rect width="4" height="12" x="2" y="9"/>'
        '<circle cx="4" cy="4" r="2"/>'
    ),
    "download": (
        '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>'
        '<polyline points="7 10 12 15 17 10"/>'
        '<line x1="12" x2="12" y1="15" y2="3"/>'
    ),
    "external": (
        '<path d="M15 3h6v6"/>'
        '<path d="M10 14 21 3"/>'
        '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'
    ),
    "arrow-right": (
        '<path d="M5 12h14"/>'
        '<path d="m12 5 7 7-7 7"/>'
    ),
    "arrow-left": (
        '<path d="m12 19-7-7 7-7"/>'
        '<path d="M19 12H5"/>'
    ),
    "arrow-up": (
        '<path d="m5 12 7-7 7 7"/>'
        '<path d="M12 19V5"/>'
    ),
    "copy": (
        '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/>'
        '<path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>'
    ),
    "sun": (
        '<circle cx="12" cy="12" r="4"/>'
        '<path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41'
        'M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>'
    ),
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "menu": (
        '<line x1="4" x2="20" y1="12" y2="12"/>'
        '<line x1="4" x2="20" y1="6" y2="6"/>'
        '<line x1="4" x2="20" y1="18" y2="18"/>'
    ),
    "close": (
        '<path d="M18 6 6 18"/>'
        '<path d="m6 6 12 12"/>'
    ),
    "github": (
        '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5'
        '.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2'
        'c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5'
        '-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/>'
        '<path d="M9 18c-4.51 2-5-2-7-2"/>'
    ),
    "scholar": (
        '<path d="M22 10v6M2 10l10-5 10 5-10 5z"/>'
        '<path d="M6 12v5c3 3 9 3 12 0v-5"/>'
    ),
}


def icon(name: str, extra_class: str = "") -> str:
    """Render a tiny, crisp inline SVG stroke icon."""
    body = _ICONS.get(name)
    if not body:
        return ""
    cls = f"icon {extra_class}".strip()
    return (
        f'<svg class="{esc(cls)}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{body}</svg>'
    )
