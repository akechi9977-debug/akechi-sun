# AKECHI-SUN website

**明日への叡智を。 / Wisdom for a Brighter Future**

The website for Akechi's online Japanese lessons. It is plain HTML and CSS with no build step, hosted for free on GitHub Pages.

## Status
- Staging repo, owned by Retro099. Private for now.
- It moves to Akechi's own GitHub account once she approves it, and Retro stays on as a collaborator who pushes changes.
- The `setup` branch has the skeleton. `main` stays clean until review.
- Akechi reviews it from **Dec 7, 2026** (she is busy Dec 1 to 4).

## Structure
```
index.html          language chooser (日本語 / English)
ja/                 8 Japanese pages
en/                 8 English pages
assets/css/style.css  one shared stylesheet
assets/img/         illustrations (no photos)
PLAN.md             page map, content sources, open issues
```

Each language has the same 8 pages:

| Page | ja | en |
|---|---|---|
| Home | ja/index.html | en/index.html |
| About | ja/about.html | en/about.html |
| Lessons | ja/lessons.html | en/lessons.html |
| Prices | ja/prices.html | en/prices.html |
| Free trial and booking | ja/trial.html | en/trial.html |
| Policies (cancellation, payment) | ja/policy.html | en/policy.html |
| FAQ | ja/faq.html | en/faq.html |
| Contact | ja/contact.html | en/contact.html |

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

