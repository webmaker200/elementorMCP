"""Build the Alaska state page from the content doc "Medical Billing Services in Alaska".

The client asked for a standard layout rather than a copy of every screenshot, so sections are a mix of
existing site sections and new V4 ones, with no layout repeated back to back:
  hero (copy + audit form, white form box)     <- California d8ac86e, client banner 412204
  KPIs (4 numbers + intro)                     <- California ad92569
  outsourced services (8)                      new: icon cards, 4 per row (as New York services)
  billing laws (6) + claims-review CTA box     <- Texas 1d90565 (2-col cards + CTA)
  Alaska Medicaid without managed care (5)     new: brand-blue step band
  where revenue slips, by payer (6)            <- Texas f73fb14 pastel cards (3 -> 6)
  tribal / rural billing (3)                   new: split, intro + stat chips left, cards right
  six-step takeover                            new: numbered step cards
  cities and regions                           new: city chips
  EHR carousel (+ intro)                       <- Texas 57e694b, brand blue
  why choose (checklist + image 399656)        new split
  testimonials shortcode, FAQ (8), bottom CTA  <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/ak_data.json; deploy with deploy_ak.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, el, find, nid, raw, regen_ids, s, set_text, walk  # noqa: E402
import build_ny as ny  # noqa: E402
from build_ny import HOVER, ICON, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, bullets, h2, x  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-alaska'
M = 'https://medcaremso.com/'
DEMO = f'{M}request-demo/?utm_source={SLUG}'
AK_HERO, AK_THUMB, WHY_IMG = 412204, 412203, 399656
KS_ID = 412021                                      # Kansas state page (takeover + why-choose layouts)
HUB_IMG = 412292                                    # alaska-billing-takeover-steps.webp (tools/make_hub.py)
STEP6_ICON = (412293, 'https://medcaredemo.online/medcare/wp-content/uploads/2026/12/step06-icon.svg')
# placeholder city photos (Anchorage = Alaska thumbnail; others are existing Kentucky / South Carolina photos) until Alaska photos are uploaded
CITY_IMG = [411415, AK_THUMB, 411416, 411417, 411418, 411419, 411420, 411421, 411422, 411423, 411424,
            411379, 411380, 411381, 411382, 411383, 411384]

TITLE = 'Medical Billing Services in Alaska | MedCare MSO'
DESC = 'Medical billing services in Alaska for Medicaid, Medicare and Premera. Choose a medical billing company in Alaska that knows your payers. Free Audit.'

# ---------------------------------------------------------------- copy (content doc; obvious typos fixed, see README)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Alaska for Medicaid, Medicare, and Commercial Claims',
    '5813535': 'MedCare MSO offers medical billing services in Alaska with one goal: getting your claims paid correctly the first time. We work with physician groups, tribal health organizations, critical access hospitals, community health centers and behavioral health and specialty practices, from Anchorage to Fairbanks and across Southeast. We handle the billing, from the first eligibility check to the final payment, so your time goes to your patients.',
    # KPIs (California)
    '2cc357f': 'The Numbers Behind Cleaner Alaska Claims',
    # laws (Texas)
    '5ef1b33': 'Alaska Billing Laws and Filing Deadlines We Track for You',
    '92ae833': 'In Alaska, health insurers have 30 calendar days to pay a clean claim or tell you why they will not. If they ask for more information, payment is due within 15 calendar days of receiving it. After that, interest accrues at 15 percent per year under ' + x('https://www.akleg.gov/basis/statutes.asp#21.36.495', 'AS 21.36.495') + '.',
    'ed5af0a': 'Get a Free Alaska Claims Review',
    '03c921a': 'Find out which of your claims are past these deadlines or paid below what you are owed.',
    'ef30ad8': 'Get a Free Claim Review',
    # payers (Texas pastel)
    '278105a': 'Where Revenue Slips With Each Alaska Payer',   # (unused since the payer cards are numbered cards)
    '5009b5e': 'Every Alaska payer costs you money in its own way. Here is the main risk we watch for with each one, and what we do about it.',
    # EHR (Texas)
    'a9838b4': 'EHR and Practice Management Systems We Work In',
    # FAQ (California)
    '8c643c4': 'Frequently Asked Questions',
    # bottom CTA (Texas)
    '497cf92': 'Ready to Get Paid Faster by Alaska Payers?',
    '58b14ce': 'How much revenue is your practice leaving with Alaska Medicaid, Medicare, Premera and Moda? Find out. The billing audit is free, and there is no obligation.',
    '249933c': 'Book a Free Billing Audit',
}
KPI_P = 'Our Alaska medical billing services run on the same process that delivers these results for practices nationwide.'
KPIS = [('96%', 'Net Collection Ratio'), ('98.5%', 'First-Pass Clean Claim Rate'), ('35%', 'Average Revenue Increase'), ('50+', 'Specialties Served')]

SRV_H = 'Outsourced Medical Billing Services in Alaska, <span>From Eligibility to A/R</span>'
SRV_P = 'From the moment a visit is scheduled to the day the claim is paid, we handle each step. Everything below is shaped around the payers you bill most: Alaska Medicaid, Medicare through Noridian, Premera and Moda.'
SERVICES = [
    ('Eligibility and Alaska Medicaid Verification', 'Before every visit, we confirm your patient’s DenaliCare or Denali KidCare coverage and look for ' + a(M + 'services/coverage-discovery-services/', 'any other insurance on file') + '. If the patient has a marketplace plan, we check whether it is Premera or Moda and whether you are in network. That means fewer eligibility denials and fewer awkward conversations at the front desk.'),
    ('Prior Authorization for Alaska Payers', 'Alaska Medicaid has its own service authorization rules. So do Premera and Moda, and none of them match. We keep track of what each payer wants, send the request with the right clinical documentation and stay on it until the approval number is in hand before the patient is seen.'),
    ('Medical Billing and Coding for Alaska Practices', 'The medical billing and coding Alaska practices depend on starts with ' + a(M + 'ai-eco-system/ai-medical-coding/', 'certified coders') + '. They read your documentation, assign the CPT and ICD-10 codes and add the right modifiers, such as GT or 95 for telehealth visits. What goes on the claim matches the care you gave.'),
    ('Claim Scrubbing and Submission', 'No claim leaves our system until it has been scrubbed for errors. Alaska Medicaid claims go through the Health Enterprise portal or EDI, Medicare Part B claims go to Noridian, and commercial claims go through each payer’s portal. Your claims land in the right place the first time.'),
    ('Payment Posting and Underpayment Recovery', 'When a payment arrives, we post it and check it against your contracted fee schedule and Alaska’s 20-day prompt payment rule. Out-of-network payments need a closer look now. Since the 80th percentile rule was repealed, each insurer pays differently, so we review every one and go after whatever you are still owed.'),
    ('Denial Management and Appeals', 'When a claim is denied, we find out why, fix it and ' + a(M + 'services/denial-management-services/', 'resubmit it or file an appeal') + ' before the payer’s deadline passes. It does not matter whether the denial came from Alaska Medicaid, Noridian, Premera or Moda. You get a clear report of what was denied and what we got back.'),
    ('A/R Follow-Up and Recovery', 'The longer a claim sits unpaid, the harder it is to collect. We work through your ' + a(M + 'services/ar-recovery-services/', 'aging accounts receivable') + ' payer by payer and follow up with Alaska Medicaid and commercial insurers before filing limits run out. The balances your staff never had time to chase are the ones we recover.'),
    ('Credentialing and Alaska Medicaid Enrollment', 'Alaska Medicaid asks for a single enrollment with the state. There are no managed care plans to credential with. We take care of that application, along with Alaska State Medical Board licensure records, CAQH, PECOS and ' + a(M + 'services/medical-credentialing-services/', 'contracting with Premera and Moda') + ', so your providers can start billing without avoidable delays.'),
]
SRV_ICONS = [
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>",
    "<rect x='5' y='4' width='14' height='17' rx='2'/><path d='M9 4V3h6v1'/><path d='M9 13l2 2 4-4'/>",
    "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M14 5l-4 14'/>",
    "<path d='M21 3L10 14'/><path d='M21 3l-7 18-4-7-7-4z'/>",
    "<rect x='3' y='6' width='18' height='13' rx='2'/><path d='M3 10h18'/><path d='M7 15h4'/>",
    "<path d='M20 11a8 8 0 1 0-2.3 5.7'/><path d='M20 4v7h-7'/>",
    "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",
    "<rect x='3' y='5' width='18' height='14' rx='2'/><circle cx='9' cy='11' r='2.5'/><path d='M5.5 16.5c.7-1.6 2-2.5 3.5-2.5s2.8.9 3.5 2.5'/><path d='M15 10h3M15 13h3'/>",
]

LAWS = [
    ('30-Day Prompt Payment Under AS 21.36.495', 'This is the rule that puts a clock on insurers: 30 calendar days to pay a clean claim or send notice of what is missing, then 15 more once you supply it. We log every submission date, flag any claim that runs past the deadline, and follow up for the 15 percent annual interest you are owed. It applies only to state-regulated plans, so we check the plan type first.'),
    ('12-Month Alaska Medicaid Filing Limit', 'Alaska Medicaid gives you 12 months from the date of service to get a claim in, under ' + x('https://www.akleg.gov/basis/aac.asp#7.145.005', '7 AAC 145.005(c)') + '. There is an extension when a patient’s eligibility is established later. We file well inside the window and keep watch on every unpaid Medicaid claim. A correction or resubmission should never be the reason you miss the deadline and lose the payment.'),
    ('Out-of-Network Payment After the 80th Percentile Repeal', 'Alaska’s 80th percentile rule ended on January 1, 2024. Since then, each insurer has set its own basis for paying out-of-network claims, and the amounts are not the same from plan to plan. We read your contracts, check every out-of-network payment against the method the insurer says it uses, and dispute the ones that come short. Lower payments do not slip by unnoticed.'),
    ('Surprise Billing Under the Federal No Surprises Act', 'Alaska does not have a balance-billing law of its own. The ' + x('https://www.cms.gov/initiatives/no-surprise-billing/overview/policies-resources/provider-requirements-resources', 'federal No Surprises Act') + ' fills that gap for emergency care and certain out-of-network services. We help you stay within its limits on billing patients, prepare good-faith estimates for uninsured and self-pay patients and handle independent dispute resolution when an insurer’s out-of-network payment is too low to accept.'),
    ('Telehealth Coverage Under AS 21.42.422 and HB 265', 'Under AS 21.42.422, state-regulated insurers have to cover telehealth, and they cannot insist on an in-person visit first. ' + x('https://www.akleg.gov/basis/Bill/Detail/32?Root=HB%20265', 'HB 265') + ' carried the same idea over to Alaska Medicaid, which pays for telehealth in the same manner as in-person care under AS 47.07.069. We put the right modifier and place of service on each claim, payer by payer, so your virtual visits are paid without rework.'),
    ('Workers’ Compensation Medical Fee Schedule', 'Fees for treating injured workers are capped in Alaska under AS 23.30.097. The 2026 medical fee schedule took effect on April 1, 2026. We bill workers’ compensation claims at the current schedule rates and attach the reports carriers ask for. Every payment is then checked against the schedule, so you collect the full amount it allows.'),
]

MCD_H = 'How Alaska Medicaid Billing Works <span>Without Managed Care</span>'
MCD_P = 'Alaska Medicaid program is fee-for-service across the whole state. That means one payer, one portal and one set of rules with no list of managed care plans and separate contracts to juggle. Billing is simpler as a result but there is no room for a missed step. Here is how we take care of each one.'
MCD = [
    ('Enroll with Alaska Medicaid', 'Every provider enrolls with the state directly, through its fiscal agent and the Health Enterprise portal. You have no managed care contracts to negotiate and no plans to credential with. We put your application together, submit it and track it through to approval. After that, we keep your enrollment current so a lapsed record never holds up a claim.'),
    ('Verify DenaliCare or Denali KidCare Eligibility', 'Medicaid coverage can change from one month to the next. So before every visit, we confirm your patient has active DenaliCare or Denali KidCare coverage and check for any other insurance on file. You know who to bill before the patient walks in, and you do not get a denial weeks later because eligibility ended the week before.'),
    ('Bill Other Insurance First', 'In most cases, Alaska Medicaid pays last. If your patient has commercial coverage, Medicare or another third party that payer gets the bill first. There is no exception: the Indian Health Service is not billed ahead of Medicaid. We put every claim in the right order and attach the primary payer’s explanation of benefits, so Medicaid processes the balance and does not send it back.'),
    ('Submit Within 12 Months', 'You have 12 months from the date of service to file. Depending on your volume, we submit through the Health Enterprise portal, in batches, or by EDI. Behavioral health claims go to the same state system. We file early, which leaves plenty of time to correct anything Medicaid returns before the deadline.'),
    ('Fix Denials and Appeal on Time', 'A corrected claim has to reach Alaska Medicaid inside the same 12-month window, so slow rework costs you money. We look at each denial as it comes in, fix the claim and resubmit it. When Medicaid’s decision is wrong, we file a provider appeal. A claim that should be paid is not written off just because a deadline passed.'),
]

PAY_H = 'Where Revenue Slips <span>With Each Alaska Payer</span>'
PAY_P = 'Every Alaska payer costs you money in its own way. Here is the main risk we watch for with each one, and what we do about it.'
PAYERS = [
    ('Premera Blue Cross Blue Shield of Alaska', 'Premera is Alaska’s largest commercial insurer, and it is the only marketplace insurer that covers the whole state. With that much of your revenue coming through one payer, even small underpayments add up fast. We check every Premera payment against your contracted fee schedule. Out-of-network payments get reviewed under the method Premera adopted in 2024, and we dispute each shortfall we find.'),
    ('Moda in Anchorage, Mat-Su, Kenai, Fairbanks and Southeast', 'Moda sells marketplace plans in only five places: Anchorage, the Mat-Su Borough, the Kenai Peninsula, the Fairbanks North Star Borough and Southeast Alaska. If a patient sees a provider outside Moda’s network, you can end up with a denied or reduced claim. We check network status and plan details before the visit, so you know ahead of time what Moda will pay.'),
    ('Medicare through Noridian, With No Medicare Advantage', 'Alaska has no individual Medicare Advantage plans. Nearly all of your Medicare billing is Original Medicare, and Noridian processes it in Jurisdiction F. A claim that does not meet Noridian’s coverage rules is denied for medical necessity. We code to Noridian’s local coverage determinations, document why the service was needed, and file within Medicare’s one-year limit. More of your claims are paid the first time.'),
    ('Alaska Medicaid and Denali KidCare', 'In many practices, Alaska Medicaid covers a large share of patients and it pays through a single fee-for-service system. The main risks are eligibility that has lapsed, other insurance that was not billed first, and the 12-month filing limit. Billing experts at MedCare MSO efficiently handle each step.'),
    ('AlaskaCare, Union Trusts, and Self-Funded Plans', 'AlaskaCare (administered by Aetna), union trusts and many large employers run self-funded plans. Alaska’s prompt payment law does not reach these plans, and neither do other state insurance rules. An interest demand that works with an insured plan goes nowhere here. So we confirm the plan type first, then collect by following the plan’s own claim and appeal rules.'),
    ('Workers’ Comp, TRICARE and VA', 'Workers’ compensation claims are paid under the Alaska medical fee schedule, and they need the right reports attached. TRICARE and VA claims are common around the military bases in Anchorage and Fairbanks. Both depend on referrals and authorizations issued before care. We bill each program by its own rules and check every payment, so missing paperwork does not become unpaid work.'),
]

TRIBAL_H = 'Tribal Health and <span>Rural Alaska Billing</span>'
TRIBAL_P = 'Rural Alaska relies on three kinds of facilities and each is paid under its own rules. The ' + x('https://www.ruralhealthinfo.org/states/alaska/', 'Rural Health Information Hub') + ' counts 13 critical access hospitals and 31 rural FQHC sites in the state and the tribal health system reaches every region.'
TRIBAL_STATS = [('13', 'critical access hospitals'), ('31', 'rural FQHC sites')]
TRIBAL = [
    ('users', 'Tribal Health Billing and the IHS Encounter Rate', 'Alaska Medicaid pays tribal health organizations the IHS all-inclusive rate for each qualifying encounter instead of line by line. The rate is published every year, and the state pays one encounter per patient, per facility, per day for each encounter type: medical, dental and behavioral health. We bill encounters to those rules, keep payer order correct and reconcile each payment against the current year’s rate.'),
    ('hospital', 'Critical Access Hospital Billing in Alaska', 'Medicare pays critical access hospitals based on reasonable cost, settled through the annual cost report, so accurate claim data matters beyond each claim. We submit institutional claims (837I or UB-04) with the correct revenue codes, bill types and swing-bed days to give your business office the support of a full ' + a(M + 'services/hospital-billing-services/', 'hospital billing team') + '.'),
    ('clinic', 'FQHC and Community Health Center Billing', a(M + 'specialties/fqhc-billing-services/', 'FQHCs') + ' are paid per encounter, so one coding or documentation error can cost you the whole visit payment. Under Alaska law, Medicaid must treat telehealth visits the same as in-person visits when it calculates FQHC rates. We bill each qualifying encounter with the right codes and modifiers.'),
]
TRIBAL_ICONS = {
    'users': ICON.get('users') or stroke_icon("<circle cx='9' cy='8' r='3.5'/><path d='M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6'/><path d='M16 4.6a3.5 3.5 0 0 1 0 6.8'/><path d='M18 14.4c2.1.7 3.5 2.7 3.5 5.6'/>"),
    'hospital': stroke_icon("<path d='M4 21V7l8-4 8 4v14'/><path d='M12 8v6M9 11h6'/><path d='M9 21v-4h6v4'/>"),
    'clinic': stroke_icon("<path d='M3 11l9-7 9 7'/><path d='M5 10v10h14V10'/><path d='M12 12v5M9.5 14.5h5'/>"),
}

STEPS_H = 'How We Take Over Your Billing <span>in Six Steps</span>'
STEPS_P = 'Your practice stays yours to run. We lift the billing work off your staff, one step at a time.'
STEPS = [
    ('Free Billing Audit', 'It costs you nothing. We go through your recent claims, denials and aging A/R, then show you where money is leaking and how much of it you can still recover.'),
    ('Onboarding in 2 to 4 Weeks', 'We connect to your EHR and practice management system, set up payer enrollments and clearinghouse links and settle on a go-live date with you. Most practices are up and running within two to four weeks.'),
    ('Eligibility Verification', 'Before each visit, we check your patient’s coverage and benefits. If an authorization is needed before care, we flag it.'),
    ('Coding and Claim Submission', 'Certified coders review your documentation and complete charge entry. Once a claim has been scrubbed, it goes to the right payer: Alaska Medicaid, Noridian, Premera or Moda.'),
    ('Payment Posting and Denial Follow-Up', 'Every payment is posted and checked against your fee schedules. Denials and underpayments are worked until each one is resolved.'),
    ('Monthly Reporting', 'Every month you get a report covering collections, denials, first-pass acceptance, clean claim rate and days in A/R. Your account manager works Alaska business hours, so your questions get an answer the same day.'),
]

CITIES_H = 'Medical Billing Services Across <span>Alaska Cities and Regions</span>'
CITIES_H_PLAIN = 'Medical Billing Services Across Alaska Cities and Regions'
CITIES_P = 'Our Alaska medical billing services reach practices in every part of the state, and we adjust billing to the payers in your region.'
CITIES = ['Eagle River', 'Anchorage', 'Palmer', 'Wasilla', 'Fairbanks', 'Mat-Su Valley', 'Sitka', 'Juneau', 'Southeast Alaska',
          'Ketchikan', 'Soldotna', 'Kenai', 'Bethel', 'Homer', 'Kotzebue', 'Nome', 'Rural hub communities']
PIN = stroke_icon("<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>", '#0367A1')

EHR_P = 'We work inside the system you already use. There is no new software to buy and nothing new for your staff to learn.'

WHY_H = 'Why Alaska Practices <span>Choose MedCare MSO</span>'
WHY_P = 'When you choose a medical billing company in Alaska, two things matter most: who knows your payers and who picks up when you call. Here is what you get with us:'
WHY = ['Certified coders who know each payer’s rules', 'One US-based account manager who knows your account',
       'Live dashboards, so you can see collections, denials and A/R', 'HIPAA-compliant processes backed by SOC 2-aligned security controls',
       'Experience in more than 50 specialties', 'Onboarding in two to four weeks', 'Pricing that is typically 3 to 7 percent of collections']

FAQ = [
    ('What do your medical billing services in Alaska include?', 'Everything in the revenue cycle. That means eligibility verification, prior authorization, medical coding, charge entry, claim scrubbing and submission, payment posting, denial management, appeals and A/R follow-up. We also take care of credentialing, provider enrollment and telehealth billing for Alaska Medicaid, Medicare, Premera, Moda and any other payer you bill.'),
    ('How much does a medical billing company in Alaska charge?', 'Most billing companies take a percentage of what they collect for you. At MedCare MSO, that is typically 3 to 7% of collections. Where you land depends on your specialty, your claim volume and the services you need. Ask for a quote with your free billing audit and you will know the cost before you commit.'),
    ('Why choose outsourced medical billing services in Alaska over an in-house team?', 'Experienced billers are hard to hire and harder to keep and a single absence can stall your claims. With outsourcing, you get a full team of certified coders and billers, fewer claim denials and faster follow-up. It often costs less than in-house staff. You also get a report every month so you can see how your billing is performing.'),
    ('How long do insurers have to pay a claim in Alaska?', 'Thirty calendar days. Under AS 21.36.495, a state-regulated insurer must pay a clean claim in that time or explain why it will not. If the insurer asks for more information, payment is due within 15 calendar days of receiving it. Late payments earn 15 percent annual interest. Self-funded plans, Medicare and Medicaid follow their own rules.'),
    ('What is the timely filing limit for Alaska Medicaid?', 'Twelve months from the date of service. Corrected claims have to arrive inside that same window. There is an extension when a patient’s eligibility is established later. We submit claims early and keep an eye on every unpaid one, so a missed deadline does not cost you the payment.'),
    ('Which Alaska payers do you bill?', 'We bill Alaska Medicaid and Denali KidCare, Medicare through Noridian, Premera Blue Cross Blue Shield of Alaska, Moda, AlaskaCare and other self-funded plans, workers’ compensation, TRICARE, and the VA. We also review out-of-network reimbursement from commercial insurers. When a payment falls below what your plan terms allow, we catch it and dispute it.'),
    ('How long does it take to get started?', 'Most practices are live within two to four weeks. It starts with a free billing audit. From there, we connect to your EHR and practice management system, set up payer and clearinghouse links and agree on a go-live date with you. We plan the handover with your team, so claims keep moving while the switch happens.'),
    ('Do we have to change our EHR to work with you?', 'No. Our team works inside the system you already use, whether that is AdvancedMD, athenahealth, eClinicalWorks, NextGen, Tebra, Epic, Cerner, or PointClickCare. Your software stays, your workflows stay and you keep full visibility into your accounts. Live dashboards let you check performance whenever you like.'),
]


# ---------------------------------------------------------------- new sections
def icon_box(svg, bgc='var(--DeepSkyBlue)', size=48):
    return div([], f'flex: 0 0 {size}px; width: {size}px; height: {size}px; border-radius: 12px; background: {bgc}; position: relative; '
                   f'&::before {{ content: ""; position: absolute; inset: 0; background: {svg} center / {size // 2}px {size // 2}px no-repeat; }}')


def services_section():
    cards = []
    for k, ((title, body), icon) in enumerate(zip(SERVICES, SRV_ICONS), 1):
        cards.append(div([
            div([icon_box(stroke_icon(icon)), p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between;'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'),
            p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 165%; & a { color: var(--DeepSkyBlue); text-decoration: underline; }',
              gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], 'position: relative; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px 28px; border-radius: 16px; '
           'background: var(--PureWhite); border: 1px solid var(--Lightgray); border-bottom: 3px solid var(--HealthGreen); '
           'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile='grid-template-columns: minmax(0, 1fr); gap: 16px;')
    return section([h2(SRV_H), intro(SRV_P, 'width: 80%; text-align: center;'), grid], 'background-color: var(--BackGround);')


def medicaid_section():
    head = div([h2(MCD_H, 'text-align: start; color: var(--PureWhite);', span='var(--SkyBlue)', tablet='text-align: center;'),
                intro(MCD_P, 'width: 100%; text-align: start; color: rgba(255, 255, 255, 0.85);',
                      tablet='text-align: center; color: rgba(255, 255, 255, 0.85);', mobile='color: rgba(255, 255, 255, 0.85);')],
               'width: 100%; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 8%; align-items: center;',
               tablet='grid-template-columns: minmax(0, 1fr); row-gap: 14px;')
    steps = []
    for k, (title, body) in enumerate(MCD, 1):
        steps.append(div([
            div([p(f'{k:02d}', 'flex: 0 0 44px; width: 44px; height: 44px; border-radius: 50%; border: 2px solid var(--SkyBlue); '
                               'color: var(--PureWhite); font-size: 14px; font-weight: 600; line-height: 40px; text-align: center; box-sizing: border-box;'),
                 div([], 'flex: 1 1 auto; height: 1px; background: rgba(255, 255, 255, 0.3);')],
                'display: flex; flex-direction: row; align-items: center; gap: 12px;'),
            p(f'Step {k}', f'{LABEL} color: var(--HealthGreen);'),
            h(title, 'h3', 'color: var(--PureWhite); font-size: 1.2rem; font-weight: 500; line-height: 1.35;'),
            p(body, 'color: rgba(255, 255, 255, 0.8); font-size: 14.5px; line-height: 1.65;'),
        ], 'display: flex; flex-direction: column; gap: 10px; padding: 6px 4px;'))
    grid = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 40px; row-gap: 44px; margin-top: 10px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 28px;', mobile='grid-template-columns: minmax(0, 1fr); row-gap: 30px;')
    return section([head, grid], 'background-color: var(--DeepSkyBlue); gap: 40px;')


def tribal_section():
    stats = div([div([p(n, 'color: var(--DeepSkyBlue); font-size: 2.2rem; font-weight: 600; line-height: 1;'),
                      p(lbl, 'color: var(--DarkGray); font-size: 13px; line-height: 1.4;')],
                     'flex: 1 1 0; display: flex; flex-direction: column; gap: 6px; padding: 18px 20px; border-radius: 14px; '
                     'background: var(--PureWhite); border-left: 4px solid var(--HealthGreen);') for n, lbl in TRIBAL_STATS],
                'width: 100%; display: flex; flex-direction: row; gap: 14px;')
    left = div([h2(TRIBAL_H, 'text-align: start;', tablet='text-align: center;'),
                intro(TRIBAL_P, 'width: 100%; text-align: start; & a { color: var(--DeepSkyBlue); text-decoration: underline; }',
                      tablet='text-align: center;'), stats],
               'width: 38%; display: flex; flex-direction: column; gap: 22px; position: sticky; top: 120px;',
               tablet='width: 100%; position: static;')
    cards = [div([icon_box(TRIBAL_ICONS[icon]),
                  div([h(title, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;'),
                       p(body, 'color: var(--DarkGray); line-height: 165%; & a { color: var(--DeepSkyBlue); text-decoration: underline; }',
                         gclasses=(TEXT,), mobile='font-size: 15px;')], 'display: flex; flex-direction: column; gap: 8px; flex: 1 1 auto;')],
                 'display: flex; flex-direction: row; align-items: flex-start; gap: 18px; padding: 24px; border-radius: 16px; '
                 'background: var(--PureWhite); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER,
                 mobile='flex-direction: column; padding: 20px;') for icon, title, body in TRIBAL]
    right = div(cards, 'width: 56%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')
    row = div([left, right], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between; gap: 6%;',
              tablet='flex-direction: column; gap: 30px;')
    return section([row], 'background-color: var(--LightGreenBackground);')


def numbered_cards_section(head, intro_text, items, bg):
    """Numbered white cards (green number badge on the top edge), 3 per row."""
    cards = []
    for k, (title, body) in enumerate(items, 1):
        cards.append(div([
            p(str(k), 'position: absolute; top: -22px; left: 24px; width: 44px; height: 44px; border-radius: 50%; '
                      'background: var(--HealthGreen); color: var(--PureWhite); font-size: 18px; font-weight: 600; line-height: 44px; '
                      'text-align: center; box-shadow: 0 0 0 5px var(--PureWhite);'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35; margin-top: 12px;'),
            p(body, 'color: var(--DarkGray); line-height: 165%;', gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], 'position: relative; display: flex; flex-direction: column; gap: 8px; padding: 30px 24px 26px; border-radius: 16px; '
           'background: var(--PureWhite); border: 1px solid var(--Lightgray); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); column-gap: 24px; row-gap: 46px; margin-top: 22px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile='grid-template-columns: minmax(0, 1fr); row-gap: 40px;')
    return section([h2(head), intro(intro_text), grid], f'background-color: {bg};')


def cities_section(ca_sec):
    """California/Kentucky photo-card city grid (245b176). Images are placeholders until Alaska photos are uploaded."""
    sec = ca_sec
    set_text(find(sec, '226f454'), CITIES_H_PLAIN)
    set_text(find(sec, '52b0c66'), CITIES_P)
    grid = find(sec, '1293631')
    tpl = grid['elements'][0]
    cards = []
    for k, city in enumerate(CITIES):
        card = copy.deepcopy(tpl)
        img, label = card['elements']
        label['settings']['paragraph']['value'] = city
        src = img['settings']['image']['value']['src']['value']
        src['id']['value'] = CITY_IMG[k]
        src['alt'] = {'$$type': 'string', 'value': city}
        add_css(card, 'flex: 0 0 auto; width: calc(20% - 16px); justify-content: flex-start; ' + HOVER)
        add_css(label, 'text-align: center;')
        img['styles'] = {}
        img_sid = f"e-{img['id']}-{nid()}"
        img['styles'][img_sid] = {'id': img_sid, 'label': 'local', 'type': 'class', 'variants': [{'meta': {'breakpoint': 'desktop', 'state': None}, 'props': {},
                                  'custom_css': raw('width: 100%; height: auto; aspect-ratio: 1 / 1; object-fit: cover;')}]}
        img['settings']['classes'] = {'$$type': 'classes', 'value': [img_sid]}
        add_css_bp(card, 'tablet', 'width: calc(25% - 15px);')
        add_css_bp(card, 'mobile', 'width: calc(50% - 8px);')
        cards.append(card)
    grid['elements'] = cards
    # 17 cards: flex-wrap so the last row is centred
    add_css(grid, 'display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; width: 100%;')
    add_css_bp(grid, 'mobile', 'gap: 16px;')
    return sec


def why_section(ks_sec):
    """Kansas "Why Kansas Practices Choose MedCare MSO" (e18fdb1): copy + check list left, photo right, grey band."""
    sec = ks_sec
    set_text(find(sec, '18265c0'), 'Why Alaska Practices Choose MedCare MSO')
    set_text(find(sec, '2bb7ff9'), WHY_P)
    lst = find(sec, 'b844adb')['settings']
    old = lst['icon_list']
    lst['icon_list'] = [{'text': w, '_id': old[k]['_id'] if k < len(old) else nid()} for k, w in enumerate(WHY)]
    return sec


def takeover_section(ks_sec):
    """Kansas "How KanCare Medical Billing Works" (1958f95): numbered timeline left, hub diagram image right."""
    sec = ks_sec
    set_text(find(sec, '467c4af'), 'How We Take Over Your Billing in Six Steps')
    sec['elements'].insert(1, intro(STEPS_P, 'width: 75%; align-self: center; text-align: center;'))
    tl = find(sec, 'a0bd37b')
    items = tl['elements'] + [copy.deepcopy(tl['elements'][-1])]
    for k, (wrap, (title, body)) in enumerate(zip(items, STEPS), 1):
        box_ = wrap['elements'][0]['settings']
        box_['title_text'] = title
        box_['description_text'] = body
        if k == 6:
            box_['selected_icon']['value'] = {'url': STEP6_ICON[1], 'id': STEP6_ICON[0]}
    tl['elements'] = items
    find(sec, 'd0279f1')['settings']['image']['value']['src']['value']['id']['value'] = HUB_IMG
    find(sec, 'd0279f1')['settings']['image']['value']['src']['value']['alt'] = {'$$type': 'string', 'value': 'Six steps MedCare MSO uses to take over billing for Alaska practices'}
    return sec


# ---------------------------------------------------------------- build
def build(ca, tx, ks):
    random.seed(4121)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    KS = {e['id']: copy.deepcopy(e) for e in ks}

    # hero: same split layout as the other state pages (California d8ac86e: copy left, audit form right in a white box)
    hero = json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {AK_HERO}}}')
    assert str(AK_HERO) in hero, 'hero image not swapped'
    CA['d8ac86e'] = json.loads(hero.replace('Medical Billing California', 'Medical Billing Alaska'))
    add_css(find(CA['d8ac86e'], '8202ebb'), 'background-color: var(--PureWhite);')
    hp = find(CA['d8ac86e'], '5813535')     # hero copy stays white on every device (global-text sets a dark mobile colour)
    for bp in ('desktop', 'tablet', 'mobile_extra', 'mobile'):
        add_css_bp(hp, bp, 'color: var(--PureWhite) !important;')
    for sec in list(CA.values()) + list(TX.values()):
        for i, t in TEXTS.items():
            try:
                set_text(find(sec, i), t)
            except IndexError:
                pass

    # KPIs: heading + intro + 4 numbers
    kpi = CA['ad92569']
    kpi['elements'] = [e for e in kpi['elements'] if e['id'] != '476839a']
    kgrid = find(kpi, '4d3a2e3')
    kgrid['elements'].append(copy.deepcopy(kgrid['elements'][-1]))
    for item, (num, label) in zip(kgrid['elements'], KPIS):
        item['elements'][0]['settings']['paragraph']['value'] = num
        item['elements'][1]['settings']['paragraph']['value'] = label
    next(iter(kgrid['styles'].values()))['variants'][0]['props']['grid-template-columns']['value']['size'] = 4
    add_css(kgrid, 'width: 85%;')
    add_css_bp(kgrid, 'mobile_extra', 'grid-template-columns: repeat(2, 1fr); grid-template-rows: auto; row-gap: 24px;')
    kpi['elements'].insert(1, intro(KPI_P, 'width: 70%; text-align: center;'))
    add_css(kpi, 'background-color: var(--BackGround);')     # same as the services section below it

    # laws: Texas compliance cards 4 -> 6 (white cards on white? no: section grey-blue cards stay #E8EFF4) + its CTA box
    laws = TX['1d90565']
    lgrid = find(laws, '80b07a8')
    cards = lgrid['elements'] + [copy.deepcopy(lgrid['elements'][0]), copy.deepcopy(lgrid['elements'][1])]
    for card, (title, body) in zip(cards, LAWS):
        hd, pp = card['elements']
        hd['settings']['title']['value'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(card, HOVER + ' & a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    lgrid['elements'] = cards
    add_css(lgrid, 'grid-template-rows: auto;')
    add_css_bp(lgrid, 'mobile_extra', 'grid-template-columns: minmax(0, 1fr); grid-template-rows: auto;')
    add_css(find(laws, '92ae833'), '& a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    add_css_bp(find(laws, '49834db'), 'mobile', 'width: 100%; background-image: none;')
    add_css(laws, 'background-color: var(--PureWhite);')

    pay = numbered_cards_section(PAY_H, PAY_P, PAYERS, 'var(--AzureMist)')

    # EHR: light-blue band (the photo city section above is blue), with the doc's intro line
    ehr = TX['57e694b']
    ehr['elements'].insert(1, intro(EHR_P, 'width: 75%; align-self: center; text-align: center; margin-top: -36px;',
                                    tablet='width: 100%; margin-top: -24px;', mobile='margin-top: -20px;'))
    add_css(ehr, 'background-color: var(--AzureMist);')   # light blue so the white logo boxes stay visible

    # testimonials + FAQ white
    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    acc = find(CA['d303d44'], '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    items = []
    for k, (cont, (q, ans)) in enumerate(zip(conts, FAQ)):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        items.append({'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()})
    acc['settings']['items'] = items
    acc['elements'] = conts
    add_css(CA['d303d44'], 'background-color: var(--PureWhite);')

    # bottom CTA (Texas) + external-link script
    bottom = TX['b7c86b8']
    bottom['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                               'settings': {'html': LINK_JS.replace('ma-links', 'ak-links'), '_css_classes': 'ak-links'}})

    page = [CA['d8ac86e'], kpi, services_section(), laws, medicaid_section(), pay, tribal_section(), takeover_section(KS['1958f95']),
            cities_section(CA['245b176']), ehr, why_section(KS['e18fdb1']), CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'CalAIM', 'Kaiser', 'New York', 'Massachusetts']
    ids = []
    for e in out:
        walk(e, lambda x_: ids.append(x_['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    return [w for w in words if w in t], len(ids)


if __name__ == '__main__':
    ca = json.load(open(f'/tmp/claude-0/src_{CA_ID}.json'))
    tx = json.load(open(f'/tmp/claude-0/src_{TX_ID}.json'))
    kcache = f'/tmp/claude-0/src_{KS_ID}.json'
    if os.path.exists(kcache) and '--fresh' not in sys.argv:
        ks = json.load(open(kcache))
    else:
        import mcp
        ks = json.loads(mcp.rest('GET', f'wp/v2/states/{KS_ID}?context=edit&_fields=meta')['meta']['_elementor_data'])
        json.dump(ks, open(kcache, 'w'))
    out = build(ca, tx, ks)
    bad, n = check(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ak_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
