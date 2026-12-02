#!/usr/bin/env python3
"""Builds the ClinicRelay VA website pages from shared header/footer templates."""
import json, os

OUT = os.path.dirname(os.path.abspath(__file__))
def U(pid, w=1200): return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=80"
def pick(slot, fallback):
    # Drop your own photo into assets/img/<slot>.jpg (or .png/.webp) and it replaces the stock photo
    for ext in ('jpg','jpeg','png','webp'):
        p = f'assets/img/{slot}.{ext}'
        if os.path.exists(os.path.join(OUT, p)): return p
    return fallback
IMG = {
 'headset': pick('hero', 'https://images.pexels.com/photos/7195308/pexels-photo-7195308.jpeg?auto=compress&cs=tinysrgb&w=1400'),
 'phone_doc': pick('specialties', 'https://images.pexels.com/photos/7578806/pexels-photo-7578806.jpeg?auto=compress&cs=tinysrgb&w=1400'),
 'laptop': pick('security', 'https://images.pexels.com/photos/7195379/pexels-photo-7195379.jpeg?auto=compress&cs=tinysrgb&w=1400'),
 'reception': pick('how-it-works', U('photo-1758691461932-d0aa0ebf6b31', 1400)),
 'doctor': pick('about', 'https://images.pexels.com/photos/19957222/pexels-photo-19957222.jpeg?auto=compress&cs=tinysrgb&w=1400'),
}
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
IC = {
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 'card': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
 'clip': '<path d="M9 3h6l1 3H8z"/><rect x="5" y="5" width="14" height="16" rx="2"/><path d="M9 12h6M9 16h4"/>',
 'doc': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
 'user': '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
 'heart': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
 'baa': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 15l2 2 4-4"/>',
 'cap': '<path d="M22 10L12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 'pc': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'block': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M4 4l16 16"/>',
 'eye': '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 'swap': '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
}
def icon(k): return f'<div class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg></div>'
def sicon(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'

LOGO_MARK = '''<svg width="40" height="40" viewBox="0 0 64 64" aria-hidden="true" style="overflow:visible"><rect x="13" y="20" width="8" height="24" rx="2.5" fill="#FF6A4D"/><rect x="5" y="28" width="24" height="8" rx="2.5" fill="#FF6A4D"/><path d="M36 22a14 14 0 0 1 0 20" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round"/><path d="M44 15a23 23 0 0 1 0 34" fill="none" stroke="{b}" stroke-width="5" stroke-linecap="round"/><path d="M52 8a32 32 0 0 1 0 48" fill="none" stroke="#FFC857" stroke-width="5" stroke-linecap="round"/></svg>'''
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%232A1238'/%3E%3Cg transform='translate(4 6) scale(.82)'%3E%3Crect x='12' y='18' width='10' height='28' rx='2.5' fill='%23FF6A4D'/%3E%3Crect x='3' y='27' width='28' height='10' rx='2.5' fill='%23FF6A4D'/%3E%3Cpath d='M38 21a15 15 0 0 1 0 22' fill='none' stroke='%23FFF7EE' stroke-width='7' stroke-linecap='round'/%3E%3Cpath d='M50 12a28 28 0 0 1 0 40' fill='none' stroke='%23FFC857' stroke-width='7' stroke-linecap='round'/%3E%3C/g%3E%3C/svg%3E"

NAV = [('services.html','Services'),('pricing.html','Pricing'),('how-it-works.html','How it works'),('security.html','Security'),('about.html','About'),('faq.html','FAQ')]

def page(file, title, desc, body, extra_head=''):
    menu = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a></li>' for h,t in NAV)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{'<base href="/">' if '<base href="/">' in extra_head else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://clinicrelayva.com/{'' if file=='index.html' else file}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ClinicRelay VA">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://clinicrelayva.com/{'' if file=='index.html' else file}">
<meta property="og:image" content="https://clinicrelayva.com/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2A1238">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js');setTimeout(function(){{if(!window.__cr)document.documentElement.classList.remove('js')}},2500);</script>
{extra_head.replace('<base href="/">','')}</head>
<body>
<div class="progress" aria-hidden="true"></div>
<header>
 <div class="wrap nav">
  <a href="index.html" class="logo" aria-label="ClinicRelay VA home">
   {LOGO_MARK.format(a='#2A1238', b='#5B3F73')}
   <div><div class="logo-word">Clinic<span>Relay</span> VA</div><div class="logo-tag">MEDICAL VIRTUAL ASSISTANTS</div></div>
  </a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2A1238" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <ul class="menu" id="menu">{menu}</ul>
  <a href="contact.html" class="btn btn-primary">Start free trial</a>
 </div>
</header>
<main>
{body}
</main>
<footer>
 <div class="wrap">
  <div class="f-grid">
   <div>
    <a href="index.html" class="logo" style="margin-bottom:18px">
     {LOGO_MARK.format(a='#FFF7EE', b='#C9B6DA')}
     <div><div class="logo-word" style="color:#FFF7EE">Clinic<span style="color:#FF6A4D">Relay</span> VA</div><div class="logo-tag" style="color:#C9B6DA">MEDICAL VIRTUAL ASSISTANTS</div></div>
    </a>
    <p style="max-width:300px">HIPAA-trained medical virtual assistants for US healthcare practices, available 24/7/365.</p>
   </div>
   <div><h3>Services</h3><ul><li><a href="virtual-medical-receptionist.html">Virtual medical receptionist</a></li><li><a href="virtual-medical-scribe.html">Virtual medical scribe</a></li><li><a href="medical-billing-virtual-assistant.html">Medical billing assistant</a></li><li><a href="insurance-verification-prior-authorization.html">Insurance &amp; prior auth</a></li><li><a href="bilingual-medical-virtual-assistant.html">Bilingual (Spanish) assistants</a></li><li><a href="dental-virtual-assistant.html">Dental virtual assistant</a></li></ul></div>
   <div><h3>Company</h3><ul><li><a href="about.html">About us</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="security.html">Security &amp; HIPAA</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="faq.html">FAQ</a></li><li><a href="blog.html">Blog</a></li></ul></div>
   <div><h3>Contact</h3><ul><li><a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a></li><li>Miami, Florida</li><li>Available 24/7/365</li><li><a href="contact.html">Start a free trial</a></li></ul></div>
  </div>
  <div class="f-bottom"><span>© 2026 ClinicRelay VA. All rights reserved. · <a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Service</a></span><span>HIPAA-trained staff · BAA signed with every client</span></div>
 </div>
</footer>
<div class="sticky-cta"><a href="contact.html" class="btn btn-primary">Start free trial</a></div>
<script src="assets/site.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, file), 'w').write(html)

def cta_band(title='Ready to give your team time back?', text='Tell us what you need and we will match you with a trained assistant. Your first week is free.'):
    return f'''<section class="tight">
 <div class="wrap">
  <div class="band peach-b" data-reveal>
   <div><h2>{title}</h2><p class="lead">{text}</p></div>
   <div class="cta-row" style="margin-top:0;justify-content:flex-end;align-items:center"><a href="contact.html" class="btn btn-primary">Start free trial {ARROW}</a><a href="mailto:info@clinicrelayva.com" class="link">info@clinicrelayva.com</a></div>
  </div>
 </div>
</section>'''

def page_hero(crumb, eyebrow, h1, lead):
    return f'''<section class="page-hero">
 <div class="wrap">
  <div class="crumb load" style="--i:0"><a href="index.html">Home</a> / {crumb}</div>
  <div class="eyebrow load" style="--i:1">{eyebrow}</div>
  <h1 data-words>{h1}</h1>
  <p class="lead load" style="--i:3">{lead}</p>
 </div>
</section>'''

EHRS = ['Epic','Oracle Health (Cerner)','athenahealth','eClinicalWorks','NextGen','AdvancedMD','Tebra / Kareo','Veradigm',
        'Office Ally','Practice Fusion','DrChrono','ModMed','Dentrix','Eaglesoft','Open Dental']
def slug(n): return ''.join(c for c in n.lower().split(' (')[0].replace(' / ','-').replace(' ','-') if c.isalnum() or c=='-')
def ehr_tile(n):
    # A logo file dropped into assets/logos/<slug>.svg or .png replaces the text automatically
    for ext in ('svg','png','webp'):
        p = f'assets/logos/{slug(n)}.{ext}'
        if os.path.exists(os.path.join(OUT, p)):
            return f'<span class="logo-tile"><img src="{p}" alt="{n}" loading="lazy"></span>'
    return f'<span class="logo-tile">{n}</span>'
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

SVC_PAGE = {'receptionist':'virtual-medical-receptionist.html','insurance':'insurance-verification-prior-authorization.html','prior-auth':'insurance-verification-prior-authorization.html','billing':'medical-billing-virtual-assistant.html','scribe':'virtual-medical-scribe.html'}
def svc_href(i): return SVC_PAGE.get(i, f'services.html#{i}')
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
def fact_card(n, suf, t, d):
    num = f'<b data-count="{n}" data-suffix="{suf}">{n}{suf}</b>' if n.isdigit() else f'<b>{n}{suf}</b>'
    return f'<div class="fact">{num}<h3>{t}</h3><p>{d}</p></div>'

home = f'''<section class="hero">
 <div class="wrap hero-grid">
  <div>
   <div class="eyebrow load" style="--i:0">Medical virtual assistants for US practices</div>
   <h1 data-words>More time for patients. Less time on paperwork.</h1>
   <p class="sub load" style="--i:3">Get a trained, HIPAA-ready virtual assistant who works like part of your team, without the cost and hassle of hiring in-house.</p>
   <div class="cta-row load" style="--i:4"><a href="contact.html" class="btn btn-primary">Start your free trial {ARROW}</a><a href="services.html" class="btn btn-outline">Explore services</a></div>
  </div>
  <div class="hero-media load" style="--i:2">
   <div class="hero-blob" aria-hidden="true"></div>
   <div class="frame"><img data-parallax src="{IMG['headset']}" alt="Medical virtual assistant in scrubs with a headset, smiling at her laptop" fetchpriority="high"></div>
   <div class="float" style="left:-34px;top:54px"><span class="ci" style="background:var(--ok-bg);color:var(--ok)">✓</span><div>HIPAA-trained<small>BAA signed with every practice</small></div></div>
   <div class="float" style="right:-26px;top:52%;animation-delay:-2s"><span class="ci" style="background:var(--lav);color:var(--plum)">24/7</span><div>Always covered<small>Every hour, every day</small></div></div>
   <div class="float" style="left:30px;bottom:-26px;animation-delay:-4s"><span class="ci" style="background:var(--peach);color:var(--coral-d)">1 wk</span><div>Free trial<small>No setup fees</small></div></div>
  </div>
 </div>
</section>

<div class="logos-strip">
 <div class="wrap"><p class="logos-title" data-reveal>Works inside the EHR and EMR systems you already use</p></div>
 <div class="marquee" aria-label="EHR and EMR systems our assistants work in"><div class="marquee-track">{''.join(ehr_tile(e) for e in EHRS*2)}</div></div>
</div>

<section>
 <div class="wrap">
  <div class="head-row">
   <div class="head" data-reveal><div class="eyebrow">Services</div><h2>Hand off the work that keeps your team from patients.</h2></div>
   <a href="services.html" class="link" data-reveal>View all services {ARROW}</a>
  </div>
  <div class="grid g3" data-stagger>
   {''.join(f'<a class="card spot" href="{svc_href(i)}" style="text-decoration:none">{icon(k)}<h3>{t}</h3><p>{d}</p><span class="link">Learn more {ARROW}</span></a>' for i,k,t,d,_ in SERVICES[:6])}
  </div>
 </div>
</section>

<section class="dark facts-sec">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Why ClinicRelay VA</div><h2>Built for the way medical practices work.</h2></div>
  <div class="facts" data-stagger>{''.join(fact_card(*f) for f in FACTS)}</div>
 </div>
</section>

<section class="lav">
 <div class="wrap split">
  <div>
   <div class="eyebrow" data-reveal>Specialties</div>
   <h2 data-reveal>Support for every kind of medical practice.</h2>
   <p class="lead" data-reveal>From solo clinics to multi-location groups, your assistant is trained in the workflows and software of your specialty.</p>
   <div class="chips" data-stagger>{''.join(f'<span>{s}</span>' for s in HOME_SPECS)}<a href="services.html#specialties" class="chip-more">+{SPEC_COUNT - len(HOME_SPECS)} more</a></div>
   <div class="callout" data-reveal><span class="ci">ES</span><p><b style="color:var(--aub)">Spanish-speaking patients?</b> Every role is also available as a bilingual English–Spanish assistant. <a href="bilingual-medical-virtual-assistant.html">Bilingual assistants</a></p></div>
  </div>
  <div class="media img-reveal"><img data-parallax src="{IMG['phone_doc']}" alt="Smiling doctor talking with a patient" loading="lazy" style="height:600px"></div>
 </div>
</section>

<section>
 <div class="wrap">
  <div class="head-row">
   <div class="head" data-reveal><div class="eyebrow">How it works</div><h2>From first email to a working assistant.</h2></div>
   <a href="how-it-works.html" class="link" data-reveal>See the full process {ARROW}</a>
  </div>
  <div style="position:relative"><div class="steps-line" aria-hidden="true"><i></i></div>
  <ol class="steps s5" data-stagger>{''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t,d in STEPS_SHORT)}</ol></div>
 </div>
</section>

<section class="lav">
 <div class="wrap split rev">
  <div>
   <div class="eyebrow" data-reveal>Security &amp; HIPAA</div>
   <h2 data-reveal>Patient data stays protected.</h2>
   <p class="lead" data-reveal>Every assistant is HIPAA-trained and works on locked-down company equipment. We sign a Business Associate Agreement before any patient data is shared.</p>
   <ul class="check" data-stagger><li>BAA signed with every practice</li><li>Company-owned computers with VPN</li><li>Screenshot and USB blocking</li><li>Two-factor login and activity monitoring</li></ul>
   <div class="cta-row" data-reveal><a href="security.html" class="btn btn-dark">How we protect data {ARROW}</a></div>
  </div>
  <div class="media img-reveal"><img data-parallax src="{IMG['laptop']}" alt="Healthcare worker in scrubs at a laptop" loading="lazy" style="height:560px"></div>
 </div>
</section>

<section>
 <div class="wrap">
  <div class="head-row">
   <div class="head" data-reveal><div class="eyebrow">Pricing</div><h2>Simple hourly pricing.</h2><p class="lead">Training and an account manager included. No setup fees.</p></div>
   <a href="pricing.html" class="link" data-reveal>Full pricing and terms {ARROW}</a>
  </div>
  <div class="grid g2" data-stagger>
   <div class="card price-mini spot"><div><h3>English VMA</h3><p class="muted">Fluent English-speaking assistant</p></div><div class="pm-rates"><div><b>$8</b><span>/hour part-time</span></div><div><b>$7</b><span>/hour full-time</span></div></div></div>
   <div class="card price-mini spot"><div><h3>Bilingual VMA</h3><p class="muted">English and Spanish</p></div><div class="pm-rates"><div><b>$12.50</b><span>/hour part-time</span></div><div><b>$11.50</b><span>/hour full-time</span></div></div></div>
  </div>
 </div>
</section>

{cta_band()}'''
org = {"@context":"https://schema.org","@type":"Organization","name":"ClinicRelay VA","url":"https://clinicrelayva.com","email":"info@clinicrelayva.com","address":{"@type":"PostalAddress","addressLocality":"Miami","addressRegion":"FL","addressCountry":"US"},"description":"HIPAA-trained medical virtual assistants for US healthcare practices, available 24/7/365."}
page('index.html','Virtual Medical Assistants for US Practices | ClinicRelay VA','HIPAA-trained virtual medical assistants for your front desk, billing, insurance and scribing. English or Spanish, 24/7/365, from $7/hour with a free 1-week trial.',home,
     f'<script type="application/ld+json">{json.dumps(org)}</script>\n')

# ---------------- SERVICES ----------------
svc_cards = ''.join(f'''<div class="card" id="{i}">{icon(k)}<h3>{t}</h3><p>{d}</p><ul class="check">{''.join(f"<li>{x}</li>" for x in tasks)}</ul>{f'<a class="link" href="{SVC_PAGE[i]}">More about {t.lower()} {ARROW}</a>' if i in SVC_PAGE else ''}</div>''' for i,k,t,d,tasks in SERVICES)
services = f'''{page_hero('Services','Services','Medical virtual assistants for every part of your office.','Choose one role or combine several. Every assistant is HIPAA-trained and works inside the systems you already use.')}
<section>
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Roles</div><h2>What your assistant can take on.</h2></div>
  <div class="grid g2" data-stagger>{svc_cards}</div>
 </div>
</section>

<section class="lav" id="bilingual">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Language</div><h2>English or bilingual: your choice.</h2><p class="lead">Every role above is available in two versions. Pick based on the patients you serve.</p></div>
  <div class="grid g2" data-stagger>
   <div class="card">{icon('phone')}<h3>English VMA</h3><p>A fluent English-speaking assistant for practices whose patients mainly speak English.</p><ul class="check"><li>All roles and tasks</li><li>Every US time zone</li><li>From $7/hour</li></ul></div>
   <div class="card">{icon('globe')}<h3>Bilingual VMA · English &amp; Spanish</h3><p>For practices with Spanish-speaking patients: calls, reminders and follow-ups in both languages.</p><ul class="check"><li>All roles and tasks</li><li>Patient calls in Spanish</li><li>From $11.50/hour</li></ul></div>
  </div>
  <div class="cta-row" data-reveal><a href="bilingual-medical-virtual-assistant.html" class="btn btn-dark">About bilingual assistants {ARROW}</a><a href="pricing.html" class="btn btn-outline">Compare prices</a></div>
 </div>
</section>

<section id="specialties">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Specialties</div><h2>Trained for {SPEC_LABEL}+ specialties.</h2><p class="lead">Your assistant learns the terms, workflows and software of your field. Don't see yours? <a href="contact.html">Ask us</a>.</p></div>
  <div class="spec-groups">{''.join(f'<div class="spec-group" data-reveal><h3>{g}</h3><div class="chips" data-stagger>{"".join(f"<span>{x}</span>" for x in items)}</div></div>' for g,items in SPEC_GROUPS)}</div>
 </div>
</section>

<section class="lav tight">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Software</div><h2>Works inside the systems you already use.</h2></div>
  <div class="logo-grid" data-stagger>{''.join(ehr_tile(e) for e in EHRS)}</div>
 </div>
</section>

{cta_band()}'''
page('services.html','Healthcare Virtual Assistant Services | ClinicRelay VA','Healthcare virtual assistants for every role: medical receptionist, insurance verification, billing, prior authorization, scribing and admin, in English or Spanish.',services)

# ---------------- PRICING ----------------
pricing = f'''{page_hero('Pricing','Pricing','Simple hourly pricing. Everything included.','No setup fees, no training fees and no hidden costs. Start with a free week and choose part-time or full-time hours.')}
<section>
 <div class="wrap">
  <div class="grid g2" data-stagger>
   <div class="card plan">
    <h3>English VMA</h3><p class="rate-sub" style="margin-top:6px">A fluent English-speaking medical virtual assistant.</p>
    <div class="rate"><b>$7</b><span>/hour full-time</span></div>
    <p class="rate-sub">$8/hour part-time · about $1,213/month at 40 hours a week</p>
    <ul class="check"><li>Any role: front desk, billing, scribe or admin</li><li>Dedicated account manager</li><li>Free replacement if needed</li></ul>
    <a href="contact.html" class="btn btn-dark">Start free trial {ARROW}</a>
   </div>
   <div class="card plan featured">
    <span class="badge b-saf">English + Spanish</span>
    <h3>Bilingual VMA</h3><p class="rate-sub" style="margin-top:6px">For practices with Spanish-speaking patients.</p>
    <div class="rate"><b>$11.50</b><span>/hour full-time</span></div>
    <p class="rate-sub">$12.50/hour part-time · about $1,993/month at 40 hours a week</p>
    <ul class="check"><li>Everything in English VMA</li><li>Patient calls and follow-ups in Spanish</li><li>Free replacement if needed</li></ul>
    <a href="contact.html" class="btn btn-primary">Start free trial {ARROW}</a>
   </div>
  </div>
  <p class="muted" style="margin-top:22px;font-size:15px">Full-time means 40 hours a week or more. Monthly figures are based on 52 weeks ÷ 12 months.</p>
 </div>
</section>

<section class="lav tight">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Terms</div><h2>Clear terms, no surprises.</h2></div>
  <div class="terms" data-stagger>
   <div class="term"><h3>Free 1-week trial</h3><p>Your assistant works with your team for a full week at no cost.</p></div>
   <div class="term"><h3>Hours you choose</h3><p>Part-time hours are set by you. 40+ hours a week gets the full-time rate.</p></div>
   <div class="term"><h3>Billing</h3><p>Weekly for your first weeks, then monthly.</p></div>
   <div class="term"><h3>Payment</h3><p>US bank transfer (ACH), international wire or card.</p></div>
   <div class="term"><h3>14 days' notice</h3><p>A simple service agreement. Cancel with 14 days' notice.</p></div>
   <div class="term"><h3>Backup and replacement</h3><p>A trained backup VA is always ready, and replacements are free.</p></div>
  </div>
 </div>
</section>

<section id="calculator">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Savings calculator</div><h2>See what you could save.</h2></div>
  <div class="calc" id="calc" data-reveal>
   <div class="calc-in">
    <div class="field"><label id="type-label">Type of assistant</label><div class="seg" role="group" aria-labelledby="type-label"><button type="button" aria-pressed="true" data-type="en">English VMA</button><button type="button" aria-pressed="false" data-type="bi">Bilingual VMA</button></div></div>
    <div class="field"><label for="hours">Hours per week</label><input type="number" id="hours" min="5" max="168" value="40"><p class="hint">40 hours or more gets the full-time rate.</p></div>
    <div class="field" style="margin-bottom:0"><label for="cost">What an in-house employee costs you per hour ($)</label><input type="number" id="cost" min="1" step="0.5" value="25"><p class="hint">Example value. Enter your own: wage plus payroll taxes and benefits.</p></div>
   </div>
   <div class="calc-out" aria-live="polite">
    <div style="font-size:15px">Estimated monthly savings</div>
    <div class="big-num" id="save">$0</div>
    <div class="row"><span>Your in-house cost</span><b id="inhouse">$0</b></div>
    <div class="row"><span>ClinicRelay VA cost</span><b id="ours">$0</b></div>
    <div class="row"><span>Rate applied</span><b id="rate">$0</b></div>
    <small>An estimate. Actual savings depend on your costs.</small>
   </div>
  </div>
 </div>
</section>

<section class="lav">
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Compare</div><h2>ClinicRelay VA vs hiring in-house.</h2></div>
  <div class="tbl-wrap" data-reveal>
   <table>
    <thead><tr><th scope="col"></th><th scope="col" class="us">ClinicRelay VA</th><th scope="col">In-house hire</th></tr></thead>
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

{cta_band('Start with a free week.','No setup fees and no commitment during your trial.')}'''
page('pricing.html','Pricing | ClinicRelay VA','English medical virtual assistants from $7/hour and bilingual English-Spanish assistants from $11.50/hour. Everything included, free 1-week trial.',pricing)

# ---------------- HOW IT WORKS ----------------
how = f'''{page_hero('How it works','How it works','A trained assistant on your team, without the hiring work.','We handle recruiting and training. You tell us what you need, interview your match and decide.')}
<section>
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">The process</div><h2>Five steps to your first day.</h2></div>
  <div style="position:relative"><div class="steps-line" aria-hidden="true"><i></i></div>
  <ol class="steps s5" data-stagger>
   <li><h3>Tell us what you need</h3><p>Email us or fill in the form with your hours, tasks, software and whether you need Spanish.</p></li>
   <li><h3>We match your VMA</h3><p>We shortlist an experienced assistant for your specialty and systems, as soon as you are ready.</p></li>
   <li><h3>You interview them</h3><p>Meet your assistant on a video call. Ask anything, and start only when you are happy with the match.</p></li>
   <li><h3>Free 1-week trial</h3><p>Your assistant joins your team for a full week at no cost, so you can see the work first.</p></li>
   <li><h3>Keep going</h3><p>Continue part-time or full-time, with an account manager who checks in regularly.</p></li>
  </ol></div>
 </div>
</section>

<section class="lav">
 <div class="wrap split">
  <div>
   <div class="eyebrow" data-reveal>Hiring</div>
   <h2 data-reveal>Only experienced assistants reach your practice.</h2>
   <p class="lead" data-reveal>Every candidate passes three steps before joining our team.</p>
   <div class="grid" style="margin-top:28px" data-stagger>
    <div class="card"><h3>1 · Interview</h3><p>Experience, communication and English, plus Spanish for bilingual roles.</p></div>
    <div class="card"><h3>2 · Skills test</h3><p>Practical tests on scheduling, insurance verification, billing and EHR tasks.</p></div>
    <div class="card"><h3>3 · Credibility check</h3><p>References and background are verified before anyone joins.</p></div>
   </div>
  </div>
  <div class="media img-reveal"><img data-parallax src="{IMG['reception']}" alt="Doctor on a video call with a medical assistant" loading="lazy" style="height:440px"></div>
 </div>
</section>

<section>
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">After you start</div><h2>Support that continues after day one.</h2></div>
  <div class="grid g3" data-stagger>
   <div class="card">{icon('swap')}<h3>Trained backup VA</h3><p>A backup who already knows your workflow steps in for sick days and leave.</p></div>
   <div class="card">{icon('cap')}<h3>Monthly workshops</h3><p>Assistants keep training every month, including HIPAA refreshers.</p></div>
   <div class="card">{icon('user')}<h3>Account manager</h3><p>One contact for questions, changes and free replacement if a match isn't right.</p></div>
  </div>
 </div>
</section>

{cta_band()}'''
page('how-it-works.html','How It Works | ClinicRelay VA','How ClinicRelay VA matches your practice with a trained medical virtual assistant: five simple steps, a free 1-week trial and a backup VA.',how)

# ---------------- SECURITY ----------------
security = f'''{page_hero('Security','Security &amp; HIPAA','Built to protect your patients’ data.','HIPAA-trained people, locked-down equipment and access that you control.')}
<section>
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">Safeguards</div><h2>How we protect patient information.</h2></div>
  <div class="grid g3" data-stagger>
   <div class="card">{icon('baa')}<h3>Business Associate Agreement</h3><p>We sign a BAA with every practice before any patient data is shared.</p></div>
   <div class="card">{icon('cap')}<h3>HIPAA training</h3><p>Assistants are trained when hired and attend monthly workshops.</p></div>
   <div class="card">{icon('pc')}<h3>Company-owned computers</h3><p>Work is done on company devices, never personal ones, connected through a VPN.</p></div>
   <div class="card">{icon('block')}<h3>Screenshot and USB blocking</h3><p>Screenshots, screen recording and USB drives are blocked on work devices.</p></div>
   <div class="card">{icon('eye')}<h3>Activity monitoring</h3><p>Work sessions are monitored and logged so every action is accountable.</p></div>
   <div class="card">{icon('lock')}<h3>Two-factor login</h3><p>Every account is protected with two-factor authentication.</p></div>
  </div>
 </div>
</section>

<section class="lav">
 <div class="wrap split rev">
  <div>
   <div class="eyebrow" data-reveal>Access</div>
   <h2 data-reveal>You stay in control.</h2>
   <p class="lead" data-reveal>Your assistant only sees the systems and records you choose to share.</p>
   <ul class="check" data-stagger><li>You create and own the accounts your assistant uses</li><li>Access can be changed or removed at any time</li><li>Assistants only work inside your approved systems</li><li>Questions about security go straight to your account manager</li></ul>
  </div>
  <div class="media img-reveal"><img data-parallax src="{IMG['laptop']}" alt="Healthcare worker in scrubs at a laptop" loading="lazy" style="height:560px"></div>
 </div>
</section>

<section>
 <div class="wrap split">
  <div>
   <div class="eyebrow" data-reveal>Our team</div>
   <h2 data-reveal>Our assistants work all over the world.</h2>
   <p class="lead" data-reveal>Our VMAs work remotely from the United States, Pakistan and Spanish-speaking countries across Latin America. A team spread across time zones lets us cover every US hour, 24/7/365, and every assistant follows the same security rules wherever they are.</p>
  </div>
  <div class="countries" data-stagger>
   {''.join(f'<span class="country"><i>{code}</i>{name}</span>' for name,code in COUNTRIES)}
  </div>
 </div>
</section>

{cta_band('Questions about security?','Ask us anything before you start. We are happy to walk your team through our safeguards.')}'''
page('security.html','Security & HIPAA | ClinicRelay VA','How ClinicRelay VA protects patient data: BAA with every practice, HIPAA-trained assistants, company-owned computers, VPN, screenshot and USB blocking, and two-factor login.',security)

# ---------------- ABOUT ----------------
about = f'''{page_hero('About','About us','Reliable support for busy medical practices.','ClinicRelay VA provides HIPAA-trained medical virtual assistants to practices across the United States, in English and Spanish, at any hour.')}
<section>
 <div class="wrap split">
  <div>
   <div class="eyebrow" data-reveal>Who we are</div>
   <h2 data-reveal>A team built around your front desk.</h2>
   <p class="lead" data-reveal>Practices lose hours every day to calls, insurance checks and paperwork. We give them trained remote staff who handle that work reliably, so doctors and nurses can focus on patients.</p>
   <p class="lead" data-reveal>Our assistants work from the United States, Pakistan and across Latin America, covering every US time zone in English and Spanish.</p>
  </div>
  <div class="media img-reveal"><img data-parallax src="{IMG['doctor']}" alt="Smiling doctor with a tablet" loading="lazy" style="height:520px;object-position:center 22%"></div>
 </div>
</section>

<div class="strip">
 <div class="wrap">
  <div class="stats" data-stagger>
   <div class="stat"><b>24/7/365</b><span>coverage in every US time zone</span></div>
   <div class="stat"><b data-count="2">2</b><span>languages: English and Spanish</span></div>
   <div class="stat"><b data-count="{SPEC_LABEL}" data-suffix="+">{SPEC_LABEL}+</b><span>specialties supported</span></div>
   <div class="stat"><b data-count="{len(EHRS)}" data-suffix="+">{len(EHRS)}+</b><span>EHR and EMR systems</span></div>
  </div>
 </div>
</div>

<section>
 <div class="wrap">
  <div class="head" data-reveal><div class="eyebrow">What we stand for</div><h2>How we work.</h2></div>
  <div class="grid g3" data-stagger>
   <div class="card">{icon('shield')}<h3>Protection first</h3><p>Patient data is handled with care on secure equipment, under a signed BAA.</p></div>
   <div class="card">{icon('card')}<h3>Honest pricing</h3><p>One published hourly rate with everything included and no hidden fees.</p></div>
   <div class="card">{icon('user')}<h3>People you can rely on</h3><p>Experienced assistants who learn your workflow and treat your patients with care.</p></div>
  </div>
 </div>
</section>

{cta_band()}'''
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
faq_html = ''.join(f'''<div class="faq-group" id="{gid}"><h2 data-reveal>{gt}</h2>{''.join(f'<details id="{qid}" data-reveal><summary>{q}</summary><p class="ans">{a}</p></details>' for qid,q,a in qs)}</div>''' for gid,gt,qs in FAQ)
faq_nav = ''.join(f'<a class="badge b-lav" style="text-decoration:none;font-size:14px;padding:9px 16px" href="#{gid}">{gt}</a>' for gid,gt,_ in FAQ)
faq = f'''{page_hero('FAQ','FAQ','Frequently asked questions.','Answers about getting started, pricing, our assistants and security. Can’t find yours? <a href="contact.html">Ask us</a>.')}
<section>
 <div class="wrap" style="max-width:900px">
  <div class="faq-nav" data-reveal>{faq_nav}</div>
  {faq_html}
 </div>
</section>
{cta_band('Still have questions?','Email us at info@clinicrelayva.com or send a request and we will get back to you.')}'''
faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for _,_,qs in FAQ for _,q,a in qs]}
page('faq.html','FAQ | ClinicRelay VA','Answers to common questions about ClinicRelay VA medical virtual assistants: pricing, contracts, languages, security and HIPAA.',faq,
     f'<script type="application/ld+json">{json.dumps(faq_schema)}</script>\n')

# ---------------- CONTACT ----------------
contact = f'''{page_hero('Contact','Contact','Start your free week.','Tell us about your practice and what you need. We will match you with a trained assistant.')}
<section>
 <div class="wrap contact">
  <div>
   <div class="eyebrow" data-reveal>Get in touch</div>
   <h2 data-reveal>We reply to every request.</h2>
   <ul class="info-list" data-stagger>
    <li><span class="ci">{sicon('mail')}</span><div><b style="color:var(--aub)">Email</b><br><a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a></div></li>
    <li><span class="ci">{sicon('pin')}</span><div><b style="color:var(--aub)">Location</b><br>Miami, Florida</div></li>
    <li><span class="ci">{sicon('clock')}</span><div><b style="color:var(--aub)">Availability</b><br>24/7/365</div></li>
   </ul>
   <h3 style="margin-top:44px" data-reveal>What happens next</h3>
   <ul class="check" data-stagger><li>We review your request and contact you</li><li>We match an assistant to your practice</li><li>Your free 1-week trial begins</li></ul>
  </div>
  <form class="form" id="lead-form" name="trial-request" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field" novalidate data-reveal>
   <input type="hidden" name="form-name" value="trial-request">
   <p hidden><label>Leave this empty: <input name="bot-field"></label></p>
   <div class="warn">Please don’t include any patient information in this form.</div>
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
   <button type="submit" class="btn btn-primary" style="width:100%">Request my free trial {ARROW}</button>
   <p class="form-note">Please do not include patient health information in this form. By submitting, you agree to our <a href="privacy.html">Privacy Policy</a>.</p>
   <p class="form-msg" id="form-msg" role="status"></p>
  </form>
 </div>
</section>'''
page('contact.html','Contact | ClinicRelay VA','Start a free 1-week trial with a HIPAA-trained medical virtual assistant. Email info@clinicrelayva.com.',contact)
thanks = f'''{page_hero('Thank you','Request received','Thank you. We have your request.','We will review your details and contact you soon to match you with a trained assistant.')}
<section class="tight"><div class="wrap"><div class="cta-row"><a href="index.html" class="btn btn-dark">Back to home {ARROW}</a><a href="services.html" class="btn btn-outline">Explore services</a></div></div></section>'''
page('thanks.html','Thank You | ClinicRelay VA','Your free trial request has been received.',thanks,'<meta name="robots" content="noindex">\n')
exec(open('seo_pages.py').read())
exec(open('blog.py').read())
exec(open('legal.py').read())
exec(open('extras.py').read())
print('built')
