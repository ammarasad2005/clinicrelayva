# SEO landing pages (week 1). Executed from build.py, shares its helpers.
SITE = 'https://clinicrelayva.com/'
RATES = 'English assistants from $7/hour full-time ($8 part-time). Bilingual English–Spanish assistants from $11.50/hour full-time ($12.50 part-time).'

SEO_PAGES = [
{
 'file': 'virtual-medical-receptionist.html',
 'signs': ['Patients say they cannot get through on the phone', 'Voicemails wait until the next day', 'Your front desk eats lunch at the desk', 'No-shows leave gaps you could have filled'],
 'nav': 'Virtual medical receptionist',
 'title': 'Virtual Medical Receptionist for Practices | ClinicRelay VA',
 'desc': 'A HIPAA-trained virtual medical receptionist who answers patient calls, books appointments and clears voicemails in your EHR. From $7/hour, free 1-week trial.',
 'eyebrow': 'Virtual medical receptionist',
 'h1': 'A virtual medical receptionist who never lets a call go to voicemail.',
 'lead': 'Your remote front desk answers patient calls, books and confirms visits, and keeps your schedule full, in English or Spanish, during your hours or around the clock.',
 'img': 'headset', 'alt': 'Virtual medical receptionist with a headset taking a patient call',
 'service': 'Virtual medical receptionist',
 'intro': [
  'Missed calls are missed appointments. When your front desk is checking patients in, answering the phone and returning voicemails at the same time, something gets dropped, and patients who cannot get through often book somewhere else.',
  'A ClinicRelay VA virtual medical receptionist takes the phone and the inbox off your in-office team. They work in your phone system and your EHR, follow your scheduling rules, and hand anything clinical straight to your staff.'],
 'outcomes': ['Calls answered live during your hours','Voicemails and portal messages cleared daily','Fewer no-shows with reminder calls and texts','Front desk free to focus on patients in the room'],
 'tasks': [
  ('phone','Inbound patient calls','Answers new and existing patients, routes urgent and clinical calls to your team using your protocol.'),
  ('cal','Scheduling & rescheduling','Books, moves and cancels visits in your EHR, following provider templates and visit-type rules.'),
  ('clock','Reminders & no-show follow-up','Confirms tomorrow\'s appointments and calls patients who missed theirs to rebook.'),
  ('mail','Voicemail, portal & email','Works through messages in order, logs every contact and closes the loop with patients.'),
  ('user','New patient intake','Collects demographics and insurance details, sends forms and preps charts before the first visit.'),
  ('swap','Refill & referral requests','Takes the request, documents it in the chart and passes it to the right person for approval.')],
 'day': [
  ('8:00','Checks overnight voicemails and portal messages, returns calls in priority order.'),
  ('8:30','Answers the morning call rush while your team checks patients in.'),
  ('10:00','Calls patients who no-showed yesterday and offers new times.'),
  ('12:00','Covers phones through your staff\'s lunch break.'),
  ('2:00','Confirms tomorrow\'s schedule and fills cancellations from the waitlist.'),
  ('4:30','Logs open items and hands off anything that needs a provider\'s decision.')],
 'systems': ['athenahealth','eClinicalWorks','Epic','NextGen','AdvancedMD','Tebra / Kareo','RingCentral','Weave'],
 'faqs': [
  ('Can a virtual receptionist answer our main phone line?','Yes. Most practices forward calls or add the assistant as a user in their phone system (for example RingCentral, Weave or a VoIP line), so patients dial your usual number.'),
  ('What happens with urgent or clinical calls?','Your receptionist follows your written protocol: emergencies are directed to 911, and clinical questions are passed to your nurse or provider right away. They never give medical advice.'),
  ('Can they cover after-hours and weekends?','Yes. We cover every US time zone, 24/7/365, so you can choose business hours only, extended hours or overnight and weekend coverage.'),
  ('Do you offer Spanish-speaking receptionists?','Yes. A bilingual English–Spanish receptionist can handle calls and reminders for Spanish-speaking patients from $11.50/hour full-time.'),
  ('How much does a virtual medical receptionist cost?', RATES + ' Your first week is free.')],
 'related': ['insurance-verification-prior-authorization.html','bilingual-medical-virtual-assistant.html','dental-virtual-assistant.html'],
 'cta': ('Stop losing patients to voicemail.','Interview a matched receptionist and try them free for one week.'),
},
{
 'file': 'virtual-medical-scribe.html',
 'signs': ['Providers finish notes at night or on weekends', 'Notes are short because there is no time to write more', 'Visits run late because of typing', 'You want more eye contact with patients'],
 'nav': 'Virtual medical scribe',
 'title': 'Virtual Medical Scribe & Remote Scribing | ClinicRelay VA',
 'desc': 'HIPAA-trained remote medical scribes who document visits live or from recordings in your EHR, so providers finish notes on time. From $7/hour, free 1-week trial.',
 'eyebrow': 'Virtual medical scribe',
 'h1': 'Remote medical scribes, so notes are done before you leave.',
 'lead': 'A virtual medical scribe documents each visit in your EHR, live or from a recording, using your templates. You see patients; your notes are ready to review and sign.',
 'img': 'laptop', 'alt': 'Remote medical scribe documenting a visit on a laptop',
 'service': 'Virtual medical scribe',
 'intro': [
  'Charting after hours is one of the biggest reasons providers burn out. Every evening spent finishing notes is time taken from family, rest and the next day\'s patients.',
  'A ClinicRelay VA remote scribe joins your visits through a secure audio connection, or works from recordings you upload, and writes the note in your EHR in your style. You stay in control: you review, edit and sign every note.'],
 'outcomes': ['Notes ready to sign the same day','More eye contact, less typing during visits','Your templates and wording followed','Charts prepped before each patient arrives'],
 'tasks': [
  ('doc','Live visit documentation','Listens through a secure connection and writes HPI, exam, assessment and plan as the visit happens.'),
  ('clock','Recorded visit notes','Works from your recordings when live scribing is not practical, with a same-day turnaround.'),
  ('clip','Chart preparation','Pulls up history, recent labs, imaging and open care gaps before each visit.'),
  ('swap','Orders & referrals','Queues orders, referrals and follow-up instructions for your review and signature.'),
  ('user','Patient instructions','Drafts after-visit summaries and patient instructions from your plan.'),
  ('cap','Your templates, your style','Learns your specialty\'s terms and your preferred phrasing during onboarding and the free week.')],
 'day': [
  ('7:30','Preps today\'s charts: history, meds, recent results and open orders.'),
  ('8:00','Scribes the morning clinic live, one note per visit.'),
  ('12:00','Finishes any notes from recorded visits and flags questions for you.'),
  ('1:00','Scribes the afternoon clinic.'),
  ('5:00','Checks that every note is ready for your review and signature.'),
  ('5:15','Queues tomorrow\'s chart prep list.')],
 'systems': ['Epic','Oracle Health (Cerner)','athenahealth','eClinicalWorks','NextGen','ModMed','DrChrono','Practice Fusion'],
 'faqs': [
  ('How does a virtual scribe hear the visit?','Through a secure audio connection on a device in the exam room, or from recordings you upload. You decide which works for your clinic and your patients.'),
  ('Who signs the note?','You do. The scribe drafts the documentation; the provider reviews, edits and signs every note.'),
  ('Is remote scribing HIPAA compliant?','We sign a Business Associate Agreement with every practice. Scribes are HIPAA-trained and work on company-owned, monitored computers with VPN, screenshot and USB blocking.'),
  ('How is a human scribe different from an AI scribe?','A human scribe follows your templates, asks you when something is unclear, preps charts and queues orders. Some practices use both: AI for a first draft and a scribe to check and complete it.'),
  ('How much does a virtual medical scribe cost?', RATES + ' Your first week is free.')],
 'related': ['virtual-medical-receptionist.html','medical-billing-virtual-assistant.html','insurance-verification-prior-authorization.html'],
 'cta': ('Finish your notes before you go home.','Interview a matched scribe and try them free for one week.'),
},
{
 'file': 'bilingual-medical-virtual-assistant.html',
 'signs': ['A large share of your patients prefer Spanish', 'Staff use family members or apps to explain visits', 'Spanish-speaking patients miss more appointments', 'You struggle to hire bilingual front desk staff locally'],
 'nav': 'Bilingual (Spanish) assistants',
 'title': 'Bilingual Spanish Medical Virtual Assistant | ClinicRelay VA',
 'desc': 'Bilingual English–Spanish medical virtual assistants for US practices: patient calls, scheduling, reminders and insurance in both languages. From $11.50/hour.',
 'eyebrow': 'Bilingual English–Spanish assistants',
 'h1': 'Spanish-speaking medical virtual assistants your patients understand.',
 'lead': 'Give Spanish-speaking patients the same easy experience as everyone else. Our bilingual assistants handle calls, scheduling, reminders and insurance questions in English and Spanish.',
 'img': 'phone_doc', 'alt': 'Bilingual medical assistant speaking with a patient',
 'service': 'Bilingual English–Spanish medical virtual assistant',
 'intro': [
  'When a Spanish-speaking patient calls and nobody at the front desk speaks Spanish, the call takes longer, details get lost and patients may not come back. Hiring locally for a bilingual role can take months.',
  'ClinicRelay VA bilingual assistants are fluent in English and Spanish. Many of our assistants are based in Spanish-speaking countries across Latin America, so they bring natural, everyday Spanish and cover every US time zone.'],
 'outcomes': ['Patients served in their own language','Fewer misunderstandings about visits and costs','Reminders that patients actually read','One assistant for both languages'],
 'tasks': [
  ('phone','Calls in English and Spanish','Answers and returns patient calls in either language and notes the preferred language in the chart.'),
  ('cal','Scheduling & reminders','Books visits and sends reminder calls and texts in the patient\'s language.'),
  ('shield','Insurance & cost questions','Explains co-pays, deductibles and coverage in plain Spanish before the visit.'),
  ('user','Intake & forms','Helps patients complete intake forms and gathers missing details by phone.'),
  ('heart','Follow-ups & recalls','Calls patients for follow-ups, lab results scheduling and annual recalls.'),
  ('mail','Messages & translation support','Handles portal messages and helps your team communicate non-clinical information in Spanish.')],
 'day': [
  ('8:00','Returns overnight Spanish and English voicemails.'),
  ('9:00','Answers live calls and books visits in either language.'),
  ('11:00','Calls Spanish-speaking patients with tomorrow\'s reminders.'),
  ('1:00','Explains insurance and cost estimates to patients before their visits.'),
  ('3:00','Recall calls for patients due for annual or follow-up visits.'),
  ('5:00','Logs every contact and preferred language in your EHR.')],
 'systems': ['athenahealth','eClinicalWorks','Tebra / Kareo','AdvancedMD','NextGen','Dentrix','Open Dental','Weave'],
 'faqs': [
  ('Can a bilingual assistant interpret during visits?','Our assistants support non-clinical communication such as calls, scheduling, reminders and billing questions. For medical interpretation during visits, practices should use a qualified medical interpreter.'),
  ('Where are your bilingual assistants located?','Our bilingual assistants work remotely from the United States and Spanish-speaking countries across Latin America, which lets us cover every US time zone.'),
  ('Can they do every role, not just phones?','Yes. Every role we offer, from receptionist to billing and insurance verification, is available as a bilingual English–Spanish assistant.'),
  ('How much does a bilingual medical virtual assistant cost?','$11.50/hour full-time or $12.50/hour part-time, with everything included. Your first week is free.')],
 'related': ['virtual-medical-receptionist.html','insurance-verification-prior-authorization.html','dental-virtual-assistant.html'],
 'cta': ('Serve every patient in their own language.','Interview a bilingual assistant and try them free for one week.'),
},
{
 'file': 'medical-billing-virtual-assistant.html',
 'signs': ['Claims go out once a week or later', 'Denials pile up without appeals', 'A/R over 90 days keeps growing', 'Your office manager does billing after hours'],
 'nav': 'Medical billing assistant',
 'title': 'Medical Billing Virtual Assistant | ClinicRelay VA',
 'desc': 'A medical billing virtual assistant who submits claims, posts payments, works denials and calls patients about balances in your practice software. From $7/hour.',
 'eyebrow': 'Medical billing virtual assistant',
 'h1': 'A medical billing assistant who keeps your claims moving.',
 'lead': 'Your remote billing assistant submits clean claims, posts payments, chases denials and follows up on patient balances, so revenue does not sit in your A/R.',
 'img': 'reception', 'alt': 'Medical billing assistant working on claims at a computer',
 'service': 'Medical billing virtual assistant',
 'intro': [
  'Billing work piles up quietly. Claims wait to be sent, denials sit unworked and patient balances age past 90 days. Each week of delay makes money harder to collect.',
  'A ClinicRelay VA billing assistant works in your practice management system and clearinghouse every day. They follow your billing rules, flag coding questions to your team and keep a clear log of everything they touch.'],
 'outcomes': ['Claims submitted daily, not weekly','Denials worked and appealed on time','Payments posted accurately','Patient balances followed up politely'],
 'tasks': [
  ('card','Claim submission & scrubbing','Checks claims for missing or mismatched details and submits them through your clearinghouse.'),
  ('doc','Payment posting','Posts insurance and patient payments from ERAs and EOBs and reconciles them.'),
  ('swap','Denial follow-up & appeals','Works denials by reason, corrects and resubmits claims, and prepares appeals for your review.'),
  ('phone','Payer calls','Calls insurers about claim status, missing information and underpayments.'),
  ('user','Patient balance calls','Explains statements, sets up payment plans you approve and answers billing questions.'),
  ('clip','A/R reports','Keeps an aging report up to date and tells you where money is stuck.')],
 'day': [
  ('8:00','Posts yesterday\'s ERAs and payments.'),
  ('9:30','Scrubs and submits yesterday\'s charges.'),
  ('11:00','Works new denials and resubmits corrected claims.'),
  ('1:00','Calls payers on claims older than 30 days.'),
  ('3:00','Patient balance calls and payment plan setup.'),
  ('4:30','Updates the A/R log and flags coding questions for your team.')],
 'systems': ['AdvancedMD','Tebra / Kareo','athenahealth','eClinicalWorks','NextGen','Office Ally','Veradigm','DrChrono'],
 'faqs': [
  ('Does the assistant code visits?','Your assistant handles billing tasks such as claims, payments, denials and follow-up. Coding decisions stay with your providers or certified coder; the assistant flags anything that looks wrong.'),
  ('Which billing systems can they use?','Common practice management systems and clearinghouses, including AdvancedMD, Tebra/Kareo, athenahealth, eClinicalWorks, Office Ally and Veradigm. Tell us yours during matching.'),
  ('Can they call patients about balances?','Yes. They follow your script and policies for statements, payment plans and collections, and always stay polite and professional.'),
  ('How much does a medical billing virtual assistant cost?', RATES + ' Your first week is free.')],
 'related': ['insurance-verification-prior-authorization.html','virtual-medical-receptionist.html','virtual-medical-scribe.html'],
 'cta': ('Get your claims out the door every day.','Interview a matched billing assistant and try them free for one week.'),
},
{
 'file': 'insurance-verification-prior-authorization.html',
 'signs': ['Patients are surprised by bills after the visit', 'Claims are denied for eligibility or missing auth', 'Procedures are cancelled because auths are not ready', 'Staff spend hours on hold with payers'],
 'nav': 'Insurance verification & prior auth',
 'title': 'Insurance Verification & Prior Auth Services | ClinicRelay VA',
 'desc': 'Remote insurance eligibility verification and prior authorization support for US practices. Benefits checked before every visit, auths tracked to approval.',
 'eyebrow': 'Insurance verification & prior authorization',
 'h1': 'Insurance checked and prior auths submitted before the patient arrives.',
 'lead': 'Your assistant verifies eligibility and benefits for every scheduled patient and prepares, submits and tracks prior authorizations until the payer decides.',
 'img': 'doctor', 'alt': 'Healthcare professional reviewing insurance details',
 'service': 'Insurance verification and prior authorization',
 'intro': [
  'Coverage surprises at checkout upset patients, and a missing prior authorization can mean a denied claim or a cancelled procedure. Both are preventable with steady, daily follow-through that busy front desks rarely have time for.',
  'A ClinicRelay VA assistant checks every upcoming appointment, records benefits in your EHR and manages the full prior authorization cycle: gathering documents, submitting through payer portals and following up until there is a decision.'],
 'outcomes': ['Eligibility checked 1–3 days before visits','Co-pays and deductibles known up front','Prior auths submitted and tracked daily','Fewer denials for missing authorization'],
 'tasks': [
  ('shield','Eligibility & benefits checks','Verifies active coverage, co-pays, deductibles and visit limits through payer portals and calls.'),
  ('doc','Benefits notes in your EHR','Records what is covered and what the patient owes, so your front desk can collect with confidence.'),
  ('clip','Prior auth preparation','Gathers clinical notes, codes and supporting documents your providers have already written.'),
  ('swap','Submission to payers','Submits requests through payer portals, fax or phone, following each payer\'s rules.'),
  ('clock','Tracking & follow-up','Checks pending auths every day and chases payers until there is a decision.'),
  ('user','Team & patient updates','Tells your team and patients about approvals, denials and peer-to-peer requests right away.')],
 'day': [
  ('8:00','Verifies insurance for patients scheduled in the next 1–3 days.'),
  ('10:00','Calls payers where portals do not show full benefits.'),
  ('11:30','Prepares new prior authorization requests from today\'s orders.'),
  ('1:30','Submits auths and logs reference numbers.'),
  ('3:00','Follows up on pending auths and requests missing information.'),
  ('4:30','Updates your team on approvals, denials and upcoming deadlines.')],
 'systems': ['Availity','athenahealth','eClinicalWorks','Epic','NextGen','AdvancedMD','Tebra / Kareo','Dentrix'],
 'faqs': [
  ('How far ahead do you verify insurance?','Usually 1–3 business days before each appointment, plus same-day checks for new and walk-in patients. We follow the schedule that works for your practice.'),
  ('Do you handle prior auths for medications, imaging and procedures?','Yes. The assistant prepares and submits requests for the services your practice orders, using documentation your providers have written, and tracks each one to a decision.'),
  ('What if a payer asks for a peer-to-peer review?','The assistant schedules it and gives your provider the case details and deadline. Clinical discussions with the payer stay with the provider.'),
  ('How much does insurance verification support cost?', RATES + ' Your first week is free.')],
 'related': ['medical-billing-virtual-assistant.html','virtual-medical-receptionist.html','dental-virtual-assistant.html'],
 'cta': ('No more surprises at checkout.','Interview a matched assistant and try them free for one week.'),
},
{
 'file': 'dental-virtual-assistant.html',
 'signs': ['Your hygiene schedule has open slots', 'Overdue recall lists keep growing', 'Treatment plans are presented but not scheduled', 'Insurance breakdowns are done at the last minute'],
 'nav': 'Dental virtual assistant',
 'title': 'Dental Virtual Assistant & Receptionist | ClinicRelay VA',
 'desc': 'A HIPAA-trained dental virtual assistant for recalls, scheduling, insurance breakdowns and claims in Dentrix, Eaglesoft or Open Dental. From $7/hour, free week.',
 'eyebrow': 'Dental virtual assistant',
 'h1': 'A dental virtual assistant who keeps your chairs full.',
 'lead': 'Your remote dental assistant answers calls, books hygiene recalls, runs insurance breakdowns and follows up on treatment plans, inside the dental software you already use.',
 'img': 'headset', 'alt': 'Virtual dental receptionist with a headset',
 'service': 'Dental virtual assistant',
 'intro': [
  'In a dental office, an empty hygiene chair and an unscheduled treatment plan are lost revenue. Front desk teams know which patients are overdue, but rarely have time to call them all.',
  'A ClinicRelay VA dental assistant works in Dentrix, Eaglesoft, Open Dental or your practice software. They keep the schedule full, check insurance before every visit and follow up on unscheduled treatment, so your in-office team can focus on patients in the chair.'],
 'outcomes': ['Hygiene recalls called every week','Insurance breakdowns ready before visits','Unscheduled treatment followed up','Phones answered during busy hours'],
 'tasks': [
  ('phone','Dental reception','Answers calls, books new patients and emergencies, and confirms tomorrow\'s schedule.'),
  ('cal','Hygiene recall & reactivation','Calls and texts patients who are overdue for cleanings and books them in.'),
  ('shield','Insurance breakdowns','Checks eligibility, frequencies, waiting periods and remaining maximums before each visit.'),
  ('clip','Treatment plan follow-up','Calls patients with unscheduled treatment and helps them book.'),
  ('card','Claims & attachments','Submits claims with x-rays and narratives, and follows up on unpaid claims.'),
  ('mail','Reviews & patient messages','Responds to messages and asks happy patients for reviews, following your policy.')],
 'day': [
  ('8:00','Confirms today\'s and tomorrow\'s appointments and fills openings.'),
  ('9:00','Runs insurance breakdowns for patients scheduled this week.'),
  ('11:00','Hygiene recall calls for overdue patients.'),
  ('1:00','Covers phones during lunch and books emergencies.'),
  ('2:30','Follows up on unscheduled treatment plans.'),
  ('4:00','Submits yesterday\'s claims with attachments and checks unpaid claims.')],
 'systems': ['Dentrix','Eaglesoft','Open Dental','Curve Dental','Denticon','Weave','NexHealth','Availity'],
 'faqs': [
  ('Which dental software do your assistants use?','Common systems include Dentrix, Eaglesoft, Open Dental, Curve Dental and Denticon. Tell us yours and we will match you with an assistant who fits.'),
  ('Can the assistant do full insurance breakdowns?','Yes. They check eligibility, frequencies, waiting periods, downgrades and remaining maximums, and record them in your software before the visit.'),
  ('Do you offer Spanish-speaking dental assistants?','Yes. Bilingual English–Spanish assistants are available from $11.50/hour full-time.'),
  ('How much does a dental virtual assistant cost?', RATES + ' Your first week is free.')],
 'related': ['virtual-medical-receptionist.html','insurance-verification-prior-authorization.html','bilingual-medical-virtual-assistant.html'],
 'cta': ('Keep every chair full.','Interview a matched dental assistant and try them free for one week.'),
},
]
SEO_BY_FILE = {p['file']: p for p in SEO_PAGES}

SEO_IMG = {  # hero image, full-bleed band image
 'virtual-medical-receptionist.html': ('role-receptionist', 'front-desk', 'phonein'),
 'virtual-medical-scribe.html': ('role-scribe', 'laptop', 'doc'),
 'bilingual-medical-virtual-assistant.html': ('role-bilingual', 'waiting-room', 'lang'),
 'medical-billing-virtual-assistant.html': ('role-billing', 'calculator', 'receipt'),
 'insurance-verification-prior-authorization.html': ('role-insurance', 'filing', 'shield'),
 'dental-virtual-assistant.html': ('role-dental', 'hallway', 'tooth'),
}

def seo_body(p):
    hero_img, band_img, ic = SEO_IMG[p['file']]
    tasks = ''.join(f'<div class="card">{icon(k)}<h3>{t}</h3><p>{d}</p></div>' for k,t,d in p['tasks'])
    day = ''.join(f'<li><time>{t}</time><p>{d}</p></li>' for t,d in p['day'])
    chips = ''.join(f'<span>{s}</span>' for s in p['systems'])
    faqs = faq_list([(None, q, a) for q, a in p['faqs']])
    rel = ''.join(f'<a class="card" href="{r}">{icon(SEO_IMG[r][2])}<h3>{SEO_BY_FILE[r]["nav"]}</h3><p>{SEO_BY_FILE[r]["lead"].split(". ")[0]}.</p><span class="link">Learn more {ARROW}</span></a>' for r in p['related'])
    intro = ''.join(f'<p class="lead" data-reveal>{x}</p>' for x in p['intro'])
    outcomes = ''.join(f'<li>{x}</li>' for x in p['outcomes'])
    signs = '; '.join((x[0].lower()+x[1:]) if x[1].islower() else x for x in p['signs'])
    aside = f'''<div class="float" style="left:-22px;bottom:-26px;max-width:290px" aria-hidden="true">
 <div class="t"><span>Works in your systems</span></div>
 <div class="pills" style="margin-top:6px">{''.join(f'<span>{s}</span>' for s in p['systems'][:4])}</div>
</div>'''
    hero = f'''<section class="s-hero page-hero">
 <div class="wrap row">
  <div class="col-wide">
   <div class="crumb load" style="--i:0"><a href="index.html">Home</a> / <a href="services.html">Services</a> / {p['nav']}</div>
   <p class="eyebrow amber load" style="--i:1;display:flex;align-items:center;gap:10px">{icon(ic)}{p['eyebrow']}</p>
   <h1 class="display-sm load" style="--i:2">{p['h1']}</h1>
   <p class="lead load" style="--i:3">{p['lead']}</p>
   <div class="btns load" style="--i:4"><a href="contact.html" class="btn btn-cta btn-lg" data-track="Service hero: start free trial">Start your free trial {ARROW}</a><a href="#pricing" class="btn btn-outline btn-lg">Pricing &amp; trial</a></div>
  </div>
  <div class="hero-media load" style="--i:2">{ph(hero_img, ALT[hero_img], '(min-width: 1024px) 40vw, 100vw', eager=True)}{aside}</div>
 </div>
</section>'''
    return f'''{hero}
<section class="s-paper sec">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col-wide">
   <p class="eyebrow" data-reveal>Why it matters</p>
   {intro}
   <div class="callout" data-reveal>{icon('clip')}<p><b style="color:var(--ink)">Signs you need this:</b> {signs}.</p></div>
  </div>
  <div class="col card" data-reveal>
   <h2 class="h3" style="font-size:20px">What changes for your practice</h2>
   <ul class="check">{outcomes}</ul>
   <div class="btns"><a href="contact.html" class="btn btn-cta" data-track="Service outcomes: start free trial">Start your free trial {ARROW}</a></div>
  </div>
 </div>
</section>

<section class="s-sage sec">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">What they handle</p><h2 class="h2">Tasks your {p['nav'].lower()} takes on.</h2></div>
  <div class="grid g3" data-stagger>{tasks}</div>
 </div>
</section>

<section class="s-night sec" id="pricing">
 <div class="wrap row" style="align-items:flex-start">
  <div class="col-wide">
   <div class="head" data-reveal style="margin-bottom:16px"><p class="eyebrow">A typical day</p><h2 class="h2">What a day looks like.</h2><p class="lead">An example schedule. Your assistant follows your hours, time zone and priorities.</p></div>
   <ol class="day" data-stagger>{day}</ol>
  </div>
  <div class="col side" data-reveal>
   <h3>Works in your systems</h3>
   <p class="muted" style="margin-top:6px">Your assistant uses your own logins and software, for example:</p>
   <div class="pills">{chips}</div>
   <hr>
   <h3>Pricing &amp; trial</h3>
   <p style="margin-top:6px">{RATES}</p>
   <ul class="check"><li>Free 1-week trial</li><li>You interview your assistant first</li><li>BAA signed before any access</li><li>14 days' notice to stop</li></ul>
   <div class="btns" style="margin-top:20px"><a href="pricing.html" class="link">See full pricing {ARROW}</a></div>
  </div>
 </div>
</section>

<section class="band band-plain" aria-hidden="true">{img(band_img, '', '100vw')}</section>

<section class="s-paper sec">
 <div class="wrap narrow">
  <div class="head" data-reveal><p class="eyebrow">FAQ</p><h2 class="h2">Questions about this service.</h2></div>
  {faqs}
 </div>
</section>

<section class="s-paper sec-sm" style="padding-top:0">
 <div class="wrap">
  <div class="head" data-reveal><p class="eyebrow">Related services</p><h2 class="h2">Often combined with.</h2></div>
  <div class="grid g3" data-stagger>{rel}</div>
 </div>
</section>

{cta_band(*p['cta'], pic='consult', surface='s-sand')}'''

def seo_schema(p):
    url = SITE + p['file']
    org = {"@type": "Organization", "name": "ClinicRelay VA", "url": SITE}
    data = [
     {"@context": "https://schema.org", "@type": "Service", "name": p['service'], "serviceType": p['service'],
      "description": p['desc'], "url": url, "provider": org, "areaServed": {"@type": "Country", "name": "United States"},
      "offers": {"@type": "Offer", "priceCurrency": "USD", "price": "7.00" if 'Bilingual' not in p['service'] else "11.50",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": "7.00" if 'Bilingual' not in p['service'] else "11.50", "priceCurrency": "USD", "unitText": "HOUR"}}},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faqs']]},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
       {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
       {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services.html"},
       {"@type": "ListItem", "position": 3, "name": p['nav'], "item": url}]},
    ]
    return ''.join(f'<script type="application/ld+json">{json.dumps(d)}</script>\n' for d in data)

for p in SEO_PAGES:
    page(p['file'], p['title'], p['desc'], seo_body(p), seo_schema(p))
