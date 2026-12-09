# Blog: index + articles. Executed from build.py, shares its helpers.
BLS_REC = 'https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm'
BLS_ECEC = 'https://www.bls.gov/opub/ted/2026/compensation-costs-for-private-industry-workers-averaged-46-89-per-hour-worked-in-june-2026.htm'
HHS_BA = 'https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html'
HHS_CE = 'https://www.hhs.gov/ocr/privacy/HIPAA/understanding/coveredentities/index.html'
HHS_BAA = 'https://www.hhs.gov/hipaa/for-professionals/covered-entities/sample-business-associate-agreement-provisions/'
MWE = 'https://www.mwe.com/?p=322505'

# in-house cost model (sources above)
WAGE = 19.00                 # BLS median hourly wage, receptionists in healthcare & social assistance, May 2025
BEN_RATIO = 17.03 / 36.97    # BLS ECEC June 2026, private industry full-time: benefits / wages
HOURS = 2080
inh_total = WAGE * (1 + BEN_RATIO)
inh_year = inh_total * HOURS
va_year = 7 * HOURS
va_bi_year = 11.5 * HOURS
saving = inh_year - va_year
def usd(x, d=0): return f'${x:,.{d}f}'

ARTICLES = [
{
 'file': 'blog/medical-virtual-assistant-cost.html',
 'slug': 'medical-virtual-assistant-cost',
 'title': 'How Much Does a Medical Virtual Assistant Cost in 2026?',
 'meta': 'Medical Virtual Assistant Cost in 2026 | ClinicRelay VA',
 'desc': 'What a medical virtual assistant costs per hour and per year in 2026, what is included, and how it compares with hiring an in-house receptionist.',
 'date': '2026-11-27', 'date_h': 'November 27, 2026', 'read': '7 min read',
 'tag': 'Pricing',
 'summary': f'A full-time medical virtual assistant from ClinicRelay VA costs $7 per hour, about {usd(va_year)} a year, with training, management and equipment included. A comparable in-house receptionist costs roughly {usd(inh_total,2)} per hour once benefits are added, about {usd(inh_year)} a year.',
 'body': f'''
<p class="lead-answer"><b>Short answer:</b> a full-time medical virtual assistant (VMA) from ClinicRelay VA costs <b>$7 per hour</b>, or about <b>{usd(va_year)} a year</b> for 40 hours a week. A bilingual English–Spanish assistant costs $11.50 per hour. An in-house medical receptionist costs roughly <b>{usd(inh_total,2)} per hour</b> once wages and benefits are counted, or about <b>{usd(inh_year)} a year</b>.</p>

<p>Below we break down where those numbers come from, what is included in a virtual assistant's hourly rate, and the costs that are easy to miss when you compare the two options.</p>

<h2 id="what-you-pay">What you pay for a medical virtual assistant</h2>
<p>Most medical VA companies charge by the hour. Prices vary by language, hours and the type of work. These are our rates, with everything included:</p>
<div class="table-wrap"><table>
<thead><tr><th>Assistant</th><th>Full-time (40 hrs/week)</th><th>Part-time</th><th>Full-time per year</th></tr></thead>
<tbody>
<tr><td>English medical virtual assistant</td><td>$7.00/hour</td><td>$8.00/hour</td><td>{usd(va_year)}</td></tr>
<tr><td>Bilingual English–Spanish assistant</td><td>$11.50/hour</td><td>$12.50/hour</td><td>{usd(va_bi_year)}</td></tr>
</tbody></table></div>
<p>Yearly figures assume 2,080 working hours (40 hours × 52 weeks). Part-time hours are set by you.</p>

<h3>What the hourly rate includes</h3>
<ul class="check">
<li>Recruiting, interviews, skills testing and background checks</li>
<li>HIPAA training and monthly skills workshops</li>
<li>A secure, monitored work computer and internet connection</li>
<li>An account manager and cover if your assistant is unavailable</li>
<li>No setup fee, no training fee and no payroll taxes for you</li>
</ul>

<h2 id="in-house">What an in-house receptionist really costs</h2>
<p>According to the US Bureau of Labor Statistics, the median hourly wage for receptionists in healthcare and social assistance was <b>${WAGE:.2f}</b> in May 2025 (<a href="{BLS_REC}" target="_blank" rel="noopener">BLS</a>). That is only the wage.</p>
<p>Employers also pay for benefits: paid leave, insurance, retirement contributions and legally required items such as Social Security, Medicare and unemployment insurance. In June 2026, private employers paid an average of $17.03 per hour in benefits on top of $36.97 in wages for full-time workers (<a href="{BLS_ECEC}" target="_blank" rel="noopener">BLS</a>). That is about {BEN_RATIO*100:.0f}% on top of wages.</p>
<p>If a receptionist's benefits follow that average, the real cost is:</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Per hour</th><th>Per year (2,080 hrs)</th></tr></thead>
<tbody>
<tr><td>Wage (BLS median, healthcare)</td><td>${WAGE:.2f}</td><td>{usd(WAGE*HOURS)}</td></tr>
<tr><td>Benefits (~{BEN_RATIO*100:.0f}% of wages)</td><td>{usd(WAGE*BEN_RATIO,2)}</td><td>{usd(WAGE*BEN_RATIO*HOURS)}</td></tr>
<tr class="total"><td>Total in-house cost</td><td>{usd(inh_total,2)}</td><td>{usd(inh_year)}</td></tr>
<tr><td>ClinicRelay VA, English, full-time</td><td>$7.00</td><td>{usd(va_year)}</td></tr>
<tr class="total"><td>Difference</td><td>{usd(inh_total-7,2)}</td><td>{usd(saving)}</td></tr>
</tbody></table></div>
<p class="note">This is an estimate. Wages are higher in many cities, and small practices often offer fewer benefits than the national average. Use your own numbers for the most accurate comparison.</p>

<h2 id="hidden">Costs that are easy to miss</h2>
<ul>
<li><b>Hiring time.</b> Job ads, interviews and onboarding take weeks of your office manager's time, every time someone leaves.</li>
<li><b>Training.</b> A new hire needs time to learn your EHR, scheduling rules and payers before they are fully productive.</li>
<li><b>Cover for absences.</b> When your receptionist is sick or on vacation, someone else covers the phones or calls go to voicemail.</li>
<li><b>Space and equipment.</b> A desk, computer, phone and software license for every in-office employee.</li>
<li><b>Overtime and extended hours.</b> Early-morning, evening or weekend coverage costs more in-house. A virtual assistant can work in any US time zone at the same rate.</li>
</ul>

<h2 id="when-in-house">When an in-house hire still makes sense</h2>
<p>A virtual assistant cannot greet patients in person, scan insurance cards at the desk or room patients. Most practices keep at least one person on site and move phones, scheduling, insurance checks, billing follow-up and documentation to a virtual assistant. That lets your in-office staff focus on the patients in front of them.</p>

<h2 id="questions">Questions to ask any medical VA company about price</h2>
<ol>
<li>Is the hourly rate all-inclusive, or are there setup, training or management fees?</li>
<li>Is there a minimum number of hours or a long contract?</li>
<li>What happens, and what does it cost, if the assistant is sick or leaves?</li>
<li>Do you sign a Business Associate Agreement (BAA) for HIPAA?</li>
<li>Can I interview the assistant and try them before paying?</li>
</ol>

<h2 id="bottom-line">The bottom line</h2>
<p>For the work that happens on the phone and in your software, a medical virtual assistant usually costs a fraction of an in-house hire. Based on the national averages above, one full-time virtual assistant can save a practice around {usd(round(saving,-3))} a year. The best way to know if it works for you is to try it: <a href="contact.html">start a free 1-week trial</a> and see the work first.</p>
''',
 'faqs': [
  ('How much does a medical virtual assistant cost per hour?','At ClinicRelay VA, $7 per hour full-time or $8 per hour part-time for an English-speaking assistant, and $11.50 or $12.50 per hour for a bilingual English–Spanish assistant, with everything included.'),
  ('Is a virtual assistant cheaper than a medical receptionist?',f'Usually yes. A full-time in-house receptionist costs roughly {usd(inh_total,2)} per hour with benefits, based on BLS national data, compared with $7 per hour for a full-time ClinicRelay VA assistant.'),
  ('Are there extra fees?','No. Training, management, equipment and cover are included in the hourly rate. There are no setup fees.'),
 ],
 'links': [('Pricing','pricing.html'),('Virtual medical receptionist','virtual-medical-receptionist.html')],
},
{
 'file': 'blog/is-a-virtual-medical-assistant-hipaa-compliant.html',
 'slug': 'is-a-virtual-medical-assistant-hipaa-compliant',
 'title': 'Is a Virtual Medical Assistant HIPAA Compliant? What to Check Before You Hire',
 'meta': 'Are Virtual Medical Assistants HIPAA Compliant? | ClinicRelay VA',
 'desc': 'Can a virtual medical assistant be HIPAA compliant? What the law requires, what a Business Associate Agreement covers, offshore rules and a 10-point checklist.',
 'date': '2026-11-27', 'date_h': 'November 27, 2026', 'read': '8 min read',
 'tag': 'Security & HIPAA',
 'summary': 'Yes, a virtual medical assistant can work in line with HIPAA, as long as the company signs a Business Associate Agreement, protects patient data with real safeguards and limits access to what the job needs.',
 'body': f'''
<p class="lead-answer"><b>Short answer:</b> yes. A virtual medical assistant can work with patient data in line with HIPAA, as long as the company providing them <b>signs a Business Associate Agreement (BAA)</b> with your practice, <b>protects the data with administrative, physical and technical safeguards</b>, and <b>gives the assistant access only to what the job needs</b>. No person or product is "HIPAA certified"; compliance depends on how the work is set up.</p>

<p class="note">This article is general information, not legal advice. For decisions about your practice, talk to your compliance officer or a healthcare attorney.</p>

<h2 id="business-associate">A virtual assistant company is a "business associate"</h2>
<p>Under HIPAA, a <b>business associate</b> is a person or company that performs functions or services for a covered entity, such as your practice, that involve protected health information (PHI). HHS lists administrative and management services among business associate services (<a href="{HHS_BA}" target="_blank" rel="noopener">HHS</a>). A company whose assistants answer patient calls, schedule visits or work in your EHR fits that description.</p>
<p>When a practice works with a business associate, it must have a written business associate contract that sets out what the business associate will do and requires it to protect the privacy and security of PHI (<a href="{HHS_CE}" target="_blank" rel="noopener">HHS</a>). Business associates are also directly liable under HIPAA for unauthorized uses or disclosures and for failing to safeguard electronic PHI (<a href="{HHS_BAA}" target="_blank" rel="noopener">HHS</a>).</p>

<h2 id="baa">What a Business Associate Agreement should cover</h2>
<p>HHS publishes sample BAA provisions (<a href="{HHS_BAA}" target="_blank" rel="noopener">HHS</a>). A proper BAA should, among other things:</p>
<ul class="check">
<li>Say exactly how the company may use and disclose PHI</li>
<li>Require safeguards for electronic PHI under the HIPAA Security Rule</li>
<li>Require the company to report breaches and unauthorized uses to you</li>
<li>Apply the same rules to any subcontractors</li>
<li>Require PHI to be returned or destroyed when the contract ends, where feasible</li>
</ul>
<p>If a VA company will not sign a BAA, do not give them access to patient data.</p>

<h2 id="offshore">Can a HIPAA-compliant assistant work outside the US?</h2>
<p>HIPAA itself does not ban business associates or their staff from working outside the United States. What it requires is the same BAA and the same safeguards wherever the work happens. Some contracts add rules of their own: for example, the Centers for Medicare &amp; Medicaid Services has not prohibited offshoring but requires Medicare Advantage plans to collect information about offshore vendors' safeguards from providers that use them, and many payer contracts include their own restrictions (<a href="{MWE}" target="_blank" rel="noopener">McDermott Will &amp; Emery</a>).</p>
<p><b>What to do:</b> check your payer contracts, especially Medicare Advantage, for offshore clauses before you start, and ask your VA company where its assistants work. ClinicRelay VA assistants work from the United States, Latin America and Pakistan, and we tell you which before you begin.</p>

<h2 id="safeguards">Safeguards to look for</h2>
<p>A BAA is a promise; safeguards are how the promise is kept. Ask how the company handles each of these:</p>
<div class="table-wrap"><table>
<thead><tr><th>Safeguard</th><th>What good looks like</th></tr></thead>
<tbody>
<tr><td>Training</td><td>HIPAA training before any client work, refreshed regularly</td></tr>
<tr><td>Devices</td><td>Company-managed computers, not personal laptops</td></tr>
<tr><td>Network</td><td>VPN or secure connection; no public Wi-Fi</td></tr>
<tr><td>Data loss</td><td>Screenshot, USB and printing blocked; no local copies of PHI</td></tr>
<tr><td>Accounts</td><td>Each assistant has their own login in your systems, with two-factor authentication</td></tr>
<tr><td>Monitoring</td><td>Activity monitoring and the ability to review access</td></tr>
<tr><td>Screening</td><td>Background or credibility checks before hiring</td></tr>
<tr><td>Offboarding</td><td>Access removed the same day an assignment ends</td></tr>
</tbody></table></div>

<h2 id="your-side">Your side of HIPAA</h2>
<p>Your practice stays responsible for how it shares PHI. A few simple habits make remote work safer:</p>
<ul>
<li>Create a <b>separate user account</b> for each assistant; never share logins.</li>
<li>Give the <b>minimum access</b> the role needs, for example scheduling but not full clinical notes for a receptionist.</li>
<li>Add the assistant to your <b>HIPAA policies and training records</b>.</li>
<li>Review access regularly and <b>remove it immediately</b> when the assignment ends.</li>
</ul>

<h2 id="checklist">10 questions to ask before you hire</h2>
<ol>
<li>Will you sign a Business Associate Agreement before any access?</li>
<li>Where will my assistant work from?</li>
<li>What HIPAA training do assistants complete, and how often?</li>
<li>Do assistants use company-managed computers?</li>
<li>Are screenshots, USB drives and printing blocked?</li>
<li>Is all work done over a VPN or secure connection?</li>
<li>How do you screen assistants before hiring?</li>
<li>How do you monitor activity, and can I see reports?</li>
<li>How fast will you tell me about a security incident?</li>
<li>What happens to my data and access when we stop working together?</li>
</ol>

<h2 id="how-we-do-it">How ClinicRelay VA handles HIPAA</h2>
<p>We sign a BAA with every practice before any assistant sees patient data. Our assistants are HIPAA-trained, pass a three-step hiring process, and work on company-owned computers with VPN, screenshot and USB blocking, two-factor login and activity monitoring. You create and control their accounts in your systems. Read more on our <a href="security.html">security page</a>, or <a href="contact.html">start a free 1-week trial</a>.</p>
''',
 'faqs': [
  ('Is a virtual medical assistant HIPAA compliant?','It can be. The company must sign a Business Associate Agreement with your practice and protect patient data with proper safeguards, and you should give the assistant only the access their role needs.'),
  ('Does a virtual assistant company need to sign a BAA?','Yes, if its assistants create, receive, maintain or transmit protected health information for your practice. HHS requires a written business associate contract in that case.'),
  ('Can a HIPAA-compliant virtual assistant work from another country?','HIPAA does not ban it, but the same BAA and safeguards apply, and some payer contracts, such as Medicare Advantage, have extra rules for offshore vendors. Check your contracts first.'),
 ],
 'links': [('Security & HIPAA','security.html'),('Insurance verification & prior auth','insurance-verification-prior-authorization.html')],
},
]

def article_page(a):
    faqs = faq_list([(None, q, ans) for q, ans in a['faqs']], reveal=False)
    links = ''.join(f'<a href="{h}">{t}</a>' for t, h in a['links'])
    others = ''.join(f'<a class="card post" href="blog/{o["slug"]}.html"><span class="chip back">{o["tag"]}</span><h3>{o["title"]}</h3><span class="link">Read article {ARROW}</span></a>' for o in ARTICLES if o is not a)
    body = f'''<article>
<section class="s-hero page-hero">
 <div class="wrap" style="max-width:860px">
  <div class="crumb load" style="--i:0"><a href="index.html">Home</a> / <a href="blog.html">Blog</a> / {a['tag']}</div>
  <p class="eyebrow amber load" style="--i:1">{a['tag']}</p>
  <h1 class="display-sm load" style="--i:2">{a['title']}</h1>
  <p class="byline load" style="--i:3">By ClinicRelay VA Team · <time datetime="{a['date']}">{a['date_h']}</time> · {a['read']}</p>
 </div>
</section>
<section class="s-paper sec-sm">
 <div class="wrap prose" style="max-width:860px">
  {a['body']}
  <h2 id="faq">Frequently asked questions</h2>
  {faqs}
  <div class="related-links"><b>Related:</b> {links}</div>
 </div>
</section>
</article>
{('<section class="s-sage sec-sm"><div class="wrap"><div class="head" data-reveal><p class="eyebrow">More from the blog</p></div><div class="grid g3">' + others + '</div></div></section>') if others else ''}
{cta_band('See the difference for yourself.','Interview a matched assistant and try them free for one week.', pic='desk-coffee')}'''
    url = SITE + a['file']
    schema = [
     {"@context":"https://schema.org","@type":"BlogPosting","headline":a['title'],"description":a['desc'],"datePublished":a['date'],"dateModified":a['date'],
      "author":{"@type":"Organization","name":"ClinicRelay VA Team","url":SITE},"publisher":{"@type":"Organization","name":"ClinicRelay VA","url":SITE,"logo":{"@type":"ImageObject","url":SITE+"assets/og-image.jpg"}},
      "mainEntityOfPage":url,"image":SITE+"assets/og-image.jpg"},
     {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q, ans in a['faqs']]},
     {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Home","item":SITE},{"@type":"ListItem","position":2,"name":"Blog","item":SITE+"blog.html"},{"@type":"ListItem","position":3,"name":a['title'],"item":url}]},
    ]
    head = '<base href="/">\n' + ''.join(f'<script type="application/ld+json">{json.dumps(d)}</script>\n' for d in schema)
    page(a['file'], a['meta'], a['desc'], body, head)

os.makedirs(os.path.join(OUT, 'blog'), exist_ok=True)
for a in ARTICLES:
    article_page(a)

BLOG_IMG = {'medical-virtual-assistant-cost': 'calculator', 'is-a-virtual-medical-assistant-hipaa-compliant': 'laptop-lock'}
cards = ''.join(f'''<a class="card role post" href="blog/{a['slug']}.html">{ph(BLOG_IMG.get(a['slug'], 'desk-coffee'), '', '(min-width: 1024px) 50vw, 100vw')}<div class="body"><span class="chip back" style="align-self:flex-start">{a['tag']}</span><h2>{a['title']}</h2><p>{a['summary']}</p><p class="tiny muted" style="margin-top:14px">{a['date_h']} · {a['read']}</p><div class="foot"><span class="link">Read article {ARROW}</span></div></div></a>''' for a in ARTICLES)
blog = f'''{page_hero('Blog','Blog','Guides for busy medical practices.','Straight answers about costs, HIPAA and getting more done with a virtual assistant.', btns=False)}
<section class="s-paper sec-sm"><div class="wrap"><div class="grid g2" data-stagger>{cards}</div></div></section>
{cta_band(pic='desk-coffee', surface='s-sand')}'''
page('blog.html','Blog: Guides for Medical Practices | ClinicRelay VA','Guides for US medical practices on virtual assistant costs, HIPAA compliance and running a more efficient front office.',blog)
