# AKECHI-SUN Website Review Pack & Questionnaire (Retro's Copy)

This document is the internal English companion to `review/GUIDE_JA.md` for Retro (Prithivi Raj Mohanta / Retro099).

> [!IMPORTANT]
> **Confidentiality & Control**: This file and `GUIDE_JA.md` are repository review artifacts only. Do NOT send or share this file or contact Akechi until Retro gives explicit instruction to do so.

---

## 1. Overview of the Review Pack

The client review pack has been prepared for Phase P3 client review. It allows Akechi to review all 8 Japanese pages and answer the 5 outstanding business decisions without needing any technical tools or setup.

The guide is written flexibly so Retro can share the site either as a **live Web Preview link** or as a **zip file** (`akechi-site-preview.zip`).

---

## 2. Review Instructions Provided to Akechi

- **Method A: Web Preview Link (Recommended)**
  Akechi opens the URL directly on her phone or computer browser. No installation or setup required.
- **Method B: ZIP File**
  Akechi unzips `akechi-site-preview.zip` on her computer and double-clicks `index.html` (or `ja/index.html`) to open it directly in her default web browser.

---

## 3. Review Checklist Structure (Summary of Japanese Guide)

Akechi is asked to verify each of the 8 Japanese pages:

1. **Home (`ja/index.html`)**: Core value proposition, 3 pillars (lessons, study materials, plain Japanese social info), free trial CTA.
2. **About (`ja/about.html`)**: Background narrative (graduate legal studies, language teaching), qualification disclaimer ("no license as lawyer/scrivener/accountant"), display name.
3. **Lessons (`ja/lessons.html`)**: Current courses (N1 intensive, beginner Kana, N5 Kanji), planned courses, 1:1 online setup.
4. **Prices (`ja/prices.html`)**: Draft pricing, payment methods, mobile table responsiveness.
5. **Trial (`ja/trial.html`)**: One free 30-min trial terms, 4-step intake process.
6. **Policy (`ja/policy.html`)**: Strict cancellation schedule (24h/3h), 15-min lateness rule, material IP protection, 1-year data retention.
7. **FAQ (`ja/faq.html`)**: No exam pass guarantee, simple English support, online environment.
8. **Contact (`ja/contact.html`)**: Official LINE button, email address, response time commitment (within 1 day), sensitive info warning.

---

## 4. The 5 Open Business Decisions (Questionnaire Form)

These correspond to the 5 TODO items intentionally maintained in the codebase:

1. **Teacher Display Name**: Confirm whether to keep "Akechi" as the public display name or disclose her full personal name.
2. **Scope of Legal/Administrative Assistance**: Confirm agreement with the explicit disclaimers stating that document preparation for government offices, tax filings, and legal counseling are not provided.
3. **Payment Methods**: Confirm whether payments remain strictly prepaid bank transfer (Japan) and Stripe checkout links (international), or if PayPay/PayPal will be added.
4. **Final Lesson & Option Pricing**: Finalize the draft price points (e.g. ¥2,000/60 min for JLPT) and option rates (material preparation, weakness analysis).
5. **GitHub Account for Handover**: Coordinate creation of her free GitHub account to receive repository transfer.

---

## 5. Workflow for Retro

1. **Format Choice**: Decide whether to send Akechi the live preview URL (from `akechi-preview`) or `dist/akechi-site-preview.zip`.
2. **Sharing**: Forward `review/GUIDE_JA.md` (or copy its text into a message/email) along with the link or zip.
3. **Batch Collection**: Akechi fills out the answer template in one single reply.
4. **Applying Changes**: Once received, the answers are applied in one clean commit batch (Phase P4), resolving all 29 TODO items safely.
