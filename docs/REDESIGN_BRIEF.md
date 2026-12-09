# Website Redesign Brief

## Goal
A more polished, trustworthy, conversion-focused design for US practice owners and office managers (doctors, dentists, clinic managers). Main action: **book a free trial / contact**. The site must look like an established US healthcare-services company, while staying fast and simple.

## Audience and message
- Readers: owners and managers of small US medical and dental practices, short on front-desk and admin staff.
- Core promises (already on the site, keep them true): HIPAA-trained assistants, BAA signed with every practice, English or bilingual English-Spanish, 24/7 coverage in every US time zone, from $7/hour all-inclusive, interview your assistant first, free 1-week trial, company-owned monitored computers.
- Services: virtual medical receptionist, remote medical scribe, medical billing, insurance verification & prior authorization, dental VA, bilingual VA.

## Must keep (SEO and function)
1. **All current URLs and filenames** (the 19 in `sitemap.xml`, plus thanks.html and 404.html). No renames, no removed pages. New pages are fine — add them to the sitemap.
2. Per-page `<title>`, meta description, canonical tag, Open Graph tags, og-image.
3. All JSON-LD structured data (Service, FAQPage, BreadcrumbList, BlogPosting). FAQ text in schema must match visible FAQ text.
4. Heading structure: one H1 per page; keep the main keywords in H1/H2 on the service pages.
5. Page copy on service pages and blog posts — wording may be tightened but not shortened heavily (it is what ranks). Blog sources and figures stay.
6. **Netlify contact form**: `data-netlify` form named `trial-request` with honeypot `bot-field`, and fields name, practice, email, phone, hours, start, message. Field `name` attributes must not change. Success page `thanks.html`.
7. `_headers` security headers, `robots.txt`, `404.html` (noindex).
8. `<base href="/">` handling in `build.py` for pages in `blog/` (must stay at the top of `<head>`).
9. Internal links: service cards → service pages; footer links to all service pages, blog, privacy, terms.

## Design freedom
- Layout, typography, colour use, spacing, components, illustrations/icons, animations (subtle), header/footer design, mobile navigation — all open.
- Brand: logos and colour system in `brand/logos/` (see `ClinicRelayVA-website-color-system.jpg`) and SVGs in `brand/source-svg/`. Logo stays; palette can be refined.
- Images: only `brand/images/` or properly licensed/free stock. No photos of real people presented as staff or clients.

## Not allowed
- Fake testimonials, reviews, client logos, ratings, "trusted by X practices", team size, or invented statistics.
- Heavy frameworks or build tools that break the simple Python build + static Netlify deploy. Plain HTML/CSS/JS only (small vanilla JS is fine).
- Third-party trackers or chat widgets without the owner's approval.

## Quality bar
- Mobile-first; looks right at 360px, 768px, 1280px+.
- Lighthouse: Performance ≥ 90, Accessibility ≥ 95, SEO 100 on mobile.
- WCAG AA contrast; visible focus states; alt text on images; forms labelled.
- Total CSS + JS small; images compressed (WebP where possible), width/height set.

## Deploy
Build with `python3 build.py` in `website/`. Deploy steps in `docs/DEPLOY.md`. Work on branch `redesign`, PR into `main`.
