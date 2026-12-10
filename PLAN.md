# Plan

## Facts from Akechi (confirmed Nov–Dec 2026)
- **Brand:** AKECHI-SUN. **Slogan:** 明日への叡智を。 / Wisdom for a Brighter Future
- **Brand Mission (§T012):** 「日本語を教える」から「日本語学習の課題を分析し、解決する」へ。 / From "Teaching Japanese" to "Analyzing and Solving Japanese Learning Challenges."
- **Display Name & Legal Disclosure (Q1/Q2):** Show `Akechi` only on all public pages. Publish legal name `Kayoko Watanabe` on `tokushoho.html` only; address & phone disclosed without delay upon request (`請求があった場合には遅滞なく開示します`); email `akechi9977@gmail.com`.
- **Audience:** foreign residents in Japan, JLPT N2 and N1 test-takers, self-learners, beginners, and business learners.
- **Format:** online only (Google Meet or Zoom). 1:1, with group lessons possible.
- **Hours:** weekends and Japanese holidays, 10:00 to 20:00 JST.
- **Confirmed Lesson prices (Q3/Q9, all `税込` / tax included):**
  - JLPT prep (N2, N1 総合対策): ¥2,000 (tax included) per 60 min, plus options
  - Beginner: ¥1,500 (tax included) per 60 min (+ material prep)
  - Business Japanese: ¥2,000 (tax included) per 60 min (+ material prep)
  - Conversation: ¥1,500 (tax included) per 60 min (+ material prep)
  - Free 30-minute trial: one per person
- **Confirmed Learning Materials & Support prices (Q3/Q7, all `税込` / tax included):**
  - Custom Materials: Mini ¥1,500, Basic ¥3,500, Advanced ¥6,000〜
  - Personalized Support: Mini Analysis ¥1,000, Basic Analysis ¥2,500, Advanced Analysis ¥5,000〜, Study Plan ¥1,500〜
  - Recommended Package: Weakness Improvement Package ¥5,000〜
  - Digital Materials (PDF, Ready Now):
    - N1 読解 問題9 オリジナル演習（全選択肢解説付き）: ¥800
    - N5 漢字 スライド教材（全6回）: ¥1,500 set / ¥300 per lesson
    - N1 間違えやすい文法・語彙・漢字: ¥500
  - Digital Materials (In Preparation / 準備中):
    - N1 分野別解き方ガイド全5回（解説付き）: ¥500/part
    - N1 読解 問題8 演習セット: ¥800
    - ひらがな・カタカナ 宿題プリント（英語説明付き）4回分: ¥500 each
    - N4・N3 漢字シリーズ: ¥1,500 each
- **Cancellation, Revision & Delivery (Q5/Q6/Q7/Q8/Q10):**
  - Lessons: >24h: reschedule or 100% refund; 24h–3h: 50% refund or reschedule; <3h: no refund (100% cancellation fee). Up to 15 min late counts as attended.
  - Custom Materials: 3–7 business days lead time in PDF; 1 free minor revision within 7 days of delivery (`納品後7日以内`).
  - Personalized Support: Mini/Basic answer analysis within 5 days; Advanced mock exam analysis within 10 days; Study Plan quoted individually.
  - Digital Materials: PDF sent via email or LINE within 5 days after payment confirmation (`お支払い確認後5日以内`); non-refundable after purchase (except seller defect).
  - Cancellation (Custom Materials & Support): Pre-start: full refund (customer pays transfer fee); mid-work: settled by progress (actual costs deducted; customer pays transfer fee); post-delivery: non-refundable due to digital nature.
  - Data retention: 1 year after last interaction, then deleted.
- **Payment (Q4):** prepaid. Lessons: domestic bank transfer (Japan), Stripe payment link (overseas). Materials & Support: domestic bank transfer (Japan), Stripe credit card link (domestic & overseas). No PayPay/PayPal; no on-site shopping cart.
- **Contact:** LINE https://line.me/R/ti/p/@299lixox and email akechi9977@gmail.com, with replies within 1 day.
- **Visuals:** SVG sun-arc logo and `hero.svg` illustration (keep until replaced).
- **Domain & Launch Target (Q11):** Preview at `retro099.github.io/akechi-preview/`; production target `akechi-sun.com` in Akechi's own GitHub repo within 2026 (`年内`).

## Page map (6-item Top Navigation)
| Page | Route (JA / EN) | Content | Top Nav |
|---|---|---|---|
| Home | `index.html` | Hero, brand slogan, mission blockquote, target learners, service overview, CTA | Yes (1) |
| Lessons | `lessons.html` | Online 1:1 lesson details (JLPT N1/N5, Beginner, Business, Conversation), schedule, trial CTA | Yes (2) |
| Materials | `materials.html` | Initial 3-product lineup, Custom materials (Mini/Basic/Advanced), 5-step flow, digital materials table, Weakness Improvement Package, terms box | Yes (3) |
| Support | `support.html` | Diagnostic error analysis, weakness reports, personalized study plans, 5-step diagnostic flow, Weakness Improvement Package | Yes (4) |
| About | `about.html` | Akechi instructor bio (法科大学院修了), teaching philosophy, languages, professional scope notice | Yes (5) |
| Contact | `contact.html` | LINE link, email, message intake hours, inquiry template, privacy notice | Yes (6) |
| Pricing | `prices.html` | Split pricing: Lesson Fees vs Materials & Support Fees, uniform tax note, payment & cancellation overview | Sub-page (Footer & buttons) |
| Free Trial | `trial.html` | 30-min complimentary trial booking flow, prerequisites, lesson hours | Sub-page (Footer & buttons) |
| FAQ | `faq.html` | Common questions regarding lessons, materials, payments, and legal scope | Sub-page (Footer) |
| Policy | `policy.html` | Lesson terms of service, cancellation policy, lateness rules, privacy policy | Sub-page (Footer) |
| Materials Terms | `terms-materials.html` | Specific terms for custom materials, lead times (3–7 days), 1 free revision, digital no-refund | Sub-page (Footer) |
| Tokushoho | `tokushoho.html` | Statutory Specified Commercial Transactions Act disclosure table with `[Akechi to provide]` placeholders | Sub-page (Footer) |

## Remaining before production cutover
1. **Akechi's GitHub account & empty repo:** Send her the Japanese setup guide (`review/GITHUB_SETUP_GUIDE_JA.md`) so she creates her account/repo and invites `Retro099` as collaborator.
2. **Custom domain (`akechi-sun.com`):** Purchase/configure DNS for `akechi-sun.com` (or deploy to `<her-username>.github.io` first and bind `akechi-sun.com` as soon as DNS is ready).
3. **Production publish:** Run `python scripts/publish.py --target production --base-url "https://akechi-sun.com/"` (stripping `noindex`, internal docs, and writing `CNAME`), then push clean files to `main` in her repo.
