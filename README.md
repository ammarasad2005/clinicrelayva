# ClinicRelay VA

Website and business assets for **ClinicRelay VA** (https://clinicrelayva.com), HIPAA-trained medical virtual assistants for US practices.

## Repository layout

```
.
├── website/            Static site: generators (*.py), built HTML, assets. This folder is the Netlify publish root.
│   ├── build.py        Main generator (runs seo_pages.py, blog.py, legal.py, extras.py)
│   ├── assets/         CSS, JS, images, logos, OG image
│   └── blog/           Blog posts
├── brand/
│   ├── logos/          Final logo exports (profile, workspace, 400/500px directory sizes)
│   ├── source-svg/     Editable SVG logo sources
│   └── images/         Site photography / cropped images
├── invoice/            Sample invoice (HTML source + PDF)
└── docs/
    ├── HANDOVER.md     Full project handover (infra, SEO, listings, LLC, open tasks)
    ├── DEPLOY.md       Build and deploy steps
    ├── PROJECT_CONTEXT.md  Full history, state, rules, open work (read first)
    ├── REDESIGN_BRIEF.md   Rules and goals for the website redesign
    └── NEW_SESSION_PROMPT.md  Step 1 prompt for the redesign session (understanding only)
```

See `docs/HANDOVER.md` before changing anything.
