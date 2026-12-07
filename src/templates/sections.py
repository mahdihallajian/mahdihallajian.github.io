"""
Section Renderers for the Single-Page Academic Website.

Every section renderer checks `site_config` so hidden sections never appear
and internal links never point to disabled sections or disabled detail pages.
"""

from src.templates.html_utils import esc, icon, url_for


def _section_header(eyebrow: str, title: str, intro: str = "", heading_id: str = "") -> str:
    id_attr = f' id="{esc(heading_id)}"' if heading_id else ""
    intro_html = f'<p class="section__intro">{esc(intro)}</p>' if intro else ""
    return (
        '<header class="section__header">\n'
        f'      <p class="section__eyebrow">{esc(eyebrow)}</p>\n'
        f'      <h2 class="section__title"{id_attr}>{esc(title)}</h2>\n'
        f"      {intro_html}\n"
        "    </header>"
    )


def _render_kicker(cfg: dict, data: dict) -> str:
    """Render hero kicker items, safely resolving internal project/section links."""
    profile = data["profile"]
    items = profile.get("kicker_items")
    if not items:
        return esc(profile.get("kicker", ""))

    sections = cfg["SECTIONS"]
    base_path = cfg["SITE"]["base_path"]
    detail_pages_enabled = cfg["FEATURES"].get("project_detail_pages", True)
    visible_projects = {
        p["slug"]: p for p in data["projects"]["items"] if p.get("visible", True)
    }

    parts = []
    for item in items:
        text_html = esc(item["text"])
        href = None
        slug = item.get("project_slug")
        if slug:
            project = visible_projects.get(slug)
            if sections.get("projects", False) and project:
                href = f"#project-{esc(slug)}"
            elif detail_pages_enabled and project and project.get("detail_page", True):
                href = esc(url_for(f"/projects/{slug}/", base_path))
            elif sections.get("experience", False):
                href = "#experience"
        elif item.get("href"):
            raw_href = item["href"]
            if raw_href.startswith("#"):
                target_key = raw_href[1:].replace("-", "_")
                if sections.get(target_key, False):
                    href = esc(raw_href)
            else:
                href = esc(url_for(raw_href, base_path))

        if href:
            parts.append(f'<a class="hero__kicker-link" href="{href}">{text_html}</a>')
        else:
            parts.append(f"<span>{text_html}</span>")

    sep = '<span class="hero__kicker-sep" aria-hidden="true">|</span>'
    return sep.join(parts)


def render_home(cfg: dict, data: dict) -> str:
    profile = data["profile"]
    base_path = cfg["SITE"]["base_path"]
    sections = cfg["SECTIONS"]

    cv = profile["cv"]
    cv_url = url_for(cv["url"], base_path)

    actions = [
        f'<a class="btn btn--primary" href="{esc(cv_url)}" download>{icon("download")}<span>{esc(cv["label"])}</span></a>'
    ]
    if sections.get("projects", False):
        actions.append(
            f'<a class="btn" href="#projects"><span>View Projects</span>{icon("arrow-right")}</a>'
        )

    profile_links = []
    if sections.get("contact", False):
        profile_links.append('<a class="hero__link" href="#contact">Contact</a>')
    for link in profile["links"]:
        href = url_for(link["url"], base_path)
        attrs = ' target="_blank" rel="noopener noreferrer"' if link.get("external") else ""
        profile_links.append(
            f'<a class="hero__link" href="{esc(href)}"{attrs}>'
            f'{icon(link.get("icon", "external"))}<span>{esc(link["label"])}</span></a>'
        )

    photo = profile["photo"]
    photo_src = url_for(photo["src"], base_path)
    caption_html = ""
    if photo.get("is_placeholder") and photo.get("caption"):
        caption_html = f'<figcaption class="hero__photo-caption">{esc(photo["caption"])}</figcaption>'

    links_html = f'<div class="hero__links">{" ".join(profile_links)}</div>' if profile_links else ""

    return f"""  <section id="home" class="section section--hero" aria-labelledby="hero-name">
    <div class="container hero">
      <div class="hero__header">
        <p class="hero__kicker">{_render_kicker(cfg, data)}</p>
        <h1 id="hero-name" class="hero__name">{esc(profile['name'])}</h1>
      </div>
      <figure class="hero__photo-figure">
        <img class="hero__photo" src="{esc(photo_src)}" alt="{esc(photo['alt'])}" width="400" height="500">
        {caption_html}
      </figure>
      <div class="hero__body">
        <p class="hero__headline">{esc(profile['headline'])}</p>
        <p class="hero__intro">{esc(profile['intro'])}</p>
        <div class="hero__direction">
          <span class="hero__direction-label">{esc(profile['research_direction_label'])}</span>
          <span class="hero__direction-text">{esc(profile['research_direction'])}</span>
        </div>
        <div class="hero__actions">
          {' '.join(actions)}
        </div>
        {links_html}
      </div>
    </div>
  </section>"""


def render_about(cfg: dict, data: dict) -> str:
    about = data["about"]
    paragraphs_html = "\n        ".join(f"<p>{esc(p)}</p>" for p in about["paragraphs"])
    facts_html = "\n          ".join(
        (
            '<div class="about-summary__item">\n'
            f"            <dt>{esc(item['label'])}</dt>\n"
            f"            <dd>{esc(item['value'])}</dd>\n"
            "          </div>"
        )
        for item in about["summary_facts"]
    )
    return f"""  <section id="about" class="section reveal" aria-labelledby="about-heading">
    <div class="container">
      {_section_header(about['eyebrow'], about['title'], heading_id='about-heading')}
      <div class="about-grid">
        <div class="about-prose">
          {paragraphs_html}
        </div>
        <aside class="about-summary" aria-label="{esc(about['summary_title'])}">
          <h3 class="about-summary__title">{esc(about['summary_title'])}</h3>
          <dl class="about-summary__list">
            {facts_html}
          </dl>
        </aside>
      </div>
    </div>
  </section>"""


def render_research_interests(cfg: dict, data: dict) -> str:
    ri = data["research_interests"]
    cards_html = "\n        ".join(
        (
            '<article class="research-item">\n'
            f'          <span class="research-item__stage">{esc(item["stage"])}</span>\n'
            f'          <h3 class="research-item__title">{esc(item["title"])}</h3>\n'
            f'          <p class="research-item__desc">{esc(item["description"])}</p>\n'
            "        </article>"
        )
        for item in ri["items"]
    )
    return f"""  <section id="research-interests" class="section reveal" aria-labelledby="research-heading">
    <div class="container">
      {_section_header(ri['eyebrow'], ri['title'], ri.get('intro', ''), heading_id='research-heading')}
      <div class="research-grid">
        {cards_html}
      </div>
    </div>
  </section>"""


def _render_project_card(project: dict, base_path: str, detail_pages_enabled: bool) -> str:
    has_detail = detail_pages_enabled and project.get("detail_page", True)
    detail_url = url_for(f"/projects/{project['slug']}/", base_path)
    img_src = url_for(project["image"], base_path)

    if has_detail:
        title_html = f'<a href="{esc(detail_url)}">{esc(project["title"])}</a>'
    else:
        title_html = esc(project["title"])

    tags_html = "".join(f'<li class="tag">{esc(tag)}</li>' for tag in project.get("tags", []))

    footer_links = []
    if has_detail:
        footer_links.append(
            f'<a class="text-link" href="{esc(detail_url)}"><span>Project details</span>{icon("arrow-right")}</a>'
        )
    for ext in project.get("external_links", []):
        ext_url = url_for(ext["url"], base_path)
        footer_links.append(
            f'<a class="text-link" href="{esc(ext_url)}" target="_blank" rel="noopener noreferrer">'
            f'<span>{esc(ext["label"])}</span>{icon("external")}</a>'
        )

    footer_html = ""
    if footer_links:
        footer_html = f'<div class="project-card__footer">{" ".join(footer_links)}</div>'

    return f"""        <article id="project-{esc(project['slug'])}" class="project-card">
          <div class="project-card__thumb">
            <img src="{esc(img_src)}" alt="{esc(project['image_alt'])}" loading="lazy" width="800" height="500">
          </div>
          <div class="project-card__body">
            <p class="project-card__category">{esc(project['category'])}</p>
            <h3 class="project-card__title">{title_html}</h3>
            <p class="project-card__desc">{esc(project['short_description'])}</p>
            <ul class="tag-list">{tags_html}</ul>
            {footer_html}
          </div>
        </article>"""


def render_projects(cfg: dict, data: dict) -> str:
    projects_data = data["projects"]
    base_path = cfg["SITE"]["base_path"]
    detail_pages_enabled = cfg["FEATURES"].get("project_detail_pages", True)

    visible_projects = [p for p in projects_data["items"] if p.get("visible", True)]
    featured = next((p for p in visible_projects if p.get("featured")), None)
    others = [p for p in visible_projects if p is not featured]

    featured_html = ""
    if featured:
        has_detail = detail_pages_enabled and featured.get("detail_page", True)
        detail_url = url_for(f"/projects/{featured['slug']}/", base_path)
        img_src = url_for(featured["image"], base_path)
        highlights_html = "\n            ".join(f"<li>{esc(h)}</li>" for h in featured.get("highlights", []))
        tags_html = "".join(f'<li class="tag">{esc(t)}</li>' for t in featured.get("tags", []))

        actions = []
        if has_detail:
            actions.append(
                f'<a class="btn btn--primary btn--sm" href="{esc(detail_url)}"><span>Read Case Study</span>{icon("arrow-right")}</a>'
            )
        for ext in featured.get("external_links", []):
            actions.append(
                f'<a class="btn btn--sm" href="{esc(ext["url"])}" target="_blank" rel="noopener noreferrer">'
                f'<span>{esc(ext["label"])}</span>{icon("external")}</a>'
            )

        featured_html = f"""      <article id="project-{esc(featured['slug'])}" class="project-featured">
        <div>
          <p class="project-featured__eyebrow">Featured Initiative · {esc(featured['category'])}</p>
          <h3 class="project-featured__title">{esc(featured['title'])}</h3>
          <p class="project-featured__meta">{esc(featured['role'])} · {esc(featured['period'])}</p>
          <p class="project-featured__desc">{esc(featured['short_description'])}</p>
          <ul class="project-highlights">
            {highlights_html}
          </ul>
          <ul class="tag-list">{tags_html}</ul>
          <div class="hero__actions">{' '.join(actions)}</div>
        </div>
        <div class="project-media-frame">
          <img src="{esc(img_src)}" alt="{esc(featured['image_alt'])}" loading="lazy" width="800" height="500">
        </div>
      </article>"""

    cards_html = "\n".join(
        _render_project_card(p, base_path, detail_pages_enabled) for p in others
    )

    return f"""  <section id="projects" class="section reveal" aria-labelledby="projects-heading">
    <div class="container">
      {_section_header(projects_data['eyebrow'], projects_data['title'], projects_data.get('intro', ''), heading_id='projects-heading')}
      {featured_html}
      <div class="projects-grid">
{cards_html}
      </div>
    </div>
  </section>"""


def render_publications(cfg: dict, data: dict) -> str:
    pubs = data["publications"]
    base_path = cfg["SITE"]["base_path"]
    detail_pages_enabled = cfg["FEATURES"].get("project_detail_pages", True)
    visible_slugs = {
        p["slug"]
        for p in data["projects"]["items"]
        if p.get("visible", True) and p.get("detail_page", True)
    }

    rows = []
    for item in pubs["items"]:
        highlight = item.get("highlight_author", "")
        authors_formatted = ", ".join(
            f"<strong>{esc(a)}</strong>" if a == highlight else esc(a)
            for a in item["authors"]
        )

        actions = [
            f'<a class="btn btn--sm" href="{esc(item["doi_url"])}" target="_blank" rel="noopener noreferrer">'
            f'<span>DOI: {esc(item["doi"])}</span>{icon("external")}</a>'
        ]
        if item.get("bibtex"):
            actions.append(
                f'<button type="button" class="btn btn--sm btn--copy" data-copy-text="{esc(item["bibtex"])}">'
                f'{icon("copy")}<span data-copy-label>Copy BibTeX</span></button>'
            )
        slug = item.get("project_slug", "")
        if slug and detail_pages_enabled and slug in visible_slugs:
            proj_url = url_for(f"/projects/{slug}/", base_path)
            actions.append(
                f'<a class="text-link" href="{esc(proj_url)}"><span>Related project</span>{icon("arrow-right")}</a>'
            )

        summary_html = f'<p class="pub-item__summary">{esc(item["summary"])}</p>' if item.get("summary") else ""

        rows.append(
            f"""        <article class="pub-item">
          <div class="pub-item__year">{esc(item['year'])}</div>
          <div>
            <h3 class="pub-item__title">{esc(item['title'])}</h3>
            <p class="pub-item__authors">{authors_formatted}</p>
            <p class="pub-item__venue">{esc(item['venue'])}</p>
            {summary_html}
            <div class="pub-item__actions">
              {' '.join(actions)}
            </div>
          </div>
        </article>"""
        )

    return f"""  <section id="publications" class="section reveal" aria-labelledby="publications-heading">
    <div class="container">
      {_section_header(pubs['eyebrow'], pubs['title'], pubs.get('intro', ''), heading_id='publications-heading')}
      <div class="pub-list">
{chr(10).join(rows)}
      </div>
    </div>
  </section>"""


def render_education(cfg: dict, data: dict) -> str:
    edu = data["education"]
    show_coursework = cfg["FEATURES"].get("show_coursework", True)

    degrees_html = "\n        ".join(
        f"""<article class="edu-item">
          <div class="edu-item__period">{esc(d['period'])}</div>
          <div>
            <h3 class="edu-item__degree">{esc(d['degree'])}</h3>
            <p class="edu-item__school">
              <a href="{esc(d['institution_url'])}" target="_blank" rel="noopener noreferrer">{esc(d['institution'])}</a>
              · {esc(d['location'])} · <span class="edu-item__gpa">{esc(d['gpa'])}</span>
            </p>
            <p class="edu-item__notes">{esc(d['notes'])}</p>
          </div>
        </article>"""
        for d in edu["degrees"]
    )

    honors_html = "\n        ".join(
        f"""<article class="honor-card">
          <p class="honor-card__year">{esc(h['year'])}</p>
          <h4 class="honor-card__title">{esc(h['title'])}</h4>
          <p class="honor-card__detail">{esc(h['detail'])}</p>
        </article>"""
        for h in edu["honors"]
    )

    coursework_html = ""
    if show_coursework and edu.get("coursework_groups"):
        groups = "\n        ".join(
            f"""<div class="coursework-group">
          <h4 class="coursework-group__title">{esc(g['group'])}</h4>
          <ul class="coursework-group__list">
            {''.join(f'<li class="tag">{esc(c)}</li>' for c in g['courses'])}
          </ul>
        </div>"""
            for g in edu["coursework_groups"]
        )
        coursework_html = f"""
      <h3 class="sub-heading">{esc(edu['coursework_title'])}</h3>
      <div class="coursework-grid">
        {groups}
      </div>"""

    return f"""  <section id="education" class="section reveal" aria-labelledby="education-heading">
    <div class="container">
      {_section_header(edu['eyebrow'], edu['title'], heading_id='education-heading')}
      <div class="edu-list">
        {degrees_html}
      </div>
      <h3 class="sub-heading">{esc(edu['honors_title'])}</h3>
      <div class="honors-grid">
        {honors_html}
      </div>{coursework_html}
    </div>
  </section>"""


def render_impact(cfg: dict, data: dict) -> str:
    impact = data["impact"]
    metrics_html = "\n        ".join(
        f"""<div class="impact-metric">
          <div class="impact-metric__value">{esc(m['value'])}</div>
          <div class="impact-metric__label">{esc(m['label'])}</div>
          <div class="impact-metric__detail">{esc(m['detail'])}</div>
        </div>"""
        for m in impact["metrics"]
    )
    return f"""  <section id="impact" class="section reveal" aria-labelledby="impact-heading">
    <div class="container">
      {_section_header(impact['eyebrow'], impact['title'], impact.get('caption', ''), heading_id='impact-heading')}
      <div class="impact-grid">
        {metrics_html}
      </div>
    </div>
  </section>"""


def render_experience(cfg: dict, data: dict) -> str:
    exp = data["experience"]
    show_teaching = cfg["FEATURES"].get("show_teaching", True)

    roles_html = []
    for item in exp["professional"]:
        bullets = "\n            ".join(f"<li>{esc(b)}</li>" for b in item["highlights"])
        roles_html.append(
            f"""        <article class="exp-item">
          <div>
            <div class="exp-item__period">{esc(item['period'])}</div>
            <div class="exp-item__location">{esc(item['location'])}</div>
          </div>
          <div>
            <div class="exp-item__header">
              <h3 class="exp-item__org"><a href="{esc(item['organization_url'])}" target="_blank" rel="noopener noreferrer">{esc(item['organization'])}</a></h3>
            </div>
            <p class="exp-item__role">{esc(item['role'])}</p>
            <p class="exp-item__summary">{esc(item['summary'])}</p>
            <ul class="exp-item__highlights">
              {bullets}
            </ul>
          </div>
        </article>"""
        )

    teaching_html = ""
    if show_teaching and exp.get("teaching"):
        t_items = "\n        ".join(
            f"""<li class="teaching-item">
          <div class="teaching-item__role">{esc(t['role'])}</div>
          <div class="teaching-item__meta">{esc(t['organization'])} · {esc(t['period'])}</div>
        </li>"""
            for t in exp["teaching"]
        )
        teaching_html = f"""
      <h3 class="sub-heading">{esc(exp['teaching_title'])}</h3>
      <ul class="teaching-list">
        {t_items}
      </ul>"""

    return f"""  <section id="experience" class="section reveal" aria-labelledby="experience-heading">
    <div class="container">
      {_section_header(exp['eyebrow'], exp['title'], heading_id='experience-heading')}
      <div class="exp-list">
{chr(10).join(roles_html)}
      </div>{teaching_html}
    </div>
  </section>"""


def render_skills(cfg: dict, data: dict) -> str:
    skills = data["skills"]
    rows_html = "\n        ".join(
        f"""<div class="skill-row">
          <div class="skill-row__category">{esc(g['category'])}</div>
          <ul class="skill-row__items">
            {''.join(f'<li class="skill-pill">{esc(item)}</li>' for item in g['items'])}
          </ul>
        </div>"""
        for g in skills["groups"]
    )
    return f"""  <section id="skills" class="section reveal" aria-labelledby="skills-heading">
    <div class="container">
      {_section_header(skills['eyebrow'], skills['title'], heading_id='skills-heading')}
      <div class="skills-table">
        {rows_html}
      </div>
    </div>
  </section>"""


def render_beyond_academia(cfg: dict, data: dict) -> str:
    interests = data["interests"]
    base_path = cfg["SITE"]["base_path"]
    cards_html = "\n        ".join(
        f"""<article class="beyond-card">
          <img class="beyond-card__img" src="{esc(url_for(item['image'], base_path))}" alt="{esc(item['alt'])}" loading="lazy" width="480" height="320">
          <div class="beyond-card__body">
            <h3 class="beyond-card__title">{esc(item['title'])}</h3>
            <p class="beyond-card__desc">{esc(item['description'])}</p>
          </div>
        </article>"""
        for item in interests["items"]
    )
    return f"""  <section id="beyond-academia" class="section reveal" aria-labelledby="beyond-heading">
    <div class="container">
      {_section_header(interests['eyebrow'], interests['title'], interests.get('intro', ''), heading_id='beyond-heading')}
      <div class="beyond-grid">
        {cards_html}
      </div>
    </div>
  </section>"""


def render_contact(cfg: dict, data: dict) -> str:
    contact = data["contact"]
    profile = data["profile"]
    base_path = cfg["SITE"]["base_path"]
    show_phone = cfg["FEATURES"].get("show_phone", False)

    phone_html = ""
    if show_phone and contact.get("phone"):
        phone_html = f"""
          <div class="contact-row">
            <span class="contact-row__label">Phone</span>
            <div class="contact-row__value">
              <a href="tel:{esc(contact['phone'].replace(' ', '').replace('(', '').replace(')', ''))}">{esc(contact['phone'])}</a>
            </div>
          </div>"""

    cv_url = url_for(profile["cv"]["url"], base_path)

    return f"""  <section id="contact" class="section reveal" aria-labelledby="contact-heading">
    <div class="container">
      {_section_header(contact['eyebrow'], contact['title'], heading_id='contact-heading')}
      <div class="contact-grid">
        <div>
          <h3 class="contact-heading">{esc(contact['heading'])}</h3>
          <p class="contact-copy">{esc(contact['invitation'])}</p>
        </div>
        <div class="contact-box">
          <div class="contact-row">
            <span class="contact-row__label">Email</span>
            <div class="contact-row__value">
              <a href="mailto:{esc(contact['email'])}">{esc(contact['email'])}</a>
              <button type="button" class="btn btn--sm btn--copy" data-copy-text="{esc(contact['email'])}">
                {icon('copy')}<span data-copy-label>Copy</span>
              </button>
            </div>
          </div>
          <div class="contact-row">
            <span class="contact-row__label">LinkedIn</span>
            <div class="contact-row__value">
              <a href="{esc(contact['linkedin']['url'])}" target="_blank" rel="noopener noreferrer">{esc(contact['linkedin']['label'])}</a>
            </div>
          </div>
          <div class="contact-row">
            <span class="contact-row__label">Curriculum Vitae</span>
            <div class="contact-row__value">
              <a href="{esc(cv_url)}" download>{esc(profile['cv']['label'])}</a>
            </div>
          </div>{phone_html}
        </div>
      </div>
    </div>
  </section>"""


SECTION_RENDERERS = {
    "home": render_home,
    "about": render_about,
    "research_interests": render_research_interests,
    "projects": render_projects,
    "publications": render_publications,
    "education": render_education,
    "impact": render_impact,
    "experience": render_experience,
    "skills": render_skills,
    "beyond_academia": render_beyond_academia,
    "contact": render_contact,
}
