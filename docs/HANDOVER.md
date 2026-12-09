# ClinicRelay VA — Project Handover (2 Dec 2026)

Live version: https://claude.ai/artifact/Wy9J5oGsEbh7pJQea8kMVG

## Overview
Lead-gen site for a medical VA business (receptionist, scribe, billing, insurance verification/prior auth, dental, bilingual). Owner: Muhammad Muneeb, Pakistan.
- Site live on Netlify, HTTPS, security headers, 19 sitemap URLs, Netlify Form `trial-request` → info@clinicrelayva.com.
- Google Workspace email with SPF, DKIM, DMARC (p=quarantine).
- Search Console (`sc-domain:clinicrelayva.com`, ~10 pages indexed) and Bing Webmaster (sitemap OK).

## DNS (GoDaddy)
| Record | Value |
|---|---|
| A @ | 75.2.60.5 |
| CNAME www | shimmering-axolotl-cf4abc.netlify.app |
| MX | Google Workspace |
| TXT | SPF (GoDaddy include), google._domainkey DKIM, _dmarc p=quarantine, google-site-verification |

2-step verification on Google, Netlify, GoDaddy.

## SEO done
Titles/meta/canonical/OG on all pages; Service, FAQPage, BreadcrumbList, BlogPosting schema; 6 service landing pages; 2 sourced blog posts; 404, robots, sitemap.
Not done: About page owner name/photo decision (about.html exists), Microsoft Clarity, specialty pages, Google Business Profile (virtual office not allowed).

## Directory listings
| Site | Status | Address | To do |
|---|---|---|---|
| Crunchbase | Live | Miami, FL (city) | Upload logo |
| GoodFirms | In review | Rawalpindi | Await approval |
| Outsource Accelerator | Pending approval | none | Fill profile after approval |
| Clutch | Under review | Rawalpindi | Location verify 7-10 days; get reviews |

Address must be unified to the US address once available.

## Business setup
- Wyoming LLC via doola Starter planned (formation, EIN, agent, virtual address). Name: ClinicRelay VA LLC.
- Mercury bank does NOT support Pakistan residents (prohibited list). Banking unresolved; Payoneer recommended now, try Wise.
- Form 5472 + pro forma 1120 due 15 April yearly ($25,000 penalty if missed) — needs accountant.
- Zelle not needed; PayPal low priority; Stripe after a US bank exists.

## Rules
- No disclosure of team size/practice counts; no fake reviews or bought links.
- Owner enters passwords, codes, IDs, phone himself.
- Keep name/address/phone consistent everywhere.

## Open tasks
Owner: doola bank question + purchase, Payoneer, accountant, Workspace billing (~6 Dec), backup codes, forward directory approval emails.
Developer: connect repo to Netlify, update address everywhere when ready, Crunchbase logo, OA profile, Search Console monitoring, link building (LinkedIn, profiles, guest posts, Featured/Qwoted), December content plan.

## Working documents (Claude artifacts, owner must share)
Backlink Tracker R3XBuSBQNK3YwEdvTVWniS · SEO Plan 67spRQhJVk65G1yEBSWjMU · December Plan SoUtRpzorGwUdM6NXJTkai · Status Report KBpx92UH2MAunGF5yJ2jAs · Profile Texts 8YiKe1tULtZUSNyB3iiayH · Cold Email Playbook 13uojTsPig3HSRwJJcfav4 · Lead Tracker Q7TncafikEZK814wg4LpNE · Invoice Template 5xB8fiYgPHz9Qt38mPrNwS (prefix https://claude.ai/artifact/)
