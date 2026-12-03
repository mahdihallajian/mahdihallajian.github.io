"""
Dedicated Project Detail Page Renderer (`/projects/<slug>/index.html`).
"""

from src.templates.html_utils import esc, icon, url_for


def render_project_detail(
    *,
    cfg: dict,
    project: dict,
    prev_project: dict | None,
    next_project: dict | None,
) -> str:
    base_path = cfg["SITE"]["base_path"]
    projects_section_visible = cfg["SECTIONS"].get("projects", True)
    back_href = url_for("/#projects" if projects_section_visible else "/", base_path)
    back_label = "Projects" if projects_section_visible else "Home"

    detail = project.get("detail", {})
    tags_html = "".join(f'<li class="tag">{esc(t)}</li>' for t in project.get("tags", []))

    blocks = []
    if detail.get("overview"):
        blocks.append(
            f'<section class="detail-block"><h2>Overview</h2><p>{esc(detail["overview"])}</p></section>'
        )
    if detail.get("motivation"):
        blocks.append(
            f'<section class="detail-block"><h2>Background &amp; Motivation</h2><p>{esc(detail["motivation"])}</p></section>'
        )
    if detail.get("role_details"):
        items = "\n          ".join(f"<li>{esc(r)}</li>" for r in detail["role_details"])
        blocks.append(
            f'<section class="detail-block"><h2>Role &amp; Responsibilities</h2><ul>{items}</ul></section>'
        )
    if detail.get("technical_approach"):
        blocks.append(
            f'<section class="detail-block"><h2>Technical Approach</h2><p>{esc(detail["technical_approach"])}</p></section>'
        )
    if detail.get("outcomes"):
        items = "\n          ".join(f"<li>{esc(o)}</li>" for o in detail["outcomes"])
        blocks.append(
            f'<section class="detail-block"><h2>Results &amp; Outcomes</h2><ul>{items}</ul></section>'
        )

    gallery = detail.get("gallery", [])
    if gallery:
        gallery_items = []
        for media in gallery:
            img_src = url_for(media["src"], base_path)
            caption = media.get("caption", "")
            caption_html = f'<div class="gallery-caption">{esc(caption)}</div>' if caption else ""
            gallery_items.append(
                f"""<button type="button" class="gallery-trigger"
                    data-lightbox-src="{esc(img_src)}"
                    data-lightbox-alt="{esc(media['alt'])}"
                    data-lightbox-caption="{esc(caption)}">
                  <img src="{esc(img_src)}" alt="{esc(media['alt'])}" width="800" height="500">
                  {caption_html}
                </button>"""
            )
        blocks.append(
            f'<section class="detail-block"><h2>Visuals</h2><div class="detail-gallery">{"".join(gallery_items)}</div></section>'
        )

    references = detail.get("references") or project.get("external_links") or []
    if references:
        ref_items = "\n          ".join(
            f'<li><a href="{esc(r["url"])}" target="_blank" rel="noopener noreferrer">{esc(r["label"])} {icon("external")}</a></li>'
            for r in references
        )
        blocks.append(
            f'<section class="detail-block"><h2>External References</h2><ul>{ref_items}</ul></section>'
        )

    if detail.get("pending_note"):
        blocks.append(f'<div class="detail-note">{esc(detail["pending_note"])}</div>')

    prev_html = "<span></span>"
    if prev_project:
        prev_url = url_for(f"/projects/{prev_project['slug']}/", base_path)
        prev_html = f'<a class="text-link" href="{esc(prev_url)}">{icon("arrow-left")}<span>{esc(prev_project["title"])}</span></a>'

    next_html = "<span></span>"
    if next_project:
        next_url = url_for(f"/projects/{next_project['slug']}/", base_path)
        next_html = f'<a class="text-link" href="{esc(next_url)}"><span>{esc(next_project["title"])}</span>{icon("arrow-right")}</a>'

    return f"""  <article class="container detail-page">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="{esc(url_for('/', base_path))}">Home</a>
      <span aria-hidden="true">/</span>
      <a href="{esc(back_href)}">{esc(back_label)}</a>
      <span aria-hidden="true">/</span>
      <span aria-current="page">{esc(project['title'])}</span>
    </nav>

    <header class="detail-header">
      <p class="detail-header__category">{esc(project['category'])}</p>
      <h1 class="detail-header__title">{esc(project['title'])}</h1>
      <p class="detail-header__summary">{esc(project['short_description'])}</p>
      <ul class="tag-list">{tags_html}</ul>
      <dl class="detail-meta">
        <div>
          <dt>Role</dt>
          <dd>{esc(project['role'])}</dd>
        </div>
        <div>
          <dt>Period / Status</dt>
          <dd>{esc(project['period'])}</dd>
        </div>
        <div>
          <dt>Category</dt>
          <dd>{esc(project['category'])}</dd>
        </div>
      </dl>
    </header>

    <div class="detail-body">
      {chr(10).join(blocks)}
    </div>

    <nav class="project-detail-nav" aria-label="Project navigation">
      {prev_html}
      <a class="btn btn--sm" href="{esc(back_href)}">Back to {esc(back_label)}</a>
      {next_html}
    </nav>
  </article>

  <dialog id="image-lightbox" class="lightbox-dialog" aria-label="Image preview">
    <div class="lightbox-dialog__header">
      <button type="button" class="icon-btn" data-lightbox-close aria-label="Close image preview">{icon("close")}</button>
    </div>
    <div class="lightbox-dialog__media"></div>
    <p class="lightbox-dialog__caption"></p>
  </dialog>"""
