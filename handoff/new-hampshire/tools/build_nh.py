"""Build the New Hampshire state page from the content doc "Medical Billing Services in New Hampshire".

Sections follow the doc's screenshots (layout only; the copy is the doc's):
  hero (copy + audit form)                             <- California d8ac86e        (doc image4)
  4 stats + 1.5% a month strip in one card             new                          (image17 + image3)
  where NH practices lose claim revenue (5 cards)      <- California 242f0fb        (image2)
  end-to-end services (9 pastel cards)                 new, Maine pastel cards      (image6)
  payers we bill (3 icon points + doctor image)        new                          (image15)
  deadlines table as cards + CTA card                  new                          (image10)
  NH Medicaid care management (5-step timeline)        new                          (image8)
  rural health clinic / CAH billing (2 cards + CTA)    new                          (image12)
  specialties that fit (6 icon cards)                  new                          (image16)
  in-house vs MedCare MSO comparison                   new                          (image13)
  results (2 case cards)                               new                          (image1)
  switching billing companies (4 steps + illustration) new                          (image7)
  serving practices (12 photo cards)                   <- California 245b176        (image14)
  testimonials, FAQ (10), bottom CTA bar               <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes. Writes ../build/nh_data.json; deploy with deploy_nh.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, raw, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, h2, image, x  # noqa: E402
import build_me as me  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-new-hampshire'
M = 'https://www.medcaremso.com/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
NH_HERO = 376853          # placeholder until a New Hampshire banner is uploaded
NH_THUMB = None
DOCTOR_IMG = 412474       # nh-payers-female-doctor.webp (supplied by the user, 81 KB)
SWITCH_IMG = 412111       # billing technology illustration
STEPS_IMG = 412459        # nh-medicaid-billing-steps.webp (tools/make_steps.py), 37 KB
# placeholder city photos (existing Kentucky photos, as on Alaska) until New Hampshire city photos are uploaded
CITY_IMG = [411415, 411416, 411417, 411418, 411419, 411420, 411421, 411422, 411423, 411424, 411379, 411380]

TITLE = 'Medical Billing Services in New Hampshire | MedCare MSO'
DESC = ('Medical billing services in New Hampshire for NH Medicaid plans, Medicare and commercial payers. '
        'Claims filed inside every deadline. 3-7% of collections.')
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')
CHECK = "<path d='M5 12.5l4.5 4.5L19 7.5'/>"

# ---------------------------------------------------------------- copy (content doc, verbatim; typo "Hampahsire" fixed)
TEXTS = {
    '9e08573': 'Medical Billing Services in New Hampshire, Built Around the 120-Day Medicaid Clock',
    '5813535': 'MedCare MSO’s medical billing services in New Hampshire are built for physician groups, behavioral health practices, hospital-based specialists and rural clinics, from Nashua to the North Country. New Hampshire practices have 120 days to file a claim with any of the three Medicaid health plans. State-regulated insurers must pay a clean electronic claim within 15 calendar days or owe 1.5% interest per month. MedCare MSO submits each claim within the given timeline after charge capture and follows it until it’s paid, interest included.',
    # where practices lose revenue (California 242f0fb)
    'ae498ae': 'Where New Hampshire Practices Lose Claim Revenue',
    'e6b3a4a': 'In New Hampshire, a lot of unpaid revenue comes down to a missed deadline. Here’s how the money slips away:',
    'a9838b4': 'EHR Flexible Billing Solutions in New Hampshire',
    '8c643c4': 'Frequently Asked Questions',
    '497cf92': 'Find Out What New Hampshire Payers Owe You',
    '58b14ce': 'If you’re choosing a medical billing company in New Hampshire, begin with what your payers owe you today. You can send us 90 days of remittances. Our expert medical billing and coding team shows you which claims are near the 120-day limit, which payer’s payments are late, and what that’s worth to your practice.',
    '249933c': 'Get Free Revenue Audit',
}

STATS = [('96%', 'Net Collection Ratio'), ('98.5%', 'First-Pass Clean Claim Rate'), ('3-7%', 'Of Net Collections'),
         ('14 Days', 'Go-Live for Most Practices')]
LATE_BADGE = '1.5% a Month'
LATE_P = 'State-regulated insurers in New Hampshire owe 1.5% a month on clean claims they pay late. Is anyone claiming it for you?'

LOSE = [
    ('120 Days Go Fast', 'New Hampshire’s three Medicaid managed care plans (AmeriHealth Caritas New Hampshire, NH Healthy Families and WellSense) let you file a claim within 120 days from the date of service. While the claim sits on hold for a missing authorization, the timely filing deadline still runs. If the deadline passes, the payer may deny it and your practice can lose payment for the visit.'),
    ('New Providers Who Can’t Bill', 'Insurers are given 30 days to complete credentialing for primary care physicians and 45 days for specialty care providers. The credentialing clock only starts once the application is complete. Missing paperwork delays the start of that review and every visit in the meantime waits to be billed.'),
    ('Late Payments Nobody Chases', 'According to New Hampshire’s prompt-payment law, insurers have 15 calendar days to pay clean electronic claims and 30 calendar days to pay clean paper claims. If state-regulated insurers fail to pay within the timeline, they owe 1.5% monthly interest from the due date. That interest often goes uncollected because no one tracks the dates.'),
    ('Coverage That Changes Between Visits', 'Starting in 2027, New Hampshire reviews Granite Advantage eligibility every six months. A patient covered in March may not be covered in September. The plan may deny the claim if coverage is inactive on the day of the visit.'),
    ('Telehealth Paid Short', 'New Hampshire requires insurers subject to its telemedicine law to reimburse covered telehealth services on the same basis as in-person care. That includes medically necessary phone visits. If no one compares what the insurer allowed with what you expected for each service, underpayments slip through.'),
]

SVC_H = 'End-to-End Medical Billing Services <span>in New Hampshire</span>'
SVC_P = 'Our ' + a(M + 'services/medical-billing-services/', 'medical billing services') + ' cover your full revenue cycle inside your EHR. Each service is built around how New Hampshire’s payers work, and our medical billing and coding services follow their rules from the first eligibility check to the last payment posted.'
SVC = [
    ('Eligibility and Benefits Verification', 'New Hampshire has three Medicaid managed care plans, and starting in 2027, Granite Advantage members will report every six months. Our experts thoroughly check the patient’s plan and coverage through the NH MMIS portal or each payer’s own tool before every visit. We confirm which Medicaid plan the patient belongs to, whether a Medicare patient has moved to a Medicare Advantage plan, and who pays first when there’s a second insurer. ' + a(M + 'services/coverage-discovery-services/', 'Coverage discovery') + ' finds the payers your front desk missed.',
     "<circle cx='11' cy='11' r='7'/><path d='M20 20l-4-4'/><path d='M8 11l2 2 4-4'/>"),
    ('Prior Authorization', 'AmeriHealth Caritas NH, Medicare Advantage plans, WellSense and commercial insurers each keep their own prior authorization lists. We fulfill their requirements by sending complete requests with the required clinical notes, then follow up on their decision. Since Jan 1, 2026, the federal government has required Medicare Advantage plans, Medicaid health plans and Marketplace plans to decide on a standard request within 7 calendar days or 72 hours if it’s urgent. If a decision runs late, our team follows up from that day.',
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"),
    ('Medical Billing and Coding for New Hampshire Practices', 'Backed by ' + a(M + 'ai-eco-system/ai-medical-coding/', 'AI medical coding') + ', our AAPC- and AHIMA-certified coders assign CPT, ICD-10-CM, and HCPCS codes with 99% accuracy. Each assigned code is checked against the payer’s policy and the NCCI edits that Medicare and NH Medicaid apply. For telehealth visits, our coders use place-of-service codes and modifiers required by New Hampshire payers. Accurate diagnosis codes support medical necessity on every claim and keep it consistent with your documentation if a payer audits.',
     "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M13.5 5l-3 14'/>"),
    ('Charge Entry and Claim Scrubbing', 'We capture your charges and scrub each claim against the health plan’s billing rules before we submit it. That covers using the right payer ID to route the claim and checking the provider\'s NPI, taxonomy code and referring provider details whenever needed. For instance, our team uses 87716 for AmeriHealth Caritas New Hampshire and chooses 68069 for medical claims or 68068 for behavioral health claims with NH Healthy Families. This catches errors that would get a claim rejected before the payer processes it.',
     "<path d='M7 3h8l4 4v14H7z'/><path d='M10 12h6M10 16h6'/>"),
    ('Claim Submission', 'Once the charge is captured, we submit clean claims. Fee-for-service Medicaid claims are sent through NH MMIS, managed care claims to the patient’s Medicaid health plan and commercial claims through your clearinghouse. For Original Medicare, our team routes Part A and B claims to National Government Services and durable medical equipment claims to Noridian. We keep track of filing deadlines by payer and claim type.',
     "<path d='M4 12l16-8-6 16-3-7z'/>"),
    ('Payment Posting and Underpayment Review', 'MedCare MSO’s billing specialists post payments and adjustments from each ERA and match them to your electronic deposits (EFTs). We then compare what the payer allowed with your contracted rate. When a state-regulated insurer pays a clean claim late, we check whether it included the 1.5% monthly interest. And if we find any underpayment, we ask the payer to correct it or file an appeal when required.',
     "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/>"),
    ('Denial Management and Appeals', a(M + 'services/denial-management-services/', 'Denial management') + ' starts with identifying the root cause so the same denial doesn’t hit future claims. Most of the appeals are filed, either with required corrections or as a challenge to the payer’s decision. For example, NH Healthy Families accepts a provider’s claim appeal within 60 calendar days after the provider receives the explanation of payment (EOP). For corrected claims, it gives participating providers 180 days and nonparticipating providers 90 days from the denial notice or the original payment.',
     "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/>"),
    ('A/R Follow-Up and Recovery', 'We track every unpaid claim by age and payer and work it before its deadline expires. If a claim needs a correction or an appeal, we follow up before the filing window closes. When an insurer pays a qualifying claim late under New Hampshire’s prompt-payment law, we bill for the interest. Our ' + a(M + 'services/ar-recovery-services/', 'A/R recovery') + ' team reviews older balances, including claims your previous biller left open and pursues payment where there’s a recovery possibility.',
     "<path d='M3 17l6-6 4 4 8-8'/><path d='M15 7h6v6'/>"),
    ('Credentialing and Provider Enrollment', 'Our ' + a(M + 'services/medical-credentialing-services/', 'medical credentialing services') + ' in New Hampshire handle all three Medicaid managed care plans and Medicare enrollment through PECOS. We also update your CAQH profile for commercial plans. For each new hire, we check whether they qualify under ' + x('https://gc.nh.gov/rsa/html/XXXVII/420-J/420-J-4.htm', 'RSA 420-J:4') + ' for payment at the contracted rate while credentialing is pending.',
     "<circle cx='12' cy='9' r='4'/><path d='M8 13l-2 8 6-3 6 3-2-8'/>"),
]

PAY_H = 'The New Hampshire Payers <span>We Bill Every Day</span>'
PAY_P = 'Most New Hampshire practices bill a long list of payers, and Medicaid alone runs through four routes: NH MMIS fee-for-service and three managed care plans. Each route has its own claim checks, submission process and filing deadlines. We handle all four, so your team has no need to switch between portals and look up billing guidelines.'
PAYERS = [
    ('Medicare and Medicare Advantage', 'For Original Medicare, we send New Hampshire Part A and Part B claims to National Government Services, the ' + x('https://www.cms.gov/medicare/medicare-contracting/medicare-administrative-contractors/who-are-the-macs-a-b-mac-jurisdiction-k-jk', 'Jurisdiction K contractor') + ', along with home health and hospice claims. DME claims are routed to Noridian. For Medicare Advantage, our team verifies the patient’s plan and follows its claim processing. NH’s 2027 options cover plans from UnitedHealthcare, Humana and Devoted Health.',
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>"),
    ('NH Medicaid and Granite Advantage', 'Most NH Medicaid members, including those in Granite Advantage, get their coverage through three ' + x('https://www.dhhs.nh.gov/programs-services/medicaid/medicaid-care-management', 'Medicaid Care Management') + ' plans. We bill all three: WellSense Health Plan, AmeriHealth Caritas New Hampshire and NH Healthy Families. All three allow clinicians to file an initial claim within 120 days from the date of service. Members outside a health plan are billed fee-for-service through NH MMIS with a limit of one year. Before we submit the claim, we confirm which plan was active on the date of service. This helps prevent delays from sending it to the wrong payer, as the filing clock keeps running.',
     "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/><path d='M10 20v-5h4v5'/>"),
    ('Commercial and Marketplace Plans', 'We bill Anthem Blue Cross and Blue Shield, Harvard Pilgrim Health Care, Cigna, UnitedHealthcare, Aetna, Tufts and Ambetter from NH Healthy Families. For plans subject to New Hampshire insurance law, we track the state’s prompt-payment, credentialing and telehealth reimbursement rules. We confirm how each employer plan is funded because the same insurer can issue fully insured coverage or administer a self-funded plan. So, our team keeps track of which requirements apply before following up.',
     "<rect x='3' y='7' width='18' height='13' rx='2'/><path d='M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2'/>"),
]

DL_H = 'What We Do When a New Hampshire <span>Deadline Passes</span>'
DEADLINES = [
    ('15 days electronic, 30 days paper', 'Clean claims must be paid in this window', 'We flag every unpaid clean claim the day after the deadline and escalate it'),
    ('1.5% interest a month', 'Owed on every overdue clean claim', 'We claim the interest owed on each late claim'),
    ('Same 15- or 30-day window', 'A denial or pend notice is due, or the claim is treated as clean', 'We answer each information request and log the date it went out'),
    ('45 days after you send information', 'The insurer must decide the claim', 'We follow up on day 46'),
    ('45 days for NH Medicaid fee-for-service', 'DHHS pays clean Medicaid claims', 'We track every MMIS claim to payment'),
    ('120 days for each Medicaid health plan', 'Plan filing limits', 'We submit within 24 to 48 hours of charge capture'),
]
DL_CTA = 'See which of these deadlines your claims are missing.'

STEP_H = 'How NH Medicaid Care Management <span>Billing Works</span>'
STEP_P = 'New Hampshire Medicaid pays through four doors: three health plans and fee-for-service MMIS. Here’s how a claim gets through each route and where it gets stuck.'
STEPS = [
    ('Step 1: Enroll with NH Medicaid Before Any Health Plan', 'Every clinician must enroll in NH Medicaid through the MMIS Health Enterprise Portal before a health plan will credential them. We submit your enrollment application, and once your New Hampshire Medicaid provider ID is issued, we use it to complete the plan applications. We also track your revalidation deadlines, as the state requires providers to revalidate at least every five years.'),
    ('Step 2: Credential with AmeriHealth Caritas NH, NH Healthy Families and WellSense', 'Each of the three plans credentials on its own timeline, so you may be in-network with one while another is still reviewing your file. We submit to all three at once. Our team follows up on missing documentation and verifies your effective date so you know the date you can start billing each plan.'),
    ('Step 3: Verify The Health Plan Before Every Visit', 'The Medicaid plan on file with your front desk may have changed since the last visit of the patient. We check NH MMIS to confirm the active status of coverage and identify which plan to bill before each appointment. If we find coverage changes, we flag it so your team can review.'),
    ('Step 4: Send the Claim to the Right Payer', 'Plan members’ claims go to their plan under its payer ID, with behavioral health claims to NH Healthy Families on a separate ID. Getting the payer right the first time helps prevent filing delays. For most initial managed care claims, the 120-day filing window starts on the date of service and keeps running even if the claim goes to the wrong payer.'),
    ('Step 5: Correct and Appeal Inside Each Plan’s Window', 'AmeriHealth Caritas New Hampshire lets you submit a corrected claim inside 365 calendar days from the date of service. NH Healthy Families measures its correction window from the original payment or denial notice. Participating providers correct claims within 180 days and nonparticipating providers have 90 days. Late fee-for-service claims need a Timely Filing Override Form.'),
]

RURAL_H = 'Rural Health Clinic and Critical Access Hospital <span>Billing in New Hampshire</span>'
RURAL_P = 'More than a third of New Hampshire residents (37.1%) live in nonmetro areas. The state’s rural healthcare network includes ' + x('https://ruralhealthinfo.org/states/new-hampshire', '13 critical access hospitals, 18 rural health clinics and 26 rural FQHC sites') + '.'
RURAL = [
    ('Critical Access Hospital Billing', 'Original Medicare usually pays critical access hospitals 101% of reasonable costs for covered inpatient and outpatient facility services. Capturing all billable services on UB-04 helps keep claims complete. Our ' + a(M + 'services/hospital-billing-services/', 'hospital billing') + ' team submits institutional claims and follows up on unpaid balances across commercial insurers, Original Medicare and NH Medicaid.',
     "<path d='M4 21V7l8-4 8 4v14'/><path d='M12 8v6M9 11h6'/><path d='M4 21h16'/>"),
    ('Rural Health Clinic and FQHC Billing', 'When it comes to rural health clinics (RHCs), Medicare pays an all-inclusive rate for each qualifying visit. On the other hand, FQHCs are paid for qualifying visits under Medicare’s prospective payment system. When a patient has more than one visit on the same day, we check whether Medicare allows separate payments, such as a medical visit and a mental health visit. Our RHC and ' + a(M + 'specialties/fqhc-billing-services/', 'FQHC billing') + ' teams review the documentation, code each encounter, and bill Medicare, NH Medicaid and commercial insurers.',
     "<path d='M3 21l6-10 4 6 3-4 5 8z'/><circle cx='17' cy='6' r='2'/>"),
]
RURAL_CTA = 'Each facility type is paid under its own Medicare rules. Ask how we’d bill yours.'

FIT_H = 'A Medical Billing Company in New Hampshire <span>That Fits Your Practice</span>'
FIT_P = 'We bill for 50+ specialties. The following carry the New Hampshire rules that cost practices the most when they’re overlooked.'
FIT = [
    ('Behavioral Health and Telehealth', 'New Hampshire gives insurers subject to its managed care law 30 calendar days to credential mental health providers once they receive a complete application. We bill therapy, psychiatry and telehealth visits and check whether insurers reimburse covered telehealth services on the same basis as in-person care. If we find an underpayment, we follow up with the payer and appeal when needed.',
     "<circle cx='12' cy='9' r='5'/><path d='M9 14v7h6v-7'/>"),
    ('Anesthesia, Radiology, Emergency Medicine and Pathology', 'Surprise billing protections limit what out-of-network providers can charge patients for covered emergency services and certain services at in-network facilities. We submit claims, review payer payments and prepare eligible disputes for negotiation or independent dispute resolution. New Hampshire’s state process applies to qualifying claims.',
     "<path d='M12 3v18M3 12h18'/><circle cx='12' cy='12' r='9'/>"),
    ('Family Practice and Primary Care', 'Insurers subject to New Hampshire’s managed care law have 30 calendar days to credential primary care physicians after receiving a complete application. We bill preventive visits, evaluation and management (E/M) visits and chronic care management services across New Hampshire Medicaid plans, Medicare and commercial insurers.',
     "<circle cx='8' cy='8' r='3'/><circle cx='17' cy='9' r='2.5'/><path d='M2 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><path d='M14 15c2.8 0 6 1.5 6 5'/>"),
    ('Internal Medicine', 'We code office visits and chronic care management services according to the patient’s plan. When a Medicare Advantage plan requires prior authorization, we check it before the service and flag missing or mismatched approvals before we submit the claim.',
     "<path d='M6 3v6a6 6 0 0 0 12 0V3'/><path d='M12 15v2a4 4 0 0 0 8 0v-2'/><circle cx='20' cy='13' r='2'/>"),
    ('Urgent Care', 'Walk-ins give your front desk less time to check coverage. We verify eligibility at check-in and submit clean claims within 24 to 48 hours of charge capture.',
     "<circle cx='12' cy='13' r='8'/><path d='M12 9v4l2.5 2'/><path d='M9 2h6'/>"),
    ('Small Practices', 'Solo providers and small groups work with the same billing team. You pay 3-7% of net collections, with no setup fees and month-to-month terms.',
     "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/>"),
]

VS_H = 'Outsource Medical Billing in New Hampshire for <span>Less Than One In-House Biller</span>'
VS = [
    ('Cost', '$120,000 per biller, fully loaded', '3–7% of net collections'),
    ('Clean claim rate', '82–86% (industry average)', '98.5% first pass'),
    ('Days in A/R', '45+', '30 or fewer'),
    ('Adding a specialty or state', 'Hire and train: 8–12 weeks', 'Same day'),
    ('Commitment', 'Salary, benefits, software', 'Month-to-month'),
]

RES_H = 'Results From <span>Practices Like Yours</span>'
RESULTS = [
    ('C&CCC', '$160K', '$1.5M+', 'Monthly collections grew from $160K to more than $1.5M (838%), with a 94% clean claim rate'),
    ('EHP LLC (home health)', '$5K', '$50K', 'Monthly collections grew from $5K to $50K, with a 95% collection ratio, 87% fewer denials and 59% fewer days in A/R'),
]
RES_NOTE = 'Results from MedCare MSO clients outside New Hampshire. ' + a('https://medcaremso.com/case-studies/', 'Read the case studies') + '.'

SW_H = 'Switching Billing Companies <span>Without Losing Your Old A/R</span>'
SW_P = 'Changing your medical billing company in New Hampshire shouldn’t stall your cash flow. Here’s how the move works:'
SWITCH = [
    ('Audit:', 'Our team reviews 90 days of claims and remittances. This is how we let you know what’s unpaid, overdue or close to a filing deadline.'),
    ('Connect:', 'We alleviate the stress of switching tools by working within the EHR and practice management system your team is already using.'),
    ('Set Up Payers:', 'Our billing team confirms your enrollment and checks that electronic remittance advice (ERA) and electronic fund transfers (EFT) are set up with each payer.'),
    ('Go Live:', 'Your practice can start billing with MedCare MSO in as little as 14 days. However, timing varies with practice size. Larger multispecialty groups may need a few more weeks.'),
]
SW_END = 'Importantly, we don’t overlook your old A/R. Our ' + a(M + 'services/ar-recovery-services/', 'A/R recovery') + ' team works with your previous biller’s open claims alongside your new ones, on the same month-to-month contract.'

AREA_H = 'Serving Practices from Nashua <span>to the North Country</span>'
PLACES = ['Manchester', 'Nashua', 'Concord', 'Derry', 'Dover', 'Rochester', 'Salem', 'Portsmouth', 'Keene', 'Lebanon',
          'The Lakes Region', 'North Country']
STATES_URL = 'https://medcaremso.com/states/'

FAQ = [
    ('How much do your medical billing services in New Hampshire cost?', 'Most practices pay 3% to 7% of net collections, depending on specialty, claim volume and payer mix. You pay only after payers pay. There\'s no setup fee and no software charge, and the free revenue audit is the first step toward your quote.'),
    ('Do you bill NH Medicaid, Medicare and Anthem?', 'Yes. We bill fee-for-service NH Medicaid through MMIS, all three Medicaid health plans, Medicare through National Government Services, Medicare Advantage plans, Anthem Blue Cross and Blue Shield of NH, Harvard Pilgrim and the other commercial plans your patients carry. For practices near the border, we also bill MassHealth and Vermont Medicaid.'),
    ('Will we have to change our EHR or practice management system?', 'No. We work inside your current system, including athenahealth, eClinicalWorks, AdvancedMD, NextGen, Tebra and Epic. Your staff keeps its workflow, and your data stays where it is.'),
    ('What happens to the claims our current biller hasn\'t collected?', 'We work them. During onboarding, your previous biller\'s open A/R runs alongside your new claims, starting with the ones closest to a filing or appeal limit, so nothing ages out while you switch.'),
    ('Who will we work with, and how fast do you respond?', 'You get a dedicated billing manager who knows your practice and your payers. Requests get a response within 12 hours, and you see your collections, denials and A/R in regular reports.'),
    ('How do you protect our patient data?', 'We sign a Business Associate Agreement before we see any data. MedCare MSO is HIPAA-compliant and HITRUST, SOC 2 and PCI DSS certified.'),
    ('Do we have to sign a long-term contract?', 'No. Month-to-month contracts are available. We keep your business by collecting for you, not by locking you in.'),
    ('Can you get our new providers credentialed and billing quickly?', 'Yes. We start with NH Medicaid enrollment, then credential with the three health plans, Medicare and your commercial insurers. New Hampshire insurers must finish within 30 or 45 days of a complete application, and we send complete ones. Where NH law allows billing while credentialing is pending, we use it.'),
    ('How should we compare medical billing companies in New Hampshire?', 'Ask each company to name the 120-day filing limit for AmeriHealth Caritas NH, NH Healthy Families and WellSense. Ask whether it claims prompt-pay interest from late insurers, and whether it tracks credentialing against NH\'s 30- and 45-day deadlines. Then compare pricing, contract terms and EHR fit. The right medical billing company in New Hampshire answers all of it in writing, and our answers are on this page.'),
]


# ---------------------------------------------------------------- helpers
def btn(text, href=DEMO):
    return me.btn(text, href)


def white(e):
    for bp in ALL_BP:
        add_css_bp(e, bp, 'color: var(--PureWhite) !important;')
    return e


def h3(t, css='', **bp):
    return h(t, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35; {css}', **bp)


def small(t, css='', **bp):
    return p(t, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS + ' ' + css, **bp)


def check_dot(bg='var(--HealthGreen)', size=22):
    return div([], f'flex: 0 0 {size}px; width: {size}px; height: {size}px; border-radius: 50%; background: {bg}; position: relative; '
                   f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(CHECK)} center / {size - 8}px {size - 8}px no-repeat; }}')


# ---------------------------------------------------------------- sections
def stats_section():
    """Stats and the 1.5% late-claim strip merged into one white card on light blue."""
    cells = [div([p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 1.9rem;'),
                  p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')],
                 'width: 100%; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 10px; padding: 8px 12px; '
                 + ('' if k == 0 else 'border-left: 1px solid var(--LightSkyBlue);'),
                 tablet='border-left: 0;')
             for k, (n, l) in enumerate(STATS)]
    grid = div(cells, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; padding: 34px 28px 30px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr)); row-gap: 28px;', mobile='padding: 26px 14px;')
    badge = div([p('1.5%', 'color: var(--PureWhite); font-size: 1.5rem; font-weight: 700; line-height: 1;'),
                 p('a month', 'color: var(--PureWhite); font-size: 12px; font-weight: 500; letter-spacing: .06em; text-transform: uppercase;')],
                'flex: 0 0 auto; width: auto; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 14px 18px; border-radius: 14px; '
                'background: var(--HealthGreen);')
    text = p(f'<strong>{LATE_BADGE}</strong> {LATE_P}', f'flex: 1 1 0; min-width: 0; width: auto; color: var(--DarkGray); font-size: 1.05rem; line-height: 1.6; '
                                                         f'& strong {{ color: {NAVY}; font-weight: 600; }}', tablet='text-align: center;')
    b = btn('Check My Late Claim')
    add_css(b, 'align-self: center;')
    strip = div([badge, text, b], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 26px; padding: 22px 28px; '
                                  'background: var(--LightGreenBackground); border-top: 1px solid var(--PastelGreen);',
                tablet='flex-direction: column; text-align: center; gap: 16px;')
    card = div([grid, strip], 'width: 100%; display: flex; flex-direction: column; border-radius: 22px; overflow: hidden; background: var(--PureWhite); '
                              'box-shadow: 0 16px 40px rgba(15, 45, 78, 0.08); border: 1px solid var(--LightSkyBlue);')
    return section([card], 'background-color: var(--AzureMist);')


def services_section():
    cards = []
    for k, (t, b, icon) in enumerate(SVC):
        bgc, accent = me.PASTEL[k % 3]
        cards.append(div([me.icon_tile(icon, accent, 48), h3(t), small(b)],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(SVC_H), intro(SVC_P, 'width: 80%; text-align: center; ' + LINKS), grid], 'background-color: var(--BackGround);')


def payers_section():
    items = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 46), div([h3(t), small(b)], 'display: flex; flex-direction: column; gap: 6px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 20px; border-radius: 16px; '
                 'background: var(--PureWhite); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER) for t, b, icon in PAYERS]
    text = div(items, 'width: 60%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    pic = div([image(DOCTOR_IMG, 'MedCare MSO billing specialist for New Hampshire payers', ())],
              'width: 36%; display: flex; justify-content: center;', tablet='display: none;')
    add_css(pic['elements'][0], 'width: 100%; max-width: 420px; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;')
    return section([h2(PAY_H), intro(PAY_P, 'width: 80%; text-align: center;'), row], 'background-color: var(--AzureMist);')


def deadlines_section():
    cards = []
    for dl, rule, we in DEADLINES:
        cards.append(div([
            p(dl, f'color: {NAVY}; font-size: 1.2rem; font-weight: 700; line-height: 1.3;'),
            div([p('What the rule says', f'{LABEL} color: #8A97A6;'), small(rule)], 'display: flex; flex-direction: column; gap: 4px;'),
            div([check_dot(), div([p('What we do', f'{LABEL} color: var(--HealthGreen);'),
                                   p(we, f'color: {NAVY}; font-size: 14.5px; font-weight: 500; line-height: 1.55;')],
                                  'display: flex; flex-direction: column; gap: 4px;')],
                'margin-top: auto; display: flex; flex-direction: row; align-items: flex-start; gap: 10px; padding: 14px; border-radius: 12px; '
                'background: var(--LightGreenBackground);'),
        ], 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 24px 22px; border-radius: 18px; background: var(--PureWhite); ' + HOVER))
    cta = div([white(p(f'<strong>{DL_CTA}</strong>', 'font-size: 1.25rem; line-height: 1.45; & strong { font-weight: 600; }')),
               btn('Audit My Claims Against NH Deadlines')],
              'width: 100%; display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 18px; padding: 28px; '
              'border-radius: 18px; border: 1px dashed rgba(255, 255, 255, 0.55); background: rgba(255, 255, 255, 0.08); grid-column: span 2;',
              tablet='grid-column: span 2; align-items: center; text-align: center;', mobile_extra='grid-column: span 1;')
    grid = div(cards + [cta], 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px; align-items: stretch;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    head = h2(DL_H)
    add_css(head, '& span { color: var(--SkyBlue) !important; }')
    white(head)
    return section([head, grid], 'background-color: var(--DeepSkyBlue);')


def steps_section():
    steps = []
    for k, (t, b) in enumerate(STEPS, 1):
        last = k == len(STEPS)
        steps.append(div([
            div([p(f'{k}', 'color: var(--PureWhite); font-size: 1.1rem; font-weight: 700;')],
                'flex: 0 0 52px; width: 52px; height: 52px; border-radius: 50%; background: var(--DeepSkyBlue); display: flex; align-items: center; '
                'justify-content: center; position: relative; z-index: 1; box-shadow: 0 0 0 6px var(--AzureMist);'),
            div([h3(t, 'font-size: 1.2rem;'), small(b)], 'display: flex; flex-direction: column; gap: 8px; padding: 22px 24px; border-radius: 16px; '
                                                          'background: var(--PureWhite); border: 1px solid var(--Lightgray); width: 100%; ' + HOVER),
        ], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 22px; position: relative; '
           + ('' if last else '&::before { content: ""; position: absolute; left: 25px; top: 52px; bottom: -22px; width: 2px; background: var(--SkyBlue); }'),
           mobile='gap: 14px;'))
    timeline = div(steps, 'width: 58%; display: flex; flex-direction: column; gap: 22px;', tablet='width: 100%;')
    pic = div([image(STEPS_IMG, 'Five steps of NH Medicaid care management billing', ())],
              'width: 38%; display: flex; justify-content: center; position: sticky; top: 120px;',
              tablet='width: 55%; position: static;', mobile_extra='display: none;')
    add_css(pic['elements'][0], 'width: 100%; max-width: 480px; height: auto;')
    row = div([timeline, pic], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column-reverse; align-items: center; gap: 28px;')
    return section([h2(STEP_H), intro(STEP_P), row], 'background-color: var(--PureWhite);')


def rural_section():
    cards = [div([me.icon_tile(icon, 'var(--HealthGreen)', 50), h3(t, 'font-size: 1.25rem;'), small(b)],
                 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px 28px; border-radius: 20px; background: var(--PureWhite); '
                 'border: 1px solid var(--Lightgray); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 24px 20px;')
             for t, b, icon in RURAL]
    grid = me.card_grid(cards, 2)
    cta = div([p(f'<strong>{RURAL_CTA}</strong>', f'color: {NAVY}; font-size: 1.1rem; line-height: 1.5; & strong {{ font-weight: 600; }}',
                 tablet='text-align: center;'), btn('Talk to Our Billing Team')],
              'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 20px; padding: 20px 26px; '
              'border-radius: 16px; background: var(--AzureMist); border: 1px dashed var(--SkyBlue);', tablet='flex-direction: column;')
    return section([h2(RURAL_H), intro(RURAL_P, 'width: 70%; text-align: center; ' + LINKS), grid, cta], 'background-color: var(--BackGround);')


def fit_section():
    cards = [div([div([me.icon_tile(icon, 'var(--AzureMist)', 46, '#0367A1'), h3(t)], 'display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                  small(b)],
                 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px; border-radius: 18px; background: var(--PureWhite); '
                 'box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER) for t, b, icon in FIT]
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(FIT_H), intro(FIT_P), grid], 'background-color: var(--AzureMist);')


VS_COLS = 'display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr) minmax(0, 1.2fr);'


def vs_section():
    cell = 'padding: 18px 22px; display: flex; align-items: center; gap: 10px;'
    head = div([p('', ''), p('In-house billing', f'{cell} color: {NAVY}; font-weight: 600; background: var(--BackGround); border-radius: 14px 14px 0 0;'),
                p('MedCare MSO', f'{cell} color: var(--PureWhite); font-weight: 600; background: var(--DeepSkyBlue); border-radius: 14px 14px 0 0;')],
               VS_COLS + ' column-gap: 14px;', mobile_extra='display: none;')
    rows = []
    for k, (lbl, inh, mso) in enumerate(VS):
        last = k == len(VS) - 1
        rows.append(div([
            p(lbl, f'{cell} color: {NAVY}; font-weight: 600; border-top: 1px solid var(--Lightgray);', mobile_extra='padding: 14px 16px 4px; border-top: 0;'),
            p(inh, f'{cell} color: var(--DarkGray); background: var(--BackGround);' + (' border-radius: 0 0 14px 14px;' if last else ''),
              mobile_extra='padding: 6px 16px; border-radius: 10px; &::before { content: "In-house: "; font-weight: 600; }'),
            div([check_dot('rgba(255, 255, 255, 0.22)'), p(mso, 'color: var(--PureWhite); font-weight: 600;')],
                f'{cell} background: var(--DeepSkyBlue);' + (' border-radius: 0 0 14px 14px;' if last else ''),
                mobile_extra='padding: 10px 16px; border-radius: 10px;'),
        ], VS_COLS + ' column-gap: 14px;', mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 6px; padding-bottom: 12px; '
                                                         'border-bottom: 1px solid var(--Lightgray);'))
    table = div([head] + rows, 'width: 100%; display: flex; flex-direction: column; padding: 26px; border-radius: 22px; background: var(--PureWhite); '
                               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);', mobile='padding: 16px;')
    return section([h2(VS_H), table, btn('Get My Pricing Estimate')], 'background-color: var(--PureWhite);')


def results_section():
    cards = []
    for name, before, after, text in RESULTS:
        cards.append(div([
            white(p(name, 'font-size: 1.1rem; font-weight: 600;')),
            white(p('Monthly collections', f'{LABEL} opacity: .8;')),
            div([white(p(before, 'font-size: 1.4rem; font-weight: 500; opacity: .75;')), white(p('&rarr;', 'font-size: 1.4rem;')),
                 white(p(after, 'font-size: 2.6rem; font-weight: 700; line-height: 1;', mobile='font-size: 2.1rem;'))],
                'display: flex; flex-direction: row; align-items: baseline; gap: 12px;'),
            p(text, f'color: {NAVY}; font-size: 15px; line-height: 1.6; padding: 16px 18px; border-radius: 12px; background: var(--PureWhite);'),
        ], 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px 28px; border-radius: 22px; '
           'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, #13314F 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.22); ' + HOVER,
           mobile='padding: 24px 20px;'))
    note = p(RES_NOTE, 'color: var(--DarkGray); font-size: 14px; text-align: center; ' + LINKS)
    return section([h2(RES_H), me.card_grid(cards, 2), note], 'background-color: var(--AzureMist);')


def switch_section():
    items = [div([p(f'{k:02d}', 'flex: 0 0 auto; width: 40px; height: 40px; border-radius: 50%; background: var(--HealthGreen); color: var(--PureWhite); '
                                'display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 600;'),
                  p(f'<strong>{lead}</strong> {b}', f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; & strong {{ color: {NAVY}; font-weight: 600; }}')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                 'background: var(--PureWhite); ' + HOVER) for k, (lead, b) in enumerate(SWITCH, 1)]
    text = div([h2(SW_H, 'text-align: start;', tablet='text-align: center;'),
                p(SW_P, 'color: var(--DarkGray); line-height: 170%;', gclasses=(TEXT,), tablet='text-align: center;')] + items +
               [p(SW_END, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,)), btn('Plan My Switch')],
               'width: 56%; display: flex; flex-direction: column; align-items: flex-start; gap: 14px;', tablet='width: 100%; align-items: center;')
    pic = div([image(SWITCH_IMG, 'Switching medical billing companies in New Hampshire', ())], 'width: 40%; display: flex; justify-content: center;',
              tablet='width: 55%;', mobile='width: 85%;')
    add_css(pic['elements'][0], 'width: 100%; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], 'background-color: var(--LightGreenBackground);')


def cities_section(ca_sec):
    """California photo-card city grid (245b176), as on Alaska / Kentucky; photos are placeholders until NH photos are uploaded."""
    sec = ca_sec
    set_text(find(sec, '226f454'), 'Serving Practices from Nashua to the North Country')
    sec['elements'] = [e for e in sec['elements'] if e['id'] not in ('52b0c66', '8e9b4d9')]   # no intro line in the doc; own button below
    grid = find(sec, '1293631')
    tpl = grid['elements'][0]
    cards = []
    for k, place in enumerate(PLACES):
        card = copy.deepcopy(tpl)
        img, label = card['elements']
        label['settings']['paragraph']['value'] = place
        src = img['settings']['image']['value']['src']['value']
        src['id']['value'] = CITY_IMG[k]
        src['alt'] = {'$$type': 'string', 'value': place}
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
    sec['elements'].append(btn('See All States', STATES_URL))
    add_css(sec, 'background-color: var(--AzureMist);')
    return sec


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4128)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {NH_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing New Hampshire'))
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

    # where practices lose revenue: California numbered cards on white, hover
    lose = CA['242f0fb']
    for card, (t, b) in zip(find(lose, '2264b96')['elements'], LOSE):
        card['elements'][0]['settings']['title_text'] = t
        card['elements'][1]['settings']['paragraph']['value'] = b
        add_css(card, HOVER)
    add_css(lose, 'background-color: var(--PureWhite);')
    add_css(find(lose, 'e6b3a4a'), 'width: 75%; text-align: center;')
    add_css_bp(find(lose, 'e6b3a4a'), 'tablet', 'width: 100%;')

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
                               'settings': {'html': LINK_JS.replace('ma-links', 'nh-links'), '_css_classes': 'nh-links'}})

    page = [CA['d8ac86e'], stats_section(), lose, services_section(), payers_section(), deadlines_section(),
            steps_section(), rural_section(), fit_section(), vs_section(), results_section(), switch_section(), cities_section(CA['245b176']),
            CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'TMHP', 'Alabama', 'Missouri', 'Wisconsin', 'Maine', 'Montana', 'IPA ', 'CMIA', 'Hampahsire']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'nh_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
