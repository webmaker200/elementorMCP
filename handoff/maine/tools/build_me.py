"""Build the Maine state page from the content doc "Medical Billing Services in Maine".

Sections follow the doc's screenshots:
  hero (copy + audit form)                              <- California d8ac86e          (doc image14)
  results (4 KPI cards)                                 new                            (image2)
  "Ready to grow" blue band with doctor image           new                            (image12)
  MaineCare has no MCOs (intro + flow, 3 cards, 4 steps) new                           (image4)
  2026 primary-first rule (3 pastel cards)              new, like Texas f73fb14        (image3)
  "Fix MaineCare claims" callback bar                   <- Texas 48a690a               (image1)
  services, eligibility to payment (6 steps)            <- California cbfc466          (image7)
  patient billing (3 icon cards + button)               new                            (image15)
  Maine payers (2 cards + 1 wide)                       <- California d4a5b2b          (image6)
  specialties                                           <- California ce0a3b8          (image16)
  specialist CTA box (call button)                      <- Texas 49834db               (image9)
  practices across Maine (copy + map)                   new                            (image5)
  testimonials, FAQ (7), bottom CTA bar                 <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/me_data.json; deploy with deploy_me.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import G, LINK_JS, a, h2, image, x  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-maine'
M = 'https://medcaremso.com/'
DEMO = f'{M}request-demo/?utm_source={SLUG}'
TEL = 'tel:8006406409'
ME_HERO = 376853          # placeholder until a Maine banner is uploaded
ME_THUMB = None
DOCTOR_IMG = 412384       # medcare-doctor-blue-curve-transparent

TITLE = 'Medical Billing Services in Maine | MedCare MSO'
DESC = ('Maine medical billing services built around MaineCare section rules, the 2026 primary-first change, '
        'credentialing-gap payments and Maine collection law.')
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
WLINKS = '& a { color: var(--PureWhite) !important; text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')
COVERME = 'https://www.coverme.gov/'

# ---------------------------------------------------------------- copy (content doc, verbatim)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Maine, Run on MaineCare and Maine Insurance Rules',
    '5813535': 'Maine billing services run on its own rulebook. MaineCare pays fee-for-service claims directly under its section rules, with no managed care plan in between. From January 12, 2026, certain behavioral health, durable medical equipment and physician claims must go to the patient’s primary insurer before MaineCare. State law also sets when insurers must pay for visits during credentialing and limits how your practice can collect patient balances. As your medical billing company in Maine, MedCare MSO builds these rules into every claim, from eligibility checks to final payment.',
    # callback bar (Texas 48a690a)
    '88f9a76': 'Fix MaineCare Claims Stalled by the 2026 Changes',
    'd3ae281': 'Let our Maine billing experts handle your billing process, so you can focus on patients.',
    'bbcf569': 'Review My MaineCare Billing',
    # services (California cbfc466)
    '6f0f65f': 'Our Medical Billing and Coding Services in Maine, From Eligibility to Payment',
    '55374bd': 'Our medical billing services in Maine cover the full revenue cycle. MaineCare, Medicare, commercial insurers and workers’ compensation payers have their own billing rules. We check which rules apply before we submit your claim, then follow up if payment is late, denied or lower than expected. Here’s how we handle each phase:',
    # payers (California d4a5b2b)
    'c86391c': 'Maine Payers We Bill',
    '29080ac': 'Any healthcare entity in Maine may bill MaineCare, Medicare, commercial plans and workers’ compensation insurers in the same week. Each has its own claim process and payment rules. We verify who should receive the claim, which billing requirements apply and what you should expect to be paid.',
    # specialist CTA box (Texas 49834db)
    'ed5af0a': 'Talk to a Billing Specialist About Your Specialty’s Maine Rules',
    '03c921a': 'Behavioral health, DME, primary care or emergency medicine: we’ll walk you through the Maine rules that touch your claims, from MaineCare section billing to out-of-network payments.',
    'ef30ad8': 'Call 800-640-6409',
    # FAQ
    '8c643c4': 'Frequently Asked Questions',
    # bottom CTA (Texas)
    '497cf92': 'Talk to a Medical Billing Company in Maine That Knows MaineCare',
    '58b14ce': 'Tell us your specialty, the MaineCare sections you bill and your main commercial payers. A billing specialist will show you where Maine’s rules are most likely costing you money. The claim-level audit starts only after we sign a business associate agreement (BAA) with your practice',
    '249933c': 'Get My Free Maine Revenue Audit',
}

KPIS = [('98.5%', 'First-Pass Clean Claim Rate'), ('35%', 'A/R reduction'), ('96%', 'Collection Ratio'), ('50+', 'Billing Specialties')]
KPI_ICONS = [
    "<path d='M9 11l3 3 8-8'/><path d='M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9'/>",
    "<path d='M3 7l6 6 4-4 8 8'/><path d='M21 11v6h-6'/>",
    "<circle cx='12' cy='12' r='9'/><path d='M14.5 9.5c-.5-1-1.5-1.5-2.5-1.5-1.5 0-2.5.8-2.5 2s1 1.7 2.5 2 2.5.8 2.5 2-1 2-2.5 2c-1 0-2-.5-2.5-1.5'/><path d='M12 6.5V8M12 16v1.5'/>",
    "<path d='M12 3v18M3 12h18'/><rect x='5' y='5' width='14' height='14' rx='3'/>",
]

GROW_H = 'Ready to Grow Your Maine Practice’s Revenue?'
GROW_P = 'Outsource medical billing services in Maine to MedCare MSO and see where payments get held up. Start with a free claim review.'

MCO_H = 'MaineCare Has No MCOs, So the <span>Section Rules Decide Payment</span>'
MCO_P = 'In most states, Medicaid billing means juggling several managed care plans. Maine works differently. For fee-for-service claims, you bill MaineCare directly through the Office of MaineCare Services (OMS). The rules depend on the service you provide. The ' + x('https://www.maine.gov/sos/rulemaking/agency-rules/mainecare-benefits-manual', 'MaineCare Benefits Manual') + ' spells out what MaineCare covers, what your practice needs to document and how to bill. We use the section that applies to your service and check the payment against the rate in effect on the date of service.'
MCO_CARDS = [
    ('Billing to Your MaineCare Benefits Manual Section', 'Chapter I covers general claim requirements, including NPI and timely filing. Chapter II breaks down the rules by service. For example, Section 60 covers medical supplies and durable medical equipment, and Section 65 covers behavioral health services. MedCare MSO checks your claims against the requirements for each section and applies the relevant NCCI edits to catch code combinations that may cause payment problems.'),
    ('Rate Reviews and Cost-of-Living Changes We Track for You', 'Under ' + x('https://legislature.maine.gov/statutes/22/title22sec3173-J.html', 'Maine’s rate reform law') + ', MaineCare compares its rates with Medicare and other payers every four years. Rates tied to Medicare are updated at least annually. Some rates based on state rate studies qualify for a cost-of-living adjustment. When MaineCare changes a rate, such as the annual update for Section 60 DME and supplies, we update the expected payment and flag claims that come in short.'),
    ('PCPlus and Accountable Community Practices', x('https://www.maine.gov/dhhs/oms/providers/value-based-purchasing/primary-care', 'Primary Care Plus (PCPlus)') + ' ties payments to the patients a practice serves and to measures of cost and quality. Enrollment opens each year on July 1. MaineCare’s Accountable Communities program compares the total cost of care with a benchmark. Depending on the arrangement, participants can share in savings or repay part of a loss. If your practice participates, accurate claims help support payment and give MaineCare a clearer record of the care you provided.'),
]
MCO_ICONS = [
    "<path d='M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z'/><path d='M5 17a3 3 0 0 1 3-3h11'/><path d='M9 8h6'/>",
    "<path d='M3 17l5-5 4 4 8-8'/><path d='M15 8h5v5'/>",
    "<circle cx='9' cy='8' r='3'/><circle cx='17' cy='9' r='2.5'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><path d='M15 14.5c2.8 0 6 1.7 6 5.5'/>",
]
HOLD_H = 'When MaineCare Rules Hold Up Your Payment'
HOLD = [
    ('Match and Pre-Check:', 'During onboarding, we match each service you provide to its MaineCare Benefits Manual section. Before submission, we check each claim for the codes, modifiers and limits that apply.'),
    ('Track Rate Changes:', 'We update our payment checks when MaineCare changes a rate or applies a cost-of-living adjustment. If a payment falls short of the rate in effect on the date of service, we flag it for follow-up.'),
    ('Fix Underpaid or Denied Claims:', 'For suspected underpayments, we request a review within 120 days of the remittance statement date. If a denied claim needs a correction, we fix and resubmit it within the applicable filing window, generally one year from the date of service.'),
    ('Contest Recoupment and Sanctions:', 'We help prepare an informal review request if MaineCare seeks to take back a payment or imposes a sanction, generally due within 60 calendar days of receiving the decision. For eligible disputes involving $10,000 or less, the provider and the state can agree to use arbitration.'),
]

PF_H = 'The 2026 Primary-First Rule for <span>MaineCare Secondary Claims</span>'
PF_P = 'MaineCare is generally the payer of the last resort. If your patient has another insurer responsible for the service, you bill that insurer first. ' + x('https://www.maine.gov/dhhs/oms/providers/provider-bulletins/updated-guidance-provider-responsibility-regarding-third-party-liability-and-secondary', 'Since January 12, 2026') + ', MaineCare no longer exempts certain behavioral health, DME and physician services from that step. If you send an affected claim straight to MaineCare, payment can be delayed while you bill the primary plan and get its response.'
PF = [
    ('Which Claims the Change Affects', 'The change applies to certain services for MaineCare members who also have primary coverage, such as Medicare or commercial insurance. You still bill the primary plan first if it uses a different code for the same service or covers only part of what MaineCare covers. For DME suppliers, ' + a(M + 'specialties/durable-medical-equipment-billing/', 'durable medical equipment billing in Maine') + ' means billing the primary plan for affected items even when you expect it to pay little or nothing.'),
    ('How We Sequence Coordination of Benefits', 'Before the visit, we check whether the ' + a(M + 'guide/eligibility-verification-guide-for-fewer-front-desk-surprises/', 'patient has other coverage') + ' and confirm which plan to bill first. We submit the claim using that plan’s codes, then use its explanation of benefits (EOB) to bill MaineCare as secondary. When the primary plan pays and uses a different code, MaineCare can still process the claim if the provider, member, dates of service and billed charges match. We use the most specific code for the service on each claim.'),
    ('How We Follow Up on MaineCare Secondary Claims', 'If MaineCare returns a claim because it’s missing the primary insurer’s response, we bill the primary plan first. Once we have its explanation of benefits, we attach it and resubmit the claim to MaineCare. If the primary plan denies the claim, we appeal when it should have covered the service or document the denial when the service is outside the plan’s coverage. We track MaineCare’s one-year filing window from the date on the primary insurer’s EOB.'),
]
PF_ICONS = [
    "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",
    "<rect x='3' y='4' width='7' height='7' rx='1.5'/><rect x='14' y='13' width='7' height='7' rx='1.5'/><path d='M10 7.5h4a3 3 0 0 1 3 3V13'/>",
    "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/>",
]
PASTEL = [('var(--AzureMist)', 'var(--DeepSkyBlue)'), ('var(--LightYellowBG)', 'var(--Mustard)'),
          ('var(--LightGreenBackground)', 'var(--HealthGreen)')]

STEPS = [   # California cbfc466 icon-box ids
    ('3fae60e', 'Eligibility and Prior Authorization', 'Before each visit, we confirm which coverage is active, which plan pays first and whether the service needs ' + a(M + 'ai-eco-system/ai-authorization-verification/', 'prior authorization') + '. MaineCare approvals can last up to 12 months, depending on the service and documentation of ongoing need. Covered care that’s only available outside Maine generally requires advance approval. We track each approval’s end date so your team can request a renewal before it expires.'),
    ('1a068db', 'Coding and Claim Submission', 'Our certified coders ' + a(M + 'ai-eco-system/ai-medical-coding/', 'review CPT, HCPCS and ICD-10-CM codes') + ' and modifiers against the documentation and the payer’s rules before submission. We submit MaineCare claims as electronic 837 files or enter them directly in the Health PAS Online portal. For carriers subject to Maine’s electronic payment rule, we can request an electronic funds transfer (EFT) option for claim payments.'),
    ('9595d87', 'Late Payments, Denials and A/R Follow-Up', 'Maine’s prompt-payment law generally gives insurers 30 days to pay an undisputed claim. If the insurer requests reasonable additional information in writing within that period, the deadline runs from when it receives the information. Overdue undisputed amounts accrue 1.5% interest per month. We track the applicable due date and follow up on interest owed. If a claim comes back with a billing error, ' + a(M + 'services/denial-management-services/', 'we correct and resubmit it') + '. During a practice-wide or facility-wide prepayment review, Maine requires the carrier to give you a chance to fix minor documentation errors before denying a claim solely on that basis.'),
    ('66512a0', 'Payment Posting and the 12-Month Recoupment Limit', 'When we ' + a(M + 'ai-eco-system/ai-payment-posting/', 'post a payment') + ', we compare what the insurer allowed with the amount you expected. If the insurer later asks for money back, we check its written reason and the original payment date. Maine generally limits these takebacks to 12 months. Certain cases can go out to 36 months, including duplicate payments, services that weren’t delivered, adjustments involving another payer and claims tied to legal action. Separate exceptions apply to fraud and certain federally covered services. We dispute takebacks that fall outside the applicable rule.'),
    ('709d64a', 'Getting Paid for Visits During Credentialing', 'Insurers subject to Maine’s credentialing law must review an application for missing information within 30 days and decide on a complete application within 60 days, unless the Bureau of Insurance grants an extension. If the insurer approves the provider, qualifying visits can be paid back to the date the complete application was submitted. Our ' + a(M + 'services/medical-credentialing-services/', 'credentialing team') + ' tracks the application alongside MaineCare enrollment. We hold the affected claims until the insurer confirms approval and the effective date.'),
    ('56a301a', 'Out-of-Network and Surprise Bill Payments', 'For qualifying surprise bills and out-of-network emergency services, ' + x('https://legislature.maine.gov/statutes/24-a/title24-Asec4303-C.html', 'Maine generally requires the insurer to pay the higher of two amounts') + ': its own median in-network rate or the all-payer median in-network rate for comparable services in the area. Exceptions apply, including separate ambulance rules. We check the payment, follow up on any shortfall and prepare eligible cases for Maine’s independent dispute resolution process. Patients are responsible only for the applicable in-network cost sharing on protected claims.'),
]

PAT_H = 'Patient Billing That Works Within <span>Maine’s Medical Debt Laws</span>'
PAT_P = 'Maine has removed most of the old pressure behind patient collections. ' + x('https://www.maine.gov/pfr/consumercredit/laws_rules/new/pl201.pdf', 'Medical debt can\'t be reported to a credit bureau') + ', and the law prohibits wage garnishment to collect a medical debt judgment. Debt collectors also can’t add interest or fees to medical debt. We start by checking what the patient owes and what payment options your practice offers before the first statement goes out.'
PAT = [
    ('Patient Balances That Match the EOB', 'For covered in-network care under a managed care plan subject to Maine’s law, patients owe only the cost-sharing their plan requires. If the insurer fails to pay its share, we follow up with the insurer. Before sending a statement, we review the explanation of benefits (EOB) and confirm the patient’s remaining deductible, copay or coinsurance.'),
    ('Good Faith Estimates for Uninsured and Self-Pay Patients', 'If your practice fails to provide a ' + x('https://legislature.maine.gov/legis/statutes/22/title22sec1718-J.html', 'required good faith estimate') + ' that meets Maine’s rules, it can’t refer that debt to a collection agency, sue the patient over it or take other collection actions covered by the law. We prepare estimates for uninsured and self-pay patients, keep a copy with the account and flag balances with missing estimates before any collection referral.'),
    ('Payment Plans and Collection Referrals', 'Maine requires providers to tell patients about any ' + x('https://legislature.maine.gov/legis/statutes/9-a/title9-Asec5-116-A.html', 'payment arrangements') + ' they offer and give them a way to catch up if they fall behind. We include your available options on ' + a(M + 'ai-eco-system/ai-patient-statement-agent/', 'patient statements') + ' and set up interest-free plans based on your practice’s terms. Before referring a balance to collections, we check whether it’s eligible for referral under Maine law.'),
]
PAT_ICONS = [
    "<path d='M7 3h8l4 4v14H7z'/><path d='M15 3v4h4'/><path d='M10 12h6M10 16h6'/>",
    "<path d='M4 4h16v12H8l-4 4z'/><path d='M9 9h6M9 12h4'/>",
    "<rect x='3' y='5' width='18' height='15' rx='2'/><path d='M3 10h18'/><path d='M8 3v4M16 3v4'/>",
]
PAT_BTN = 'Review My Self-Pay Process'

PAYERS = [   # California d4a5b2b card ids (heading, paragraph)
    ('7f395cb', '17f7719', 'Medicare Through National Government Services', 'We send Maine’s Original Medicare Part A and Part B claims to ' + x('https://www.cms.gov/Medicare/Medicare-Contracting/Medicare-Administrative-Contractors/Who-are-the-MACs-A-B-MAC-Jurisdiction-K-JK', 'National Government Services (NGS)') + ', the Medicare contractor for Jurisdiction K. We check applicable Medicare coverage policies for documentation requirements and route durable medical equipment (DME) claims to Noridian, the Jurisdiction A contractor. When a patient has both Medicare and MaineCare, we bill Medicare first for Medicare-covered services and use its EOB to submit a MaineCare secondary claim when needed.'),
    ('1d9d465', '9bcba42', 'Commercial and ' + x(COVERME, 'CoverME.gov') + ' Carriers', 'Anthem, Harvard Pilgrim Health Care and Community Health Options offer 2027 plans through Maine’s Marketplace. Mending Health, formerly Taro Health, leaves ' + x(COVERME, 'CoverME.gov') + ' after 2026, so we recheck coverage for patients who had Mending before billing their 2027 visits. For employer coverage, we verify whether the plan is fully insured or self-funded before applying Maine’s insurance rules. The same carrier can issue fully insured coverage and administer self-funded plans.'),
    ('084c46c', '887fc44', 'Workers’ Compensation Under the Board’s Fee Schedule', 'We identify the insurer that covered the employer on the injury date and check the applicable Maine Workers’ Compensation ' + x('https://www1.maine.gov/wcb/Departments/omrs/medfeesched/Medical_Fee_Schedule_January_2026_rev2.pdf', 'Board Fee Schedule') + '. We send the bill to the insurer and keep covered injury care off the patient’s statement. When an M-1 medical report is required, we help your team send it to the employer and employee within five business days of the exam or the employer receiving notice of the injury, whichever is later. We also follow up on authorization denials and disputed bills.'),
]

AREA_H = 'Medical Billing Services for <span>Practices Across Maine</span>'
AREA_P = 'MedCare MSO works with practices across Maine, from Greater Portland, Lewiston-Auburn and Augusta to Bangor, the Penobscot region and Aroostook County. If your coastal practice sees summer visitors, we verify their out-of-state coverage before billing. If your rural clinic uses telehealth when weather or travel makes an office visit difficult, we check the patient’s plan for telehealth billing requirements. Solo clinicians and independent groups with up to six clinicians may qualify for help with insurer disputes through the ' + x('https://www.maine.gov/pfr/insurance/consumers/independent-health-care-provider-complaint', 'Maine Bureau of Insurance’s provider assistance program') + '. Our remote billing team provides the same support wherever you practice in Maine. We also serve practices in other states, including ' + a(M + 'states/medical-billing-massachusetts/', 'Massachusetts') + '.'

FAQ = [
    ('Do you bill MaineCare directly, or do we have to change how we submit claims?', 'We bill MaineCare directly for fee-for-service claims, and you can keep your current EHR. We submit claims as electronic 837 files or enter them in MaineCare’s Health PAS Online portal. Your team documents visits in the system it already uses. We use that documentation to code claims, check them against the applicable MaineCare Benefits Manual section and follow up on payment.'),
    ('How do you handle the 2026 primary-first rule for behavioral health or DME claims?', 'We check for other coverage before the visit. For services affected by the January 12, 2026 change, we bill the primary plan first, even if it uses a different code or covers only part of the service. We then submit the secondary claim to MaineCare with the primary insurer’s explanation of benefits (EOB) and track the one-year filing window from the date shown on the EOB.'),
    ('Can you get us paid for visits a new provider saw before credentialing finished?', 'Yes, if the visit qualifies and the carrier approves the provider. Maine law requires carriers subject to the rule to pay qualifying claims for services rendered from the date the provider submitted a complete credentialing application. We hold those claims until the carrier confirms approval and the effective date. If the carrier has no decision by 60 days and hasn’t received an extension, we follow up.'),
    ('How is MedCare MSO different from other medical billing companies in Maine?', 'We build Maine’s rules into your billing workflow. That means checking claims against the right MaineCare Benefits Manual section, billing primary insurers first when required and tracking claims for visits during credentialing. Our certified coders review your claims, and our payer-level reports show where payments are delayed. You can start with a free claim review.'),
    ('Do you work with small practices in Maine?', 'Yes. We support solo providers and small groups and scale our billing work to your claim volume. Eligible independent practices with up to six clinicians can also get help with insurer disputes through the Maine Bureau of Insurance. If your practice qualifies, we help you gather the records needed to file a complaint.'),
    ('How much do your Maine medical billing services cost?', 'We charge a percentage of the payments we collect for your practice, with no setup or separate software fees. Your rate depends on your specialty, claim volume and payer mix. We review your claims for free and give you a quote before you decide.'),
    ('Will the 2027 Marketplace changes affect our claims?', 'They can. Mending Health, formerly Taro Health, stops offering plans through ' + x(COVERME, 'Cover.ME.gov') + ' after December 31, 2026. We verify each affected patient’s coverage before their first 2027 visit and bill the plan that’s active on the date of service. For earlier visits, we verify which plan covered the patient at the time.'),
]


# ---------------------------------------------------------------- helpers
BTN = {}


def btn(text, href=DEMO):
    b = copy.deepcopy(BTN['src'])
    set_text(b, text)
    b['settings']['link']['value']['destination']['value'] = href
    add_css(b, 'margin-block-start: 0; flex: 0 0 auto; white-space: nowrap;')
    return b


def icon_tile(icon, bgc, size=52, stroke='#FFFFFF'):
    return div([], f'flex: 0 0 {size}px; width: {size}px; height: {size}px; border-radius: 14px; background: {bgc}; position: relative; '
                   f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon, stroke)} center / {size // 2}px {size // 2}px no-repeat; }}')


def card_grid(cards, cols=3):
    return div(cards, f'width: 100%; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')


# ---------------------------------------------------------------- new sections
def kpi_section():
    cards = []
    for (num, label), icon in zip(KPIS, KPI_ICONS):
        cards.append(div([
            icon_tile(icon, 'var(--DeepSkyBlue)', 48),
            p(num, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 2rem;'),
            p(label, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;'),
        ], 'width: 100%; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding: 26px 24px; border-radius: 18px; '
           'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile='gap: 14px;')
    return section([h2('Results Across <span>MedCare MSO Clients</span>'), grid], 'background-color: var(--PureWhite);')


GROW_ICON = "<path d='M3 17l6-6 4 4 8-8'/><path d='M15 7h6v6'/><path d='M3 21h18'/>"


def grow_section():
    """Compact rounded banner card: growth icon, heading + line, button on the right; stacks on tablet."""
    icon = div([], 'flex: 0 0 84px; width: 84px; height: 84px; border-radius: 50%; position: relative; z-index: 1; '
                   'background: rgba(255, 255, 255, 0.14); border: 1px solid rgba(255, 255, 255, 0.28); '
                   f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(GROW_ICON)} center / 38px 38px no-repeat; }}')
    head = h(GROW_H, 'h2', 'line-height: 125%; font-size: 2rem;', gclasses=('g-0a6ebf3',),
             tablet_extra='font-size: 1.75rem;', mobile='font-size: 1.45rem;')
    line = p(GROW_P, 'line-height: 170%; opacity: .92;', gclasses=(TEXT,))
    for bp in ALL_BP:
        add_css_bp(head, bp, 'color: var(--PureWhite) !important;')
        add_css_bp(line, bp, 'color: var(--PureWhite) !important;')
    text = div([head, line], 'flex: 1 1 auto; display: flex; flex-direction: column; gap: 10px; position: relative; z-index: 1;',
               tablet='align-items: center; text-align: center;')
    b = btn('Request a Demo')
    add_css(b, 'align-self: center; position: relative; z-index: 1;')
    card = div([icon, text, b],
               'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 32px; padding: 44px 52px; border-radius: 28px; '
               'position: relative; overflow: hidden; background: linear-gradient(115deg, var(--DeepSkyBlue) 0%, #13314F 100%); '
               'box-shadow: 0 22px 48px rgba(3, 103, 161, 0.25); transition: transform .3s ease, box-shadow .3s ease; '
               '&:hover { transform: scale(1.02); box-shadow: 0 26px 56px rgba(3, 103, 161, 0.32); } '
               '&::before { content: ""; position: absolute; width: 340px; height: 340px; right: -90px; top: -150px; border-radius: 50%; '
               'border: 46px solid rgba(255, 255, 255, 0.06); } '
               '&::after { content: ""; position: absolute; width: 160px; height: 160px; left: -50px; bottom: -80px; border-radius: 50%; '
               'background: var(--HealthGreen); opacity: .18; }',
               tablet='flex-direction: column; text-align: center; padding: 36px 28px; gap: 20px;',
               mobile='padding: 30px 20px; border-radius: 22px;')
    return section([card], 'background-color: var(--AzureMist);')


def flow(label, steps, accent):
    chip = lambda t: p(t, f'padding: 6px 12px; border-radius: 8px; font-size: 13px; font-weight: 500; line-height: 1.3; background: var(--PureWhite); color: {NAVY}; border: 1px solid var(--LightSkyBlue);')
    arrow = lambda: p('&rarr;', f'color: {accent}; font-size: 16px; font-weight: 600;')
    items = []
    for k, t in enumerate(steps):
        if k:
            items.append(arrow())
        items.append(chip(t))
    return div([p(label, f'{LABEL} color: {accent};'),
                div(items, 'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 8px;')],
               'display: flex; flex-direction: column; gap: 10px;')


def mco_section():
    head = div([h2(MCO_H, 'text-align: start;', tablet='text-align: center;'),
                p(MCO_P, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,), tablet='text-align: center;')],
               'width: 58%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')
    diagram = div([flow('Most states', ['Claim', 'MCO 1 · MCO 2 · MCO 3', 'Payment'], 'var(--DarkGray)'),
                   div([], 'width: 100%; height: 1px; background: var(--LightSkyBlue);'),
                   flow('Maine', ['Claim', 'OMS', 'Manual section', 'Payment'], 'var(--HealthGreen)'),
                   p('No managed care layer between your claim and MaineCare.', 'color: var(--DarkGray); font-size: 13px; line-height: 1.5;')],
                  'width: 38%; display: flex; flex-direction: column; gap: 16px; padding: 24px; border-radius: 18px; '
                  'background: var(--AzureMist); border: 1px solid var(--LightSkyBlue);', tablet='width: 100%;')
    top = div([head, diagram], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
              tablet='flex-direction: column; gap: 24px;')
    cards = card_grid([div([
        icon_tile(icon, 'var(--DeepSkyBlue)'),
        h(t, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;', mobile='font-size: 1.1rem;'),
        p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
    ], 'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 28px 24px; border-radius: 20px; background: var(--PureWhite); '
       'border: 1px solid var(--Lightgray); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 24px 20px;')
        for (t, body), icon in zip(MCO_CARDS, MCO_ICONS)])
    steps = div([div([
        p(f'{k:02d}', 'flex: 0 0 auto; color: var(--PureWhite); background: var(--HealthGreen); width: 40px; height: 40px; border-radius: 50%; '
                      'display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 600;'),
        p(f'<strong>{lead}</strong> {body}', f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; & strong {{ color: {NAVY}; font-weight: 600; }}'),
    ], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 22px; border-radius: 16px; '
       'background: var(--PureWhite); border-left: 4px solid var(--HealthGreen); ' + HOVER)
        for k, (lead, body) in enumerate(HOLD, 1)],
        'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px;',
        mobile_extra='grid-template-columns: minmax(0, 1fr);')
    hold = div([h(HOLD_H, 'h3', f'color: {NAVY}; font-size: 1.5rem; font-weight: 500; line-height: 1.3; text-align: center;',
                  mobile='font-size: 1.25rem;'), steps], 'width: 100%; display: flex; flex-direction: column; gap: 22px; margin-top: 10px;')
    return section([top, cards, hold], 'background-color: var(--BackGround);')


def pastel_section(head, lead, items, icons, bg='var(--PureWhite)'):
    cards = [div([
        icon_tile(icon, accent),
        h(t, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;', mobile='font-size: 1.1rem;'),
        p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
    ], f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px 26px; border-radius: 20px; background: {bgc}; '
       f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;')
        for (t, body), icon, (bgc, accent) in zip(items, icons, PASTEL)]
    return section([h2(head), intro(lead, 'width: 80%; text-align: center; ' + LINKS), card_grid(cards)], f'background-color: {bg};')


def patient_section():
    cards = [div([
        icon_tile(icon, 'var(--AzureMist)', 50, '#0367A1'),
        h(t, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;'),
        p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
    ], 'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 28px 24px; border-radius: 20px; background: var(--PureWhite); '
       'border: 1px solid var(--Lightgray); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 24px 20px;')
        for (t, body), icon in zip(PAT, PAT_ICONS)]
    return section([h2(PAT_H), intro(PAT_P, 'width: 80%; text-align: center; ' + LINKS), card_grid(cards), btn(PAT_BTN)],
                   'background-color: var(--BackGround);')


def area_section():
    text = div([h2(AREA_H, 'text-align: start;', tablet='text-align: center;'),
                p(AREA_P, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,), tablet='text-align: center;')],
               'width: 50%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')
    gmap = {'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
            'settings': {'html': '<iframe src="https://maps.google.com/maps?q=Maine%2C%20USA&z=6&output=embed" width="100%" height="440" '
                                 'style="border:0;display:block;width:100%;min-height:320px" loading="lazy" title="Map of Maine" '
                                 'referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'}}
    box = div([gmap], 'width: 46%; border-radius: 18px; overflow: hidden; border: 1px solid var(--LightSkyBlue); '
                      'box-shadow: 0 14px 36px rgba(15, 45, 78, 0.08);', tablet='width: 100%;')
    row = div([text, box], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
              tablet='flex-direction: column; gap: 24px;')
    return section([row], 'background-color: var(--AzureMist);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4126)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    # hero: white form box; copy white on every device (no hero button: the audit form is the CTA, as on Oklahoma)
    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {ME_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Maine'))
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

    # callback bar (Texas)
    cb = find(TX['d2e03a9'], '48a690a')
    find(cb, 'bbcf569')['settings']['link']['value']['destination']['value'] = DEMO
    add_css(cb, 'width: 100%; background-color: var(--PureWhite);')
    callback = section([cb], 'background-color: var(--AzureMist);')

    # services (California six steps)
    svc = CA['cbfc466']
    for i, t, body in STEPS:
        find(svc, i)['settings'].update({'title_text': t, 'description_text': body})
    add_css(svc, '& .elementor-icon-box-description a { color: var(--PureWhite) !important; text-decoration: underline; } '
                 '& .elementor-icon-box-description { color: var(--PureWhite); }')
    for bp in ALL_BP:
        add_css_bp(find(svc, '55374bd'), bp, 'color: var(--PureWhite) !important;')

    # payers (California cards): three cards, the third full width; no CTA box
    pay = CA['d4a5b2b']
    pay['elements'] = [e for e in pay['elements'] if e['id'] != 'b27b9a5']
    grid = find(pay, '3cc985f')
    grid['elements'] = grid['elements'][:3]
    for hid, pid, t, body in PAYERS:
        find(pay, hid)['settings']['title']['value'] = t
        find(pay, pid)['settings']['paragraph']['value'] = body
        add_css(find(pay, pid), LINKS)
        add_css(find(pay, hid), LINKS)
    add_css(grid, 'grid-template-rows: none !important; grid-auto-rows: auto !important;')
    for k, card in enumerate(grid['elements']):
        add_css(card, 'background-color: var(--PureWhite); ' + HOVER + (' grid-column: 1 / -1; padding: 32px !important;' if k == 2 else ''))
    add_css(pay, 'background-color: var(--AzureMist);')

    # specialties heading from the doc
    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')
    walk(CA['ce0a3b8'], lambda e: e.get('widgetType') == 'e-heading' and e['settings'].get('title', {}).get('value') == 'Our Specialties'
         and e['settings']['title'].update({'value': 'Specialties We Bill in Maine'}))

    # specialist CTA box (Texas): white box, call button
    cta_box = find(TX['1d90565'], '49834db')
    find(cta_box, 'ef30ad8')['settings']['link']['value']['destination']['value'] = TEL
    add_css(cta_box, 'background-color: var(--PureWhite);')
    add_css_bp(cta_box, 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    cta = section([cta_box], 'background-color: var(--BackGround);')

    # testimonials + FAQ (7) white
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
                               'settings': {'html': LINK_JS.replace('ma-links', 'me-links'), '_css_classes': 'me-links'}})

    page = [CA['d8ac86e'], kpi_section(), grow_section(), mco_section(),
            pastel_section(PF_H, PF_P, PF, PF_ICONS), callback, svc, patient_section(), pay, CA['ce0a3b8'], cta,
            area_section(), CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'Alabama', 'Oklahoma', 'Missouri', 'Wisconsin', 'IPA ', 'CMIA', 'chatgpt']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'me_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
