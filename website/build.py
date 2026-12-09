#!/usr/bin/env python3
"""Builds the ClinicRelay VA website pages from shared header/footer templates (v3 design)."""
import json, os

OUT = os.path.dirname(os.path.abspath(__file__))
os.chdir(OUT)

# ---------------- site settings ----------------
# Analytics is OFF until the owner approves a tool and the privacy policy is updated (see docs/PLACEHOLDERS.md).
# To switch on, paste the tool's snippet here, e.g. Plausible:
#   ANALYTICS = '<script defer data-domain="clinicrelayva.com" src="https://plausible.io/js/script.js"></script>'
# site.js already sends events (CTA clicks, form started, trial request, calculator used) to Plausible or Clarity if present.
ANALYTICS = ''
SHOW_FOUNDER = False   # About page founder card: owner decision pending (name/photo)
EMAIL = 'info@clinicrelayva.com'

# ---------------- images ----------------
# assets/img/<name>-640.webp and <name>-<full width>.webp
IMG_META = {'check-in': [895, 1120], 'front-desk': [1248, 832], 'hallway': [1344, 756], 'laptop-lock': [1344, 756],
            'consult': [1344, 756], 'role-receptionist': [1248, 832], 'role-insurance': [1248, 832], 'role-billing': [1248, 832],
            'role-scribe': [1248, 832], 'role-dental': [1248, 832], 'role-bilingual': [1248, 832], 'laptop': [1152, 864],
            'desk-coffee': [1152, 864], 'calculator': [1344, 756], 'filing': [1344, 756], 'waiting-room': [1248, 832]}
PEOPLE = {'check-in', 'consult', 'role-bilingual'}
ALT = {'role-receptionist': 'A desk phone and an open notebook on a clinic front desk',
       'role-insurance': 'An insurance card being handed across a clinic desk',
       'role-billing': 'Billing paperwork, a calculator and a computer on an office desk',
       'role-scribe': 'An exam room with a computer on a wall arm',
       'role-dental': 'A bright dental treatment room',
       'role-bilingual': 'Two women in a clinic waiting room looking at a phone together'}   # generated images with people: always labelled "Illustrative image"

def img(n, alt='', sizes='(min-width: 1024px) 50vw, 100vw', eager=False, cls='', style=''):
    w, h = IMG_META[n]
    full, small = f'assets/img/{n}-{w}.webp', f'assets/img/{n}-640.webp'
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    s = f' style="{style}"' if style else ''
    return f'<img src="{full}" srcset="{small} 640w, {full} {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}{c}{s}>'

def illus(n): return '<span class="tag-illus">Illustrative image</span>' if n in PEOPLE else ''

def ph(n, alt='', sizes='(min-width: 1024px) 50vw, 100vw', eager=False, style='', pos=''):
    return f'<div class="ph"{f" style={chr(34)}{style}{chr(34)}" if style else ""}>{illus(n)}{img(n, alt, sizes, eager, style=f"object-position:{pos}" if pos else "")}</div>'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
IC = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'phonein': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/><path d="M16 2v6h6M22 2l-6 6"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'card': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
 'receipt': '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 'clip': '<path d="M9 3h6l1 3H8z"/><rect x="5" y="5" width="14" height="16" rx="2"/><path d="M9 12h6M9 16h4"/>',
 'doc': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
 'user': '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'usercheck': '<circle cx="9" cy="8" r="4"/><path d="M2 21c1-4 3.5-6 7-6s6 2 7 6"/><path d="M16 11l2 2 4-4"/>',
 'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
 'calcheck': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4"/>',
 'heart': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
 'baa': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 15l2 2 4-4"/>',
 'cap': '<path d="M22 10L12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 'pc': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'laptop': '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
 'block': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M4 4l16 16"/>',
 'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'swap': '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
 'lang': '<path d="M4 5h8M8 3v2M6 5c0 4 2 7 5 8M10 5c0 4-2 7-6 9"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
 'tooth': '<path d="M8 3c-2.5 0-4 2-4 4.5 0 3 1.2 5.5 2 8.5.4 1.7.9 5 2 5s1.4-2.6 1.8-4c.4-1.2.9-1.8 2.2-1.8s1.8.6 2.2 1.8c.4 1.4.7 4 1.8 4s1.6-3.3 2-5c.8-3 2-5.5 2-8.5C20 5 18.5 3 16 3c-1.6 0-2.4.8-4 .8S9.6 3 8 3z"/>',
 'exit': '<path d="M9 21H5V3h4"/><path d="M16 17l5-5-5-5M21 12H9"/>',
 'report': '<path d="M7 3h10a2 2 0 0 1 2 2v16H5V5a2 2 0 0 1 2-2z"/><path d="M9 8h6M9 12h6M9 16l1.5 1.5L13 15"/>',
 'clinic': '<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-5h6v5M12 8v5M9.5 10.5h5"/>',
 'check': '<path d="M5 12l4 4 10-10"/>',
}
def svg(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
def tile(k, cls=''): return f'<span class="tile{" " + cls if cls else ""}">{svg(k)}</span>'
icon = tile          # older name, used by the other generators
sicon = svg

def logo_mark(stroke='#14201C', size=32):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="{stroke}" stroke-width="7" stroke-linecap="round">'
            '<path d="M8.5 39.5V22A14 14 0 0 1 22.5 8"/><path d="M8.5 39.5V22A14 14 0 0 1 22.5 8" transform="rotate(180 24 24)"/></g>'
            '<circle cx="24" cy="24" r="5" fill="#F0A050"/></svg>')

NAV = [('services.html','Services'),('pricing.html','Pricing'),('how-it-works.html','How it works'),('security.html','Security'),('about.html','About'),('faq.html','FAQ')]
FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Sans:wght@600&family=Newsreader:opsz,wght@6..72,400..600&display=swap'

def page(file, title, desc, body, extra_head=''):
    menu = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a></li>' for h,t in NAV)
    canon = f"https://clinicrelayva.com/{'' if file=='index.html' else file}"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{'<base href="/">' if '<base href="/">' in extra_head else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ClinicRelay VA">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://clinicrelayva.com/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14201C">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js');setTimeout(function(){{if(!window.__cr)document.documentElement.classList.remove('js')}},2500);</script>
{ANALYTICS}
{extra_head.replace('<base href="/">','')}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap nav">
  <a href="index.html" class="logo" aria-label="ClinicRelay VA home">{logo_mark()}<span class="logo-word">ClinicRelay</span></a>
  <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><svg class="bars" viewBox="0 0 24 24" fill="none" stroke="#14201C" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="x" viewBox="0 0 24 24" fill="none" stroke="#14201C" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  <ul class="menu" id="menu">{menu}<li class="m-only"><a href="contact.html" class="btn btn-cta" data-track="Menu: start free trial">Start free trial</a></li></ul>
  <a href="contact.html" class="btn btn-cta" data-track="Header: start free trial">Start free trial</a>
 </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div class="f-grid">
   <div>
    <a href="index.html" class="logo">{logo_mark('#F7F6F2')}<span class="logo-word">ClinicRelay</span></a>
    <p style="max-width:320px">HIPAA-trained medical virtual assistants for US healthcare practices, available 24/7/365.</p>
   </div>
   <div><h2>Services</h2><ul><li><a href="virtual-medical-receptionist.html">Virtual medical receptionist</a></li><li><a href="virtual-medical-scribe.html">Virtual medical scribe</a></li><li><a href="medical-billing-virtual-assistant.html">Medical billing assistant</a></li><li><a href="insurance-verification-prior-authorization.html">Insurance &amp; prior auth</a></li><li><a href="bilingual-medical-virtual-assistant.html">Bilingual (Spanish) assistants</a></li><li><a href="dental-virtual-assistant.html">Dental virtual assistant</a></li></ul></div>
   <div><h2>Company</h2><ul><li><a href="about.html">About us</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="security.html">Security &amp; HIPAA</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="faq.html">FAQ</a></li><li><a href="blog.html">Blog</a></li></ul></div>
   <div><h2>Contact</h2><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Miami, Florida</li><li>Available 24/7/365</li><li><a href="contact.html" data-track="Footer: start free trial">Start a free trial</a></li></ul></div>
  </div>
  <div class="f-bottom"><span>© 2026 ClinicRelay VA. All rights reserved.</span><nav aria-label="Legal"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a><span>HIPAA-trained staff · BAA signed with every client</span></nav></div>
 </div>
</footer>
<div class="sticky-cta"><a href="contact.html" class="btn btn-cta btn-lg" data-track="Sticky: start free trial">Start free trial {ARROW}</a></div>
<script src="assets/site.js" defer></script>
</body>
</html>
'''
    open(os.path.join(OUT, file), 'w').write(html)

# ---------------- shared blocks ----------------
def cta_band(title='Ready to give your team time back?', text='Tell us what you need and we will match you with a trained assistant. Your first week is free.', pic='waiting-room', surface='s-paper'):
    return f'''<section class="{surface} sec">
 <div class="wrap">
  <div class="cta-card" data-reveal>
   {img(pic, '', '(min-width: 760px) 58vw, 100vw')}
   {illus(pic)}
   <div class="in">
    <p class="eyebrow amber">Free 1-week trial</p>
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="btns"><a href="contact.html" class="btn btn-cta btn-lg" data-track="CTA band: start free trial">Start free trial {ARROW}</a><a href="mailto:{EMAIL}" class="link">{EMAIL}</a></div>
   </div>
  </div>
 </div>
</section>'''

def page_hero(crumb, eyebrow, h1, lead, pic=None, alt='', aside='', btns=True):
    left = f'''<div class="crumb load" style="--i:0"><a href="index.html">Home</a> / {crumb}</div>
   <p class="eyebrow amber load" style="--i:1">{eyebrow}</p>
   <h1 class="display-sm load" style="--i:2">{h1}</h1>
   <p class="lead load" style="--i:3">{lead}</p>
   {f'<div class="btns load" style="--i:4"><a href="contact.html" class="btn btn-cta" data-track="Page hero: start free trial">Start your free trial {ARROW}</a><a href="pricing.html" class="btn btn-outline">See pricing</a></div>' if btns else ''}'''
    if not pic:
        return f'<section class="s-hero page-hero"><div class="wrap"><div style="max-width:820px">{left}</div></div></section>'
    return f'''<section class="s-hero page-hero">
 <div class="wrap row">
  <div class="col-wide">{left}</div>
  <div class="hero-media load" style="--i:2">{ph(pic, alt, '(min-width: 1024px) 40vw, 100vw', eager=True)}{aside}</div>
 </div>
</section>'''

def band(pic, eyebrow, text, pos='50% 50%'):
    return f'''<section class="band" aria-label="{eyebrow}">
 {img(pic, '', '100vw', style=f'object-position:{pos}')}
 <div class="wrap"><p class="eyebrow">{eyebrow}</p><p class="band-text" data-reveal>{text}</p></div>
</section>'''

def faq_list(qs, reveal=True):
    r = ' data-reveal' if reveal else ''
    return '<div class="faq">' + ''.join(f'<details{f" id={chr(34)}{qid}{chr(34)}" if qid else ""}{r}><summary>{q}</summary><p class="ans">{a}</p></details>' for qid, q, a in qs) + '</div>'

# ---------------- data (unchanged from the current site) ----------------
EHRS = ['Epic','Oracle Health (Cerner)','athenahealth','eClinicalWorks','NextGen','AdvancedMD','Tebra / Kareo','Veradigm',
        'Office Ally','Practice Fusion','DrChrono','ModMed','Dentrix','Eaglesoft','Open Dental']
def slug(n): return ''.join(c for c in n.lower().split(' (')[0].replace(' / ','-').replace(' ','-') if c.isalnum() or c=='-')
def ehr_tile(n):
    # A logo file dropped into assets/logos/<slug>.svg or .png replaces the text automatically
    for ext in ('svg','png','webp'):
        p = f'assets/logos/{slug(n)}.{ext}'
        if os.path.exists(os.path.join(OUT, p)):
            return f'<span><img src="{p}" alt="{n}" loading="lazy"></span>'
    return f'<span>{n}</span>'
SPEC_GROUPS = [
 ('Primary & general care',['Primary care & family medicine','Internal medicine','Pediatrics','OB/GYN & women’s health','Urgent care','Telehealth practices','Geriatrics']),
 ('Dental & oral health',['General dentistry','Orthodontics','Oral & maxillofacial surgery','Pediatric dentistry','Periodontics & endodontics']),
 ('Mental & behavioral health',['Psychiatry','Psychology & therapy','Behavioral health','Addiction treatment']),
 ('Medical specialists',['Cardiology','Dermatology','Endocrinology','Gastroenterology','Nephrology','Neurology','Oncology','Pulmonology','Rheumatology','Urology','ENT','Allergy & immunology','Ophthalmology','Optometry']),
 ('Surgery & musculoskeletal',['Orthopedics','General surgery','Plastic & cosmetic surgery','Physical therapy','Chiropractic','Podiatry','Pain management']),
 ('Wellness & other care',['Med spas & aesthetics','Weight loss clinics','Fertility clinics','Sleep medicine','Home health','Hospice','Imaging & radiology','Labs','Multi-location groups']),
]
SPEC_COUNT = sum(len(g[1]) for g in SPEC_GROUPS)
SPEC_LABEL = SPEC_COUNT // 5 * 5
COUNTRIES = [('United States','US'),('Pakistan','PK'),('Mexico','MX'),('Colombia','CO'),('Venezuela','VE'),('Peru','PE'),('Ecuador','EC'),('Argentina','AR'),('Chile','CL'),('Dominican Republic','DO'),('Guatemala','GT'),('Honduras','HN'),('El Salvador','SV'),('Costa Rica','CR'),('Panama','PA'),('Bolivia','BO'),('Paraguay','PY'),('Uruguay','UY')]
HOME_SPECS = ['Primary care','Pediatrics','Dental','Mental health','Dermatology','Cardiology','Orthopedics','OB/GYN','Urgent care','Physical therapy','Med spas','Multi-location groups']
SERVICES = [
 ('receptionist','phone','Virtual receptionist','Answers calls, books and confirms appointments, returns voicemails and manages your inbox.',
  ['Inbound and outbound patient calls','Scheduling, rescheduling and reminders','Voicemail, portal messages and email','New patient intake']),
 ('insurance','shield','Insurance verification','Checks eligibility and benefits before every visit, so there are no surprises at checkout.',
  ['Eligibility and benefits checks','Co-pays, deductibles and coverage notes','Dental breakdowns and frequencies','Updates in your EHR']),
 ('billing','card','Billing & claims','Submits claims, posts payments and follows up on denials to keep revenue moving.',
  ['Claim submission and scrubbing','Payment posting','Denial follow-up and appeals','Patient balance calls']),
 ('prior-auth','clip','Prior authorization','Prepares and submits prior auths, tracks status and chases payers for decisions.',
  ['Gathering clinical documents','Submitting to payers','Tracking and follow-up','Updating your team on decisions']),
 ('scribe','doc','Medical scribe','Documents visits in real time so providers finish notes before they leave.',
  ['Live or recorded visit notes','Chart prep before visits','Orders and referrals','Follows your templates']),
 ('admin','cal','Medical admin assistant','Takes care of referrals, records requests, data entry and daily office tasks.',
  ['Referrals and records requests','Data entry and EHR updates','Faxes and document filing','Supply and vendor follow-up']),
 ('coordination','user','Patient care coordination','Keeps patients on track with follow-ups, recalls and care plan reminders.',
  ['Recall and reactivation calls','Post-visit follow-ups','Care plan reminders','Lab and imaging follow-up']),
 ('rpm','heart','Remote patient monitoring support','Supports RPM and chronic care programs with readings review and patient outreach.',
  ['Device onboarding calls','Reading checks and escalation to your team','Monthly time logging','Patient check-ins']),
]
SVC_IMG = {'receptionist':'role-receptionist','insurance':'role-insurance','billing':'role-billing','prior-auth':'filing','scribe':'role-scribe','admin':'desk-coffee','coordination':'hallway','rpm':'laptop'}
SVC_PAGE = {'receptionist':'virtual-medical-receptionist.html','insurance':'insurance-verification-prior-authorization.html','prior-auth':'insurance-verification-prior-authorization.html','billing':'medical-billing-virtual-assistant.html','scribe':'virtual-medical-scribe.html'}
def svc_href(i): return SVC_PAGE.get(i, f'services.html#{i}')

# in-house comparison, same sources as the cost article (BLS median wage + BLS ECEC benefits ratio)
INH_HOUR = 19.00 * (1 + 17.03 / 36.97)
def per_month(rate): return rate * 40 * 52 / 12
def usd0(x): return f'${x:,.0f}'

# ---------------- HOME ----------------
STEPS_SHORT = [
 ('Tell us what you need','Your hours, tasks, software and language.'),
 ('We match your VMA','We shortlist an experienced assistant for your specialty.'),
 ('You interview them','Meet your assistant and start only when you are happy.'),
 ('Free 1-week trial','Your VMA works with your team at no cost.'),
 ('Keep going','Continue part-time or full-time.'),
]
FACTS = [
 ('24/7','/365','Always covered','Day shifts, nights, weekends and holidays, in every US time zone.'),
 ('2','','Languages','English and Spanish, so every patient is understood.'),
 (str(SPEC_LABEL),'+','Specialties supported','From primary care and dental to cardiology and med spas.'),
 (str(len(EHRS)),'+','EHR & EMR systems','Your assistant works inside the software you already use.'),
 ('3','-step','Hiring process','Interview, skills test and credibility check before anyone joins.'),
 ('1','-week','Free trial','See the work first. No setup fees.'),
]
def figure(n, suf, t, d):
    num = f'<b data-count="{n}" data-suffix="{suf}">{n}{suf}</b>' if n.isdigit() else f'<b>{n}{suf}</b>'
    return f'<div>{num}<span><strong style="color:var(--on-night);font-weight:600">{t}.</strong> {d}</span></div>'

# home role cards: the six roles with their own pages
ROLES = [
 ('virtual-medical-receptionist.html','role-receptionist','phonein','Virtual medical receptionist','Answers calls, books and confirms appointments, returns voicemails and manages your inbox.','ok','Booked · Thu 10:30','$7'),
 ('insurance-verification-prior-authorization.html','role-insurance','shield','Insurance verification &amp; prior auth','Checks benefits before every visit and tracks prior auths until the payer decides.','ok','Prior auth · Approved','$7'),
 ('medical-billing-virtual-assistant.html','role-billing','receipt','Medical billing assistant','Submits claims, posts payments and follows up on denials to keep revenue moving.','back','Claim · Resubmitted','$7'),
 ('virtual-medical-scribe.html','role-scribe','doc','Remote medical scribe','Documents visits live or from recordings, so providers finish notes before they leave.','back','Note · Ready to sign','$7'),
 ('dental-virtual-assistant.html','role-dental','tooth','Dental virtual assistant','Hygiene recalls, insurance breakdowns and treatment plan follow-up.','ok','Recall · 6 patients booked','$7'),
 ('bilingual-medical-virtual-assistant.html','role-bilingual','lang','Bilingual English–Spanish','Any role above, for practices with Spanish-speaking patients.','ok','Recordatorio · Confirmado','$11.50'),
]
def role_card(href, pic, ic, t, d, cls, chip, price, warm=False):
    return f'''<a class="card role{" warm" if warm else ""}" href="{href}">
 {ph(pic, '', '(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw')}
 <div class="body">{tile(ic)}<span class="from">From {price}/hr</span><h3>{t}</h3><p>{d}</p><div class="foot"><span class="chip {cls}">{chip}</span><span class="link">Learn more {ARROW}</span></div></div>
</a>'''

hero_aside = f'''<div class="float top float-anim" style="left:-28px;top:24px;width:210px" aria-hidden="true">
 <div class="t"><span>Eligibility check</span><span class="chip ok">Active</span></div>
 <p style="font-weight:600">Sample Health Plan</p><p class="tiny muted">Co-pay $30 · verified before the visit</p>
</div>
<div class="float" style="right:-20px;bottom:-34px;width:min(300px,90%)">
 <div class="t"><span>End-of-shift hand-off</span><span>Sample data</span></div>
 <div class="row-i"><span>Overnight voicemails returned</span><span class="chip ok">Done</span></div>
 <div class="row-i"><span>New patient booked, Thu 10:30</span><span class="chip ok">Done</span></div>
 <div class="row-i"><span>Tomorrow’s insurance verified</span><span class="chip ok">Done</span></div>
 <div class="row-i"><span>Refill request to your nurse</span><span class="chip back">Handed back</span></div>
</div>'''

home = f'''<section class="s-hero hero">
 <div class="wrap row">
  <div class="col-wide">
   <p class="hero-pill load" style="--i:0">{svg('shield')}HIPAA-trained · BAA signed with every practice</p>
   <h1 class="display load" style="--i:1">More time for patients. <span class="mark">Less time on paperwork.</span></h1>
   <p class="lead load" style="--i:2">Get a trained, HIPAA-ready virtual assistant who works like part of your team, without the cost and hassle of hiring in-house.</p>
   <div class="btns load" style="--i:3"><a href="contact.html" class="btn btn-cta btn-lg" data-track="Home hero: start free trial">Start your free trial {ARROW}</a><a href="services.html" class="btn btn-outline btn-lg">Explore services</a></div>
   <ul class="minis load" style="--i:4"><li>{tile('usercheck')}Interview<br>first</li><li>{tile('calcheck')}Free<br>1-week trial</li><li>{tile('exit')}14 days’<br>notice</li></ul>
  </div>
  <div class="hero-media load" style="--i:2">
   {ph('check-in', 'A front-desk staff member at a small clinic greeting an older patient at check-in', '(min-width: 1024px) 40vw, 100vw', eager=True, pos='50% 22%')}
   {hero_aside}
  </div>
 </div>
</section>

<section class="trust" aria-label="What every practice gets">
 <div class="wrap">
  <ul>
   <li>{tile('baa','pine')}<span><b>BAA signed with every practice</b><span>Before any patient data is shared</span></span></li>
   <li>{tile('laptop','pine')}<span><b>Company-owned computers</b><span>VPN, screenshot and USB blocking</span></span></li>
   <li>{tile('clock','pine')}<span><b>Every US time zone</b><span>Days, nights, weekends · 24/7/365</span></span></li>
   <li>{tile('lang','pine')}<span><b>English and Spanish</b><span>On every role</span></span></li>
  </ul>
 </div>
</section>

<section class="s-sand sec">
 <div class="wrap">
  <div class="head center" data-reveal><p class="eyebrow amber">How the risk works</p><h2 class="h2">You can’t get stuck with the wrong person.</h2></div>
  <div class="journey-wrap"><div class="line" aria-hidden="true"><i></i></div>
  <ol class="journey" data-stagger>
   <li><span class="dot">{svg('usercheck')}</span><span class="n">Step 1</span><h3>Interview your assistant</h3><p>Meet your match on a video call and start only when you are happy.</p></li>
   <li class="hl"><span class="dot">{svg('calcheck')}</span><span class="n">Step 2</span><h3>Work together free for a week</h3><p>Your assistant joins your team for a full week at no cost.</p></li>
   <li><span class="dot">{svg('exit')}</span><span class="n">Step 3</span><h3>Stay, or stop with 14 days’ notice</h3><p>A simple service agreement. No setup fees.</p></li>
  </ol></div>
 </div>
</section>

<section class="s-paper sec">
 <div class="wrap">
  <div class="head-row">
   <div class="head" data-reveal><p class="eyebrow">Services</p><h2 class="h2">Hand off the work that keeps your team from patients.</h2></div>
   <a href="services.html" class="link" data-reveal>View all services {ARROW}</a>
  </div>
  <div class="grid g3" data-stagger>{''.join(role_card(*r, warm=(i==5)) for i, r in enumerate(ROLES))}</div>
  <p class="small muted" style="margin-top:20px">Also: <a href="services.html#admin">medical admin</a>, <a href="services.html#coordination">patient care coordination</a> and <a href="services.html#rpm">remote patient monitoring support</a>.</p>
 </div>
</section>

<section class="s-sage flush">
 <div class="split-edge">
  <div class="media">{img('front-desk', 'A tidy clinic front desk with a phone and a notebook', '(min-width: 1024px) 55vw, 100vw')}
   <div class="float" style="display:flex;gap:10px;align-items:center">{tile('phonein','pine')}<div><p style="font-weight:600">Call answered remotely</p><p class="tiny muted">Front desk free for the patient in front of them</p></div></div>
  </div>
  <div class="text">
   <p class="eyebrow" data-reveal>Specialties</p>
   <h2 class="h2" data-reveal>Support for every kind of medical practice.</h2>
   <p class="lead" data-reveal>From solo clinics to multi-location groups, your assistant is trained in the workflows and software of your specialty.</p>
   <div class="pills" style="margin-top:22px" data-stagger>{''.join(f'<span>{s}</span>' for s in HOME_SPECS)}<a href="services.html#specialties">+{SPEC_COUNT - len(HOME_SPECS)} more</a></div>
   <div class="callout" data-reveal>{tile('lang')}<p><b style="color:var(--ink)">Spanish-speaking patients?</b> Every role is also available as a bilingual English–Spanish assistant. <a href="bilingual-medical-virtual-assistant.html">Bilingual assistants</a></p></div>
  </div>
 </div>
</section>

<section class="s-paper sec has-bg">
 {img('hallway', '', '100vw', cls='bg-img')}
 <div class="wrap">
  <div class="head-row">
   <div class="head" data-reveal><p class="eyebrow">How it works</p><h2 class="h2">From first email to a working assistant.</h2></div>
   <a href="how-it-works.html" class="link" data-reveal>See the full process {ARROW}</a>
  </div>
  <ol class="steps" data-stagger>{''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t,d in STEPS_SHORT)}</ol>
  <div class="ehr" data-reveal><p>Works inside the EHR and EMR systems you already use</p>{''.join(ehr_tile(e) for e in EHRS)}</div>
 </div>
</section>

{band('waiting-room', 'The result', 'A calm front desk starts with a phone that’s always answered.', '50% 60%')}

<section class="s-paper sec">
 <div class="wrap row">
  <div class="col">
   <p class="eyebrow" data-reveal>Pricing</p>
   <h2 class="h2" data-reveal>Simple hourly pricing.</h2>
   <p class="lead" data-reveal>Training and an account manager included. No setup fees.</p>
   <div class="mini-plans" data-stagger>
    <div class="card"><p class="muted">English VMA</p><b>$7<small>/hr</small></b><p class="muted">$8/hour part-time</p></div>
    <div class="card featured"><p class="muted">Bilingual VMA</p><b>$11.50<small>/hr</small></b><p class="muted">$12.50/hour part-time</p></div>
   </div>
   <div class="btns" data-reveal><a href="pricing.html" class="btn btn-dark">Full pricing and terms {ARROW}</a></div>
  </div>
  <div class="col card" data-reveal style="flex-basis:420px">
   <h3 style="margin:0">Monthly cost, one full-time person</h3><p class="tiny muted">40 hours a week · estimate</p>
   <div class="bars">
    <div class="b1"><div class="lbl"><span>In-house receptionist, with benefits</span><b>{usd0(per_month(INH_HOUR))}</b></div><i style="width:100%"></i></div>
    <div class="b2"><div class="lbl"><span>ClinicRelay bilingual VMA</span><b>{usd0(per_month(11.5))}</b></div><i style="width:{11.5/INH_HOUR*100:.0f}%"></i></div>
    <div class="b3"><div class="lbl"><span>ClinicRelay English VMA</span><b>{usd0(per_month(7))}</b></div><i style="width:{7/INH_HOUR*100:.0f}%"></i></div>
   </div>
   <p class="tiny muted" style="margin-top:16px">In-house: ${INH_HOUR:.2f}/hour, the BLS median wage for healthcare receptionists plus average private-industry benefits. <a href="blog/medical-virtual-assistant-cost.html">How we worked this out</a></p>
  </div>
 </div>
</section>

<section class="s-night sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Why ClinicRelay VA</p><h2 class="h2">Built for the way medical practices work.</h2></div>
  <div class="figures six" data-stagger>{''.join(figure(*f) for f in FACTS)}</div>
 </div>
</section>

<section class="s-sage flush">
 <div class="split-edge rev">
  <div class="media">{img('laptop-lock', 'A locked laptop on a clinic desk', '(min-width: 1024px) 55vw, 100vw')}</div>
  <div class="text">
   <p class="eyebrow" data-reveal>Security &amp; HIPAA</p>
   <h2 class="h2" data-reveal>Patient data stays protected.</h2>
   <p class="lead" data-reveal>Every assistant is HIPAA-trained and works on locked-down company equipment. We sign a Business Associate Agreement before any patient data is shared.</p>
   <ul class="check" data-stagger><li>BAA signed with every practice</li><li>Company-owned computers with VPN</li><li>Screenshot and USB blocking</li><li>Two-factor login and activity monitoring</li></ul>
   <div class="btns" data-reveal><a href="security.html" class="btn btn-dark">How we protect data {ARROW}</a></div>
  </div>
 </div>
</section>

{cta_band(pic='consult')}'''
org = {"@context":"https://schema.org","@type":"Organization","name":"ClinicRelay VA","url":"https://clinicrelayva.com","email":EMAIL,"address":{"@type":"PostalAddress","addressLocality":"Miami","addressRegion":"FL","addressCountry":"US"},"description":"HIPAA-trained medical virtual assistants for US healthcare practices, available 24/7/365."}
page('index.html','Virtual Medical Assistants for US Practices | ClinicRelay VA','HIPAA-trained virtual medical assistants for your front desk, billing, insurance and scribing. English or Spanish, 24/7/365, from $7/hour with a free 1-week trial.',home,
     f'<link rel="preload" as="image" href="assets/img/check-in-895.webp" imagesrcset="assets/img/check-in-640.webp 640w, assets/img/check-in-895.webp 895w" imagesizes="(min-width: 1024px) 40vw, 100vw">\n<script type="application/ld+json">{json.dumps(org)}</script>\n')

# ---------------- SERVICES ----------------
def svc_card(i, k, t, d, tasks):
    more = f'<a class="link" href="{SVC_PAGE[i]}">More about {t.lower()} {ARROW}</a>' if i in SVC_PAGE else ''
    return f'''<div class="card role" id="{i}">{ph(SVC_IMG[i], '', '(min-width: 1024px) 50vw, 100vw')}
 <div class="body">{tile(k)}<h3>{t}</h3><p>{d}</p><ul class="check">{''.join(f"<li>{x}</li>" for x in tasks)}</ul>{f'<div class="foot">{more}</div>' if more else ''}</div></div>'''
services = f'''{page_hero('Services','Services','Medical virtual assistants for every part of your office.','Choose one role or combine several. Every assistant is HIPAA-trained and works inside the systems you already use.','front-desk','A tidy clinic front desk with a phone and a notebook')}
<section class="s-paper sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Roles</p><h2 class="h2">What your assistant can take on.</h2></div>
  <div class="grid g2" data-stagger>{''.join(svc_card(*s) for s in SERVICES)}</div>
 </div>
</section>

<section class="s-sand sec" id="bilingual">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow amber">Language</p><h2 class="h2">English or bilingual: your choice.</h2><p class="lead">Every role above is available in two versions. Pick based on the patients you serve.</p></div>
  <div class="grid g2" data-stagger>
   <div class="card">{tile('phone')}<h3>English VMA</h3><p>A fluent English-speaking assistant for practices whose patients mainly speak English.</p><ul class="check"><li>All roles and tasks</li><li>Every US time zone</li><li>From $7/hour</li></ul></div>
   <div class="card">{tile('lang')}<h3>Bilingual VMA · English &amp; Spanish</h3><p>For practices with Spanish-speaking patients: calls, reminders and follow-ups in both languages.</p><ul class="check"><li>All roles and tasks</li><li>Patient calls in Spanish</li><li>From $11.50/hour</li></ul></div>
  </div>
  <div class="btns" data-reveal><a href="bilingual-medical-virtual-assistant.html" class="btn btn-dark">About bilingual assistants {ARROW}</a><a href="dental-virtual-assistant.html" class="btn btn-outline">Dental virtual assistants</a><a href="pricing.html" class="btn btn-outline">Compare prices</a></div>
 </div>
</section>

<section class="s-paper sec" id="specialties">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col" style="position:sticky;top:110px">
   <p class="eyebrow" data-reveal>Specialties</p><h2 class="h2" data-reveal>Trained for {SPEC_LABEL}+ specialties.</h2>
   <p class="lead" data-reveal>Your assistant learns the terms, workflows and software of your field. Don't see yours? <a href="contact.html">Ask us</a>.</p>
  </div>
  <div class="col-wide">{''.join(f'<div class="spec-group" data-reveal><h3>{g}</h3><div class="pills">{"".join(f"<span>{x}</span>" for x in items)}</div></div>' for g,items in SPEC_GROUPS)}</div>
 </div>
</section>

<section class="s-night sec-sm">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Software</p><h2 class="h2">Works inside the systems you already use.</h2></div>
  <div class="countries" data-stagger>{''.join(f'<span><i>{n[:2].upper()}</i>{n}</span>' for n in EHRS)}</div>
 </div>
</section>

{cta_band(pic='role-receptionist')}'''
page('services.html','Healthcare Virtual Assistant Services | ClinicRelay VA','Healthcare virtual assistants for every role: medical receptionist, insurance verification, billing, prior authorization, scribing and admin, in English or Spanish.',services)

# ---------------- PRICING ----------------
pricing_aside = f'<div class="float" style="left:-18px;bottom:-18px" aria-hidden="true"><span class="muted">From</span> <b style="font-size:22px">$7</b><span class="muted">/hour, all-in</span></div>'
pricing = f'''{page_hero('Pricing','Pricing','Simple hourly pricing. Everything included.','No setup fees, no training fees and no hidden costs. Start with a free week and choose part-time or full-time hours.','calculator','A calculator and a printed invoice on a clinic desk',pricing_aside, btns=False)}
<section class="s-paper sec">
 <div class="wrap">
  <div class="grid g2" data-stagger>
   <div class="card plan">
    <h2 class="h3" style="font-size:22px">English VMA</h2><p class="muted" style="margin-top:4px">A fluent English-speaking medical virtual assistant.</p>
    <div class="rates"><div><b>$7</b><span>/hour full-time</span></div><div><b>$8</b><span>/hour part-time</span></div></div>
    <p class="small muted">About {usd0(per_month(7))}/month at 40 hours a week</p>
    <ul class="check"><li>Any role: front desk, billing, scribe or admin</li><li>Dedicated account manager</li><li>Free replacement if needed</li></ul>
    <a href="contact.html" class="btn btn-dark" data-track="Pricing: English plan">Start free trial {ARROW}</a>
   </div>
   <div class="card plan featured">
    <span class="badge">English + Spanish</span>
    <h2 class="h3" style="font-size:22px">Bilingual VMA</h2><p class="muted" style="margin-top:4px">For practices with Spanish-speaking patients.</p>
    <div class="rates"><div><b>$11.50</b><span>/hour full-time</span></div><div><b>$12.50</b><span>/hour part-time</span></div></div>
    <p class="small muted">About {usd0(per_month(11.5))}/month at 40 hours a week</p>
    <ul class="check"><li>Everything in English VMA</li><li>Patient calls and follow-ups in Spanish</li><li>Free replacement if needed</li></ul>
    <a href="contact.html" class="btn btn-cta" data-track="Pricing: bilingual plan">Start free trial {ARROW}</a>
   </div>
  </div>
  <p class="small muted" style="margin-top:22px">Full-time means 40 hours a week or more. Monthly figures are based on 52 weeks ÷ 12 months.</p>
 </div>
</section>

<section class="s-night sec">
 <div class="wrap">
  <p class="eyebrow" style="margin-bottom:28px">The short version</p>
  <div class="figures" data-stagger>
   <div><b>$0</b><span>Setup fees and training fees</span></div>
   <div><b>1 week</b><span>Free trial with your matched assistant</span></div>
   <div><b>14 days</b><span>Notice to stop. A simple service agreement.</span></div>
  </div>
 </div>
</section>

<section class="s-paper sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Terms</p><h2 class="h2">Clear terms, no surprises.</h2></div>
  <div class="terms" data-stagger>
   <div><h3>Free 1-week trial</h3><p>Your assistant works with your team for a full week at no cost.</p></div>
   <div><h3>Hours you choose</h3><p>Part-time hours are set by you. 40+ hours a week gets the full-time rate.</p></div>
   <div><h3>Billing</h3><p>Weekly for your first weeks, then monthly.</p></div>
   <div><h3>Payment</h3><p>US bank transfer (ACH), international wire or card.</p></div>
   <div><h3>14 days' notice</h3><p>A simple service agreement. Cancel with 14 days' notice.</p></div>
   <div><h3>Backup and replacement</h3><p>A trained backup VA is always ready, and replacements are free.</p></div>
  </div>
 </div>
</section>

<section class="s-sage sec" id="calculator">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Savings calculator</p><h2 class="h2">See what you could save.</h2></div>
  <div class="calc" id="calc" data-reveal>
   <div class="calc-in card">
    <div class="field"><span class="lbl" id="type-label">Type of assistant</span><div class="seg" role="group" aria-labelledby="type-label"><button type="button" aria-pressed="true" data-type="en">English VMA</button><button type="button" aria-pressed="false" data-type="bi">Bilingual VMA</button></div></div>
    <div class="field"><label for="hours">Hours per week</label><input type="number" id="hours" min="5" max="168" value="40" inputmode="numeric"><p class="hint">40 hours or more gets the full-time rate.</p></div>
    <div class="field"><label for="cost">What an in-house employee costs you per hour ($)</label><input type="number" id="cost" min="1" step="0.5" value="25" inputmode="decimal"><p class="hint">Example value. Enter your own: wage plus payroll taxes and benefits.</p></div>
   </div>
   <div class="calc-out" aria-live="polite">
    <p style="color:var(--on-night-3)">Estimated monthly savings</p>
    <p class="big" id="save">$0</p>
    <dl><dt>Your in-house cost</dt><dd id="inhouse">$0</dd><dt>ClinicRelay VA cost</dt><dd id="ours">$0</dd><dt>Rate applied</dt><dd id="rate">$0</dd></dl>
    <small>An estimate. Actual savings depend on your costs.</small>
   </div>
  </div>
 </div>
</section>

<section class="s-paper sec">
 <div class="wrap" style="max-width:1100px">
  <div class="head" data-reveal><p class="eyebrow">Compare</p><h2 class="h2">ClinicRelay VA vs hiring in-house.</h2></div>
  <div class="scroll-x" data-reveal>
   <table class="cmp">
    <thead><tr><th scope="col"><span class="sr">Item</span></th><th scope="col" class="us">ClinicRelay VA</th><th scope="col">In-house hire</th></tr></thead>
    <tbody>
     <tr><th scope="row">Cost</th><td class="us">From $7/hour, all-inclusive</td><td>Wage plus payroll taxes and benefits</td></tr>
     <tr><th scope="row">Hiring and training</th><td class="us">Done for you</td><td>Job ads, interviews and onboarding</td></tr>
     <tr><th scope="row">Sick days and leave</th><td class="us">Cover arranged by us</td><td>Gaps in coverage</td></tr>
     <tr><th scope="row">Hours</th><td class="us">Any hours, 24/7/365</td><td>Office hours</td></tr>
     <tr><th scope="row">Spanish-speaking support</th><td class="us">Bilingual VAs available</td><td>Hard to find</td></tr>
     <tr><th scope="row">Office space and equipment</th><td class="us">Not needed</td><td>Desk, computer, phone</td></tr>
     <tr><th scope="row">Try before you commit</th><td class="us">Free 1-week trial</td><td>No</td></tr>
    </tbody>
   </table>
  </div>
 </div>
</section>

{cta_band('Start with a free week.','No setup fees and no commitment during your trial.', surface='s-sand')}'''
page('pricing.html','Pricing | ClinicRelay VA','English medical virtual assistants from $7/hour and bilingual English-Spanish assistants from $11.50/hour. Everything included, free 1-week trial.',pricing)

# ---------------- HOW IT WORKS ----------------
how = f'''{page_hero('How it works','How it works','A trained assistant on your team, without the hiring work.','We handle recruiting and training. You tell us what you need, interview your match and decide.','check-in','A front-desk staff member at a small clinic greeting a patient')}
<section class="s-paper sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">The process</p><h2 class="h2">Five steps to your first day.</h2></div>
  <ol class="steps" data-stagger>
   <li><h3>Tell us what you need</h3><p>Email us or fill in the form with your hours, tasks, software and whether you need Spanish.</p></li>
   <li><h3>We match your VMA</h3><p>We shortlist an experienced assistant for your specialty and systems, as soon as you are ready.</p></li>
   <li><h3>You interview them</h3><p>Meet your assistant on a video call. Ask anything, and start only when you are happy with the match.</p></li>
   <li><h3>Free 1-week trial</h3><p>Your assistant joins your team for a full week at no cost, so you can see the work first.</p></li>
   <li><h3>Keep going</h3><p>Continue part-time or full-time, with an account manager who checks in regularly.</p></li>
  </ol>
 </div>
</section>

<section class="s-sage flush">
 <div class="split-edge rev">
  <div class="media">{img('filing', 'A locked filing cabinet in a clinic office', '(min-width: 1024px) 55vw, 100vw')}</div>
  <div class="text">
   <p class="eyebrow" data-reveal>Hiring</p>
   <h2 class="h2" data-reveal>Only experienced assistants reach your practice.</h2>
   <p class="lead" data-reveal>Every candidate passes three steps before joining our team.</p>
   <ol class="values" style="margin-top:24px" data-stagger>
    <li><span class="tile ink" style="font-weight:700">1</span><div><h3>Interview</h3><p>Experience, communication and English, plus Spanish for bilingual roles.</p></div></li>
    <li><span class="tile ink" style="font-weight:700">2</span><div><h3>Skills test</h3><p>Practical tests on scheduling, insurance verification, billing and EHR tasks.</p></div></li>
    <li><span class="tile ink" style="font-weight:700">3</span><div><h3>Credibility check</h3><p>References and background are verified before anyone joins.</p></div></li>
   </ol>
  </div>
 </div>
</section>

<section class="s-night sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">After you start</p><h2 class="h2">Support that continues after day one.</h2></div>
  <div class="grid g3" data-stagger>
   <div>{tile('swap')}<h3 class="h3" style="margin:14px 0 6px">Trained backup VA</h3><p>A backup who already knows your workflow steps in for sick days and leave.</p></div>
   <div>{tile('cap')}<h3 class="h3" style="margin:14px 0 6px">Monthly workshops</h3><p>Assistants keep training every month, including HIPAA refreshers.</p></div>
   <div>{tile('user')}<h3 class="h3" style="margin:14px 0 6px">Account manager</h3><p>One contact for questions, changes and free replacement if a match isn't right.</p></div>
  </div>
 </div>
</section>

{cta_band(pic='consult', surface='s-sand')}'''
page('how-it-works.html','How It Works | ClinicRelay VA','How ClinicRelay VA matches your practice with a trained medical virtual assistant: five simple steps, a free 1-week trial and a backup VA.',how)

# ---------------- SECURITY ----------------
sec_aside = f'''<div class="float float-anim" style="left:-22px;top:28px" aria-hidden="true"><div style="display:flex;gap:10px;align-items:center">{tile('baa','pine')}<div><p style="font-weight:600">BAA signed</p><p class="tiny muted">Before any access</p></div></div></div>
<div class="float" style="right:-16px;bottom:-22px" aria-hidden="true"><div class="pills"><span>VPN</span><span>Two-factor login</span><span>USB blocked</span></div></div>'''
security = f'''{page_hero('Security','Security &amp; HIPAA','Built to protect your patients’ data.','HIPAA-trained people, locked-down equipment and access that you control.','laptop','A laptop on a desk in a quiet clinic office',sec_aside)}
<section class="s-paper sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Safeguards</p><h2 class="h2">How we protect patient information.</h2></div>
  <div class="grid g3" data-stagger>
   <div class="card">{tile('baa','pine')}<h3>Business Associate Agreement</h3><p>We sign a BAA with every practice before any patient data is shared.</p></div>
   <div class="card">{tile('cap','pine')}<h3>HIPAA training</h3><p>Assistants are trained when hired and attend monthly workshops.</p></div>
   <div class="card">{tile('pc','pine')}<h3>Company-owned computers</h3><p>Work is done on company devices, never personal ones, connected through a VPN.</p></div>
   <div class="card">{tile('block','pine')}<h3>Screenshot and USB blocking</h3><p>Screenshots, screen recording and USB drives are blocked on work devices.</p></div>
   <div class="card">{tile('eye','pine')}<h3>Activity monitoring</h3><p>Work sessions are monitored and logged so every action is accountable.</p></div>
   <div class="card">{tile('lock','pine')}<h3>Two-factor login</h3><p>Every account is protected with two-factor authentication.</p></div>
  </div>
  <div class="statement" style="margin-top:clamp(64px,8vw,112px)" data-reveal>
   <p>Your BAA is with the company, <span class="mark">not with a freelancer.</span></p>
   <p>ClinicRelay VA signs it before any assistant sees patient data, and answers for every assistant who works under it.</p>
  </div>
 </div>
</section>

<section class="s-sage flush">
 <div class="split-edge rev">
  <div class="media">{img('laptop-lock', 'A locked laptop on a clinic desk', '(min-width: 1024px) 55vw, 100vw')}</div>
  <div class="text">
   <p class="eyebrow" data-reveal>Access</p>
   <h2 class="h2" data-reveal>You stay in control.</h2>
   <p class="lead" data-reveal>Your assistant only sees the systems and records you choose to share.</p>
   <ul class="check" data-stagger><li>You create and own the accounts your assistant uses</li><li>Access can be changed or removed at any time</li><li>Assistants only work inside your approved systems</li><li>Questions about security go straight to your account manager</li></ul>
  </div>
 </div>
</section>

<section class="s-night sec">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col">
   <p class="eyebrow" data-reveal>Our team</p>
   <h2 class="h2" data-reveal>Our assistants work all over the world.</h2>
   <p class="lead" data-reveal>Our VMAs work remotely from the United States, Pakistan and Spanish-speaking countries across Latin America. A team spread across time zones lets us cover every US hour, 24/7/365, and every assistant follows the same security rules wherever they are.</p>
  </div>
  <div class="col countries" data-stagger>{''.join(f'<span><i>{code}</i>{name}</span>' for name,code in COUNTRIES)}</div>
 </div>
</section>

{cta_band('Questions about security?','Ask us anything before you start. We are happy to walk your team through our safeguards.', pic='filing', surface='s-sand')}'''
page('security.html','Security & HIPAA | ClinicRelay VA','How ClinicRelay VA protects patient data: BAA with every practice, HIPAA-trained assistants, company-owned computers, VPN, screenshot and USB blocking, and two-factor login.',security)

# ---------------- ABOUT ----------------
founder = f'''<section class="s-paper sec-sm">
 <div class="wrap"><div class="card founder" data-reveal style="max-width:760px">
  <span class="monogram" aria-hidden="true">MM</span>
  <div><p class="eyebrow">Who’s behind ClinicRelay VA</p><h2 class="h3" style="font-size:22px">Muhammad Muneeb, founder</h2><p class="muted" style="margin-top:6px">Runs the company and answers for every assistant. <a href="mailto:{EMAIL}">Email him directly</a>.</p></div>
 </div></div>
</section>''' if SHOW_FOUNDER else ''
about = f'''{page_hero('About','About us','Reliable support for busy medical practices.','ClinicRelay VA provides HIPAA-trained medical virtual assistants to practices across the United States, in English and Spanish, at any hour.','hallway','A bright clinic hallway', btns=False)}
<section class="s-sage flush">
 <div class="split-edge">
  <div class="media">{img('waiting-room', 'A quiet, sunlit clinic waiting room', '(min-width: 1024px) 55vw, 100vw')}</div>
  <div class="text">
   <p class="eyebrow" data-reveal>Who we are</p>
   <h2 class="h2" data-reveal>A team built around your front desk.</h2>
   <p class="lead" data-reveal>Practices lose hours every day to calls, insurance checks and paperwork. We give them trained remote staff who handle that work reliably, so doctors and nurses can focus on patients.</p>
   <p class="lead" data-reveal>Our assistants work from the United States, Pakistan and across Latin America, covering every US time zone in English and Spanish.</p>
  </div>
 </div>
</section>

<section class="s-night sec">
 <div class="wrap">
  <div class="figures" data-stagger>
   <div><b>24/7</b><span>coverage in every US time zone, 365 days a year</span></div>
   <div><b data-count="2">2</b><span>languages: English and Spanish</span></div>
   <div><b data-count="{SPEC_LABEL}" data-suffix="+">{SPEC_LABEL}+</b><span>specialties supported</span></div>
   <div><b data-count="{len(EHRS)}" data-suffix="+">{len(EHRS)}+</b><span>EHR and EMR systems</span></div>
  </div>
 </div>
</section>

{founder}
<section class="s-paper sec">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col">
   <p class="eyebrow" data-reveal>What we stand for</p><h2 class="h2" data-reveal>How we work.</h2>
   <ul class="values" style="margin-top:24px" data-stagger>
    <li>{tile('shield')}<div><h3>Protection first</h3><p>Patient data is handled with care on secure equipment, under a signed BAA.</p></div></li>
    <li>{tile('card')}<div><h3>Honest pricing</h3><p>One published hourly rate with everything included and no hidden fees.</p></div></li>
    <li>{tile('user')}<div><h3>People you can rely on</h3><p>Experienced assistants who learn your workflow and treat your patients with care.</p></div></li>
   </ul>
  </div>
  <div class="col" data-reveal>{ph('desk-coffee', 'A notebook, pen and coffee on a wooden desk', '(min-width: 1024px) 45vw, 100vw', style='aspect-ratio:4/3.4')}</div>
 </div>
</section>

{band('hallway', 'How we think about it', 'We’d rather show you how we work than tell you how big we are.', '50% 45%')}

{cta_band(pic='consult')}'''
page('about.html','About Us | ClinicRelay VA','ClinicRelay VA provides HIPAA-trained medical virtual assistants to US practices, in English and Spanish, 24/7/365.',about)

# ---------------- FAQ ----------------
FAQ = [
 ('getting-started','Getting started',[
  ('what-is','What is a medical virtual assistant?','A trained remote team member who handles front desk, billing, scribing and admin work for your practice from a secure location, using your own systems.'),
  ('how-fast','How quickly can I get an assistant?','We match you as soon as you are ready. Tell us your hours, tasks and software, and we will introduce your assistant.'),
  ('interview','Can I interview my assistant before starting?','Yes. Once we have matched you, you meet your assistant on a video call and only start when you are happy with the match.'),
  ('trial','How does the free trial work?','Your assistant works with your team for one full week at no cost. If you are happy, you continue part-time or full-time.'),
  ('software','Which software do your assistants use?','Epic, athenahealth, eClinicalWorks, Tebra/Kareo, AdvancedMD, NextGen, Dentrix, Veradigm, Office Ally and other EHR and practice-management systems.'),
 ]),
 ('pricing','Pricing & contracts',[
  ('cost','How much does it cost?','English VMAs are $7/hour full-time or $8/hour part-time. Bilingual English–Spanish VMAs are $11.50/hour full-time or $12.50/hour part-time. Everything is included.'),
  ('contract','Is there a contract?','Yes, a simple service agreement. You can cancel with 14 days’ notice.'),
  ('billing','How am I billed?','Weekly for your first weeks, then monthly. You can pay by US bank transfer (ACH), international wire or card.'),
  ('fees','Are there setup or training fees?','No. Training, an account manager and replacements are included in the hourly rate.'),
 ]),
 ('staff','Assistants & languages',[
  ('where','Where are your assistants located?','Our assistants work remotely around the world, including the United States, Pakistan and Spanish-speaking countries across Latin America. This lets us cover every US time zone, 24/7/365.'),
  ('spanish','Do you offer Spanish-speaking assistants?','Yes. Our bilingual VMAs speak English and Spanish and can handle calls, reminders and follow-ups for Spanish-speaking patients.'),
  ('leave','What happens if my assistant is sick or leaves?','Every client has a trained backup assistant who knows your workflow, so the work continues. If you need a permanent change, we provide a replacement at no extra cost.'),
  ('hiring','How do you choose your assistants?','Every candidate passes an interview, a practical skills test and a credibility check, and keeps training in monthly workshops.'),
 ]),
 ('security','Security & HIPAA',[
  ('hipaa','Is your service HIPAA-compliant?','Our assistants are HIPAA-trained and we sign a Business Associate Agreement with every practice. Work is done on company-owned computers with VPN, screenshot and USB blocking, activity monitoring and two-factor login.'),
  ('access','Who controls access to our systems?','You do. You create the accounts your assistant uses and can change or remove access at any time.'),
 ]),
]
faq_html = ''.join(f'''<div class="faq-group" id="{gid}"><h2 data-reveal>{gt}</h2>{faq_list(qs)}</div>''' for gid,gt,qs in FAQ)
faq_nav = '<div class="faq-nav pills" data-reveal>' + ''.join(f'<a href="#{gid}">{gt}</a>' for gid,gt,_ in FAQ) + '</div>'
faq = f'''{page_hero('FAQ','FAQ','Frequently asked questions.','Answers about getting started, pricing, our assistants and security. Can’t find yours? <a href="contact.html">Ask us</a>.', btns=False)}
<section class="s-paper sec">
 <div class="wrap narrow">
  {faq_nav}
  {faq_html}
 </div>
</section>
{cta_band('Still have questions?','Email us at info@clinicrelayva.com or send a request and we will get back to you.', surface='s-sand')}'''
faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for _,_,qs in FAQ for _,q,a in qs]}
page('faq.html','FAQ | ClinicRelay VA','Answers to common questions about ClinicRelay VA medical virtual assistants: pricing, contracts, languages, security and HIPAA.',faq,
     f'<script type="application/ld+json">{json.dumps(faq_schema)}</script>\n')

# ---------------- CONTACT ----------------
LEAD_FIELDS = ['lead_source','first_source','landing_page','referrer','utm_campaign','utm_term','cta','form_page']
contact = f'''<section class="s-hero page-hero">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col">
   <div class="crumb load" style="--i:0"><a href="index.html">Home</a> / Contact</div>
   <p class="eyebrow amber load" style="--i:1">Contact</p>
   <h1 class="display-sm load" style="--i:2">Start your free week.</h1>
   <p class="lead load" style="--i:3">Tell us about your practice and what you need. We will match you with a trained assistant.</p>
   <h2 class="h3" style="margin-top:40px" data-reveal>We reply to every request.</h2>
   <ul class="info-list" data-stagger>
    <li>{tile('mail','pine')}<div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
    <li>{tile('pin','pine')}<div><b>Location</b>Miami, Florida</div></li>
    <li>{tile('clock','pine')}<div><b>Availability</b>24/7/365</div></li>
   </ul>
   <h2 class="h3" style="margin-top:40px" data-reveal>What happens next</h2>
   <ul class="info-list" data-stagger>
    <li>{tile('report')}<span>We review your request and contact you</span></li>
    <li>{tile('usercheck')}<span>We match an assistant to your practice</span></li>
    <li>{tile('calcheck')}<span>Your free 1-week trial begins</span></li>
   </ul>
   <div class="cta-dark" style="margin-top:32px;padding:32px" data-reveal>
    {img('desk-coffee', '', '(min-width: 1024px) 40vw, 100vw')}
    <div><h2 style="font-size:26px">Rather email first?</h2><p>Write to us with your questions. No form needed.</p></div>
    <a href="mailto:{EMAIL}" class="btn btn-cta" data-track="Contact: email">Email us {ARROW}</a>
   </div>
  </div>
  <div class="col-wide card load" style="--i:3;padding:clamp(24px,3vw,36px)">
   <form class="form" id="lead-form" name="trial-request" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field" novalidate>
    <input type="hidden" name="form-name" value="trial-request">
    <p hidden><label>Leave this empty: <input name="bot-field"></label></p>
    {''.join(f'<input type="hidden" name="{n}" value="">' for n in LEAD_FIELDS)}
    <div class="warn">{svg('shield')}<span>Please don’t include any patient information in this form.</span></div>
    <div class="two">
     <div class="field"><label for="f-name">Your name</label><input type="text" id="f-name" name="name" required autocomplete="name"></div>
     <div class="field"><label for="f-practice">Practice name</label><input type="text" id="f-practice" name="practice" required autocomplete="organization"></div>
    </div>
    <div class="two">
     <div class="field"><label for="f-email">Email</label><input type="email" id="f-email" name="email" required autocomplete="email"></div>
     <div class="field"><label for="f-phone">Phone (optional)</label><input type="tel" id="f-phone" name="phone" autocomplete="tel"></div>
    </div>
    <div class="two">
     <div class="field"><label for="f-type">Practice type</label><select id="f-type" name="type"><option>Primary care</option><option>Dental</option><option>Mental health</option><option>Specialty practice</option><option>Multi-location group</option><option>Other</option></select></div>
     <div class="field"><label for="f-va">Assistant needed</label><select id="f-va" name="va"><option>English VMA</option><option>Bilingual VMA (English &amp; Spanish)</option><option>Not sure yet</option></select></div>
    </div>
    <div class="two">
     <div class="field"><label for="f-hours">Hours per week</label><select id="f-hours" name="hours"><option>Full-time (40 hours)</option><option>Part-time (under 40 hours)</option><option>After-hours / weekends only</option><option>Not sure yet</option></select></div>
     <div class="field"><label for="f-start">When do you want to start?</label><select id="f-start" name="start"><option>As soon as possible</option><option>Within 2 weeks</option><option>Within a month</option><option>Just exploring</option></select></div>
    </div>
    <div class="field"><label for="f-msg">What should your assistant help with?</label><textarea id="f-msg" name="message" placeholder="For example: answering calls, insurance verification, scheduling"></textarea></div>
    <button type="submit" class="btn btn-cta btn-lg" style="width:100%">Request my free trial {ARROW}</button>
    <p class="form-note">Please do not include patient health information in this form. By submitting, you agree to our <a href="privacy.html">Privacy Policy</a>.</p>
    <p class="form-msg" id="form-msg" role="status"></p>
   </form>
  </div>
 </div>
</section>'''
page('contact.html','Contact | ClinicRelay VA','Start a free 1-week trial with a HIPAA-trained medical virtual assistant. Email info@clinicrelayva.com.',contact)
thanks = f'''{page_hero('Thank you','Request received','Thank you. We have your request.','We will review your details and contact you soon to match you with a trained assistant.', btns=False)}
<section class="s-paper sec-sm"><div class="wrap"><div class="btns" style="margin-top:0"><a href="index.html" class="btn btn-dark">Back to home {ARROW}</a><a href="services.html" class="btn btn-outline">Explore services</a></div></div></section>'''
page('thanks.html','Thank You | ClinicRelay VA','Your free trial request has been received.',thanks,'<meta name="robots" content="noindex">\n')
exec(open('seo_pages.py').read())
exec(open('blog.py').read())
exec(open('legal.py').read())
exec(open('extras.py').read())
print('built')
