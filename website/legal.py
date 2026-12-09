# Privacy Policy and Terms of Service pages. Executed from build.py (shares its helpers).
UPDATED = 'November 27, 2026'

def legal_page(sections):
    toc = ''.join(f'<li><a href="#{sid}">{t}</a></li>' for sid, t, _ in sections)
    body = ''.join(f'<h2 id="{sid}">{t}</h2>{html}' for sid, t, html in sections)
    return f'''<section class="s-paper sec-sm"><div class="wrap"><div class="legal">
<nav class="toc" aria-label="On this page"><strong>On this page</strong><ol>{toc}</ol></nav>
<div class="prose"><p class="muted small">Last updated: {UPDATED}</p>{body}</div>
</div></div></section>'''

PRIVACY = [
('who','Who we are','''<p>ClinicRelay VA ("ClinicRelay VA", "we", "us") provides medical virtual assistants to healthcare practices in the United States. This policy explains what information we collect through clinicrelayva.com (the "website") and by email or phone, how we use it, and the choices you have.</p>
<p>Questions about this policy can be sent to <a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a>.</p>'''),
('collect','Information we collect','''<p><strong>Information you give us.</strong> When you request a free trial, fill in our contact form, or email or call us, we may collect:</p>
<ul><li>your name, practice name, email address and phone number;</li><li>details about your practice, such as practice type, the kind of assistant you need, hours and start date;</li><li>anything else you choose to write in a message to us.</li></ul>
<p><strong>Information collected automatically.</strong> Like most websites, our hosting provider records basic technical data when you visit, such as your IP address, browser type, the pages you view and the time of your visit. We use this only to keep the website running, secure and fast.</p>
<p><strong>Cookies.</strong> We do not use advertising or tracking cookies. If we add analytics tools in the future, we will update this policy first.</p>'''),
('phi','Patient health information','''<p>Please do <strong>not</strong> send patient health information (PHI) through our website form or in a first email to us. The website is for business enquiries only.</p>
<p>When a practice becomes a client, any PHI our assistants handle is accessed inside the practice's own systems and is protected under a Business Associate Agreement (BAA) that we sign with every client, as required by HIPAA. The BAA, not this website policy, governs how PHI is handled.</p>'''),
('use','How we use your information','''<ul><li>to reply to your enquiry and arrange your free trial;</li><li>to match you with a suitable assistant and set up the service;</li><li>to send invoices and manage your account if you become a client;</li><li>to send you service updates and, occasionally, information about our services (you can opt out at any time);</li><li>to keep our website and systems secure and to meet legal obligations.</li></ul>
<p>We do <strong>not</strong> sell or rent your personal information to anyone.</p>'''),
('share','Who we share it with','''<p>We share information only with service providers who help us run our business, and only as much as they need:</p>
<ul><li><strong>Website hosting and forms:</strong> Netlify, which hosts this website and receives form submissions;</li><li><strong>Email and documents:</strong> Google Workspace;</li><li><strong>Payments:</strong> our payment processor, when you pay an invoice;</li><li><strong>Fonts:</strong> Google Fonts, which may see your IP address when it delivers the website's font.</li></ul>
<p>We may also disclose information if the law requires it, or to protect our rights, our clients or the public.</p>'''),
('security','How we protect it','''<p>We use reasonable administrative, technical and physical safeguards to protect your information, including access controls, secure (HTTPS) connections and limiting access to people who need it. Our assistants complete HIPAA training before working with clients. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.</p>'''),
('retention','How long we keep it','''<p>We keep enquiry information for as long as needed to respond and follow up, and client information for as long as you use our services and for a reasonable period afterwards for legal, tax and record-keeping purposes. After that, we delete or anonymise it.</p>'''),
('choices','Your choices and rights','''<p>You can ask us at any time to:</p>
<ul><li>see the personal information we hold about you;</li><li>correct information that is wrong;</li><li>delete your information, unless we must keep it by law;</li><li>stop sending you marketing emails (every marketing email includes a way to opt out).</li></ul>
<p>Depending on where you live, you may have additional rights under state privacy laws. To make a request, email <a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a>. We will reply within 30 days.</p>'''),
('children','Children','''<p>Our website and services are for healthcare businesses. We do not knowingly collect personal information from anyone under 18.</p>'''),
('international','Where information is processed','''<p>Our team works from several countries, including the United States, Latin America and Pakistan. Information may be accessed from outside your state or country. We apply the same protections wherever it is handled.</p>'''),
('changes','Changes to this policy','''<p>We may update this policy from time to time. The date at the top shows when it was last changed. If we make a significant change, we will post a notice on the website.</p>'''),
('contact','Contact us','''<p>ClinicRelay VA · Miami, Florida · <a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a></p>'''),
]

TERMS = [
('agreement','About these terms','''<p>These Terms of Service ("Terms") apply to your use of clinicrelayva.com and to the medical virtual assistant services provided by ClinicRelay VA ("we", "us") to your practice ("you"). By using the website or our services, you agree to these Terms. If you sign a separate service agreement with us, that agreement takes priority where it differs from these Terms.</p>'''),
('services','Our services','''<p>We provide trained remote assistants who carry out administrative and support tasks for your practice, such as answering calls, scheduling, insurance verification, billing support, prior authorizations, medical scribing and similar work. Assistants work under your direction and inside the systems you give them access to.</p>
<p>Our assistants do <strong>not</strong> provide medical advice, diagnosis or treatment, and do not make clinical decisions. Your practice remains responsible for all clinical care and for reviewing work that affects patient care or billing.</p>'''),
('trial','Free trial','''<p>New clients may receive a free trial of one (1) week. There is no charge for the trial week. If you continue after the trial, regular billing begins at the rates agreed with you.</p>'''),
('fees','Rates and billing','''<ul><li>Hourly rates are shown on our <a href="pricing.html">Pricing</a> page or agreed with you in writing.</li><li>New clients are billed weekly. After the first period, billing moves to monthly.</li><li>Invoices are due on receipt unless we agree otherwise in writing.</li><li>If an invoice is not paid on time, we may pause the service until it is paid.</li><li>Rates may change with at least 30 days' written notice.</li></ul>'''),
('term','Term and cancellation','''<p>The service continues until either side ends it. Either you or we may end the service by giving <strong>14 days' written notice</strong> (email is fine). You pay for hours worked up to the end of the notice period.</p>
<p>We may end the service sooner if you seriously breach these Terms, do not pay, or ask an assistant to do something unlawful or unsafe.</p>'''),
('responsibilities','Your responsibilities','''<ul><li>Give assistants the access, logins and instructions they need, and remove access promptly when the service ends.</li><li>Use your own systems' security controls (such as unique user accounts and access permissions) for each assistant.</li><li>Make sure your use of our services complies with the laws that apply to your practice.</li><li>Do not ask assistants to perform licensed clinical work.</li></ul>'''),
('hipaa','HIPAA and confidentiality','''<p>We will sign a Business Associate Agreement (BAA) with your practice before any assistant accesses protected health information. Both sides will keep each other's confidential information private and use it only to provide or receive the services. These duties continue after the service ends.</p>'''),
('hiring','Hiring our assistants','''<p>Our assistants are trained and managed by us. If you wish to hire an assistant directly, please talk to us first so we can agree on a fair arrangement.</p>'''),
('website','Use of the website','''<p>You may use the website for lawful purposes only. All content on the website, including text, logo and design, belongs to ClinicRelay VA or its licensors. You may not copy or reuse it without our permission. Other product names shown on the website (for example EHR systems) belong to their owners and are used only to describe compatibility.</p>'''),
('warranty','Disclaimers','''<p>We work hard to provide reliable, high-quality service, but we provide the website and services "as is". To the extent the law allows, we do not give warranties beyond those stated in these Terms or in a signed agreement.</p>'''),
('liability','Limitation of liability','''<p>To the extent the law allows, neither side is liable for indirect or consequential losses, such as lost profits. Our total liability for any claim relating to the services is limited to the fees you paid us in the three (3) months before the claim arose.</p>'''),
('law','Governing law','''<p>These Terms are governed by the laws of the State of Florida, United States. If a dispute arises, we will first try to solve it in good faith by talking with you.</p>'''),
('changes','Changes to these terms','''<p>We may update these Terms from time to time. The date at the top shows when they were last changed. Changes do not apply retroactively.</p>'''),
('contact','Contact us','''<p>ClinicRelay VA · Miami, Florida · <a href="mailto:info@clinicrelayva.com">info@clinicrelayva.com</a></p>'''),
]

page('privacy.html', 'Privacy Policy | ClinicRelay VA',
     'How ClinicRelay VA collects, uses and protects information shared through clinicrelayva.com.',
     page_hero('Privacy Policy', 'Legal', 'Privacy Policy', 'How we collect, use and protect your information.', btns=False) + legal_page(PRIVACY))
page('terms.html', 'Terms of Service | ClinicRelay VA',
     'The terms that apply to the ClinicRelay VA website and medical virtual assistant services.',
     page_hero('Terms of Service', 'Legal', 'Terms of Service', 'The terms that apply to our website and services.', btns=False) + legal_page(TERMS))

# sitemap + robots for Google Search Console
SITE = 'https://clinicrelayva.com/'
pages = ['', 'services.html', 'pricing.html', 'how-it-works.html', 'security.html', 'about.html', 'faq.html', 'contact.html', 'privacy.html', 'terms.html', 'virtual-medical-receptionist.html', 'virtual-medical-scribe.html', 'bilingual-medical-virtual-assistant.html', 'medical-billing-virtual-assistant.html', 'insurance-verification-prior-authorization.html', 'dental-virtual-assistant.html', 'blog.html', 'blog/medical-virtual-assistant-cost.html', 'blog/is-a-virtual-medical-assistant-hipaa-compliant.html']
urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>2026-11-27</lastmod></url>' for p in pages)
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /thanks.html\n\nSitemap: {SITE}sitemap.xml\n')
