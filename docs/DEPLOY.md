# Build and deploy

## Build
```
cd website
python3 build.py
```
`build.py` regenerates all HTML, then runs `seo_pages.py`, `blog.py`, `legal.py`, `extras.py` (in that order). It writes into `website/` itself.

## Deploy (Netlify, manual)
```
cd website
zip -rq ../clinicrelayva-website.zip *.html blog sitemap.xml robots.txt _headers assets
```
Netlify project `shimmering-axolotl-cf4abc` → Deploys → upload the zip → Publish. About 15 of 300 free monthly credits per deploy.

Recommended: connect this repo to Netlify (publish directory `website`) for automatic deploys.

## Do not
- Rename the Netlify project (the `www` CNAME points at it).
- Remove MX records or the `google-site-verification` TXT record at GoDaddy.
