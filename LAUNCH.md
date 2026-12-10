# AKECHI-SUN Website — Production Launch Checklist

> [!NOTE]
> **Reference Guide Only**: These instructions are for the future handover day when Akechi approves the website and the repository is transferred to her own GitHub account. **Do not perform these steps today.**

---

## 1. Pre-Launch Code Cleanups

- [ ] **Remove Preview No-Index Tags**:
  - Remove all `<meta name="robots" content="noindex, nofollow">` tags and `<!-- PREVIEW-ONLY: remove at launch -->` comments added for staging across all HTML files.
- [ ] **Swap Hero Illustration Placeholder (Optional / If Artwork Provided)**:
  - Replace `assets/img/hero.svg` if Akechi supplies custom artwork later (currently keeping `hero.svg` per Q12).
  - Retain dimensions (~140×140px on desktop) and ensure SVG or WebP format with descriptive alt text in Japanese and English.
- [x] **Q1–Q11 Answers Applied (`t014-akechi-answers`)**:
  - `tokushoho.html` updated with `Kayoko Watanabe`, `請求があった場合には遅滞なく開示します` (address & phone), and `akechi9977@gmail.com`; all other public pages keep `Akechi` only.
  - All prices marked `税込` (`tax included`), Q7 digital products & 5-day delivery added, Q5 7-day revision & Q6 cancellation rules applied, Q8 split lead times applied, Q4 bank transfer + Stripe (domestic & overseas) applied, and all 158 `.todo` markers removed.

---

## 2. Domain Placeholder Search-and-Replace

Replace the placeholder base URL `https://retro099.github.io/akechi-site/` (or `akechi-preview/`) with Akechi's official final URL (e.g. `https://<akechi-username>.github.io/` or her custom domain `https://akechi-sun.jp/`).

### Automated Single-Command Production Build (Recommended)
You can execute the automated build script to prepare the clean production files (pass `--cname akechi-sun.com` when publishing to the custom domain):
```bash
python scripts/publish.py --target production --base-url "https://akechi-sun.com/" --cname "akechi-sun.com"
```
This script automatically:
1. Replaces all placeholder URLs with her official production URL across all 26 HTML files and `sitemap.xml`.
2. Strips all `<!-- PREVIEW-ONLY: remove at launch -->` tags and `<meta name="robots" content="noindex, nofollow">` directives.
3. Rewrites `robots.txt` to `Allow: /` with the official production sitemap URL.
4. Generates production root-relative links in `404.html` and writes `CNAME` when `--cname` is supplied.

---

### Manual Verification Checklist (Files containing the domain placeholder):
1. `robots.txt`:
   - `Sitemap: https://<final-domain>/sitemap.xml`
2. `sitemap.xml`:
   - All 25 `<loc>` URLs (root + 12 JA + 12 EN) and `<xhtml:link>` hreflang alternate URLs.
3. `index.html` & `404.html`:
   - Canonical/alternate/OGP/Twitter tags on `index.html`; root-relative links on `404.html`.
4. All 12 Japanese Pages (`ja/index.html`, `ja/about.html`, `ja/lessons.html`, `ja/materials.html`, `ja/support.html`, `ja/prices.html`, `ja/trial.html`, `ja/policy.html`, `ja/terms-materials.html`, `ja/tokushoho.html`, `ja/faq.html`, `ja/contact.html`):
   - Canonical, `hreflang`, `og:url`, `og:image`, `twitter:url`, `twitter:image`.
5. All 12 English Pages (`en/index.html`, `en/about.html`, `en/lessons.html`, `en/materials.html`, `en/support.html`, `en/prices.html`, `en/trial.html`, `en/policy.html`, `en/terms-materials.html`, `en/tokushoho.html`, `en/faq.html`, `en/contact.html`):
   - Canonical, `hreflang`, `og:url`, `og:image`, `twitter:url`, `twitter:image`.

---

## 3. GitHub Account & Repository Transfer

- [ ] **Akechi Creates Free GitHub Account**:
  - Suggested username matching brand: e.g. `akechi-sun` or `akechi-japanese`.
  - Enable two-factor authentication (2FA) and store recovery codes securely.
- [ ] **Transfer Repository Ownership**:
  - In `Retro099/akechi-site` (or clean export):
    - Go to **Settings** → **Danger Zone** → **Transfer ownership**.
    - Target: Akechi's GitHub username.
    - Note: GitHub automatically retains Retro099 as a repository collaborator so Retro can push future updates without Akechi needing to touch code.
  - Akechi accepts the transfer invite email within 24 hours.
- [ ] **Rename Repository for Root URL (Recommended)**:
  - If Akechi names her repo `<her-username>.github.io`, the website will be served at the root domain `https://<her-username>.github.io/` instead of a sub-path.

---

## 4. Enable GitHub Pages

- [ ] **Configure Pages Settings**:
  - In Akechi's repository: **Settings** → **Pages**.
  - **Source**: "Deploy from a branch".
  - **Branch**: `main`, Folder: `/ (root)`.
  - Click **Save**.
- [ ] **Enforce HTTPS**:
  - Check "Enforce HTTPS" once the certificate provisions (usually 1–5 minutes).
- [ ] **Custom Domain (Optional)**:
  - If Akechi buys her own domain later: enter domain in **Custom domain**, configure DNS CNAME/A records per GitHub documentation.

---

## 5. Google Search Console & SEO Registration

- [ ] **Register Site Property**:
  - Open Google Search Console (free with her Google account).
  - Add property: URL prefix `https://<her-domain>/`.
  - Verification: upload the HTML verification file to repo root or add the DNS TXT record.
- [ ] **Submit Sitemap**:
  - In Search Console under **Sitemaps**, submit: `sitemap.xml`.
  - Verify status: "Success".
- [ ] **Check Robots.txt**:
  - Verify Googlebot can fetch `https://<her-domain>/robots.txt` without crawl errors.

---

## 6. Post-Launch Live Verification Checklist

- [ ] **All 17 URLs 200 OK**: Test Japanese and English pages on mobile and desktop.
- [ ] **404 Handling**: Test an intentional invalid URL (e.g. `https://<domain>/ja/unknown-page`) and verify the bilingual 404 page loads cleanly with working styles and logo.
- [ ] **Official Contact Links**:
  - Click official LINE button: opens `https://line.me/R/ti/p/@299lixox`.
  - Click email button: opens mail client with `akechi9977@gmail.com`.
- [ ] **Social Media Share Card Preview**:
  - Check Twitter / X Card Validator: verify 1200×630 `ogp.png` image displays with Japanese and English slogans.
  - Check LINE / Facebook URL preview: verify brand title and thumbnail appear crisp.
- [ ] **Archive Code Backup**:
  - Export final release zip and archive into Google Drive backup folder (`Akechi Website/code-backups/`).
