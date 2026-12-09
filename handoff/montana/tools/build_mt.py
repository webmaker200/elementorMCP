"""Build the Montana state page from the content doc "Medical Billing Services in Montana".

Sections follow the doc's screenshots:
  hero (copy + audit form)                                  <- California d8ac86e        (doc image4)
  KPIs (3)                                                  <- California ad92569        (image9)
  Montana Medicaid without managed care (2 H3 + illustration) new, Missouri blue_section  (image8)
  12 months to get a Medicaid claim right (3 icon points + illustration) new              (image12)
  "Keep Montana claims inside the window" banner card       Maine banner_card            (image3)
  BCBSMT and the State Plan (3 numbered rows)               new                          (image11)
  specialties                                               <- California ce0a3b8        (image1)
  commercial payment and audit rules (illustration + copy)  <- Texas d024879, reversed   (image6)
  EHR carousel                                              <- Texas 57e694b             (image2)
  workers' comp (illustration + copy)                       <- Texas 0d893b1             (image10)
  medical billing across Montana's frontier (3 region cards) new, Missouri cities style   (no screenshot)
  testimonials, FAQ (6)                                     <- California 5f5a6aed, d303d44
The doc has no bottom CTA copy, so the page ends with the FAQ (the external-link script rides on it).

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/mt_data.json; deploy with deploy_mt.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import G, LINK_JS, a, bullets, h2, image, x  # noqa: E402
import build_me as me  # noqa: E402  (banner card, button and icon helpers)

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-montana'
M = 'https://www.medcaremso.com/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
MT_HERO = 376853          # placeholder until a Montana banner is uploaded
MT_THUMB = None
MEDICAID_IMG = 387073     # billing team illustration (family-practice-coding.svg)
CLOCK_IMG = 412111        # billing technology illustration (telehealth-billing-ai-technology-illustration.webp)
UMBRELLA_IMG = 390015     # umbrella / payments illustration (cost-effecitve-solutions.svg), as in the doc screenshot

TITLE = 'Medical Billing Services in Montana'
DESC = ('Medical billing services in Montana for Montana Medicaid, HELP, Blue Cross and Blue Shield of Montana, workers\' comp '
        'and IHS referrals. Clean claims, on time.')
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')

# ---------------------------------------------------------------- copy (content doc, verbatim)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Montana',
    '5813535': 'Montana medical billing works in a different manner as compared to other states. There are no managed care plans associated with Montana Medicaid. The claims are paid by the state of Montana itself. MedCare MSO provides medical billing services in Montana keeping in view the state-specific rules and the claim deadlines. There is a 12-month window for healthcare providers to submit claims to Medicaid. Blue Cross and Blue Shield of Montana is the largest insurer of the state. The Primary Care Montana program has changed Passport to Health implying that claims do not need a passport referral ID anymore. Our billing team helps manage the revenue cycle for practices in Montana in an efficient way.',
    # KPIs (California)
    '2cc357f': 'Numbers That Define Our Medical Billing Services in Montana',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    # commercial rules (Texas d024879)
    '4841009': 'Commercial Payment and Audit Rules in Montana',
    '0433e22': 'Montana\'s rules for commercial health insurers work in two directions. The first part is how quickly they are going to pay a claim. The second one is how long they can come back later, through an audit or recoupment, and take the money back. Both directions have a direct impact on cash flow. Slower payments delay revenue and recoupments take back payments months after they were made. So, it is essential to know both the directions and keep updated records to push back on late payments and improper recoupments.',
    # EHR (Texas)
    'a9838b4': 'EHR Flexible Medical Billing in Montana',
    # workers' comp (Texas 0d893b1)
    'e4752f1': 'Workers’ Comp Medical Billing in Montana',
    '62d40b9': x('https://erd.dli.mt.gov/work-comp-claims/medical-regulations/clinical-care', 'Montana Department of Labor and Industry (DLI)') + ' is the one that decides the fee schedule of workers’ compensation. If an employee gets hurt in the workplace, the medical bills are sent to employers\' workers’ compensation insurers, not the patient’s health plan. This is the rule in the state of Montana and the state decides the fee schedule. This helps to predict the revenue from workers’ comp more predictable if it is compared with other states of the US as it is billed against a fixed fee schedule.',
    # FAQ
    '8c643c4': 'FAQs',
}

MCD_H = 'Montana Medicaid Without <span>Managed Care Plans</span>'
MCD_P = 'In most states, private managed care organizations pay Medicaid claims but the state of Montana does not. The Department of Public Health and Human Services (DPHHS) runs the Montana Healthcare Programs. This department pays Medicaid, HELP and Healthy Montana Kids Plus claims itself. This is paid as fee-for-service. For medical billing in Montana, there is one payer and one fee schedule to follow. There is also one set of state rules that every claim needs to meet for complete payments.'
MCD = [
    ('Primary Care Montana Replaced Passport to Health', 'A primary care case management program ran in the state of Montana for more than three decades, called Passport to Health. Montana Medicaid used this program to assign members to primary care providers. July 2026 brought some changes and ' + x('https://dphhs.mt.gov/assets/MedicaidTribalConsultation/June2026/PrimaryCareMontanaPresentationJune2026.pdf', 'Primary Care Montana (PCMT)') + ' solely replaced Passport, CPC+ and PCMH. This voluntary program is a multi-tiered model that pays the practices for managing care for the assigned members. If any practice does not join PCMT, it can keep billing fee-for-service.'),
    ('What Changed on Claims', 'Medical claims which have a date of services after July 01, 2026 do not ' + x('https://prod-medicaidprovider.mt.gov/docs/training/2026/July2026PCMT101Training.pdf', 'need a Passport referral ID anymore') + '. The claims of older dates still run on the previous method and rules. A referral, medical order or prior authorization for some services are still needed by Montana Medicaid. If there is a removal of passport ID as per the latest rules, it does not mean that referral requirement is finished. As a medical billing company in Montana, we check every medical claim that it needs prior authorization or referral before it goes to the payer.'),
]

CLOCK_H = '12 Months to Get a <span>Montana Medicaid Claim Right</span>'
CLOCK_P = 'As Montana Medicaid pays for the claim itself, so there is no need to track the deadlines of managed care plans. There is only one timeline to follow, which is the state. Healthcare providers have 12 months to submit an accurate claim and missing the time window leads to unpaid claims. We understand how the 12-month clock works and what habits keep the claims inside the timeline. Under ' + x('https://www.law.cornell.edu/regulations/montana/Mont-Admin-r-37.85.406', 'ARM 37.85.406') + ', the 12-month window starts from whichever is later: the date of service or the date of member\'s retroactive eligibility or the day disability was determined. How the claims stay within the time window:'
CLOCK = [
    ('Electronic filing of claims', 'The processing time of electronic claims is less than the paper claims on average. If there is a denial, for instance, it will take less time to resolve it. The paper claims can only be used when there is no other option.',
     "<rect x='4' y='5' width='16' height='11' rx='2'/><path d='M8 20h8M12 16v4'/><path d='M8 10.5l2.5 2.5 5-5'/>"),
    ('Send attachments quickly', 'If there is paperwork required for an electronic claim, there are ' + x('https://prod-medicaidprovider.mt.gov/docs/providernotices/2024PN/AvoidingClaimDenials.pdf', '8 days for submission') + ' or the claim gets denied. The paperwork can be anything such as consent form or report.',
     "<path d='M20 11.5l-7.8 7.8a5 5 0 0 1-7.1-7.1l8.5-8.5a3.3 3.3 0 0 1 4.7 4.7l-8.5 8.5a1.7 1.7 0 0 1-2.4-2.4l7.8-7.8'/>"),
    ('Don’t wait on other insurance forever', 'Medicaid pays after other coverage in many cases, so if you have submitted claims to another insurer and are waiting for more than 90 days, it may lead to revenue loss. The healthcare provider can bill Montana Healthcare Programs before the 12-month clock finishes.',
     "<circle cx='12' cy='13' r='8'/><path d='M12 9v4l2.5 2'/><path d='M9 2h6'/>"),
]

WINDOW_H = 'Keep Montana Claims Inside the 12-Month Window'
WINDOW_P = 'Send us your payer mix and denials. We\'ll show you where Medicaid, BCBSMT and workers\' comp claims are slowing down.'
CLOCK_ICON = "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>"

BLUE_H = 'Blue Cross and Blue Shield of Montana <span>and the State Plan</span>'
BLUE_P = 'Blue Cross and Blue Shield of Montana (BCBSMT) is the largest insurer in the state and it has been ' + x('https://www.bcbsmt.com/newsroom/news-releases/2025/bcbsmt-celebrates-85th-anniversary', 'serving over eight decades') + ' in Montana. As of today, BCBSMT is a division of Health Care Service Corporation (HCSC), a customer-owned insurer that runs the Blue plans in Texas, Illinois, New Mexico and Oklahoma. Most medical practices in Montana have to deal with BCBSMT and its policies, rules for prior auth, and fee schedules. We analyze the medical claims based on the policies of BCBSMT and follow prior authorization rules to keep the billing accurate and complete.'
BLUES = [
    ('Commercial Plans and Out-of-State Blue Members', 'Individual, family and employer plans of Blue Cross and Blue Shield of Montana are available on the Health Insurance Marketplace. There is an option to purchase any plan off the marketplace. Medical practices offer services to patients who have Blue plans from other states. If someone uses the Blue card in Montana but does not belong to this state, the claim is filed with the local Blue plan. Afterwards, it works with the home plan. We carefully check the member ID prefix and the rules of the home plan while managing claims in Montana.'),
    ('BCBSMT Under State Review', 'The state auditor James Brown began the ' + x('https://csimt.gov/?p=14592', 'first market conduct review of BCBSMT') + ' in more than a decade. The purpose behind the review was to analyze whether BCBSMT complies with the state laws and regulations. If medical practices are working with BCBSMT, the records should be kept accurately, all claim dates, denials and appeals. The state rules related to audit and payments are applied to fully insured plans of Blue Cross and Blue Shield of Montana.'),
    ('The State of Montana Benefit Plan', 'BCBSMT also does one more thing which is the processing of the State of Montana Benefit Plan, which covers about 29,000 state employees, retirees, legislators and dependents. The plan is self-funded and the claims risk is carried by the state. BCBSMT, in this case, acts as a third-party administrator. There is no financial risk of its own. Our experts check every claim before sending it to the payer and avoid errors that lead to denials.'),
]

COMM = [
    ('How Fast Insurers Must Pay', 'Under ' + x('https://mca.legmt.gov/bills/2009/mca/33/18/33-18-232.htm', 'MCA 33-18-232') + ', the insurer must pay or deny the claim within 30 days after it receives a complete and error-free claim. At times, the insurer needs more clarity and asks for more information, like medical records. In this case the deadline becomes double and it stretches to 60 days. The insurer has to pay 18% interest per year along with the claim amount if it delays the payment.'),
    ('The Same Time Limit Works Both Ways', 'Medical practices are given a deadline by the insurers to submit claims. In the state of Montana, the law says that the deadline has to be fair in both ways. The fairness rule allows the same number of days for either side. If the insurance company gives a medical practice 180 days to file a claim, the insurer gets the same time limit to review the claim and ask for recoupment. Our experts keep in view these fairness rules and meet the deadlines while submitting claims.'),
]

WC_H3 = 'How Montana Calculates Workers’ Comp Payments'
WC_LEAD = 'There are several fee schedules that DLI publishes and each one is used for a different kind of care:'
WC_LIST = [
    'Professional fee schedule is for the physicians and its pricing is based on the relative value scale that Medicare uses. The relative value units of a code are multiplied by the conversion factor of Montana which is set by the DLI.',
    'Facility fee schedule is used for the hospital outpatient and ambulatory surgery services are paid under the ' + x('https://erd.dli.mt.gov/_docs/2026-Facility-Fee-Schedule-Instruction-Set.pdf', 'Facility Fee Schedule of Montana') + '.',
]
WC_END = 'As a medical billing company in Montana, we help medical practices submit accurate claims to payers of all sorts. Our experts proactively create and submit claims that align with payer rules and Montana’s guidelines.'

FR_H = 'Medical Billing Across <span>Montana’s Frontier</span>'
FR_P = 'Montana is one of the most rural states in the US. It has 50 critical access hospitals, and a 2026 national study counted 41 in frontier counties, more than in any other state. The payment mechanism for critical access hospitals is different from large hospitals and the state passed a law in 2025 that requires the Department of Public Health and Human Services (DPHHS) to make tentative Medicaid settlement within 240 days of receiving the cost report of critical access hospitals. As a result, these hospitals do not have to wait for years for a tentative settlement. Our medical billing services in Montana are meant to help all types of practices and critical access hospitals improve their revenue cycle.'
FRONTIER = [
    ('Billings and Eastern Montana', 'Billings Clinic is the largest trauma center of the state and it is the only comprehensive stroke center that offers services to patients in Montana and Wyoming. It merged with Logan Health in 2023 and now, the combined system is called ' + x('https://nbcmontana.com/news/local/logan-health-billings-clinic-renamed-one-sky-health', 'One Sky Health') + '. As it serves patients from Montana, Wyoming and the western Dakotas, medical practices in Eastern Montana bill insurance plans of other states according to their rules.'),
    ('Bozeman and Southwest Montana', 'There is a fast-growing area called the Gallatin Valley in Montana. The demand for care facilities has increased here with time. Bozeman Health and Billings Clinic had a formal collaboration to expand the primary and specialty care in Bozeman. This was meant to provide care services to patients in the area.'),
    ('Kalispell, Missoula and Western Montana', 'Logan Health, which is now a part of One Sky Health, is the main health system in the Flathead valley. It has 6 hospitals and more than 68 clinics that serve 20 counties in Montana. Many tribal health programs run in Western Montana, like Blackfeet IHS Community Hospital and the Southern Piegan Tribal Health Center in Browning.'),
]
PIN = stroke_icon("<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>")

FAQ = [
    ('What do Montana medical billing services include?', 'Our end-to-end ' + a(M + 'medical-billing-services/', 'medical billing services') + ' help you verify eligibility of patients, medical coding, claim submission, payment posting, ' + a(M + 'denial-management-services/', 'denial management') + ', and A/R follow-up for Montana Medicaid. Apart from this, we help streamline BCBSMT claims, Medicare and workers’ comp claims.'),
    ('How do I bill Montana Medicaid for a patient referred by IHS or a tribal clinic?', 'The claim will be sent to Montana Medicaid in this case. However, there is something related to documentation that you need to do. Keep the referral and any care agreement with the IHS or tribal facility on file with the claim. Montana Medicaid needs that documentation and services that are offered under the agreements can qualify for full federal payment.'),
    ('Do Montana insurers have to pay telehealth at the same rate as in-person care?', 'No. Under ' + x('https://archive.legmt.gov/bills/MCA/title_0330/chapter_0220/part_0010/section_0380/0330-0220-0010-0380.html', 'MCA 33-22-138') + ', health plans are required to cover telehealth services. They can also apply deductibles, copays and coinsurance. The payments for telehealth services are determined by the contract of the insurance plan.'),
    ('Do I still need a Passport referral number on Montana Medicaid claims?', 'There is no need for the Passport referral for dates of service after July 01, 2026, when Primary Care Montana replaced Passport to Health. There are certain rules in Medicaid that require a referral, medical order or prior authorization details for some services. So, you need to check the requirements for each service before billing.'),
    ('Who processes Medicare claims in Montana?', 'Montana is in Medicare Jurisdiction F, where claims are processed by Noridian Healthcare Solutions. It also covers many states in the western part of the US.'),
    ('How much do medical billing services cost in Montana?', 'The pricing depends on the payer mix and the volume of claims. If the medical practice is in the rural area, Medicare and Montana Medicaid follow ups are done differently as compared to BCBSMT and workers’ comp claims. As a medical billing company in Montana, we quote the price after reviewing your claims data.'),
]


# ---------------------------------------------------------------- new sections
def h3(t, **bp):
    return h(t, 'h3', f'color: {NAVY}; font-size: 1.3rem; font-weight: 500; line-height: 1.35;', tablet='font-size: 1.15rem;', **bp)


def body(t, **bp):
    return p(t, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,), **bp)


def medicaid_section():
    text = div([d for t, b in MCD for d in (h3(t), body(b))], 'display: flex; flex-direction: column; gap: 14px;',
               gclasses=(G['bh-s25'], G['w-50'], G['p-0']))
    pic = div([image(MEDICAID_IMG, 'Montana Medicaid billing team reviewing claims', (G['bh-s26'],))],
              gclasses=(G['bh-s24'], G['w-50'], G['p-0']))
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 5rem;',
              tablet='gap: 3rem;', mobile_extra='flex-direction: column;')
    return section([h2(MCD_H), intro(MCD_P, 'width: 80%; text-align: center;'), row], 'background-color: var(--LightGreenBackground);')


def clock_section():
    items = [div([
        me.icon_tile(icon, 'var(--AzureMist)', 46, '#0367A1'),
        div([h(t, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'),
             p(b, 'color: var(--DarkGray); font-size: 15px; line-height: 1.65; ' + LINKS)], 'display: flex; flex-direction: column; gap: 6px;'),
    ], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 18px; border-radius: 14px; '
       'background: var(--PureWhite); border: 1px solid var(--Lightgray); ' + HOVER) for t, b, icon in CLOCK]
    text = div([h2(CLOCK_H, 'text-align: start;', tablet='text-align: center;'), body(CLOCK_P, tablet='text-align: center;')] + items,
               'width: 56%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    pic = div([image(CLOCK_IMG, 'Electronic claim filing for Montana Medicaid', ())], 'width: 40%; display: flex; justify-content: center;',
              tablet='width: 50%;', mobile='width: 85%;')
    add_css(pic['elements'][0], 'width: 100%; height: auto;')
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], 'background-color: var(--PureWhite);')


def blue_section():
    rows = []
    for k, (t, b) in enumerate(BLUES, 1):
        rows.append(div([
            div([p(f'{k:02d}', 'color: var(--HealthGreen); font-size: 14px; font-weight: 600; letter-spacing: .08em;'),
                 h(t, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;')],
                'display: flex; flex-direction: column; gap: 6px;'),
            p(b, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
        ], 'width: 100%; display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 2fr); column-gap: 40px; padding: 26px 8px; '
           'border-top: 1px solid var(--LightSkyBlue); transition: background-color .3s ease; &:hover { background: var(--AzureMist); }',
           mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 10px;'))
    head = div([h2(BLUE_H, 'text-align: start;', tablet='text-align: center;'),
                div([], 'width: 64px; height: 4px; border-radius: 4px; background: var(--HealthGreen);', tablet='align-self: center;'),
                body(BLUE_P, tablet='text-align: center;')], 'width: 100%; display: flex; flex-direction: column; gap: 16px;')
    panel = div([head, div(rows, 'width: 100%; display: flex; flex-direction: column;')],
                'width: 100%; display: flex; flex-direction: column; gap: 22px; padding: 44px 48px; border-radius: 24px; '
                'background: var(--PureWhite); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);',
                tablet='padding: 32px 26px;', mobile='padding: 26px 18px;')
    return section([panel], 'background-color: var(--AzureMist);')


def frontier_section():
    cards = []
    for k, (t, b) in enumerate(FRONTIER):
        accent = ['var(--DeepSkyBlue)', 'var(--HealthGreen)', 'var(--Mustard)'][k]
        cards.append(div([
            div([div([], f'flex: 0 0 50px; width: 50px; height: 50px; border-radius: 50%; background: {accent}; position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {PIN} center / 24px 24px no-repeat; }}'),
                 h(t, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;')],
                'display: flex; flex-direction: row; align-items: center; gap: 14px;'),
            p(b, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
        ], f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 28px 24px; border-radius: 20px; background: var(--PureWhite); '
           f'border-top: 5px solid {accent}; box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08); ' + HOVER, mobile='padding: 24px 20px;'))
    return section([h2(FR_H), intro(FR_P, 'width: 85%; text-align: center;'), me.card_grid(cards)], 'background-color: var(--AzureMist);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4127)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    # hero: white form box; copy white on every device (the audit form is the banner CTA, as on Oklahoma and Maine)
    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {MT_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Montana'))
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

    kpi = CA['ad92569']
    kpi['elements'] = [e for e in kpi['elements'] if e['id'] != '476839a']
    add_css(kpi, 'background-color: var(--PureWhite);')

    window = me.banner_card(WINDOW_H, WINDOW_P, me.btn('Request a Free Billing Review', DEMO), CLOCK_ICON, 'var(--BackGround)')

    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')

    # commercial rules: Texas copy + illustration, image on the left as in the doc screenshot, two H3 blocks, no button
    comm = TX['d024879']
    col = find(comm, '1c2f452')
    col['elements'] = [find(comm, '4841009'), find(comm, '0433e22')]
    for t, b in COMM:
        col['elements'] += [h3(t, mobile_extra='text-align: center;'), body(b)]
    add_css(col, 'display: flex; flex-direction: column; gap: 16px;')
    add_css(find(comm, '0433e22'), LINKS)
    pic = find(comm, '3a9297e')
    pic['settings']['image']['value']['src']['value']['id']['value'] = UMBRELLA_IMG
    pic['settings']['alt'] = {'$$type': 'string', 'value': 'Commercial insurer payments and audits in Montana'}
    add_css(comm, 'background-color: var(--LightGreenBackground); flex-direction: row-reverse;')
    add_css_bp(comm, 'mobile_extra', 'flex-direction: column;')

    # EHR: brand blue, white heading + arrows
    ehr = TX['57e694b']
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    # workers' comp (Texas illustration + copy): H2, intro, H3, fee schedules, closing line
    wc = TX['0d893b1']
    col = find(wc, '08d7371')
    col['elements'] = [find(wc, 'e4752f1'), find(wc, '62d40b9'), h3(WC_H3, mobile_extra='text-align: center;'), body(WC_LEAD),
                       bullets(WC_LIST, css=LINKS), body(WC_END)]
    add_css(col, 'display: flex; flex-direction: column; gap: 16px;')
    add_css(find(wc, '62d40b9'), LINKS)
    add_css(wc, 'background-color: var(--BackGround);')

    # testimonials + FAQ (6) white; the external-link script rides on the FAQ (no bottom CTA in the doc)
    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    acc = find(CA['d303d44'], '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(FAQ)]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], LINKS)
    acc['elements'] = conts[:len(FAQ)]
    faq = CA['d303d44']
    add_css(faq, 'background-color: var(--PureWhite);')
    faq['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                            'settings': {'html': LINK_JS.replace('ma-links', 'mt-links'), '_css_classes': 'mt-links'}})

    page = [CA['d8ac86e'], kpi, medicaid_section(), clock_section(), window, blue_section(), CA['ce0a3b8'], comm, ehr, wc,
            frontier_section(), CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas-', 'TMHP', 'Alabama', 'Missouri', 'Wisconsin', 'Maine', 'IPA ', 'CMIA', 'BSBSMT', 'chatgpt']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'mt_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
