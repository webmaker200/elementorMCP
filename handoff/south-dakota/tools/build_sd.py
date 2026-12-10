"""Build the South Dakota state page from the content doc "Medical Billing Services in South Dakota".

Layouts follow the doc's screenshots; the copy is the doc's own text.
  hero (copy + audit form)                           <- California d8ac86e            (image13)
  "What makes us the leading..." 4 badges            new                              (no screenshot)
  Medicaid referral rules: 4 icon cards              new                              (image17)
  rule-holds-payment table: when / what / clock      new                              (image12)
  denial review CTA bar (inside the rule section)    new                              (image16)
  six-month filing deadline: 3 pastel cards          new                              (image2)
  2027 expansion changes: 3 stat chips + 2 cards     new                              (image6)
  insurance laws: 4 numbered cards                   <- California 242f0fb            (image9)
  takebacks CTA bar (inside the insurance laws)      new                              (image8)
  billing and coding services: 8 numbered cards + quote bar   new                     (image15)
  how our services work: 6 steps + hub diagram       new (hub: tools/make_hub.py)     (image14)
  payers we bill: 3 icon rows + doctor image         new                              (image7)
  why choose MedCare MSO: 5 cards + button           new                              (image3)
  specialties (heading + intro + grid)               <- California ce0a3b8            (image1/4)
  testimonials, FAQ (6), bottom CTA                  <- California 5f5a6aed, d303d44; Texas b7c86b8
Writes ../build/sd_data.json; deploy with deploy_sd.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, h2, image, x  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402  (h3 / small / check_dot / white helpers)

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-south-dakota'
M = 'https://medcaremso.com/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
SD_HERO = 376853          # placeholder until a South Dakota banner is uploaded
SD_THUMB = None
HUB_IMG = 412480          # sd-billing-steps-hub.webp (tools/make_hub.py), 44 KB
DOCTOR_IMG = 412384       # medcare-doctor-blue-curve-transparent

TITLE = 'Medical Billing Services in South Dakota | MedCare MSO'
DESC = ('South Dakota medical billing services that clear Medicaid referrals, the six-month filing limit and 2026 recoupment rules '
        'before they cost you payment.')
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
h3, small, white, check_dot = nh.h3, nh.small, nh.white, nh.check_dot

# ---------------------------------------------------------------- copy (content doc, verbatim; "SD Medicare Portal" -> "SD Medicaid Portal")
TEXTS = {
    '9e08573': 'Medical Billing Services in South Dakota',
    '5813535': 'MedCare MSO’s medical billing services in South Dakota start with checking whether your patient needs a Medicaid Care Management referral. We verify required referrals before the visit and track Medicaid’s standard filing deadline of six months after the month of service. If a commercial insurer asks for money back, we check if South Dakota’s 18-month limit applies. From referral denials to late payments and credentialing holds, work with a medical billing company in South Dakota that follows up on what’s keeping your claims unpaid.',
    # insurance laws (California 242f0fb)
    'ae498ae': 'South Dakota Insurance Laws That Protect Your Payments',
    'e6b3a4a': 'South Dakota law sets limits on when insurers can take back a payment, how long they have to process a clean claim and when they must pay for covered visits during credentialing. It also requires an annual review of certain prior authorization rules. We verify the patient’s plan before applying these protections because the rules can differ for self-funded employer plans, Medicare and Medicaid.',
    '21d1d7c': 'Specialties We Support Across South Dakota',
    '8c643c4': 'FAQs',
    '497cf92': 'Work with a Medical Billing Company in South Dakota That Checks the Referral First',
    '58b14ce': 'MedCare MSO will look at your South Dakota claims, show you where your claims are stalling and explain what our medical billing services in South Dakota would change first.',
    '249933c': 'Schedule a Consultation',
}

LEAD_H = 'What Makes Us the Leading <span>Medical Billing Company in South Dakota</span>'
LEAD = [('Billing and RCM Professionals', "<circle cx='9' cy='8' r='3'/><circle cx='17' cy='9' r='2.5'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><path d='M15 14.5c2.8 0 6 1.7 6 5.5'/>"),
        ('Certified Coders (CPC/CCS)', "<circle cx='12' cy='9' r='5'/><path d='M8.5 13l-2 8 5.5-3 5.5 3-2-8'/>"),
        ('HIPAA-Compliant Operations', "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"),
        ('AI-Assisted Claim Scrubbing', "<path d='M12 3l1.8 4.2L18 9l-4.2 1.8L12 15l-1.8-4.2L6 9l4.2-1.8z'/><path d='M18 15l.9 2.1L21 18l-2.1.9L18 21l-.9-2.1L15 18l2.1-.9z'/>")]

REF_H = 'South Dakota Medicaid Pays Only <span>When the Referral Is Right</span>'
REF_P = 'South Dakota Medicaid pays providers fee-for-service, but patients in Care Management may need a referral from their assigned provider for certain services. If a required referral is missing or invalid, Medicaid can deny the claim. Our experts check referrals before the visit so your team has the time to fix any gaps while the standard six-month filing window is still open.'
REF = [
    ('Most Recipients Already Have a Care Management Provider', 'We use the SD Medicaid Portal to check whether the patient is enrolled in the Primary Care Provider program, Care Connect or BabyReady and who is assigned to their care. When a covering provider at the same clinic sees the patient for primary care, that can count as an in-house referral. An emergency department visit by a provider from that clinic doesn’t count as an in-house referral. We check whether the visit qualifies for a separate exemption.',
     "<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8'/>"),
    ('What a Valid Referral Has to Show', 'A ' + x('https://dss.sd.gov/docs/medicaid/providers/billingmanuals/General/Referrals.pdf', 'valid referral') + ' names the patient, the provider receiving the referral and the service or condition it covers. It also includes the referring provider’s name and NPI, the dates the referral covers, and a date and authorized signature. The referral can cover up to one year. We check those details at intake, confirm that the visit falls within the approved dates and track the filing deadline if a referral has to be obtained after the visit.',
     "<path d='M7 3h8l4 4v14H7z'/><path d='M10 12l2 2 4-4'/>"),
    ('Exempt Services and the Four-Visit Urgent Care Limit', 'Referral exemptions include qualifying emergency care, family planning, dental care, substance use disorder treatment, podiatry, chiropractic care, immunizations and outpatient mental health services. Medicaid also allows up to four medically necessary urgent care visits without a referral per patient from July 1 through June 30 in a nonemergency setting. We identify the patient’s visit count in the portal and apply the indicator for the submission method. On paper CMS-1500 claims, that generally means entering “U” or “2” in Box 10d.',
     "<circle cx='12' cy='13' r='8'/><path d='M12 9v4l2.5 2'/><path d='M9 2h6'/>"),
    ('IHS and Tribal 638 Referrals Go With the Claim', 'When an Indian Health Service (IHS) or Tribal 638 facility refers a patient to an outside specialist, we include the required referral information with the claim. If the patient qualifies for both Medicaid and IHS services and the providers have a signed care coordination agreement, eligible services can qualify for 100% federal funding to the state. Our team verifies the agreement and referral details before submission and helps participating providers keep the records needed for shared savings.',
     "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/><path d='M10 20v-5h4v5'/>"),
]

RULE_H = 'What MedCare MSO Does When a South Dakota <span>Medicaid Rule Holds Up Payment</span>'
RULES = [
    ('A referral is missing or has no referring NPI', 'Before the visit, we check the patient\'s Care Management assignment in the SD Medicaid Portal, capture the referral and count urgent care visits against the four-visit limit. After a denial, we add the referring NPI through the portal\'s Claims Work Queue when a valid referral exists. When none exists, we request one from the assigned provider and resubmit.',
     'Resubmit within 3 months of the denial. A late referral won\'t save a claim filed late.', "<path d='M7 3h8l4 4v14H7z'/><path d='M10 12h6M10 16h4'/>"),
    ('A claim nears the filing limit', 'We sort the work queue by month of service and send the claims closest to the end of their window first.',
     '6 months following the month of service', "<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/>"),
    ('A claim denies for other coverage', 'We pull the coordination of benefits (COB) report from the portal, bill the primary payer, then refile Medicaid with the primary EOB.',
     '6 months from the primary payer\'s payment or denial', "<path d='M4 7h16v5H4zM6 12v8h12v-8'/>"),
    ('An IHS-referred patient is seen', 'We confirm your care coordination agreement with the IHS facility, then submit the IHS or Tribal 638 referral with the claim.',
     'Standard Medicaid clocks', "<circle cx='9' cy='8' r='3'/><circle cx='17' cy='9' r='2.5'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/>"),
]
CLOCK = "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>"

DEN_H = 'Referral Denials Eating Into Your Medicaid Revenue?'
DEN_P = 'Send MedCare MSO last quarter’s SD Medicaid denials, and we’ll show which ones can still be fixed inside the filing window.'

FIL_H = 'South Dakota Medicaid’s <span>Six-Month Filing Deadline</span>'
FIL_P = 'South Dakota Medicaid generally gives you six months after the month of service to file. Under ' + x('https://sdlegislature.gov/Rules/Administrative/67:16:35:04', 'ARSD 67:16:35:04') + ', the Department of Social Services (DSS) must receive a completed claim by the deadline. If a referral or coverage issue comes to light after the window closes, fixing it only helps if the claim qualifies for a filing exception.'
FIL = [
    ('How South Dakota Counts the Filing Window', 'A March 3 visit and a March 28 visit have the same deadline. DSS must receive both completed claims by September 30. If a claim is rejected for missing information, we correct it and resubmit it. We prioritize claims by their filing deadline so there’s time to fix rejections before the window closes.',
     "<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/><path d='M8 15h3'/>"),
    ('Five Exceptions to the Standard Filing Deadline', 'DSS may waive or extend the standard deadline in five situations. An adjustment or void must reach DSS within three months of the original payment, and a previously denied claim must reach DSS within three months of denial. A claim may qualify for six months after an appeal established retroactive initial Medicaid eligibility or after you receive payment or a denial notice from Medicare or private insurance. The fifth exception lets DSS correct its own errors. We track the date that applies to each claim.',
     "<path d='M9 6h11M9 12h11M9 18h11'/><path d='M4 6h.01M4 12h.01M4 18h.01'/>"),
    ('When Other Insurance Pays First', 'South Dakota Medicaid is generally the payer of last resort. If a claim comes back because the patient has other coverage, we check the coordination of benefits information in the SD Medicaid Portal and bill the responsible insurer first. When we receive its payment or denial, we submit the Medicaid claim with the primary insurer’s explanation of benefits (EOB), when required. We count the six-month exception from when you receive the payment or denial notice.',
     "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/>"),
]

EXP_H = 'South Dakota Medicaid Expansion <span>Eligibility Changes in 2027</span>'
EXP_P = 'South Dakota voters rejected Amendment I on November 3, 2026, leaving Medicaid expansion in place. ' + x('https://dss.sd.gov/medicaid/HR1.aspx', 'Starting January 1, 2027') + ', federal law changes how far back Medicaid can cover care and how often the state reviews expansion eligibility. It also adds a work or community engagement requirement for expansion adults who are subject to it. We verify coverage before each visit so your front desk can address a lapse before you submit a claim.'
EXP_STATS = [('1 month', 'Retroactive coverage for expansion applicants, down from three months'),
             ('Every 6 months', 'Eligibility reviews for most expansion adults'),
             ('80 hours', 'Of qualifying activity in a month for adults subject to community engagement')]
EXP = [
    ('Retroactive Coverage Drops to One Month', 'SD Medicaid can currently cover eligible care up to three months before a patient applies. Starting January 1, 2027, that drops to one month for expansion applicants and two months for other applicants. If a visit falls outside that window, Medicaid may leave it unpaid. We flag inactive coverage the same day so your front desk can help the patient take the next step while the visit may still qualify for coverage.',
     "<path d='M4 12a8 8 0 1 0 2.3-5.7'/><path d='M4 4v5h5'/><path d='M12 8v4l3 2'/>"),
    ('Eligibility Reviews Move to Every Six Months', 'South Dakota will review most expansion adults’ eligibility every six months. The state identifies American Indians and Alaska Natives, including people eligible for Indian Health Service, as exempt from the more frequent reviews. Adults subject to the separate community engagement rule can generally meet it through 80 hours of qualifying activity in a month. For current members subject to the rule, the state checks compliance at their first renewal initiated after January 1, 2027. We verify eligibility before each visit and flag coverage changes for your front desk.',
     "<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/><path d='M9 15l2 2 4-4'/>"),
]

LAWS = [
    ('An 18-Month Limit on Insurer Takebacks', 'For covered medical services provided on or after July 1, 2026, ' + x('https://mylrc.sdlegislature.gov/api/Documents/306310.pdf', 'HB 1292') + ' generally gives insurers 18 months from the original payment date to take back a payment or reverse a paid claim. The insurer must explain the reason in writing. The rule also covers deductions from future payments and bars added fees, penalties or interest on refunds under the law. Exceptions include fraud, duplicate payments and certain adjustments involving another payer. We check the service date, payment date, plan type and written notice before you refund a payment.'),
    ('Credentialing Delays Still Get Paid', 'An insurer must send a credentialing application within 10 business days of a request unless the form is publicly available online under South Dakota\'s ' + x('https://sdlegislature.gov/Statutes/58-17-150', 'credentialing law') + '. It must flag an incomplete application within 30 days and generally decide on a complete one within 90 days, with additional time allowed for special review. We hold claims for covered visits during credentialing and submit them once the provider receives approval. The insurer’s filing window for those claims starts when the provider receives the approval notice.'),
    ('30 Days for Clean Electronic Claim', 'Insurers subject to ' + x('https://sdlegislature.gov/Statutes/58-12-20', 'South Dakota’s prompt-payment law') + ' have 30 calendar days after receipt to pay, deny or settle a clean electronic claim and 45 calendar days for a clean paper claim. If the insurer needs more information to process an otherwise clean claim, it must explain what it needs within 30 calendar days of receiving the claim. You then have 30 days from receipt of that request to respond. We track both deadlines and follow up when a claim is still open.'),
    ('Prior Authorization Lists Now Get an Annual Review', 'Since July 1, 2026, South Dakota has required insurers and utilization review organizations subject to HB1199 to review applicable prior authorization requirements each year. They must drop a requirement when approvals are so routine that keeping it no longer justifies the administrative cost through better care or lower spending. They also report what they reviewed, removed and kept to the Division of Insurance. Before a scheduled service, we check the plan’s current requirements and ' + a(M + 'ai-eco-system/ai-authorization-verification/', 'request authorization') + ' when needed.'),
]

SVC_H = 'Medical Billing and Coding Services <span>for South Dakota Practices</span>'
SVC_P = 'Our medical billing services in South Dakota handle the full revenue cycle for your practice, from checking coverage before the visit to following up on unpaid claims. We work with South Dakota Medicaid, Original Medicare through Noridian, commercial plans such as Wellmark, Avera and Sanford, and workers’ compensation insurers. We check each payer’s requirements so your team knows what to submit, when to follow up and what payment to expect.'
SVC = [
    ('Eligibility and Referral Verification', 'Before the appointment, our team ' + a(M + 'guide/eligibility-verification-guide-for-fewer-front-desk-surprises/', 'verifies the patient’s eligibility and benefits') + ' for the planned date of service. The SD Medicaid Portal shows whether the patient has an assigned Care Management Provider. If the service requires a referral, we check that it covers the visit, is still valid and includes the referring provider’s National Provider Identifier (NPI). Your front desk gets an alert if anything is missing.',
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"),
    ('Coding and Charge Capture', 'The visit note tells our certified coders which services were performed and which diagnoses support them. They ' + a(M + 'ai-eco-system/ai-medical-coding/', 'check CPT, HCPCS and ICD-10-CM codes') + ' and apply modifiers based on the documentation and the payer’s billing rules. During charge capture, our team compares completed visits with entered charges to catch services that haven’t made it onto a claim.',
     "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M13.5 5l-3 14'/>"),
    ('Claim Scrubbing and Submission', 'A South Dakota Medicaid claim can come back if the rendering provider isn’t enrolled or the prior authorization number doesn’t match the approval. Before submission, our claim scrub checks provider enrollment, the authorization number and the referring NPI where required. The team also checks timely filing so there’s room to correct a rejection and resubmit.',
     "<path d='M4 5h16l-6 8v6l-4-2v-4z'/>"),
    ('Denial Management and Appeals', 'The denial reason determines the next step. A billing error calls for a corrected claim. If the payer’s decision appears wrong, our ' + a(M + 'services/denial-management-services/', 'denial management team') + ' gathers the records and prepares the appeal. South Dakota Medicaid may extend its standard filing window if it receives the claim within three months of the prior denial. For commercial claims, we track the appeal deadline set by the plan.',
     "<path d='M7 3h8l4 4v14H7z'/><path d='M10 13l4 4M14 13l-4 4'/>"),
    ('Payment Posting and Recoupment Review', 'Each ' + a(M + 'ai-eco-system/ai-payment-posting/', 'remittance advice') + ' shows how the payer processed your claims, including payments, adjustments and deductions. During payment posting, our team compares the allowed amount with your expected reimbursement and flags differences for follow-up. If an insurer takes back a prior payment through an offset, we check the service date, original payment date, plan type and written notice to see whether South Dakota’s 18-month recoupment limit applies.',
     "<rect x='3' y='6' width='18' height='12' rx='2'/><circle cx='12' cy='12' r='2.5'/>"),
    ('A/R Follow-Up by Payer Deadlines', 'An older claim may still have time left, while a newer denial could be close to its appeal deadline. Our A/R team prioritizes claims by the next action due. South Dakota Medicaid generally allows six months after the month of service for initial filing. Insurers subject to the state’s prompt-payment law have 30 calendar days to act on clean electronic claims and 45 calendar days for clean paper claims. Workers’ compensation has a 30-day response window for properly submitted medical bills. Balances older than 120 days go to our ' + a(M + 'ar-recovery-services/', 'A/R recovery team') + ' for review.',
     "<path d='M3 17l6-6 4 4 8-8'/><path d='M15 7h6v6'/>"),
    ('Credentialing and South Dakota Medicaid Enrollment', 'When a new provider joins your practice, our ' + a(M + 'services/medical-credentialing-services/', 'credentialing team') + ' tracks South Dakota Medicaid enrollment and commercial credentialing in parallel. For insurers subject to state law, we monitor the 30-day deadline to flag incomplete applications and the 90-day decision window for complete ones, subject to special review. The filing clock for eligible claims held during credentialing starts when the provider receives the approval notice. That’s when we release those claims for submission.',
     "<circle cx='12' cy='9' r='4'/><path d='M8 13l-2 8 6-3 6 3-2-8'/>"),
    ('Workers’ Compensation Billing', 'South Dakota’s workers’ compensation fee schedule uses Relative Values for Physicians units and state conversion factors for service prices under its standard formula. Our team checks the maximum reimbursement, submits the bill with supporting records and tracks the ' + x('https://sdlegislature.gov/Statutes/62-4-1.1', 'employer’s 30-day window to pay') + ', deny or request more information. If a bill remains disputed, we help prepare the records for the applicable state review process.',
     "<path d='M14 4l6 6-9 9H5v-6z'/><path d='M12 6l6 6'/>"),
]
QUOTE_H = 'Need Billing That Already Knows South Dakota’s Rules?'
QUOTE_P = 'Tell us your specialty, payer mix and claim volume and we’ll scope the work.'

WORK_H = 'How Our Medical Billing Services <span>Work in South Dakota</span>'
WORK_P = 'Your billing starts with a review of your payer mix and open claims. From there, each step has its own check, from Medicaid referrals before the visit to insurer takebacks after payment.'
WORK = [
    ('Billing review and onboarding:', 'We review your payer mix and open A/R, confirm your South Dakota Medicaid enrollment and portal access, and show you where payments stall, starting with a free claim review.'),
    ('Eligibility and referral verification:', 'Before each visit, we confirm active coverage, primary payer, and funding source; flag expansion adults nearing renewal, and ensure the Care Management referral is on file.'),
    ('Coding and charge capture:', 'Certified coders assign CPT, HCPCS and ICD-10-CM codes under the latest payer’s rules including DSS updates and reconcile each day’s encounters against charges.'),
    ('Scrub and submit:', 'Each claim is checked for the referring NPI, a matching prior authorization number, rendering provider enrollment and its filing deadline before it goes out electronically.'),
    ('Post payments and audit takebacks:', 'We post weekly Medicaid remittances and commercial payments line by line, and test every recoupment against South Dakota’s 18-month limit and the plan type.'),
    ('Work denials and A/R, then report:', 'Denials and open claims are worked by each payer’s deadline, and you get a monthly report on denials, A/R aging and takebacks by payer.'),
]

PAY_H = 'The South Dakota <span>Payers We Bill</span>'
PAY_P = 'Your practice may see different carriers. A policy change at an insurer you bill often can trigger the same denial across several claims. Our team tracks those updates and adjusts your claim checks before the next batch goes out.'
PAYERS = [
    ('Wellmark, Avera and Sanford', 'Wellmark Blue Cross and Blue Shield of South Dakota accounted for about 69% of comprehensive group premiums in the state’s 2024 report for health insurers. In the 2025 comprehensive individual market, Avera Health Plans led with 39.5% of premiums, followed by Sanford Health Plan at 33.6%. When a carrier changes a billing policy, our team updates the claim edits for that plan so the same issue doesn’t affect a batch of claims.',
     "<rect x='3' y='7' width='18' height='13' rx='2'/><path d='M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2'/>"),
    ('Individual Health Plans Vary by County', 'For 2027, South Dakota lists Avera Health Plans, Sanford Health Plan and Wellmark in its individual health insurance market. Wellmark offers individual plans in select counties. When a patient switches plans at the start of the year, their insurance card on file may still show last year’s coverage. Before the visit, our team verifies the plan that’s active on the date of service and checks whether your provider is in that plan’s network.',
     "<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>"),
    ('Original Medicare through Noridian', 'Noridian processes South Dakota’s Original Medicare Part A and Part B claims as the Jurisdiction F contractor. Our team checks applicable local coverage determinations (LCDs) for coverage and documentation requirements. For patients with both Medicare and South Dakota Medicaid, we bill Medicare first. When a Care Connect crossover claim requires an individual ordering or referring provider’s NPI, we check that the claim includes it so Medicaid can process its share.',
     "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>"),
]
PAY_END = 'Billing a payer we haven’t named? Ask how we’d handle your payer mix.'

WHY_H = 'Why South Dakota Practices <span>Choose MedCare MSO</span>'
WHY_P = 'Outsourcing medical billing services in South Dakota should take work off your staff. It should not add a system to learn or a fixed cost to cover before results show up. These are the terms every practice gets from its first week with us. You see what we find and fix so the decision to stay with us rests on your own numbers.'
WHY = [
    ('Keep Your EHR and Workflow', 'We bill from the EHR and practice management system you already use. Your providers keep documenting the way they do now, and your front desk gets referral and eligibility flags instead of new software to learn.',
     "<rect x='3' y='4' width='18' height='12' rx='2'/><path d='M8 20h8M12 16v4'/>"),
    ('Pay Only on What We Collect', 'Our fee is a percentage of what we collect for you, with no setup fees or software costs. The rate depends on your specialty, claim volume and payer mix, and we quote it after reviewing your claims.',
     "<circle cx='12' cy='12' r='9'/><path d='M14.5 9.5c-.5-1-1.5-1.5-2.5-1.5-1.5 0-2.5.8-2.5 2s1 1.7 2.5 2 2.5.8 2.5 2-1 2-2.5 2c-1 0-2-.5-2.5-1.5'/><path d='M12 6.5V8M12 16v1.5'/>"),
    ('Monthly Reports by Payer', 'Every month you see denials, A/R aging and takebacks broken out by payer, including South Dakota Medicaid, Wellmark, Avera and Sanford, so you know where money is stalling and what\'s being done about it.',
     "<path d='M4 20V10M10 20V4M16 20v-7M22 20H2'/>"),
    ('A Free Claim Review First', 'Before you commit, we review your recent South Dakota claims and show where payments are stalling, from referral denials to recoupments, so you can judge the fit on your own data.',
     "<circle cx='11' cy='11' r='7'/><path d='M20 20l-4-4'/><path d='M8 11l2 2 4-4'/>"),
    ('Answers Within One Business Day', 'When you have a question about a claim or a report, a billing specialist replies within one business day.',
     "<path d='M4 4h16v12H8l-4 4z'/><path d='M9 9h6M9 12h4'/>"),
]

SPEC_P = 'A family practice in Sioux Falls may issue a Medicaid Care Management referral, while a specialist in Rapid City may need to verify that referral before seeing the patient. Services such as outpatient mental health, podiatry and anesthesiology can qualify for referral exemptions. Urgent care clinics have a separate rule to track: up to four medically necessary visits per patient without a referral in a nonemergency setting each July-June plan year. Our South Dakota medical billing services build those checks into your specialty’s workflow, from intake through claim submission.'
SPEC_END = 'Don’t see your specialty? ' + a(DEMO, 'Ask Us') + '.'

FAQ = [
    ('Can MedCare MSO bill South Dakota Medicaid for our practice?', 'Yes. We submit claims on your behalf under your practice’s South Dakota Medicaid enrollment and billing NPI. Your Provider Admin grants our team access to the tools we need in the SD Medicaid Portal. From there, we handle claim submission, status checks, corrections and follow-up. Your practice retains responsibility for the information submitted on its claims.'),
    ('How do you help prevent Medicaid referral denials?', 'Before the visit, our team checks the patient’s Care Management assignment in the SD Medicaid Portal. If the service requires a referral, we verify that it came from the appropriate provider, includes the referring provider’s NPI and covers the date of service. For urgent care, we check how many visits have already been billed toward the four-visit referral exemption per July-June plan year and apply the billing indicator when appropriate.'),
    ('How should we compare medical billing companies in South Dakota?', 'Ask how each company handles four situations your practice may face: a missing Care Management referral, a Medicaid filing deadline calculated from the month of service, a commercial insurer’s takeback under HB 1292 and claims held during credentialing. A billing review with MedCare MSO shows how our team handles each one and where your current claims need attention.'),
    ('Can you recover money a carrier took back after 18 months?', 'We can dispute the takeback if South Dakota’s 18-month limit applies. HB 1292 generally applies to covered medical services provided on or after July 1, 2026. The clock starts on the original payment date, and deductions from future payments count as takebacks. Our team checks the plan type, written reason and any exceptions before disputing the recovery. For takebacks covered by the law, we also check that the refund excludes added fees, penalties and interest.'),
    ('What happens to our claims while a new provider is being credentialed?', 'For insurers subject to South Dakota’s credentialing law, our team holds claims for covered visits during the credentialing period and submits them after the provider receives the approval notice. The notice starts the insurer’s filing window for those claims. During the review, we track the 10-business-day deadline to send an application when it isn’t publicly available online, the 30-day deadline to flag an incomplete application and 90-day decision window for a complete application, subject to special review. South Dakota Medicaid enrollment proceeds alongside commercial credentialing.'),
    ('How long does onboarding take, and do you work inside your EHR?', 'Onboarding starts with a review of your payer mix, open accounts receivable (A/R), South Dakota Medicaid enrollment and portal access. Your practice can go live in as little as 14 days, depending on your systems and claim volume. Our billing team works in your current EHR and practice management system, so your staff can keep its usual documentation workflow.'),
]


def btn(t, href=DEMO):
    return me.btn(t, href)


def grid(cards, cols, **bp):
    bp.setdefault('tablet', 'grid-template-columns: minmax(0, 1fr);')
    return div(cards, f'width: 100%; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 22px; align-items: stretch;', **bp)


def card(css, *kids, **bp):
    return div(list(kids), 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; ' + css + ' ' + HOVER,
               mobile='padding: 24px 20px;', **bp)


# ---------------------------------------------------------------- sections
def lead_section():
    items = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 50), p(t, f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.35;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 20px; border-radius: 16px; '
                 'background: var(--AzureMist); border: 1px solid var(--LightSkyBlue); ' + HOVER) for t, icon in LEAD]
    g = div(items, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px;',
            tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(LEAD_H), g], 'background-color: var(--PureWhite);')


def referral_section():
    cards = [div([me.icon_tile(icon, 'var(--AzureMist)', 46, '#0367A1'), div([h3(t), small(b)], 'display: flex; flex-direction: column; gap: 8px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 24px; border-radius: 18px; '
                 'background: var(--PureWhite); border: 1px solid var(--Lightgray); ' + HOVER, mobile='flex-direction: column; padding: 20px;')
             for t, b, icon in REF]
    return section([h2(REF_H), intro(REF_P, 'width: 80%; text-align: center;'), grid(cards, 2)], 'background-color: var(--BackGround);')


RCOLS = 'display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr) minmax(0, 0.95fr); column-gap: 24px;'


TAKE_H = 'Did a Carrier Take Back a Payment This Year?'
TAKE_P = 'MedCare MSO checks each takeback’s service date, plan type and written notice against HB 1292 before you refund anything.'
DEN_ICON = "<path d='M7 3h8l4 4v14H7z'/><path d='M10 13l4 4M14 13l-4 4'/>"
TAKE_ICON = "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/><path d='M9 12h6'/>"


def cta_bar(title, text, button, icon, css, icon_bg, title_color=NAVY):
    """In-section CTA: icon, heading + line, button on the right; stacks on tablet."""
    b = button
    add_css(b, 'align-self: center;')
    return div([me.icon_tile(icon, icon_bg, 56),
                div([h(title, 'h3', f'color: {title_color}; font-size: 1.35rem; font-weight: 600; line-height: 1.35;', mobile='font-size: 1.2rem;'),
                     small(text)], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 6px;',
                    tablet='align-items: center; text-align: center;'),
                b],
               'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 24px; padding: 26px 30px; border-radius: 18px; ' + css + ' ' + HOVER,
               tablet='flex-direction: column; gap: 16px;', mobile='padding: 22px 20px;')


def rules_section():
    head = div([white(p(t, f'{LABEL} opacity: .85;')) for t in ('When this happens', 'What we do', 'The clock')],
               RCOLS + ' padding: 0 24px;', mobile_extra='display: none;')
    rows = []
    for when, what, clock, icon in RULES:
        rows.append(div([
            div([me.icon_tile(icon, 'var(--AzureMist)', 40, '#0367A1'), p(when, f'color: {NAVY}; font-weight: 600; line-height: 1.4;')],
                'display: flex; flex-direction: row; align-items: flex-start; gap: 12px;'),
            small(what),
            div([div([], f'flex: 0 0 22px; width: 22px; height: 22px; background: {stroke_icon(CLOCK, "#7EB13E")} center / 20px 20px no-repeat;'),
                 p(clock, f'color: {NAVY}; font-size: 14px; font-weight: 500; line-height: 1.5;')],
                'display: flex; flex-direction: row; align-items: flex-start; gap: 8px; padding: 12px 14px; border-radius: 12px; background: var(--LightGreenBackground); height: fit-content;'),
        ], RCOLS + ' align-items: start; padding: 24px; border-radius: 16px; background: var(--PureWhite); ' + HOVER,
            mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 14px; padding: 20px;'))
    hd = white(h2(RULE_H))
    add_css(hd, '& span { color: var(--SkyBlue) !important; }')
    cta = cta_bar(DEN_H, DEN_P, btn('Get a Denial Review'), DEN_ICON, 'background: var(--PureWhite); margin-top: 14px; box-shadow: 0 16px 36px rgba(0, 0, 0, 0.12);', 'var(--HealthGreen)')
    return section([hd, head] + rows + [cta], 'background-color: var(--DeepSkyBlue); gap: 18px;')


def filing_section():
    cards = [card(f'background: {bgc}; border-top: 4px solid {accent};', me.icon_tile(icon, accent, 48), h3(t), small(b))
             for (t, b, icon), (bgc, accent) in zip(FIL, me.PASTEL)]
    return section([h2(FIL_H), intro(FIL_P, 'width: 80%; text-align: center; ' + LINKS), grid(cards, 3)], 'background-color: var(--PureWhite);')


def expansion_section():
    head = div([div([h2(EXP_H, 'text-align: start;', tablet='text-align: center;')], 'width: 40%;', tablet='width: 100%;'),
                div([small(EXP_P, 'font-size: 16px;', tablet='text-align: center;')], 'width: 56%;', tablet='width: 100%;')],
               'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 32px;',
               tablet='flex-direction: column; gap: 14px;')
    stats = grid([div([p(n, 'color: var(--DeepSkyBlue); font-size: 1.8rem; font-weight: 600; line-height: 1.1;'),
                       p(l, 'color: var(--DarkGray); font-size: 14px; line-height: 1.5;')],
                      'width: 100%; display: flex; flex-direction: column; gap: 8px; padding: 22px 24px; border-radius: 16px; '
                      'background: var(--PureWhite); border-left: 4px solid var(--HealthGreen); ' + HOVER) for n, l in EXP_STATS], 3,
                 tablet='grid-template-columns: minmax(0, 1fr);')
    cards = grid([card('background: var(--PureWhite); border: 1px solid var(--LightSkyBlue);', me.icon_tile(icon, 'var(--DeepSkyBlue)', 48), h3(t), small(b))
                  for t, b, icon in EXP], 2)
    return section([head, stats, cards], 'background-color: var(--AzureMist);')


def laws_section(sec):
    g = find(sec, '2264b96')
    g['elements'] = g['elements'][:4]
    for c, (t, b) in zip(g['elements'], LAWS):
        c['elements'][0]['settings']['title_text'] = t
        c['elements'][0]['settings']['title_size'] = 'h3'
        c['elements'][1]['settings']['paragraph']['value'] = b
        add_css(c['elements'][1], LINKS)
        add_css(c, HOVER)
    add_css(g, 'grid-template-rows: none !important; grid-auto-rows: auto !important;')
    add_css(find(sec, 'e6b3a4a'), 'width: 80%; text-align: center;')
    add_css_bp(find(sec, 'e6b3a4a'), 'tablet', 'width: 100%;')
    sec['elements'].append(cta_bar(TAKE_H, TAKE_P, btn('Check My Takebacks'), TAKE_ICON,
                                   'background: var(--AzureMist); border: 2px dashed var(--SkyBlue);', 'var(--DeepSkyBlue)'))
    add_css(sec, 'background-color: var(--PureWhite);')
    return sec


def services_section():
    cards = []
    for k, (t, b, icon) in enumerate(SVC, 1):
        cards.append(card('background: var(--PureWhite); border: 1px solid var(--Lightgray);',
                          div([me.icon_tile(icon, 'var(--AzureMist)', 46, '#0367A1'),
                               p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 1.8rem; font-weight: 700; line-height: 1;')],
                              'display: flex; flex-direction: row; align-items: center; justify-content: space-between;'),
                          h3(t), small(b)))
    bar = div([div([h(QUOTE_H, 'h3', f'color: {NAVY}; font-size: 1.3rem; font-weight: 600; line-height: 1.35;'), small(QUOTE_P)],
                   'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 6px;', tablet='align-items: center; text-align: center;'),
               btn('Get a Custom Quote')],
              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 24px; padding: 24px 28px; border-radius: 18px; '
              'background: var(--PureWhite); border-left: 5px solid var(--HealthGreen); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08);',
              tablet='flex-direction: column;')
    return section([h2(SVC_H), intro(SVC_P, 'width: 80%; text-align: center;'), grid(cards, 2), bar], 'background-color: var(--AzureMist);')


def work_section():
    steps = []
    for k, (lead, b) in enumerate(WORK, 1):
        accent = 'var(--DeepSkyBlue)' if k <= 3 else 'var(--HealthGreen)'
        steps.append(div([
            p(str(k), f'flex: 0 0 auto; width: 40px; height: 40px; border-radius: 50%; background: {accent}; color: var(--PureWhite); '
                      'display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 700;'),
            p(f'<strong>{lead}</strong> {b}', f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; & strong {{ color: {NAVY}; font-weight: 600; }}'),
        ], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 16px 18px; border-radius: 14px; '
           'background: var(--BackGround); ' + HOVER))
    left = div(steps, 'width: 50%; display: flex; flex-direction: column; gap: 12px;', tablet='width: 100%;')
    pic = div([image(HUB_IMG, 'Six steps of MedCare MSO medical billing in South Dakota', ())], 'width: 46%; display: flex; justify-content: center;',
              tablet='width: 75%;', mobile_extra='display: none;')
    add_css(pic['elements'][0], 'width: 100%; height: auto;')
    row = div([left, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
              tablet='flex-direction: column-reverse; gap: 24px;')
    return section([h2(WORK_H), intro(WORK_P, 'width: 80%; text-align: center;'), row], 'background-color: var(--PureWhite);')


def payers_section():
    items = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 46), div([h3(t), small(b)], 'display: flex; flex-direction: column; gap: 6px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 20px; border-radius: 16px; '
                 'background: var(--PureWhite); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER) for t, b, icon in PAYERS]
    end = p(PAY_END, f'color: {NAVY}; font-weight: 600; padding: 14px 18px; border-radius: 12px; border: 1px dashed var(--SkyBlue); background: var(--AzureMist);')
    text = div(items + [end], 'width: 60%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    pic = div([image(DOCTOR_IMG, 'MedCare MSO medical billing specialist for South Dakota payers', ())],
              'width: 36%; display: flex; justify-content: center;', tablet='display: none;')
    add_css(pic['elements'][0], 'width: 100%; max-width: 420px; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;')
    return section([h2(PAY_H), intro(PAY_P, 'width: 80%; text-align: center;'), row], 'background-color: var(--BackGround);')


def why_section():
    cards = [card('background: var(--PureWhite); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06);',
                  me.icon_tile(icon, 'var(--AzureMist)', 48, '#0367A1'), h3(t), small(b)) for t, b, icon in WHY]
    g = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; align-items: stretch;',
            tablet_extra='grid-template-columns: repeat(3, minmax(0, 1fr));', tablet='grid-template-columns: repeat(2, minmax(0, 1fr));',
            mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(WHY_H), intro(WHY_P, 'width: 80%; text-align: center;'), g, btn('Get a Free South Dakota Claim Review')],
                   'background-color: var(--AzureMist);')


def specialties_section(sec):
    heading = find(sec, '21d1d7c')
    k = sec['elements'].index(heading)
    sec['elements'].insert(k + 1, intro(SPEC_P, 'width: 85%; text-align: center;'))
    btn_k = next(i for i, e in enumerate(sec['elements']) if e['id'] == '785d2f5')
    sec['elements'].insert(btn_k, p(SPEC_END, f'color: {NAVY}; font-weight: 600; text-align: center; ' + LINKS))
    add_css(sec, 'background-color: var(--BackGround);')
    return sec


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4129)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {SD_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing South Dakota'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    for bp in ('desktop', 'tablet', 'mobile_extra', 'mobile'):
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
                               'settings': {'html': LINK_JS.replace('ma-links', 'sd-links'), '_css_classes': 'sd-links'}})

    page = [CA['d8ac86e'], lead_section(), referral_section(), rules_section(), filing_section(), expansion_section(),
            laws_section(CA['242f0fb']), services_section(), work_section(), payers_section(), why_section(),
            specialties_section(CA['ce0a3b8']), CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Wisconsin', 'Maine', 'Montana', 'Hampshire', 'IPA ', 'CMIA',
             'SD Medicare Portal']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'sd_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
