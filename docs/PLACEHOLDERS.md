# Placeholders and owner decisions (redesign v3)

Everything on this list was added or left open by the v3 redesign. Review it in the content phase. Copy that already existed on the live site was kept word for word unless listed here.

## 1. New copy written for the v3 layout

These lines fill new design sections. They restate facts already on the site, but the wording is new and has not been approved.

| Page | Where | Text |
|---|---|---|
| Home | Hero badge | "HIPAA-trained · BAA signed with every practice" |
| Home | Under the hero buttons | "Interview first", "Free 1-week trial", "14 days' notice" |
| Home | White strip under the hero | Four items with short sub-lines (BAA, company-owned computers, every US time zone, English and Spanish) |
| Home | Sand band | Heading "You can't get stuck with the wrong person." and the three step texts |
| Home | Service cards | Shorter descriptions for insurance, scribe, dental and bilingual |
| Home | Full-width photo band | "The result — A calm front desk starts with a phone that's always answered." |
| Home | Specialties photo | Floating label "Call answered remotely" |
| Home | Pricing | "Monthly cost, one full-time person" chart (figures come from the BLS sources in the cost article) |
| Pricing | Dark band | "$0 setup fees and training fees", "1 week free trial", "14 days' notice to stop" |
| Security | Large statement | "Your BAA is with the company, not with a freelancer." and the line under it |
| About | Full-width photo band | "We'd rather show you how we work than tell you how big we are." |
| Contact | Dark card | "Rather email first? Write to us with your questions. No form needed." |
| Service pages | Card title | "What changes for your practice" (the list under it is the existing outcomes copy) |
| Service pages | Hero | Floating "Works in your systems" card (first four existing systems) |
| Service pages | Related cards | First sentence of each related page's lead |
| All pages | Closing card | Eyebrow "Free 1-week trial" |

## 2. Sample UI shown in pictures

These are illustrations of the work, each marked "Sample data" or clearly generic:

- Home hero: "Eligibility check · Sample Health Plan · Co-pay $30" card and the "End-of-shift hand-off" card.
- Home service cards: status chips such as "Booked · Thu 10:30" and "Claim · Resubmitted".

## 3. Owner decisions

- **Founder card on About.** Built but switched off (`SHOW_FOUNDER = False` in `website/build.py`). It shows "Muhammad Muneeb, founder" with initials instead of a photo. Decide whether to show the name, and supply a real photo if wanted. Never use a generated face.
- **Analytics.** Switched off (`ANALYTICS = ''` in `build.py`). `site.js` already sends these events if Plausible or Microsoft Clarity is loaded: CTA click, Form started, Trial request, Calculator used. Before switching on:
  1. Choose a tool. Plausible is cookieless; Clarity uses cookies and session recordings.
  2. Update the Privacy Policy. It currently says the site uses no analytics.
- **Lead-source fields on the trial form.** The form now carries hidden fields: `lead_source`, `first_source`, `landing_page`, `referrer`, `utm_campaign`, `utm_term`, `cta`, `form_page`. Netlify shows them with each submission.
  - They are filled from data the site stores in the visitor's browser (localStorage and sessionStorage): the first and latest referrer, UTM tags, and the last button clicked.
  - Nothing is sent anywhere until the visitor submits the form.
  - Add a sentence about this to the Privacy Policy before launch.
- **Images.** All 16 photos are AI-generated (prompts in the image plan doc).
  - Photos that show people are labelled "Illustrative image" wherever they appear.
  - Confirm you are happy to use them, or replace them with licensed photos under the same file names in `website/assets/img/`.
- **Open Graph image.** `assets/og-image.jpg` still shows the old brand. It needs a new 1200×630 image in the v3 style.
- **Brand files.** The new logo ("The Hand-off" mark plus the "ClinicRelay" wordmark) is in `website/assets/logo.svg` and `website/assets/favicon.svg`. The exports in `brand/logos/` are still the old logo and need regenerating.

## 4. Left out on purpose until they are real

The design mock-ups used these placeholders. The coded site does not show them:

- A phone number (the mock used the fictional (305) 555-0142).
- Office hours and "reply within 1 business hour".
- A "Book a 15-minute call" link (no booking calendar exists yet).
- Sample BAA and security overview PDFs.
- Assistant voice samples.
- "ClinicRelay VA LLC" as the legal name (formation pending), and a US mailing address.
- Named staff (privacy and security officer, client success lead) and their photos.
- Testimonials, client logos, ratings and directory badges (no real proof yet).

## 5. Known limits of the check

- Lighthouse could not run in the build environment, so the performance and accessibility scores still need a run on the deploy preview.
- Google Fonts could not load during the visual check, so screenshots used fallback fonts.
