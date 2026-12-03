# Personal Academic Website — Mahdi Hallajian

A minimalist, fast-loading, zero-dependency static academic website designed for PhD applications, faculty outreach, and long-term career maintenance.

## Why This Architecture

- **Zero external dependencies**: Runs purely on standard Python 3 (already installed locally and on GitHub Actions) and outputs clean static HTML5, CSS, and ~3 KB of progressive-enhancement JavaScript.
- **Easy editing**: Every piece of text, configuration, and visibility toggle lives in simple Python data files under `src/data/`—no React, Node, or bundler knowledge required.
- **GitHub Pages ready**: Clean static routes (`/`, `/projects/ganje/`, `/projects/puppet-robot/`, etc.) work on direct visits, page refreshes, project repositories (`username.github.io/repo/`), user sites (`username.github.io/`), and custom domains.

---

## Directory Structure

```text
.
├── .github/workflows/deploy.yml   # Automatic GitHub Pages build & deploy
├── build.py                       # Static site generator -> outputs to dist/
├── serve.py                       # Local preview server with live auto-rebuild
├── public/                        # Static files copied straight into dist/
│   ├── favicon.svg                # Browser tab icon
│   ├── documents/
│   │   └── Mahdi-Hallajian-CV.pdf # CV download target (replace with final PDF)
│   └── images/
│       ├── profile-placeholder.svg
│       ├── og-card.svg
│       ├── projects/              # Project visuals
│       └── beyond/                # Personal hobby photos
└── src/
    ├── data/                      # ALL EDITABLE CONTENT LIVES HERE
    │   ├── site_config.py         # Section visibility, feature toggles, site URL
    │   ├── profile.py             # Name, headline, intro, CV link, photo, links
    │   ├── about.py               # Narrative biography & Academic Snapshot
    │   ├── research_interests.py  # Research focus areas
    │   ├── projects.py            # Projects & dedicated detail-page content
    │   ├── publications.py        # Academic papers & BibTeX
    │   ├── education.py           # Degrees, GPA, honors, TOEFL, coursework
    │   ├── impact.py              # Ganje metrics
    │   ├── experience.py          # Professional roles & teaching experience
    │   ├── skills.py              # Grouped technical skills & languages
    │   ├── interests.py           # Beyond Academia items
    │   └── contact.py             # Email, LinkedIn, optional phone
    ├── scripts/main.js            # Theme toggle, mobile menu, ScrollSpy, copy, lightbox
    ├── styles/                    # Design tokens, base, layout, sections CSS
    └── templates/                 # HTML rendering templates (rarely need editing)
```

---

## Local Preview & Build

Open a terminal inside this folder:

### Live Preview (Recommended while editing)

```bash
python serve.py
```

Open `http://127.0.0.1:8000` in your browser. Whenever you edit a file in `src/` or `public/`, `serve.py` detects the change and rebuilds automatically—just refresh your browser.

### One-Off Production Build

```bash
python build.py
```

This generates the complete static website inside `dist/`.

---

## Quick Editing Guide (Where to Change Everything)

| What you want to edit | File to open |
| --- | --- |
| **Show / hide any section** | `src/data/site_config.py` (`SECTIONS`) |
| **Dark mode, animations, phone visibility, project pages** | `src/data/site_config.py` (`FEATURES`) |
| **Production URL / custom domain** | `src/data/site_config.py` (`SITE["site_url"]`) |
| **Name, headline, intro, external profile links** | `src/data/profile.py` |
| **Profile photograph** | Replace image in `public/images/`, update `PROFILE["photo"]` in `src/data/profile.py` |
| **Downloadable CV** | Replace `public/documents/Mahdi-Hallajian-CV.pdf` with your final exported PDF |
| **About Me narrative** | `src/data/about.py` |
| **Research interests** | `src/data/research_interests.py` |
| **Projects & detail pages** | `src/data/projects.py` |
| **Publications & BibTeX** | `src/data/publications.py` |
| **Education, honors, TOEFL, coursework** | `src/data/education.py` |
| **Impact metrics** | `src/data/impact.py` |
| **Professional & teaching experience** | `src/data/experience.py` |
| **Skills & languages** | `src/data/skills.py` |
| **Beyond Academia** | `src/data/interests.py` |
| **Contact details** | `src/data/contact.py` |

---

## Common Recipes

### 1. How to Hide or Show Any Section

Open `src/data/site_config.py` and find `SECTIONS`:

```python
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
    "beyond_academia": False,  # <-- Hidden from page and navigation!
    "contact": True,
}
```

Save the file. The hidden section disappears from the page and the navigation bar without deleting any of your content.

To disable dedicated `/projects/<slug>/` pages while keeping the main Projects section (or vice versa), toggle `"project_detail_pages"` inside `FEATURES` in the same file.

### 2. How to Add a New Project

1. Save an image (if you have one) in `public/images/projects/`, e.g. `my-project.webp`.
2. Open `src/data/projects.py`.
3. Copy one of the project dictionaries inside `PROJECTS["items"]`, paste it at the desired position, and update:
   - `"slug"`: URL-safe identifier (e.g. `"network-routing-study"` -> `/projects/network-routing-study/`)
   - `"title"`, `"short_description"`, `"category"`, `"role"`, `"period"`
   - `"image"`: `"/images/projects/my-project.webp"`
   - `"detail"`: fill in `overview`, `motivation`, `role_details`, `technical_approach`, `outcomes`, `gallery`, `references`.
4. Preview locally with `python serve.py`.

### 3. How to Add a New Publication

1. Open `src/data/publications.py`.
2. Copy the commented template (or the existing entry) inside `PUBLICATIONS["items"]` and add the new publication at the top of the list.
3. Fill in `year`, `title`, `authors`, `venue`, `doi`, `doi_url`, `summary`, and `bibtex`.

---

## Image Optimization Guide

Keep images fast and crisp for professors on any connection:

- **Format**: Prefer `.webp` or `.avif` for photographs (keep `.svg` for diagrams/schematics).
- **Recommended dimensions**:
  - **Profile photo**: `800 × 1000 px` (4:5 portrait), under ~120 KB.
  - **Project cover / gallery images**: `1200 × 750 px` (16:10), under ~180 KB.
  - **Beyond Academia photos**: `720 × 480 px` (3:2), under ~100 KB.
- **Alt text**: Always write a concise, descriptive `alt` string in the corresponding `src/data/*.py` file so screen readers and search engines understand the image.

---

## Deploying to GitHub Pages (Free Hosting)

The repository includes `.github/workflows/deploy.yml`, which automatically builds and publishes your site whenever you push to `main`.

### First-Time GitHub Setup

1. Create a new repository on GitHub:
   - **Option A (Personal root site)**: name it `<your-github-username>.github.io` (serves at `https://<your-github-username>.github.io/`).
   - **Option B (Project repository)**: name it e.g. `academic-website` (serves at `https://<your-github-username>.github.io/academic-website/`). The GitHub Actions workflow handles the `/academic-website` base path automatically.
2. Push this folder to GitHub (replacing `<YOUR_REPO_URL>` with your repository URL):
   ```bash
   git init
   git branch -M main
   git add .
   git commit -m "Initial academic website"
   git remote add origin <YOUR_REPO_URL>
   git push -u origin main
   ```
3. On GitHub, open your repository **Settings → Pages**:
   - Under **Build and deployment → Source**, select **GitHub Actions**.
4. Wait ~30 seconds for the **Deploy Academic Website to GitHub Pages** workflow under the **Actions** tab to finish. Your live URL will appear under **Settings → Pages**.

### Everyday Update Workflow

After editing content locally and checking it with `python serve.py`:

```bash
git add .
git commit -m "Update website content"
git push
```

GitHub Actions automatically rebuilds and updates the live website.

---

## Connecting a Custom Domain Later

1. **In GitHub**: Go to **Repository Settings → Pages → Custom domain**, enter your domain (e.g. `mahdihallajian.com` or `www.mahdihallajian.com`), and click **Save**.
2. **At your DNS provider**:
   - For an apex domain (`mahdihallajian.com`), add `A` records pointing to GitHub Pages' four IP addresses (`185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`).
   - For a `www` subdomain (`www.mahdihallajian.com`), add a `CNAME` record pointing to `<your-github-username>.github.io`.
3. **Enable HTTPS**: Once DNS propagates, return to **Settings → Pages** and check **Enforce HTTPS** (GitHub provisions a free Let's Encrypt TLS certificate automatically).
4. **Update `site_url`**: In `src/data/site_config.py`, update `SITE["site_url"]` to `"https://mahdihallajian.com"` (keeping `SITE["base_path"] = ""`) so canonical tags, Open Graph URLs, and `sitemap.xml` match your custom domain, then commit and push.

---

## Placeholders to Replace Before Publishing

- [ ] **CV PDF**: Replace `public/documents/Mahdi-Hallajian-CV.pdf` with your final updated academic CV PDF (note: the original `.docx` draft in the workspace is ignored by `.gitignore` so it is not published by accident).
- [ ] **Portrait Photo**: Replace `public/images/profile-placeholder.svg` with your headshot and update `PROFILE["photo"]` in `src/data/profile.py` (set `"is_placeholder": False`).
- [ ] **Project Visuals**: Replace placeholders in `public/images/projects/` (especially `ganje-network.svg` and `puppet-robot.svg`) as authentic photos become available.
- [ ] **Beyond Academia Photos**: Optionally replace `public/images/beyond/*.svg` with personal photos.
- [ ] **Optional Academic Links**: In `src/data/profile.py`, uncomment Google Scholar / GitHub / ORCID once ready.
- [ ] **Production URL**: Update `SITE["site_url"]` in `src/data/site_config.py` to match your actual GitHub username or custom domain.
