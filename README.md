# AKECHI-SUN website

**明日への叡智を。 / Wisdom for a Brighter Future**

The website for Akechi's online Japanese lessons. It is plain HTML and CSS with no build step, hosted for free on GitHub Pages.

## Status
- Staging repo, owned by Retro099. Private for now.
- Akechi's `Q1–Q11` answers are applied on branch `t014-akechi-answers`, and preview is published to `Retro099/akechi-preview` (`https://retro099.github.io/akechi-preview/`).
- Next step: Akechi creates her GitHub account/repo using `review/GITHUB_SETUP_GUIDE_JA.md`, adds `Retro099` as collaborator, and production files are pushed to her repo for `akechi-sun.com`.

## Structure
```
index.html          language chooser (日本語 / English)
ja/                 12 Japanese pages
en/                 12 English pages
404.html            bilingual error page
assets/css/style.css  one shared stylesheet
assets/js/nav.js    progressive-enhancement mobile menu
assets/img/         illustrations (no photos)
PLAN.md             page map, confirmed decisions, launch steps
```

Each language has the same 12 pages:

| Page | ja | en |
|---|---|---|
| Home | ja/index.html | en/index.html |
| Japanese Lessons | ja/lessons.html | en/lessons.html |
| Learning Materials | ja/materials.html | en/materials.html |
| Learning Support | ja/support.html | en/support.html |
| About | ja/about.html | en/about.html |
| Contact | ja/contact.html | en/contact.html |
| Prices | ja/prices.html | en/prices.html |
| Free trial and booking | ja/trial.html | en/trial.html |
| Policies (cancellation, payment, privacy) | ja/policy.html | en/policy.html |
| Materials Terms of Service | ja/terms-materials.html | en/terms-materials.html |
| Specified Commercial Transactions Act | ja/tokushoho.html | en/tokushoho.html |
| FAQ | ja/faq.html | en/faq.html |

## How to edit
1. Edit the HTML file you need. Every page shares `assets/css/style.css`.
2. When you change a page in one language, change the matching page in the other language too.
3. Open the file in a browser to check it, then commit.

## Rules
- Show the brand **AKECHI-SUN** and the first name **Akechi** only. Never show her full name.
- Use illustrations, not photos.
- Don't reuse content from her old website or LinkedIn.
- Don't advertise administrative or tax (行政/税務) services. See PLAN.md.

## Publishing (later)
Once it's approved: transfer the repo to Akechi, make it public, and turn on Pages under Settings > Pages, from `main` and `/ (root)`. It goes live at `https://<her-username>.github.io/akechi-site/`.

## Building Client Preview Package
To build a clean client-preview zip package containing only public website files (excluding `.git`, `review/`, internal docs, and scripts):
- **PowerShell (Windows):**
  ```powershell
  pwsh -ExecutionPolicy Bypass -File scripts/build-preview-zip.ps1
  ```
- **Python (Cross-Platform):**
  ```bash
  python scripts/build_preview_zip.py
  ```
This generates `dist/akechi-site-preview.zip` (ignored by git), ready to be shared with Akechi or opened locally via `file://`.

