"""Build the Rhode Island state page from the content doc "Medical Billing Services in Rhode Island".

Layouts follow the doc's screenshots; the copy is the doc's own text.
  hero (copy + audit form)                                  <- California d8ac86e   (image5)
  billing calendar: 7 deadline rows with "our action"       new                     (image7)
  open-claims CTA bar                                       new                     (image8)
  prior authorization pilot: order / commercial / Medicaid table   new              (image11)
  18-month window both ways: two compare cards              new                     (image13)
  takebacks CTA (banner card)                               Maine banner card       (image2)
  payer mix: 3 icon rows + doctor image                     new                     (image14)
  billing and coding services: 9 numbered cards + quote bar new                     (image3)
  primary care / behavioral health / CHC cards              new                     (image4)
  areas we serve: town chips + border note                  new                     (image12)
  why choose: check list + illustration + button            new                     (image10)
  how it works: 3 steps                                     new                     (image6)
  testimonials, FAQ (6), bottom CTA                         <- California 5f5a6aed, d303d44; Texas b7c86b8 (image1)
Writes ../build/ri_data.json; deploy with deploy_ri.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'south-dakota'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, bullets, h2, image, x  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_sd as sd  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-rhode-island'
M = 'https://medcaremso.com/'
CONTACT = M + 'contact/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
RI_HERO = 376853          # placeholder until a Rhode Island banner is uploaded
RI_THUMB = None
DOCTOR_IMG = 412474       # nh-payers-female-doctor.webp
WHY_IMG = 387073          # billing team illustration

TITLE = 'Medical Billing Services in Rhode Island'
DESC = ("MedCare MSO's Rhode Island medical billing services track the prior auth pilot, the 90-day prompt-pay line and 18-month audit limits. "
        "Book a billing review.")
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')
h3, small, white, check_dot = nh.h3, nh.small, nh.white, nh.check_dot

TEXTS = {
    '9e08573': 'Medical Billing Services in Rhode Island That Keep Claims on Schedule',
    '5813535': 'MedCare MSO’s medical billing services in Rhode Island track the deadlines that affect your payments. Under a pilot scheduled to end October 1, 2028, certain services ordered by an in-network primary care provider can go ahead without prior authorization. A commercial claim first submitted more than 90 days after the visit generally loses Rhode Island’s prompt-payment protection. Once the insurer pays, both sides generally have 18 months to act. The insurer can ask for money back, and your practice can request the difference if it was underpaid. Work with a medical billing company in Rhode Island that tracks these dates and follows up before the applicable window closes.',
    '8c643c4': 'Frequently Asked Questions',
    '497cf92': 'Let a Medical Billing Company in Rhode Island Track Every Deadline for You',
    '58b14ce': 'Day 90, day 365 and month 18 don\'t wait for a billing team to catch up. Book a review, and we\'ll show you which of your Rhode Island claims are closest to a deadline, which takebacks you can still dispute and what our medical billing services in Rhode Island would fix first. Your team keeps its systems and its focus on patients.',
    '249933c': 'Schedule a Consultation',
}

CAL_EYEBROW = 'Rhode Island Billing Deadlines'
CAL_H = 'Rhode Island’s Billing Calendar, <span>From Credentialing to Claim Audits</span>'
CAL_P = 'Your payer’s filing deadline is one of several dates that can affect payment. Rhode Island sets timelines for credentialing, payment and post-payment audits, while Rhode Island Medicaid has its own filing rules. A missed deadline can leave a visit unpaid or limit a practice\'s ability to challenge a payment. If an insurer pays a qualifying claim late, you may be owed interest at 12% per year. We track the dates that apply to each claim and follow up when payment or interest is due.'
KINDS = {'before': ('Before the visit', 'var(--PureWhite)', 'var(--HealthGreen)', '#3F6E16', '2px solid var(--HealthGreen)'),
         'filing': ('Filing', 'var(--DeepSkyBlue)', 'var(--PureWhite)', 'var(--PureWhite)', '2px solid var(--DeepSkyBlue)'),
         'payment': ('Payment', 'var(--PureWhite)', 'var(--DeepSkyBlue)', NAVY, '2px solid var(--DeepSkyBlue)'),
         'after': ('After payment', NAVY, 'var(--HealthGreen)', 'var(--PureWhite)', f'2px solid {NAVY}')}
CAL = [   # (big, unit, kind, phase, rule, action)
    ('45', 'calendar days', 'before', 'Credentialing', 'Plans have 45 days from receipt of a complete application to decide. Billing privileges start the next business day after approval.', 'Our team tracks the decision and confirms the billing start date.'),
    ('At the order', '', 'before', 'Prior authorization', 'Qualifying in-network PCP orders skip prior authorization under the pilot scheduled to end October 1, 2028. Prescription drugs can still require approval.', 'We check the ordering provider and service for eligibility.'),
    ('90', 'days from service', 'filing', 'Prompt-pay protection', 'Initial claims filed after day 90 generally lose ' + x('https://webserver.rilegislature.gov/Statutes/TITLE27/27-18/27-18-61.htm', 'prompt-pay protection') + '.', 'Our medical billing experts in Rhode Island prioritize claims nearing that cutoff.'),
    ('180', 'days', 'filing', 'BCBSRI commercial filing', 'The standard window starts at service, inpatient discharge or primary payer processing, as applicable. Contracts may differ.', 'We queue claims by the applicable deadline.'),
    ('365', 'days from service', 'filing', 'RI Medicaid filing', 'For fee-for-service claims with no other coverage, Gainwell must generally receive the claim within 365 days.', 'Our team prioritizes claims closest to the deadline.'),
    ('30 or 40', 'days from receipt', 'payment', 'Payment and claim notices', 'Complete claims are due for payment in 30 days electronically or 40 on paper. Denial or pending notices are due in 30 days.', 'We flag delays and pursue the 12% annual interest when owed.'),
    ('12 or 18', 'months from initial payment', 'after', 'Recoupments and underpayments', 'Most takebacks and underpayment requests have an 18-month window. Qualifying behavioral health takebacks have a 12-month limit.', 'We audit takebacks and follow up on short payments before the deadline.'),
]

OPEN_H = 'Which Open Claims Hit a Rhode Island Deadline First?'
OPEN_P = 'Book a review and we’ll sort your open claims by the clock that runs out first: day 90, day 365 or month 18.'
OPEN_BTN = 'See how we start with a new Rhode Island practice →'

PA_EYEBROW = 'Primary care pilot · Oct 2025 to Oct 2028'
PA_H = 'Does This Order Need Prior Authorization <span>in Rhode Island?</span>'
PA_P = 'Under Rhode Island’s ' + x('https://webserver.rilegislature.gov/Statutes/TITLE27/27-18.9/27-18.9-16.htm', 'prior authorization pilot') + ', qualifying services ordered by an in-network primary care provider during routine primary care can skip prior authorization. The pilot began October 1, 2025, and is scheduled to end October 1, 2028. Specialist orders and prescription drugs still follow the plan’s usual authorization rules. Before skipping an authorization request, we check the plan, ordering provider and service code. If a plan denies a claim for missing authorization when pilot applies, we appeal the denial.'
NO, YES = 'No approval needed', 'Approval needed'
PA_ROWS = [   # (order, commercial, (medicaid pill, medicaid note))
    ('Your in-network PCP orders it as routine primary care, and your practice bills it', NO,
     (NO, '<strong>if</strong> the PCP is credentialed with the patient’s health plan and the patient is on that PCP’s panel')),
    ('Your PCP orders it, and another provider, such as an imaging center, bills it', NO,
     (YES, '<strong>unless</strong> the code is on ' + x('https://eohhs.ri.gov/sites/g/files/xkgbur226/files/2025-11/10.29.25_PA%20Pilot%20Guidance.pdf', 'EOHHS\'s 37-code list') + ', which includes colonoscopy, EGD, CT and MRI codes and sleep studies')),
    ('A referred specialist orders it', YES, (YES, '')),
    ('It’s a prescription drug, whoever orders it', YES, (YES, '')),
]
PA_END = 'Rhode Island Medicaid has additional limits. Its existing authorization rules still apply to fee-for-service DME and requests to override quantity limits. Medicaid also excludes providers subject to fraud, waste or abuse actions or certain managed care recoupments.'
PA_LINK = a(CONTACT, 'Ask which of the last quarter’s denials the pilot covers →')

WIN_H = 'Rhode Island’s 18-Month Window <span>Runs Both Ways</span>'
WIN_P = 'Under ' + x('https://webserver.rilegislature.gov/Statutes/TITLE27/27-18/27-18-65.htm', 'R.I. Gen. Laws § 27-18-65') + ', Rhode Island gives insurers 18 months from the first payment to finish a takeback review. Your practice generally has the window to request additional payment on an underpaid claim. MedCare MSO tracks both deadlines and checks whether a shorter limit applies to a takeback.'
WIN = [('What a Plan Can Take Back', 'Insurers generally have 18 months to finish a review that leads to a takeback or a deduction from future payments. The limit is 12 months for qualifying mental health and substance use disorder claims from participating, Rhode Island-licensed providers. We check the payment date and provider type and dispute late takebacks in writing.',
        "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/><path d='M9 12h6'/>"),
       ('What Your Practice Can Still Claim', 'Your practice generally has 18 months from the first payment to request the difference on an underpaid claim. Properly filed appeals and claims subject to continual submission can qualify for exceptions. We compare payments with your contracted rates and request adjustments before the deadline.',
        "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/><path d='M12 3v3M12 18v3'/>")]

TAKE_H = 'Has a plan taken back an old payment or underpaid a recent one?'
TAKE_P = 'We check each takeback’s payment date, your provider type and the plan’s stated reason, and list the underpayments you can still claim before month 18.'

PAY_H = 'Rhode Island Payer Mix: One Dominant Carrier <span>and Three Medicaid Plans</span>'
PAY_P = 'Blue Cross and Blue Shield of Rhode Island leads the group insurance market, while most Rhode Island Medicaid members receive care through managed care. MedCare MSO verifies the patient’s plan before the visit and tracks each payer’s filing and appeal deadlines.'
PAYERS = [
    ('Commercial Plans in Rhode Island', ['According to ' + x('https://ohic.ri.gov/sites/g/files/xkgbur736/files/2025-12/RI%202025%20Market%20Summary%20December%202025.pdf', 'OHIC\'s 2025 market summary') + ', Blue Cross & Blue Shield of Rhode Island (BCBSRI) covered 90% of small-group members and 74% of fully insured large-group members in the first quarter of 2025. Neighborhood Health Plan of Rhode Island led the individual market with 67% of members. BCBSRI generally gives participating providers 180 days to file a commercial claim and 60 days from the original remittance advice date to appeal a filing-limit denial. We track both deadlines and check your contract for different terms. We also bill UnitedHealthcare, Harvard Pilgrim, Tufts Health Plan (both part of Point32Health), Aetna and Cigna.'],
     "<rect x='3' y='7' width='18' height='13' rx='2'/><path d='M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2'/>"),
    ('Rhode Island Medicaid Health Plans', ['Rhode Island ' + x('https://eohhs.ri.gov/providers-partners/medicaid-managed-care', 'contracts with three health plans') + ': Neighborhood Health Plan of Rhode Island, UnitedHealthcare Community Plan and Tufts Health RITogether. We bill each managed care plan under its own filing rules. Fee-for-service claims go to Gainwell Technologies and are due ' + x('https://eohhs.ri.gov/providers-partners/billing-and-claims/claims-processing', 'within 365 days') + ' of service when the patient has no other insurance. For qualifying claims older than a year that involve another insurer, we file within 90 days of the date on that insurer’s valid explanation of benefits (EOB).',
                                            'Starting January 1, 2027, some Medicaid expansion adults are scheduled to renew coverage every six months. The ' + x('https://staycovered.ri.gov/updates-news/medicaid-updates/community-engagement-requirements', 'separate work requirement') + ' uses 80 hours of qualifying activity or $580 in monthly earnings for adults subject to it. Federal rules let states hold off on coverage losses through June 30, 2027, and we track Rhode Island\'s decision.'],
     "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/><path d='M10 20v-5h4v5'/>"),
    ('Medicare and Workers’ Compensation', ['We send Original Medicare Part A and Part B claims to ' + x('https://www.cms.gov/Medicare/Medicare-Contracting/Medicare-Administrative-Contractors/Who-are-the-MACs-A-B-MAC-Jurisdiction-K-JK', 'Wellpoint Federal') + ', the operating name of National Government Services, Rhode Island’s Jurisdiction K contractor. Original Medicare durable medical equipment claims go to Noridian under Jurisdiction A. For workers’ compensation, we check the applicable notice and affidavit requirements before submitting the bill.'],
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>"),
]

SVC_H = 'Medical Billing and Coding Services <span>for Rhode Island Practices</span>'
SVC_P = 'Our medical billing services in Rhode Island follow a claim through three stages. Before the visit, our team checks coverage and approvals. Before filing, we check codes and deadlines. After payment, we follow up on denials, underpayments and insurer takebacks.'
SVC = [
    ('Credentialing That Plans for the Approval Date', 'Rhode Island gives plans ' + x('https://webserver.rilegislature.gov/Statutes/TITLE27/27-18/27-18-83.htm', 'subject to its law') + ' 45 calendar days to decide after receiving a complete application. Plans must send status updates at least every 15 calendar days while materials are missing and notify the applicant within five business days of deeming the application complete. Our team submits the ' + a(M + 'services/medical-credentialing-services/', 'credentialing application') + ', follows up on missing items and confirms when billing privileges begin, generally the next business day after approval.',
     "<circle cx='12' cy='9' r='4'/><path d='M8 13l-2 8 6-3 6 3-2-8'/>"),
    ('Eligibility Checks Built for Six-Month Renewals', 'Some Rhode Island Medicaid expansion adults are scheduled to renew coverage every six months beginning January 1, 2027. Before each visit, we ' + a(M + 'guide/eligibility-verification-guide-for-fewer-front-desk-surprises/', 'verify active coverage') + ' and benefits for the planned date of service. If coverage has lapsed or the patient’s plan has changed, your front desk gets an alert before the appointment.',
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"),
    ('Prior Authorization Sorted by Ordering Provider', 'The provider, service code and patient’s plan help determine whether Rhode Island’s pilot applies to this ' + a(M + 'ai-eco-system/ai-authorization-verification/', 'authorization request') + '. Our team confirms which primary care orders qualify for the exemption and requests approval before the visit when the plan still requires it. If a plan denies a claim for missing authorization and the pilot covers the order, we appeal.',
     "<path d='M7 3h8l4 4v14H7z'/><path d='M10 12l2 2 4-4'/>"),
    ('Coding and Charge Capture', 'Certified coders ' + a(M + 'ai-eco-system/ai-medical-coding/', 'match CPT, HCPCS and ICD-10-CM codes') + ' and modifiers to your documentation and the payer’s rules. Our team also matches completed visits to entered charges to catch missing services before submission. If a claim is rejected, we correct it and resubmit while the filing window is still open.',
     "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M13.5 5l-3 14'/>"),
    ('Claims Filed Before the 90-Day Prompt-Pay Cutoff', 'We check commercial claims before submission and prioritize those nearing 90 days from the date of service. Filing after that point puts an initial claim outside Rhode Island’s prompt-pay protections. For qualifying complete claims, payment is due within 30 calendar days for electronic claims or 40 for paper claims. Late payments can accrue 12% annual interest.',
     "<circle cx='12' cy='13' r='8'/><path d='M12 9v4l2.5 2'/><path d='M9 2h6'/>"),
    ('Workers’ Compensation Notices and Affidavits', 'Rhode Island requires a compensable ' + x('https://webserver.rilegislature.gov/Statutes/TITLE28/28-33/28-33-8.htm', 'injury notice') + ' within three days of the initial post-injury visit. When the employee chooses the provider, the provider must notify the employer or insurer in writing within 15 days of starting treatment. We help prepare those notices and track the itemized bills and affidavit due 10 weeks from the injury date and every 10 weeks after that until maximum medical improvement. We also track the final bill, due within three months after treatment ends.',
     "<path d='M14 4l6 6-9 9H5v-6z'/><path d='M12 6l6 6'/>"),
    ('Payment Posting with Primary Care Rate Checks', 'When a remittance arrives, our team ' + a(M + 'ai-eco-system/ai-payment-posting/', 'posts the payment') + ' and compares the allowed amount with the rate that applies to the service. Rhode Island set its Medicaid primary care minimum fee schedule at 100% of Medicare under the FY2026 budget. For managed care claims, we check the applicable fee schedule minimum and effective date before flagging a short payment.',
     "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/>"),
    ('Denial Management and Appeals', 'The reason for a denial determines whether we ' + a(M + 'services/denial-management-services/', 'correct the claim or appeal') + '. Plans subject to Rhode Island’s prompt-pay law have 30 calendar days after receipt to explain why they denied or pended a claim and identify any information they still need. When a claim needs to be resubmitted, we track 90 days from receipt of that notice to help preserve prompt-pay protection.',
     "<path d='M7 3h8l4 4v14H7z'/><path d='M10 13l4 4M14 13l-4 4'/>"),
    ('A/R and Recoupment Follow-Up by Payer Deadline', 'Our accounts receivable (A/R) team prioritizes claims by their next deadline. We follow up on overdue commercial claims and request interest when owed, move Medicaid fee-for-service claims nearing the 365-day filing limit to the front of the queue and check takebacks against the applicable 18- or 12-month limit. Balances older than 120 days go to our ' + a(M + 'ar-recovery-services/', 'A/R recovery team') + ' for review.',
     "<path d='M3 17l6-6 4 4 8-8'/><path d='M15 7h6v6'/>"),
]
QUOTE_H = 'Need billing built around Rhode Island’s deadlines?'
QUOTE_P = 'Tell us your specialty, payer mix and claim volume, and we’ll scope the work.'

SPEC_H = 'Billing for Rhode Island Primary Care, <span>Behavioral Health and Community Health Centers</span>'
SPEC_P = 'A family practice in Providence may need to check whether an order qualifies for the prior authorization pilot. A counseling group in Warwick may need to dispute a late takeback. A community health center in Cranston may need to confirm which Medicaid plan to bill. MedCare MSO’s Rhode Island medical billing services are built around those checks in your specialty’s billing workflow.'
SPEC = [
    ('Primary Care', 'Before requesting prior authorization, our team checks who ordered the service and whether the order qualifies for Rhode Island’s pilot. We appeal denials when the plan required authorization for an exempt order. At payment posting, we compare eligible Medicaid primary care payments with the applicable minimum rate and flag shortfalls.',
     "<path d='M6 3v6a6 6 0 0 0 12 0V3'/><path d='M12 15v2a4 4 0 0 0 8 0v-2'/><circle cx='20' cy='13' r='2'/>"),
    ('Behavioral Health', 'Rhode Island’s 12-month takeback limit applies to qualifying mental health and substance use disorder claims from state-licensed providers who participate with the plan. When a payer takes back a payment, we check the service, provider’s license, network status and original payment date. If the takeback falls outside the applicable window, we dispute it.',
     "<circle cx='12' cy='9' r='5'/><path d='M9 14v7h6v-7'/>"),
    ('Community Health Centers and FQHCs', 'Some Medicaid patients are assigned to an Accountable Entity, which tracks the cost and quality of their care. Our experts confirm which Medicaid plan covers the patient and bill that plan under its own rules. For fee-for-service claims with no other insurance, we track the standard 365-day filing deadline and check the applicable federally qualified health center (FQHC) billing requirements.',
     "<path d='M4 21V7l8-4 8 4v14'/><path d='M12 8v6M9 11h6'/><path d='M4 21h16'/>"),
]

AREA_EYEBROW = 'Statewide coverage'
AREA_H = 'Rhode Island Areas <span>We Serve</span>'
AREA_P = 'From Woonsocket to Westerly, MedCare MSO provides medical billing services across all Rhode Island cities and towns. Our billing team works in your existing EHR and practice management system to submit claims, resolve denials and follow up on unpaid balances.'
TOWNS = ['Providence', 'Cranston', 'Pawtucket', 'Woonsocket', 'Johnston', 'Lincoln', 'Cumberland', 'Smithfield', 'Central Falls', 'Burrillville',
         'Glocester', 'Scituate', 'Foster', 'Warwick', 'Coventry', 'Greenwich', 'Kingstown', 'Westerly', 'Narragansett', 'Charlestown', 'Exeter',
         'Hopkinton', 'Richmond', 'New Shoreham', 'Newport', 'Portsmouth', 'Tiverton', 'Jamestown', 'Little Compton', 'Bristol', 'Warren', 'Barrington']
AREA_NOTE = 'Near the Massachusetts or Connecticut line? Some of your patients may carry coverage from those states, such as MassHealth, and we bill those plans under their own rules. See ' + a(M + 'states/medical-billing-massachusetts/', 'Medical billing in Massachusetts →')

WHY_H = 'Why Choose MedCare MSO for Medical Billing <span>Services in Rhode Island</span>'
WHY_P = 'A billing partner earns its fee when you can see what it saved. Your monthly billing report shows which claims went out on time, where payments are short and what our team is doing to resolve open issues. It tracks the Rhode Island deadlines that matter to your practice.'
WHY = ['Commercial claims submitted within the 90-day prompt-pay window', 'Medicaid fee-for-service claims nearing the applicable 365-day filing deadline',
       'Insurer takebacks reviewed against the applicable 12- or 18-month limit', 'Underpayments flagged before the 18-month deadline',
       'Denials broken down by reason and health plan', 'Billing in your current EHR and practice management system',
       'A single point of contact who knows your practice and payers', 'HIPAA-compliant handling of patient data, from eligibility to payment posting']

HOW_EYEBROW = 'How we start'
HOW_H = 'How Our Medical Billing Services <span>Work in Rhode Island</span>'
HOW_P = 'When practices outsource medical billing services in Rhode Island to us, we start with whatever expires first, then build the rest of the setup around it.'
HOW = [('Right Away', 'We review your open claims and sort them by the deadline that runs out first: day 90 for commercial claims, day 365 for Medicaid fee-for-service and month 18 for payments under review.',
        "<circle cx='12' cy='13' r='8'/><path d='M12 9v4l2.5 2'/><path d='M9 2h6'/>"),
       ('During Setup', 'We set up access to Rhode Island Medicaid and each health plan, load the state\'s rules into our eligibility and prior authorization checks and confirm every provider\'s credentialing status.',
        "<path d='M4 6h16M4 12h16M4 18h16'/><circle cx='9' cy='6' r='2'/><circle cx='15' cy='12' r='2'/><circle cx='8' cy='18' r='2'/>"),
       ('Every Month', 'We post payments, audit takebacks, work denials and A/R by payer clock and send your report with what we found.',
        "<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/>")]

FAQ = [
    ('Can MedCare MSO bill Rhode Island Medicaid and its three health plans for our practice?', 'Yes. We submit fee-for-service claims through Gainwell Technologies and bill Neighborhood Health Plan of Rhode Island, UnitedHealthcare Community Plan and Tufts Health RITogether under their own rules. Your practice keeps its enrollment and NPI. Our team tracks the applicable filing deadlines, including the standard 365-day fee-for-service window, and rechecks eligibility before each visit as six-month renewals begin for affected adults in 2027.'),
    ('How much do medical billing services Rhode Island cost?', 'Your fee is a percentage of net collections, with no software installation fees. The rate depends on your specialty, claim volume, payer mix and which billing tasks you outsource. After reviewing your claims, we give you a written quote. ' + a(M + 'blog/outsourcing-medical-billing-cost-vs-roi/', 'See how billing pricing models compare →')),
    ('Where can I find the Rhode Island Medicaid fee schedule?', 'The Rhode Island Executive Office of Health and Human Services (EOHHS) publishes fee-for-service rates on its ' + x('https://eohhs.ri.gov/providers-partners/fee-schedules', 'fee schedule page') + '. To check a payment, our team confirms the service code, date of service and applicable rate. For eligible primary care claims billed to a Medicaid managed care plan, we also check the minimum rate that applies.'),
    ('When can a new provider start billing after credentialing?', 'For plans subject to Rhode Island’s law, billing privileges begin the next business day after approval. The plan has 45 calendar days from receipt of a complete application to decide. Our team tracks the completeness notice, due within five business days of the plan deeming the application complete, and the status updates due at least every 15 calendar days while materials are missing. We confirm the effective date, so your scheduler knows when to book in-network visits.'),
    ('How do medical billing companies in Rhode Island compare?', 'Start with dates. When you compare medical billing companies in Rhode Island, ask how each company checks which orders qualify for the prior authorization pilot, tracks the 90-day prompt-pay cutoff, reviews takebacks against the 12- or 18-month limit, and bills all three Medicaid health plans. During billing review, MedCare MSO shows how those checks apply to your claims.'),
    ('How long does it take to switch our billing to MedCare MSO?', 'Your practice can go live in as little as 14 days, depending on your systems and claim volume. During onboarding, our medical billing experts in Rhode Island set up access to your existing EHR and practice management system and prioritize claims closest to a filing or appeal deadline. A billing review helps us plan the handover around those dates.'),
]


def btn(t, href=DEMO):
    return me.btn(t, href)


def eyebrow(t, center=False):
    return p(t, f'{LABEL} color: #3F6E16; background: var(--LightGreenBackground); padding: 5px 12px; border-radius: 999px; width: fit-content;'
                + (' align-self: center;' if center else ''))


# ---------------------------------------------------------------- sections
def calendar_section():
    legend = div([div([div([], f'width: 12px; height: 12px; border-radius: 3px; background: {bg}; border: {bd};'),
                       p(lbl, f'color: {NAVY}; font-size: 13px; font-weight: 500;')],
                      'width: auto; display: flex; flex-direction: row; align-items: center; gap: 6px;')
                  for lbl, bg, _, _, bd in KINDS.values()],
                 'display: flex; flex-direction: row; flex-wrap: wrap; gap: 18px;')
    rows = []
    for big, unit, kind, phase, rule, action in CAL:
        _, bg, numc, unitc, bd = KINDS[kind]
        badge = div([p(big, f'color: {numc}; font-size: {"1.25rem" if len(big) > 6 else "1.7rem"}; font-weight: 700; line-height: 1.1;')]
                    + ([p(unit, f'color: {unitc}; font-size: 12.5px; line-height: 1.35;')] if unit else []),
                    f'flex: 0 0 170px; width: 170px; display: flex; flex-direction: column; gap: 4px; padding: 16px 18px; border-radius: 12px; '
                    f'background: {bg}; border: {bd};', mobile_extra='flex: 0 0 auto; width: 100%;')
        dot = div([], f'flex: 0 0 14px; width: 14px; height: 14px; margin-top: 22px; border-radius: 50%; background: var(--PureWhite); '
                      f'border: 3px solid {"var(--HealthGreen)" if kind == "before" else "var(--DeepSkyBlue)" if kind != "after" else NAVY}; z-index: 1;',
                  mobile_extra='display: none;')
        card = div([h(phase, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'), small(rule),
                    div([p('Our action', 'flex: 0 0 auto; font-size: 10.5px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; '
                                         'color: var(--PureWhite); background: var(--HealthGreen); padding: 3px 9px; border-radius: 999px;'),
                         p(action, f'color: {NAVY}; font-size: 14px; font-weight: 500; line-height: 1.5;')],
                        'display: flex; flex-direction: row; align-items: center; gap: 10px; padding: 10px 14px; border-radius: 10px; '
                        'background: var(--LightGreenBackground);', mobile='flex-direction: column; align-items: flex-start;')],
                   'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px; padding: 20px 22px; border-radius: 14px; '
                   'background: var(--PureWhite); border: 1px solid var(--Lightgray); ' + HOVER)
        rows.append(div([badge, dot, card], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 22px; position: relative; '
                                            '&::before { content: ""; position: absolute; left: 213px; top: 0; bottom: -18px; width: 2px; background: var(--Lightgray); }',
                        mobile_extra='flex-direction: column; gap: 10px; &::before { display: none; }'))
    head = div([eyebrow(CAL_EYEBROW), h2(CAL_H, 'text-align: start;'), small(CAL_P, 'font-size: 16px;'), legend],
               'width: 100%; display: flex; flex-direction: column; gap: 14px;')
    wrap = div([head] + rows, 'width: 100%; max-width: 1100px; display: flex; flex-direction: column; gap: 18px;')
    return section([wrap], 'background-color: var(--PureWhite);')


def open_section():
    b = btn(OPEN_BTN, CONTACT)
    add_css_bp(b, 'tablet', 'white-space: normal !important; text-align: center; max-width: 100%;')
    return section([sd.cta_bar(OPEN_H, OPEN_P, b, "<circle cx='11' cy='11' r='7'/><path d='M20 20l-4-4'/><path d='M11 8v3l2 1.5'/>",
                               'background: var(--PureWhite); border-left: 5px solid var(--HealthGreen); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08);',
                               'var(--DeepSkyBlue)')], 'background-color: var(--BackGround);')


def pill(t):
    ok = t == NO
    ic = (check_dot('var(--HealthGreen)', 18) if ok else
          div([p('!', 'color: #fff; font-size: 11px; font-weight: 700; line-height: 18px; text-align: center;')],
              'flex: 0 0 18px; width: 18px; height: 18px; border-radius: 50%; background: var(--DeepSkyBlue);'))
    return div([ic, p(t, f'color: {"#3F6E16" if ok else "var(--DeepSkyBlue)"}; font-size: 13px; font-weight: 600; white-space: nowrap;')],
               f'width: fit-content; display: flex; flex-direction: row; align-items: center; gap: 6px; padding: 5px 12px 5px 6px; border-radius: 999px; '
               f'background: {"var(--LightGreenBackground)" if ok else "var(--AzureMist)"};')


PCOLS = 'display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr) minmax(0, 1.25fr); column-gap: 0;'
CELL = 'padding: 18px 20px; display: flex; flex-direction: column; gap: 8px;'


def pa_section():
    head = div([white(p(t, f'{LABEL}')) for t in ('The order', 'Commercial plans', 'Medicaid')], PCOLS + f' background: {NAVY}; border-radius: 14px 14px 0 0;',
               mobile_extra='display: none;')
    add_css(head, '& > * { padding: 16px 20px; }')
    rows = []
    for k, (order, com, (med, note)) in enumerate(PA_ROWS):
        lbl = lambda t: (f'&::before {{ content: "{t}"; display: block; margin-bottom: 2px; font-family: var(--Poppins); font-size: 11px; '
                         'font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: #8A97A6; }')
        rows.append(div([
            div([p(order, f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;')], CELL),
            div([pill(com)], CELL + ' border-left: 1px solid var(--Lightgray);', mobile_extra='border-left: 0; padding-top: 0; ' + lbl('Commercial plans')),
            div([pill(med)] + ([p(note, f'color: var(--DarkGray); font-size: 13.5px; line-height: 1.55; padding-left: 10px; border-left: 3px solid var(--Mustard); '
                                        f'& strong {{ font-size: 11px; text-transform: uppercase; letter-spacing: .06em; color: #9A6A0C; }} ' + LINKS)] if note else []),
                CELL + ' border-left: 1px solid var(--Lightgray);', mobile_extra='border-left: 0; padding-top: 0; ' + lbl('Medicaid')),
        ], PCOLS + f' background: var(--PureWhite); border-top: 1px solid var(--Lightgray);' + (' border-radius: 0 0 14px 14px;' if k == len(PA_ROWS) - 1 else ''),
            mobile_extra='grid-template-columns: minmax(0, 1fr);'))
    table = div([head] + rows, 'width: 100%; display: flex; flex-direction: column; border-radius: 14px; box-shadow: 0 14px 36px rgba(15, 45, 78, 0.08); '
                               'border: 1px solid var(--LightSkyBlue);')
    top = div([eyebrow(PA_EYEBROW), h2(PA_H, 'text-align: start;'), small(PA_P, 'font-size: 16px;')],
              'width: 100%; align-self: stretch; display: flex; flex-direction: column; gap: 14px;')
    end = div([small(PA_END, 'font-size: 15px;'), p(PA_LINK, f'color: var(--DeepSkyBlue); font-weight: 600; & a {{ color: var(--DeepSkyBlue); }}')],
              'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 18px 22px; border-radius: 12px; background: var(--PureWhite); '
              'border-left: 4px solid var(--Mustard);')
    wrap = div([top, table, end], 'width: 100%; display: flex; flex-direction: column; gap: 24px;')
    return section([wrap], 'background-color: var(--AzureMist);')


def window_section():
    cards = [div([div([me.icon_tile(icon, accent, 50), h3(t, 'font-size: 1.25rem;')], 'display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                  small(b, 'font-size: 15.5px;')],
                 f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px 28px; border-radius: 20px; background: var(--PureWhite); '
                 f'border-top: 5px solid {accent}; box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08); ' + HOVER, mobile='padding: 24px 20px;')
             for (t, b, icon), accent in zip(WIN, ('var(--DeepSkyBlue)', 'var(--HealthGreen)'))]
    take = me.banner_card(TAKE_H, TAKE_P, btn('Review My Takebacks'), "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/><path d='M9 12h6'/>",
                          'var(--PureWhite)')['elements'][0]   # the card itself, unchanged layout
    return section([h2(WIN_H), intro(WIN_P, 'width: 80%; text-align: center; ' + LINKS), me.card_grid(cards, 2), take], 'background-color: var(--PureWhite);')


def payers_section():
    items = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 46), div([h3(t)] + [small(b) for b in bs], 'display: flex; flex-direction: column; gap: 8px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 22px; border-radius: 16px; '
                 'background: var(--PureWhite); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='flex-direction: column;') for t, bs, icon in PAYERS]
    text = div(items, 'width: 62%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    pic = div([image(DOCTOR_IMG, 'MedCare MSO billing specialist for Rhode Island payers', ())], 'width: 34%; display: flex; justify-content: center;',
              tablet='display: none;')
    add_css(pic['elements'][0], 'width: 100%; max-width: 420px; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;')
    return section([h2(PAY_H), intro(PAY_P, 'width: 80%; text-align: center;'), row], 'background-color: var(--BackGround);')


def services_section():
    cards = []
    for k, (t, b, icon) in enumerate(SVC, 1):
        cards.append(sd.card('background: var(--PureWhite); border: 1px solid var(--Lightgray);',
                             div([me.icon_tile(icon, 'var(--AzureMist)', 46, '#0367A1'),
                                  p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 1.8rem; font-weight: 700; line-height: 1;')],
                                 'display: flex; flex-direction: row; align-items: center; justify-content: space-between;'),
                             h3(t), small(b)))
    g = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
            tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    bar = sd.cta_bar(QUOTE_H, QUOTE_P, btn('Get a Rhode Island Billing Quote'), "<path d='M7 3h8l4 4v14H7z'/><path d='M10 12h6M10 16h4'/>",
                     'background: var(--PureWhite); border-left: 5px solid var(--HealthGreen); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08);', 'var(--DeepSkyBlue)')
    return section([h2(SVC_H), intro(SVC_P, 'width: 80%; text-align: center;'), g, bar], 'background-color: var(--AzureMist);')


def specialty_section():
    cards = [sd.card(f'background: {bgc}; border-top: 4px solid {accent};', me.icon_tile(icon, accent, 48), h3(t, 'font-size: 1.25rem;'), small(b))
             for (t, b, icon), (bgc, accent) in zip(SPEC, me.PASTEL)]
    return section([h2(SPEC_H), intro(SPEC_P, 'width: 85%; text-align: center;'), me.card_grid(cards)], 'background-color: var(--PureWhite);')


GLOBE = stroke_icon("<circle cx='12' cy='12' r='9'/><path d='M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18'/>")
PIN = stroke_icon("<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>", '#0367A1')


def area_section():
    chips = div([p(t, f'color: {NAVY}; font-size: 14px; font-weight: 500; padding: 7px 14px 7px 30px; border-radius: 999px; background: var(--PureWhite); '
                      f'border: 1px solid var(--LightSkyBlue); position: relative; transition: background-color .3s ease; &:hover {{ background: var(--AzureMist); }} '
                      f'&::before {{ content: ""; position: absolute; left: 10px; top: 50%; width: 14px; height: 14px; transform: translateY(-50%); '
                      f'background: {PIN} center / 14px 14px no-repeat; }}') for t in TOWNS],
                 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px; padding: 24px; border-radius: 18px; '
                 'background: var(--PureWhite); border: 1px solid var(--Lightgray);', mobile='padding: 16px; gap: 8px;')
    note = div([div([], f'flex: 0 0 34px; width: 34px; height: 34px; border-radius: 50%; background: var(--HealthGreen); position: relative; '
                        f'&::before {{ content: ""; position: absolute; inset: 0; background: {GLOBE} center / 18px 18px no-repeat; }}'),
                p(AREA_NOTE, f'color: {NAVY}; font-size: 15px; line-height: 1.6; & a {{ color: var(--DeepSkyBlue); font-weight: 600; text-decoration: underline; }}')],
               'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 16px 20px; border-radius: 14px; '
               'background: var(--LightGreenBackground);')
    head = div([eyebrow(AREA_EYEBROW), h2(AREA_H, 'text-align: start;'), small(AREA_P, 'font-size: 16px;')],
               'width: 100%; align-self: stretch; display: flex; flex-direction: column; gap: 12px;')
    return section([head, chips, note], 'background-color: var(--BackGround);')


def why_btn():
    b = btn('Book a Rhode Island Billing Review', CONTACT)
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'tablet', 'align-self: center;')
    return b


def why_section():
    text = div([h2(WHY_H, 'text-align: start;', tablet='text-align: center;'), small(WHY_P, 'font-size: 16px;', tablet='text-align: center;'),
                div([bullets(WHY[:4]), bullets(WHY[4:])], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px 28px;',
                    mobile_extra='grid-template-columns: minmax(0, 1fr);'),
                why_btn()],
               'width: 58%; display: flex; flex-direction: column; align-items: flex-start; gap: 18px;', tablet='width: 100%; align-items: center;')
    pic = div([image(WHY_IMG, 'Rhode Island medical billing team illustration', ())], 'width: 38%; display: flex; justify-content: center;',
              tablet='width: 60%;', mobile='width: 90%;')
    add_css(pic['elements'][0], 'width: 100%; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], 'background-color: var(--PureWhite);')


def how_section():
    steps = []
    for k, (t, b, icon) in enumerate(HOW, 1):
        steps.append(div([
            div([me.icon_tile(icon, 'var(--PureWhite)', 64, '#0367A1')],
                'width: auto; align-self: center; padding: 6px; border-radius: 50%; border: 2px solid var(--DeepSkyBlue); background: var(--PureWhite); position: relative; z-index: 1;'),
            p(f'Step {k}', f'{LABEL} color: #3F6E16; text-align: center;'),
            sd.card('background: var(--PureWhite); border: 1px solid var(--PastelGreen); flex: 1 1 auto;', h3(t, 'font-size: 1.2rem;'), small(b)),
        ], 'width: 100%; height: 100%; display: flex; flex-direction: column; align-items: stretch; gap: 12px;'))
    track = div(steps, 'width: 100%; overflow: hidden; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 26px; position: relative; '
                       '&::before { content: ""; position: absolute; left: 16.5%; width: 67%; right: auto; top: 38px; height: 2px; background: var(--HealthGreen); }',
                tablet='grid-template-columns: minmax(0, 1fr); &::before { display: none; }')
    return section([eyebrow(HOW_EYEBROW, True), h2(HOW_H), intro(HOW_P, 'width: 70%; text-align: center;'), track], 'background-color: var(--LightGreenBackground);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4131)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {RI_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Rhode Island'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    for bp in ALL_BP:
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')
    CA['d8ac86e'] = hero

    for sec in list(CA.values()) + list(TX.values()):
        for i, t in TEXTS.items():
            try:
                set_text(find(sec, i), t)
            except IndexError:
                pass


    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    acc = find(CA['d303d44'], '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(FAQ)]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], LINKS)
    acc['elements'] = conts[:len(FAQ)]
    add_css(CA['d303d44'], 'background-color: var(--PureWhite);')

    bottom = TX['b7c86b8']
    find(bottom, '249933c')['settings']['link']['value']['destination']['value'] = DEMO
    bottom['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                               'settings': {'html': LINK_JS.replace('ma-links', 'ri-links'), '_css_classes': 'ri-links'}})

    page = [CA['d8ac86e'], calendar_section(), open_section(), pa_section(), window_section(), payers_section(), services_section(),
            specialty_section(), area_section(), why_section(), how_section(), CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Wisconsin', 'Maine', 'Hampshire', 'Dakota', 'IPA ', 'CMIA']
    ids = []
    for e in out:
        walk(e, lambda x_: ids.append(x_['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    return [w for w in words if w in t], len(ids)


if __name__ == '__main__':
    ca = json.load(open(f'/tmp/claude-0/src_{CA_ID}.json'))
    tx = json.load(open(f'/tmp/claude-0/src_{TX_ID}.json'))
    out = build(ca, tx)
    bad, n = check(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ri_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
