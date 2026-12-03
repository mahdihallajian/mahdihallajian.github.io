"""
Clean 404 Page Template (GitHub Pages serves 404.html automatically).
"""

from src.templates.html_utils import esc, icon, url_for


def render_not_found(cfg: dict) -> str:
    home_url = url_for("/", cfg["SITE"]["base_path"])
    return f"""  <section class="section">
    <div class="container">
      <p class="section__eyebrow">404</p>
      <h1 class="hero__name">Page not found</h1>
      <p class="hero__intro">
        The requested page does not exist or may have been moved.
      </p>
      <a class="btn btn--primary" href="{esc(home_url)}">{icon("arrow-left")}<span>Return to Home</span></a>
    </div>
  </section>"""
