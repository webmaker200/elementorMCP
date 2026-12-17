"""Build the Wyoming state page from the content doc "Medical Billing Services in Wyoming" (copy is the doc's own text).

  hero (copy + audit form)                                         <- California d8ac86e
  portals: table, specialists card, "Ready to Stop Juggling" CTA  native            BackGround
  revalidation: risk table, NPI card, CTA                           native            PureWhite
  first 60 days: 4-step timeline                                    native            AzureMist
  workers' comp 30-day clock: deadlines, bill-due table, CorVel     native            PureWhite
  gold cards: decision clocks, how to earn, BCBSWY Availity, CTA    native            LightGreenBackground
  monthly report table + KPIs                                       native            PureWhite
  payers (4 cards) + payer-mix CTA                                  NH card style     BackGround
  billing and coding services (7 cards + quote CTA card)            native            AzureMist
  rural clinics and small practices (5 cards + ask us)              native            PureWhite
  counties                                                          native            LightGreenBackground
  EHR carousel                                                      <- Texas 57e694b  DeepSkyBlue
  testimonials, FAQ (7)                                             <- California     PureWhite
  closing CTA                                                       native            AzureMist
Left out: the hero button (hero buttons were removed site-wide on Oklahoma).
Writes ../build/wy_data.json; deploy with deploy_wy.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'idaho'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, raw, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, h2  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_vt as vt  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'Wyoming'
SLUG = 'medical-billing-wyoming'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
HERO_IMG = 376853          # shared placeholder until a Wyoming banner is uploaded
THUMB = None
M = 'https://medcaremso.com/'

TITLE = 'Medical Billing Services in Wyoming | MedCare MSO'
DESC = ('Wyoming medical billing services from MedCare MSO: Medicaid revalidation, workers’ comp bill deadlines and prior auth gold cards, '
        'tracked for you.')
LINKS = vt.LINKS
ALL_BP = vt.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h = vt.body, vt.sub_h
RED, AMBER = '#C0392B', '#B7791F'


def a(href, text):
    return f'<a href="{href}">{text}</a>'


# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Wyoming'
HERO_P = ('MedCare MSO’s medical billing services in Wyoming are built around four payers: Wyoming Medicaid, the state’s workers’ compensation fund, '
          'Blue Cross Blue Shield of Wyoming and Original Medicare through Noridian. Each payer has its own deadlines, so our team tracks what’s due and '
          'follows up on claims that stall. With Wyoming Medicaid planning to revalidate all enrolled providers by June 2028, we track your revalidation '
          'date and help keep your enrollment current. If a revalidation is due, a prior authorization is pending or a workers\' comp bill is nearing its '
          'deadline, we flag it early so your team has time to act.')

PT_H = 'Outsource Medical Billing Services <span>in Wyoming Without Juggling Payer Portals</span>'
PT_P = ('Wyoming Medicaid uses separate systems for enrollment and claims. Medicare, Blue Cross Blue Shield of Wyoming and the state workers’ compensation '
        'fund each have their own tools. MedCare MSO handles the work across all five systems, from updating provider records to following up on unpaid claims.')
PT_HEAD = ('Portal', 'Payer', 'What happens there', 'What we do there')
PT_ROWS = [
    ('Discover Your Provider (DyP)', 'Wyoming Medicaid', 'Enrollment, revalidation, NPI and change-of-circumstance updates',
     'Keep every provider\'s record current and prepare revalidations for signature'),
    ('Wyoming Medicaid Provider Portal', 'Wyoming Medicaid', 'Eligibility, claims and claim status; claims are electronic only',
     'Verify coverage before visits, then file, correct and finalize claims inside 12 months'),
    ('Noridian Medicare Portal', 'Medicare, Jurisdiction F', 'Eligibility, claim status and remittances',
     'Work Medicare denials, confirm crossovers reach Medicaid and file them manually when they don\'t'),
    ('Availity', 'Blue Cross Blue Shield of Wyoming', 'Eligibility, claims and remittances, plus initial medical prior authorization and concurrent review',
     'Submit prior auths, track each decision clock and post remittances'),
    ('PIERS and CorVel intake', 'Workers\' comp state fund', 'PIERS provides claim information. Bills and supporting medical notes go to CorVel for processing.',
     'File reports and bills with notes inside the state fund\'s 30-day clocks'),
]
SPEC_H = 'Medical Billing Specialists Who Know Wyoming’s Payer Rules'
SPEC_P = ('Your account has a specialist for each payer, from Wyoming Medicaid enrollment and claim finalization to Noridian edits, BCBSWY authorization '
          'and workers’ comp reporting. Certified coders check each claim against the receiving payer’s rules. Your dedicated account manager consolidates '
          'everything into one monthly report, so you have one contact for claim status, denials, and payments.')
CTA1 = ('Ready to Stop Juggling Payer Portals?',
        'We work in DyP, the Wyoming Medicaid Provider Portal, Noridian, Availity and PIERS, so your staff doesn’t have to.',
        'Outsource Your Wyoming Payer Portal')

RV_H = 'Wyoming Medicaid Is Revalidating <span>Every Provider by June 2028</span>'
RV_P = ('Wyoming Medicaid launched an ' + a('https://health.wyo.gov/healthcarefin/medicaid/provider-revalidation-initiative/', 'additional revalidation cycle')
        + ' after a federal request in April 2026. The schedule depends on your provider’s risk level and when they last revalidated. MedCare MSO checks '
        'your Discover Your Provider (DyP) record, tracks what’s due and prepares the application for your signature.')
RV_HEAD = ('Risk level', 'Window', 'Status', 'Examples under federal screening rules')
RV_ROWS = [
    ('High', 'Closed October 31, 2026', 'Past due: payment suspension, then termination on February 1, 2027',
     'Providers the state flagged as high risk, plus any provider without an NPI on file', RED, '#FDECEA'),
    ('Moderate', 'November 1, 2026 to April 30, 2027', 'Open now', 'Ambulance services and independent clinical labs', AMBER, '#FDF3E1'),
    ('Low or limited', 'May 1, 2027 to June 4, 2028', 'Opens May 1, 2027', 'Physicians, nonphysician practitioners and their group practices',
     '#4E7A1F', 'var(--LightGreenBackground)'),
]
NPI_H = 'NPI Rule is Already in Effect'
NPI_P = ('Wyoming required active Medicaid providers to report a valid National Provider Identifier (NPI) by October 31, 2026. Its rollout plan called for '
         'billing suspensions starting November 1 for providers without NPI application documentation and disenrollment effective February 1, 2027 for '
         'providers still without an NPI.')
NPI_P2 = ('Our medical billing experts check your DyP record against the federal NPI registry (NPPES), prepare any updates and track revalidation through '
          'approval. If an enrollment issue has already caused denials, we address the record first and rebill eligible claims within the applicable filing '
          'window. Standard Medicaid claims generally must be submitted and finalized within 12 months of service or discharge, whichever is later.')
CTA2 = ('Not Sure When Revalidation Is Due?', 'We’ll check each provider’s DyP record and tell you what to submit and when.', 'Check My Revalidation Window')

D60_H = 'The Medical Billing Services Wyoming Practices <span>Get in the First 60 Days</span>'
D60_P = ('We start with an enrollment audit. Before submitting claims, our team checks your provider records, payer access and the deadlines that could '
         'delay payment.')
D60 = [
    ('Day 1–10', 'Enrollment Audit', 'Our team checks each provider’s Discover Your Provider (DyP) record, NPI and Medicaid revalidation deadline. We review '
     'pending credentialing applications under Wyoming’s 60-calendar-day rule, confirm BCBSWY access in Availity and check whether the workers’ compensation '
     'fund has your W-9 on file.'),
    ('Day 10–30', 'Portal Access and Claim Checks', 'Once access is in place, we configure checks for Wyoming Medicaid\'s 12-month claim finalization window '
     'and the taxonomy code required for WyoBlue Advantage claims. Our team also sets reminders for state fund medical reports.'),
    ('Day 30–45', 'First Claims', 'New claims go through those checks before submission. '
     + a(M + 'services/ar-recovery-services/', 'For any accounts receivable (A/R) you transfer to us, we work the claims closest')
     + ' to a filing or appeal deadline first.'),
    ('Day 60', 'First Monthly Report', 'Your report shows what’s been paid, which denials we’re working and which open deadlines need attention.'),
]

WC_H = 'Wyoming Workers’ Comp Bills <span>Run on a 30-Day Clock</span>'
WC_P = ('Wyoming’s Department of Workforce Services (DWS) administers the state workers’ compensation fund. In most circumstances, employers that must '
        'carry workers\' comp in Wyoming get it from the state fund, so our team confirms where each bill belongs before submission.')
WC_D_H = 'Two Deadlines for Medical Reports and Bills'
WC_D_P = ('Under ' + a('https://wyoleg.gov/statutes/compress/title27.pdf', 'W.S. 27-14-501') + ', the written medical report is due within 30 days of '
          'accepting the case and within 30 days of each exam or treatment. A missed report can cost your practice payment for those services. The itemized '
          'bill follows a separate clock. It’s due within 30 days after the first day of the month following service, and the Division may deny late bills.')
WC_HEAD = ('Services in', 'Clock starts', 'Bill due by')
WC_ROWS = [('January 2027', 'February 1', 'March 3'), ('February 2027', 'March 1', 'March 31'), ('March 2027', 'April 1', 'May 1'),
           ('April 2027', 'May 1', 'May 31')]
WC_S_H = 'Where We Send Wyoming Workers’ Comp Bills'
WC_S_P = ('Our team sends CMS-1500 or UB-04 claims and the medical notes supporting the billed codes to CorVel by mail, fax, email or EDI (payer ID E1013), '
          'as set out in the Division\'s billing instructions. Before billing, we check your W-9 status and the applicable Chapter 9 fee schedule. For '
          'nonemergency surgery, the Division offers voluntary preauthorization. We use PIERS to check claim information and follow up with CorVel on bill status.')

GC_H = 'Wyoming Gold Cards Can Reduce <span>Prior Authorization Requests</span>'
GC_P1 = ('Wyoming’s ' + a('https://wyoleg.gov/2024/Bills/HB0014.pdf', 'Ensuring Transparency in Prior Authorization Act') + ' sets deadlines for '
         'state-regulated insurers. Since January 1, 2026, qualifying providers earn a prior authorization exemption, often called a gold card. Self-funded '
         'employer plans generally follow their own rules.')
GC_P2 = ('Insurers must decide non-urgent requests within 5 calendar days and urgent requests within 72 hours. After a denial, they must offer a '
         'peer-to-peer discussion within 5 business days of your request. Approved outpatient authorizations are valid for at least one year, and insurers '
         'must give 60 days’ written notice before introducing new prior authorization requirements.')
GC_TILES = [('5 calendar days', 'non-urgent requests'), ('72 hours', 'urgent requests'), ('5 business days', 'peer-to-peer discussion'),
            ('one year', 'approved outpatient authorizations'), ('60 days’', 'written notice')]
EARN_H = 'How a Provider Earns a Gold Card'
EARN_P1 = ('A provider must submit at least five requests for the same service to the same insurer in the most recent 12 months. Wyoming sets the approval '
           'threshold at 90%, rounded down to a whole number. The exemption applies to that provider, service and insurer. Prescription drugs are excluded.')
EARN_P2 = ('MedCare MSO tracks your requests and approvals by provider, service and insurer. Before skipping a request, we confirm that the exemption is '
           'active and applies to the scheduled service. For services that still require authorization, we track the decision deadline and follow up with '
           'the insurer.')
EARN_STATS = [('5', 'requests'), ('90%', 'approval threshold')]
BC_H = 'BCBSWY Requires Availity for Initial Medical Prior Authorization'
BC_P1 = ('Since October 1, 2026, Blue Cross Blue Shield of Wyoming (BCBSWY) has required in-state providers to submit initial medical prior authorization '
         'and concurrent review requests through Availity. Pharmacy authorizations and discharge notices follow separate instructions.')
BC_P2 = ('Our team submits requests through the correct channel and tracks decision deadlines. If a request is denied and a peer-to-peer review is '
         'appropriate, we request it and track the insurer’s five-business-day window from the request date to offer the discussion. Your monthly report '
         'shows approval rates by service and insurer, so you can see which services are close to qualifying for a Wyoming gold card. The insurer grants the '
         'exemption, and we keep the request and approval records current.')
CTA3 = (None, 'See which services are close to a Wyoming gold card and which denials are holding you back.', 'Review My Auth Approvals')

RP_H = 'A Medical Billing Company in Wyoming <span>That Tracks Payer Deadlines</span>'
RP_P = 'Your monthly report shows which deadlines are coming up, which payments need follow-up and what MedCare MSO is doing about each one.'
RP_HEAD = ('Report row', 'What it shows', 'Why it matters in Wyoming')
RP_ROWS = [
    ('Medicaid revalidation', 'Each provider’s risk level, due date and application status in DyP',
     'We flag incomplete revalidations before they put enrollment and payment at risk.'),
    ('Medicaid claim finalization', 'Open claims within 60 days of the standard deadline to submit and finalize',
     'We prioritize claims that still need corrections or follow-up before the window closes.'),
    ('Workers’ comp state fund', 'Due dates and filing status for medical reports and itemized bills.',
     'We track both deadlines. A late report can cost you payment, and a late bill may be denied.'),
    ('Gold card eligibility', 'Prior authorization requests and approvals by provider, service and insurer, including progress toward the five-request minimum.',
     'We flag services close to qualifying and verify that the exemption is active before skipping a request.'),
    ('Credentialing', 'Application receipt date, any pause for missing information and days elapsed toward the 60-calendar-day limit.',
     'We follow up on delayed decisions and check whether covered visits qualify for payment back to the date the insurer received the completed application.'),
    ('Commercial claims past 45 days', 'Claims still open after the applicable response window and any late-payment interest actually posted.',
     'We flag claims for follow-up when an insurer hasn’t paid or rejected them within 45 days of receiving proof of loss and supporting evidence, where the rule applies.'),
]
KPIS = [('98.5%', 'First-Pass Clean Claim Rate', me.KPI_ICONS[0]), ('35%', 'A/R Reduction', me.KPI_ICONS[1]), ('96%', 'Collection Ratio', me.KPI_ICONS[2])]

PY_H = 'The Wyoming Payers We Bill'
PAYERS = [
    ('Wyoming Medicaid and Kid Care CHIP', 'Wyoming Medicaid and Kid Care CHIP both use fee-for-service billing. We submit Wyoming Medicaid claims electronically '
     'through the state’s fiscal agent, Acentra Health, unless a paper filing exception applies. Standard Medicaid claims must be submitted and finalized within '
     '12 months of the date of service or discharge, whichever is later. We track separate six-month windows for Medicare crossovers from the date Medicare acts '
     'and for retroactive eligibility claims from the date eligibility is determined.'),
    ('Original Medicare', 'Noridian handles Wyoming’s Original Medicare Part A and Part B claims as the Jurisdiction F contractor. We check Medicare’s coverage '
     'and coding requirements and track the standard one-calendar-year filing deadline. When reviewing professional payments under the Medicare Physician Fee '
     'Schedule, we account for Wyoming\'s 1.0 frontier-state floor on the geographic adjustment for practice expenses.'),
    ('Blue Cross Blue Shield of Wyoming and WyoBlue Advantage', 'BCBSWY generally allows one year from the date of service to file, although some groups have '
     'shorter limits. Since January 1, 2026, WyoBlue Advantage has rejected claims without a valid provider taxonomy code. Our team checks the plan’s filing '
     'deadline and verifies that the claim carries the provider\'s valid taxonomy code.'),
    ('UnitedHealthcare and Other Commercial Carriers', 'We bill UnitedHealthcare and other commercial plans and track each plan’s filing deadline. Where '
     'Wyoming’s claims law applies, the insurer has 45 days after receiving proof of loss and supporting evidence to pay or reject the claim. Our team follows '
     'up on claims still unpaid after that window. If a court finds that an insurer unreasonably refused to pay a covered loss in full, it may award 10% annual '
     'interest and reasonable attorney fees.'),
]
CTA4 = ('See Which Payer Deadlines Matter Most for Your Practice',
        'Tell us your payer mix, and we\'ll show you which filing limits and payer rules need the closest tracking.', 'Review My Payer Mix')

SV_H = 'Medical Billing and Coding Services <span>in Wyoming</span>'
SV_P = ('MedCare MSO covers every step, from pre-visit eligibility checks to payment posting and follow-up. Here’s how our team verifies coverage, prepares '
        'claims and resolves unpaid balances.')
SERVICES = [
    ('Eligibility and Benefits Verification', 'Before each visit, our team checks coverage in the Wyoming Medicaid Provider Portal, Availity or the Noridian '
     'Medicare Portal, depending on the payer. We verify whether another insurer should pay before Medicaid and share the estimated copay, deductible or '
     'coinsurance with your front desk for check-in.'),
    ('Prior Authorization Management', 'Each scheduled service is checked against the payer’s current authorization rules. If approval is required, we gather '
     'the supporting clinical notes, submit the request before the visit and track it to a decision. Our team adds the authorization number to the claim when '
     'required. If the payer denies the request, we review the reason and recommend a corrected request, peer-to-peer review or appeal.'),
    ('Coding and Charge Capture', 'Certified coders match completed visits to entered charges to catch services that haven’t been billed. They assign CPT, '
     'HCPCS, and ICD-10-CM codes and modifiers from the visit notes, then apply the relevant payer and NCCI edits. If the record needs clarification, the coder '
     'sends a query to the treating provider before finalizing the claim.'),
    ('Claim Scrubbing and Submission', 'Before submission, we check patient information, coverage, provider identifiers and any required authorization '
     'details. Claims that pass those checks go out electronically where applicable. If a claim is rejected, we review the reason, correct the issue and '
     'resubmit within the payer’s filing window.'),
    ('Workers’ Compensation Billing', 'Wyoming’s Division of Workers’ Compensation sets separate deadlines for medical reports and itemized bills. We track '
     'both, send bills with supporting medical notes to CorVel and compare payments with the applicable Chapter 9 fee schedule. For nonemergency surgery, we '
     'help request preauthorization when your practice chooses to use the Division’s voluntary process.'),
    ('Credentialing and Provider Enrollment', 'Our team handles commercial ' + a(M + 'services/medical-credentialing-services/', 'credentialing')
     + ', Medicare enrollment through Noridian and Wyoming Medicaid enrollment and revalidation in DyP. Under Wyoming’s credentialing law, insurers have 60 '
     'days from receipt to complete their review. If the insurer sends an incomplete-application notice, we respond within 30 calendar days. The insurer’s '
     'clock resumes once it verifies the completed resubmission. If the provider is approved and a fully executed contract was in effect before the services '
     'were provided, qualifying visits can be paid back to the date the insurer received the complete application.'),
    ('Payment Posting, Denials and A/R Follow-Up', 'As remittances arrive, we post payments and adjustments, then compare the allowed amount with your contract '
     'or fee schedule. If a balance remains, we check whether it belongs with a secondary payer or is eligible for a patient statement. Our A/R team '
     'prioritizes claims closest to a filing, correction or appeal deadline and uses the denial reason to decide whether to correct the claim, send records '
     'or appeal.'),
]
CTA5 = ('Get a Quote for Your Wyoming Practice', 'Tell us your specialty, claim volume and current billing setup, and we\'ll quote the services you need, '
        'from eligibility checks to A/R follow-up.', 'Get a Custom Quote')

RU_H = 'Medical Billing for Rural Clinics <span>and Small Practices in Wyoming</span>'
RU_P = ('Our Wyoming medical billing services fit practices of every size, '
        + a(M + 'services/medical-billing-for-small-practices/', 'from solo and small practices in frontier towns to multi-provider groups')
        + ' in Cheyenne and Casper.')
RURAL = [
    ('Rural Health Clinics and FQHCs', 'Encounter claims to Medicaid and Medicare, with the clinic\'s DyP record kept current through revalidation.'),
    ('Critical Access Hospital Professional Billing', 'Professional claims for providers who work in critical access hospitals, coded to the setting and the payer.'),
    ('Behavioral Health', 'Mental health and substance use claims to Medicaid, Medicare and commercial plans, with authorizations tracked by payer.'),
    ('Physical Therapy, Chiropractic and Orthopedics', 'Practices that treat work injuries get the state fund\'s report and bill clocks handled after every visit.'),
    ('Ambulance Services', 'Moderate-risk revalidation in DyP by April 30, 2027, plus Medicaid and Medicare transport claims.'),
]
RU_ASK = 'Don\'t see your specialty? Ask us.'

CO_H = 'Wyoming Medical Billing Services <span>in All Counties</span>'
CO_P = 'We bill for practices in every Wyoming county, working remotely inside your EHR and the five payer portals.'
COUNTIES = ['Laramie', 'Albany', 'Goshen', 'Platte', 'Carbon', 'Campbell', 'Sheridan', 'Johnson', 'Crook', 'Weston', 'Natrona', 'Converse', 'Fremont',
            'Niobrara', 'Park', 'Big Horn', 'Washakie', 'Hot Springs', 'Teton', 'Sweetwater', 'Uinta', 'Lincoln', 'Sublette']

FAQ = [
    ('How much do medical billing services in Wyoming cost?', 'MedCare MSO charges a percentage of net collections, with no software installation fees. Your '
     'quote depends on your specialty, claim volume and payer mix. If you’re deciding whether to outsource medical billing services in Wyoming, compare the '
     'quote with the cost of in-house billing, including backup coverage when your biller is out.'),
    ('How do I compare medical billing companies in Wyoming?', 'Ask how each company tracks Wyoming Medicaid’s deadline to submit and finalize standard '
     'claims, manages revalidation in DyP and handles state fund bills through CorVel. A sample monthly report can show whether the company tracks workers’ '
     'comp report and bill deadlines separately and reports prior authorization approvals by service and insurer. Ask how it measures any performance figures '
     'it shares.'),
    ('Does my practice need new software to work with MedCare MSO?', 'You can keep your current EHR and practice management system. Your dedicated account '
     'manager guides you through the 60-day onboarding plan, and we sign a Business Associate Agreement (BAA) before accessing patient information.'),
    ('Can you bill for practices outside Wyoming that treat Wyoming patients?', 'Yes. We help eligible out-of-state practices enroll with Wyoming Medicaid '
     'through DyP and check whether the services meet Wyoming’s coverage and authorization rules. For Original Medicare professional claims, we identify the '
     'appropriate contractor based on where the service was furnished.'),
    ('Which Wyoming Medicaid provider portal do we use for enrollment and claims?', 'Use Discover Your Provider (DyP) for enrollment, revalidation and NPI '
     'updates. Use the secure Wyoming Medicaid Provider Portal to verify eligibility, submit claims and check claim status. New pay-to providers must complete '
     'a separate web registration for the claims portal. For enrollment help, call 1-877-399-0121.'),
    ('Where are the Wyoming Medicaid and workers’ compensation fee schedules?', 'The Wyoming Department of Health publishes the Medicaid fee schedules. The '
     'Department of Workforce Services publishes the Chapter 9 workers’ compensation fee schedule and CPT, HCPCS and CDT allowables. We check the schedule in '
     'effect for the date of service when estimating reimbursement or reviewing a payment.'),
    ('Is there a Wyoming Medicaid claims address for paper claims?', 'Generally, no. Wyoming Medicaid requires electronic filing through the Provider Portal '
     'or an electronic data interchange (EDI) connection. We handle both. If a claim qualifies for a paper exception, such as one allowed by a written '
     'agreement with the state, we follow the submission instructions for that exception.'),
]
END_H = 'Work With a Medical Billing Company in Wyoming That Keeps Your Enrollment Current'
END_BTN = 'Schedule a Consultation'

# ================================================================ icons (24px stroke paths)
IC = {
    'id': "<rect x='3' y='5' width='18' height='14' rx='2'/><circle cx='9' cy='11' r='2'/><path d='M6 16c.6-1.5 1.7-2.2 3-2.2s2.4.7 3 2.2'/><path d='M14 10h4M14 13h3'/>",
    'shield': "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>",
    'code': "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M13.5 6l-3 12'/>",
    'send': "<path d='M21 3L10 14'/><path d='M21 3l-7 18-4-7-7-4z'/>",
    'hard': "<path d='M4 18h16'/><path d='M6 18v-3a6 6 0 0 1 12 0v3'/><path d='M12 9V5'/><path d='M10 5h4'/>",
    'badge': "<circle cx='12' cy='9' r='5'/><path d='M9 13.5L7.5 21l4.5-2.5 4.5 2.5-1.5-7.5'/>",
    'cash': "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/><path d='M6 9v.01M18 15v.01'/>",
    'clinic': "<path d='M4 21V8l8-5 8 5v13'/><path d='M10 21v-5h4v5'/><path d='M12 8v4M10 10h4'/>",
    'hospital': "<rect x='4' y='3' width='16' height='18' rx='1.5'/><path d='M12 7v6M9 10h6'/><path d='M9 21v-4h6v4'/>",
    'mind': "<path d='M12 21c-4 0-7-2.8-7-6.5 0-2 .9-3.5 2.2-4.6C7.5 6.5 9.5 4 12.5 4 16 4 19 6.8 19 10.5c0 1.6-.6 3-1.5 4L18 21z'/><path d='M11 9.5c1-1 3-1 3.5.5'/>",
    'bone': "<path d='M17 3a3 3 0 0 0-2.8 4.1L7.1 14.2A3 3 0 1 0 9.8 17l7.1-7.1A3 3 0 1 0 17 3z'/>",
    'amb': "<path d='M3 16V8h11l3 4h4v4'/><circle cx='7.5' cy='17' r='2'/><circle cx='17.5' cy='17' r='2'/><path d='M8 10v3M6.5 11.5h3'/>",
    'pin': "<path d='M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z'/><circle cx='12' cy='9.5' r='2.5'/>",
    'users': "<circle cx='9' cy='8' r='3.2'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><circle cx='17' cy='9' r='2.6'/><path d='M16 14.2c2.9.3 5 2.6 5 5.8'/>",
    'doc': "<path d='M6 3h8l4 4v14H6z'/><path d='M14 3v4h4'/><path d='M9 12h6M9 16h6'/>",
    'mail': "<rect x='3' y='5' width='18' height='14' rx='2'/><path d='M3 7l9 6 9-6'/>",
    'clock': "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",
    'medicaid': "<path d='M12 21s-8-4.8-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.2-8 11-8 11z'/>",
    'medicare': "<rect x='3' y='4' width='18' height='16' rx='2'/><path d='M12 8v8M8 12h8'/>",
    'bc': "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/>",
    'bldg': "<rect x='5' y='3' width='14' height='18' rx='1.5'/><path d='M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2'/>",
}


# ================================================================ helpers
def btn(text):
    return me.btn(text, DEMO)


def table(heads, rows, tmpl, cells_fn=None, mob_first=True):
    """Card table: navy header; on phones each row becomes a stacked card with inline labels."""
    hdr = div([p(t, f'{LABEL} color: var(--PureWhite); font-size: 11.5px;') for t in heads],
              f'width: 100%; display: grid; grid-template-columns: {tmpl}; gap: 20px; padding: 16px 24px; background: {NAVY};',
              mobile_extra='display: none;')
    trs = []
    for k, r in enumerate(rows):
        cells = cells_fn(r) if cells_fn else [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;')] + \
            [p(c, 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;') for c in r[1:len(heads)]]
        wrapped = [div([p(heads[j], f'{LABEL} color: #8A97A6; font-size: 10.5px; display: none;', mobile_extra='display: block;'), c],
                       'width: 100%; display: flex; flex-direction: column; gap: 4px;') for j, c in enumerate(cells)]
        trs.append(div(wrapped, f'width: 100%; display: grid; grid-template-columns: {tmpl}; gap: 20px; padding: 18px 24px; align-items: center; '
                                f'background: {"var(--PureWhite)" if k % 2 == 0 else "#F7FAFC"}; border-top: 1px solid var(--Lightgray); '
                                'transition: background .3s ease; &:hover { background: var(--AzureMist); }',
                       mobile_extra='grid-template-columns: minmax(0, 1fr); gap: 12px; padding: 18px;'))
    return div([hdr] + trs, 'width: 100%; display: flex; flex-direction: column; border-radius: 18px; overflow: hidden; border: 1px solid var(--LightSkyBlue); '
                            'background: var(--PureWhite); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);')


def cta_strip(title, text, label, dark=True):
    """Doc CTA block: heading + line on the left, button on the right."""
    tcol = 'var(--PureWhite)' if dark else NAVY
    kids = []
    if title:
        kids.append(h(title, 'h2', f'color: {tcol}; font-size: 1.5rem; font-weight: 600; line-height: 1.3;', tablet='text-align: center;', mobile='font-size: 1.3rem;'))
    kids.append(p(text, f'color: {tcol}; opacity: {".9" if dark else "1"}; font-size: 15.5px; line-height: 1.65;', tablet='text-align: center;'))
    b = btn(label)
    add_css(b, 'flex: 0 0 auto; align-self: center;')
    bg = (f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2);' if dark
          else 'background: var(--PureWhite); border: 1px dashed var(--SkyBlue);')
    return div([div(kids, 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;', tablet='flex: 0 0 auto; width: 100%; align-items: center;'), b],
               f'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 28px; padding: 30px 36px; '
               f'border-radius: 20px; {bg} ' + HOVER, tablet='flex-direction: column; gap: 18px; text-align: center;', mobile='padding: 24px 20px;')


def head(title, text=None, align='center', wide=False):
    kids = [h2(title, f'text-align: {align};', tablet='text-align: center;')]
    if text:
        kids.append(intro(text, f'width: {"80%" if align == "center" and not wide else "100%"}; text-align: {align}; ' + LINKS))
    return div(kids, f'width: 100%; display: flex; flex-direction: column; align-items: {"center" if align == "center" else "flex-start"}; gap: 14px;',
               tablet='align-items: center;')


def pill(t, color, bg):
    return p(t, f'width: auto; align-self: flex-start; color: {color}; background: {bg}; font-size: 13px; font-weight: 600; padding: 5px 12px; '
                'border-radius: 999px; line-height: 1.4;')


# ================================================================ sections
def portals_section():
    tbl = table(PT_HEAD, PT_ROWS, '1.1fr 1fr 1.4fr 1.5fr',
                cells_fn=lambda r: [div([me.icon_tile(IC['bldg'], 'var(--DeepSkyBlue)', 34), p(r[0], f'flex: 1 1 0; color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.4;')],
                                        'display: flex; flex-direction: row; align-items: center; gap: 12px;'),
                                    pill(r[1], 'var(--DeepSkyBlue)', 'var(--AzureMist)'),
                                    p(r[2], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;'),
                                    div([check_dot('var(--HealthGreen)', 20), p(r[3], f'flex: 1 1 0; color: {NAVY}; font-size: 14.5px; font-weight: 500; line-height: 1.55;')],
                                        'display: flex; flex-direction: row; align-items: flex-start; gap: 10px;')])
    spec = div([me.icon_tile(IC['users'], 'var(--HealthGreen)', 52), div([sub_h(SPEC_H), small(SPEC_P)], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 20px; padding: 30px; border-radius: 20px; background: var(--PureWhite); '
               'border: 1px solid var(--Lightgray); ' + HOVER, mobile_extra='flex-direction: column;', mobile='padding: 24px 20px;')
    return section([head(PT_H, PT_P), tbl, spec, cta_strip(*CTA1)], 'background-color: var(--BackGround);')


def reval_section():
    def cells(r):
        lvl, win, status, ex, c, bg = r
        return [pill(lvl, c, bg), p(win, f'color: {NAVY}; font-size: 14.5px; font-weight: 600; line-height: 1.5;'),
                div([div([], f'flex: 0 0 10px; width: 10px; height: 10px; border-radius: 50%; background: {c}; margin-top: 6px;'),
                     p(status, f'flex: 1 1 0; color: {c}; font-size: 14.5px; font-weight: 600; line-height: 1.5;')],
                    'display: flex; flex-direction: row; align-items: flex-start; gap: 10px;'),
                p(ex, 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;')]
    tbl = table(RV_HEAD, RV_ROWS, '0.8fr 1.1fr 1.4fr 1.5fr', cells_fn=cells)
    npi = div([div([me.icon_tile(IC['id'], 'rgba(255, 255, 255, 0.14)', 52), white(h(NPI_H, 'h3', 'font-size: 1.3rem; font-weight: 600; line-height: 1.35;')),
                    p(NPI_P, 'color: rgba(255, 255, 255, 0.88); font-size: 15px; line-height: 1.7;')],
                   f'width: 46%; display: flex; flex-direction: column; gap: 14px; padding: 32px; background: {NAVY};', tablet='width: 100%;', mobile='padding: 24px 20px;'),
               div([check_dot('var(--HealthGreen)', 40), body(NPI_P2)],
                   'width: 54%; display: flex; flex-direction: column; justify-content: center; gap: 14px; padding: 32px; background: var(--LightGreenBackground);',
                   tablet='width: 100%;', mobile='padding: 24px 20px;')],
              'width: 100%; display: flex; flex-direction: row; border-radius: 20px; overflow: hidden; ' + HOVER, tablet='flex-direction: column;')
    return section([head(RV_H, RV_P), tbl, npi, cta_strip(*CTA2, dark=False)], 'background-color: var(--PureWhite);')


D60_COLORS = ['#3D8FC4', '#0367A1', '#13314F', '#7EB13E']
D60_ICONS = ['id', 'shield', 'send', 'doc']


def days_section():
    cols = []
    n = len(D60)
    for k, (d, t, b) in enumerate(D60):
        c = D60_COLORS[k]
        clip = (f'polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%)' if k == 0 else
                f'polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%, 18px 50%)') if k < n - 1 else \
               'polygon(0 0, 100% 0, 100% 100%, 0 100%, 18px 50%)'
        chev = div([p(f'0{k + 1}', 'width: auto; color: rgba(255, 255, 255, 0.7); font-size: 12px; font-weight: 700; letter-spacing: .08em;'),
                    p(d, 'width: auto; color: var(--PureWhite); font-size: 1.15rem; font-weight: 700; white-space: nowrap;')],
                   f'width: {"100%" if k == n - 1 else "calc(100% + 14px)"}; height: 64px; display: flex; flex-direction: row; align-items: center; '
                   f'justify-content: center; gap: 10px; background: {c}; clip-path: {clip}; position: relative; z-index: {n - k};',
                   tablet='width: 100%; margin-right: 0; clip-path: none; border-radius: 14px;')
        card = div([div([me.icon_tile(IC[D60_ICONS[k]], c, 46), sub_h(t)], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                    small(b, 'font-size: 14.5px;')],
                   'width: 100%; flex: 1 1 auto; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px; border-radius: 18px; background: var(--PureWhite); '
                   f'box-shadow: 0 12px 30px rgba(15, 45, 78, 0.07); position: relative; '
                   f'&::before {{ content: ""; position: absolute; top: -8px; left: 50%; width: 16px; height: 16px; background: var(--PureWhite); '
                   f'transform: translateX(-50%) rotate(45deg); border-radius: 3px; }} ' + HOVER)
        cols.append(div([chev, card], 'width: 100%; display: flex; flex-direction: column; gap: 22px;'))
    strip = div(cols, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 14px; row-gap: 32px; align-items: stretch;',
                tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(D60_H, D60_P, wide=True), strip], 'background-color: var(--AzureMist);')


def wc_section():
    cal = []
    for k, (m, start, due) in enumerate(WC_ROWS):
        cal.append(div([p(m, f'{LABEL} color: var(--DeepSkyBlue); font-size: 12px;'),
                        div([div([p(WC_HEAD[1], 'color: var(--DarkGray); font-size: 12.5px;'), p(start, f'color: {NAVY}; font-size: 1rem; font-weight: 600; white-space: nowrap;')],
                                 'display: flex; flex-direction: column; gap: 2px;'),
                             p('→', 'width: auto; color: var(--HealthGreen); font-size: 20px;'),
                             div([p(WC_HEAD[2], 'color: var(--DarkGray); font-size: 12.5px;'), p(due, 'color: var(--HealthGreen); font-size: 1.2rem; font-weight: 700; white-space: nowrap;')],
                                 'display: flex; flex-direction: column; gap: 2px;')],
                            'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 10px;')],
                       'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 18px 20px; border-radius: 16px; background: var(--PureWhite); '
                       'border: 1px solid var(--LightSkyBlue); ' + HOVER))
    cal_card = div([p(WC_HEAD[0] + ' → ' + WC_HEAD[2], f'{LABEL} color: var(--PureWhite); font-size: 11.5px;'),
                    div(cal, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px;', mobile_extra='grid-template-columns: minmax(0, 1fr);')],
                   f'width: 46%; display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 22px; '
                   f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%);', tablet='width: 100%;', mobile='padding: 18px;')
    text = div([me.icon_tile(IC['clock'], 'var(--DeepSkyBlue)', 52), sub_h(WC_D_H), body(WC_D_P)],
               'width: 50%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    row = div([text, cal_card], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
              tablet='flex-direction: column; gap: 28px;')
    send = div([me.icon_tile(IC['send'], 'var(--HealthGreen)', 52), div([sub_h(WC_S_H), small(WC_S_P)], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 20px; padding: 30px; border-radius: 20px; background: var(--BackGround); '
               'border-left: 5px solid var(--HealthGreen); ' + HOVER, mobile_extra='flex-direction: column;', mobile='padding: 24px 20px;')
    return section([head(WC_H, WC_P), row, send], 'background-color: var(--PureWhite);')


def gold_section():
    tiles = div([div([p(n, 'color: var(--DeepSkyBlue); font-size: 1.6rem; font-weight: 700; line-height: 1.1;', mobile='font-size: 1.35rem;'),
                      p(s, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                     'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 20px; border-radius: 16px; background: var(--PureWhite); '
                     'border-bottom: 4px solid var(--DeepSkyBlue); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER)
                 for n, s in GC_TILES],
                'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 16px;',
                tablet='grid-template-columns: repeat(3, minmax(0, 1fr));', mobile_extra='grid-template-columns: repeat(2, minmax(0, 1fr));')
    stats = div([div([p(n, 'color: var(--PureWhite); font-size: 1.8rem; font-weight: 700; line-height: 1;'),
                      p(s, 'color: rgba(255, 255, 255, 0.85); font-size: 12.5px; letter-spacing: .06em; text-transform: uppercase; font-weight: 600;')],
                     'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 16px; border-radius: 14px; background: var(--HealthGreen); text-align: center;')
                 for n, s in EARN_STATS], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;')
    card = 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 20px; background: var(--PureWhite); ' \
           'box-shadow: 0 12px 30px rgba(15, 45, 78, 0.07); ' + HOVER
    earn = div([me.icon_tile(IC['badge'], 'var(--HealthGreen)', 52), sub_h(EARN_H), stats, small(EARN_P1), small(EARN_P2)], card, mobile='padding: 24px 20px;')
    bc = div([me.icon_tile(IC['shield'], 'var(--DeepSkyBlue)', 52), sub_h(BC_H), small(BC_P1), small(BC_P2)], card, mobile='padding: 24px 20px;')
    grid = div([earn, bc], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    top = div([head(GC_H, GC_P1, wide=True), intro(GC_P2, 'width: 100%; text-align: center;')], 'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px;')
    return section([top, tiles, grid, cta_strip(*CTA3)], 'background-color: var(--LightGreenBackground);')


def report_section():
    tbl = table(RP_HEAD, RP_ROWS, '1fr 1.5fr 1.7fr',
                cells_fn=lambda r: [div([check_dot('var(--DeepSkyBlue)', 22), p(r[0], f'flex: 1 1 0; color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;')],
                                        'display: flex; flex-direction: row; align-items: center; gap: 10px;'),
                                    p(r[1], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;'),
                                    p(r[2], f'color: {NAVY}; font-size: 14.5px; font-weight: 500; line-height: 1.6;')])
    cards = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                  p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 2rem;'),
                  p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')],
                 'width: 100%; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding: 26px 24px; border-radius: 18px; '
                 'background: var(--AzureMist); border: 1px solid var(--LightSkyBlue); ' + HOVER) for n, l, icon in KPIS]
    kpi = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px;', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(RP_H, RP_P), tbl, kpi], 'background-color: var(--PureWhite);')


def payers_section():
    icons = (IC['medicaid'], IC['medicare'], IC['bc'], IC['bldg'])
    cards = []
    for k, ((t, b), icon) in enumerate(zip(PAYERS, icons)):
        bgc, accent = me.PASTEL[k % 3] if k < 3 else me.PASTEL[0]
        cards.append(div([me.icon_tile(icon, accent, 48), nh.h3(t, 'font-size: 1.2rem;'), small(b)],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px 26px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;'))
    return section([head(PY_H), me.card_grid(cards, 2), cta_strip(*CTA4)], 'background-color: var(--BackGround);')


def services_section():
    icons = (IC['shield'], IC['doc'], IC['code'], IC['send'], IC['hard'], IC['id'], IC['cash'])
    cards = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48), nh.h3(t), small(b, 'font-size: 14.5px;')],
                 'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 26px 22px; border-radius: 18px; background: var(--PureWhite); '
                 'box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 22px 18px;') for (t, b), icon in zip(SERVICES, icons)]
    t, s, label = CTA5
    b = btn(label)
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'mobile_extra', 'align-self: center;')
    quote = div([me.icon_tile(IC['mail'], 'rgba(255, 255, 255, 0.16)', 48),
                 h(t, 'h2', 'color: var(--PureWhite); font-size: 1.35rem; font-weight: 600; line-height: 1.3;'),
                 p(s, 'color: rgba(255, 255, 255, 0.9); font-size: 14.5px; line-height: 1.65;'), b],
                f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px; border-radius: 18px; '
                f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.22); ' + HOVER,
                mobile_extra='align-items: center; text-align: center;')
    grid = div(cards + [quote], 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(SV_H, SV_P), grid], 'background-color: var(--AzureMist);')


def rural_section():
    icons = (IC['clinic'], IC['hospital'], IC['mind'], IC['bone'], IC['amb'])
    cards = [div([me.icon_tile(icon, 'var(--HealthGreen)', 50), nh.h3(t, 'font-size: 1.2rem;'), small(b)],
                 'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px 24px; border-radius: 20px; background: var(--PureWhite); '
                 'border: 1px solid var(--Lightgray); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.05); ' + HOVER, mobile='padding: 22px 18px;')
             for (t, b), icon in zip(RURAL, icons)]
    ask = div([me.icon_tile(IC['users'], 'var(--DeepSkyBlue)', 50), p(RU_ASK, f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.45; text-align: center;')],
              'width: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; padding: 28px 24px; border-radius: 20px; '
              'background: var(--AzureMist); border: 1px dashed var(--SkyBlue); ' + HOVER)
    grid = div(cards + [ask], 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(RU_H, RU_P, wide=True), grid], 'background-color: var(--PureWhite);')


# placeholder photos (existing Kentucky / South Carolina city photos, as on Alaska / New Hampshire) until Wyoming county photos are uploaded
CITY_IMG = [411415, 411416, 411417, 411418, 411419, 411420, 411421, 411422, 411423, 411424, 411379, 411380, 411381, 411382, 411383, 411384]


def counties_section(ca_sec):
    """California photo-card city grid (245b176), as on New Hampshire / Alaska / Kentucky."""
    sec = ca_sec
    set_text(find(sec, '226f454'), re.sub(r'</?span>', '', CO_H))
    set_text(find(sec, '52b0c66'), CO_P)
    grid = find(sec, '1293631')
    tpl = grid['elements'][0]
    cards = []
    for k, place in enumerate(COUNTIES):
        card = copy.deepcopy(tpl)
        img, label = card['elements']
        label['settings']['paragraph']['value'] = place
        src = img['settings']['image']['value']['src']['value']
        src['id']['value'] = CITY_IMG[k % len(CITY_IMG)]
        src['alt'] = {'$$type': 'string', 'value': f'{place} County, Wyoming'}
        add_css(card, 'flex: 0 0 auto; width: calc(16.666% - 17px); justify-content: flex-start; ' + HOVER)
        add_css(label, 'text-align: center;')
        sid = f"e-{img['id']}-{nid()}"
        img['styles'] = {sid: {'id': sid, 'label': 'local', 'type': 'class', 'variants': [{'meta': {'breakpoint': 'desktop', 'state': None}, 'props': {},
                               'custom_css': raw('width: 100%; height: auto; aspect-ratio: 1 / 1; object-fit: cover;')}]}}
        img['settings']['classes'] = {'$$type': 'classes', 'value': [sid]}
        add_css_bp(card, 'tablet_extra', 'width: calc(25% - 15px);')
        add_css_bp(card, 'tablet', 'width: calc(33.333% - 14px);')
        add_css_bp(card, 'mobile_extra', 'width: calc(50% - 8px);')
        cards.append(card)
    grid['elements'] = cards
    add_css(grid, 'display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; width: 100%;')
    add_css_bp(grid, 'mobile', 'gap: 16px;')
    add_css(sec, 'background-color: var(--LightGreenBackground);')
    return sec


def end_section():
    b = btn(END_BTN)
    card = div([h(END_H, 'h2', 'color: var(--PureWhite); font-size: 2rem; font-weight: 600; line-height: 1.3; text-align: center;',
                  tablet='font-size: 1.7rem;', mobile='font-size: 1.4rem;'), b],
               f'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 24px; padding: 56px 48px; border-radius: 24px; '
               f'background: radial-gradient(60% 90% at 100% 0%, rgba(126, 177, 62, 0.35), rgba(126, 177, 62, 0) 70%), '
               f'linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 20px 44px rgba(3, 103, 161, 0.22);',
               mobile='padding: 36px 20px;')
    return section([card], 'background-color: var(--AzureMist);')


# ================================================================ build
def build(ca, tx):
    random.seed(4148)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {HERO_IMG}}}')
                      .replace('Medical Billing California', f'Medical Billing {STATE}'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    set_text(find(hero, '9e08573'), HERO_H)
    set_text(find(hero, '5813535'), HERO_P)
    for bp in ALL_BP:
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'
    set_text(find(ehr, 'a9838b4'), f'EHR Flexible Billing Solutions in {STATE}')
    add_css(ehr, 'background-color: var(--AzureMist);')   # light blue: the photo county section above is blue

    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    faq = CA['d303d44']
    set_text(find(faq, '8c643c4'), 'Frequently Asked Questions')
    acc = find(faq, '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(FAQ)]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], LINKS)
    acc['elements'] = conts[:len(FAQ)]
    add_css(faq, 'background-color: var(--PureWhite);')
    faq['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                            'settings': {'html': LINK_JS.replace('ma-links', 'wy-links'), '_css_classes': 'wy-links'}})

    page = [hero, portals_section(), reval_section(), days_section(), wc_section(), gold_section(), report_section(), payers_section(),
            services_section(), rural_section(), counties_section(CA['245b176']), ehr, CA['5f5a6aed'], faq, end_section()]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'wy_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
