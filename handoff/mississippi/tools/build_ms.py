"""Build the Mississippi state page from the content doc "Medical Billing Services in Mississippi".

Sections follow the doc's screenshots:
  hero (copy + audit form) + doc button          <- California d8ac86e (button: Texas 2298cbb)
  One Credentialing Door (doc image5)            new: flow diagram + recredentialing / revalidation cards
  MississippiCAN after July 2025 (image2)        new: before / now plan table
  claim deadlines (image12)                      <- Texas f73fb14 pastel cards
  25-day CTA (image6)                            <- Texas 49834db CTA box
  BCBSMS and the State Plan (image4)             <- Texas d024879 (copy + illustration)
  specialties (image1)                           <- California ce0a3b8
  telehealth (image8)                            Behavioral Health illustrated row (global classes bh-s69/22-26)
  EHR (image3)                                   <- Texas 57e694b
  workers' comp (image13)                        <- Texas 0d893b1 (illustration + copy)
  regions (image7)                               <- California 242f0fb numbered law cards (4)
  testimonials, FAQ (5)                          <- California 5f5a6aed, d303d44
The doc ends with the FAQ, so there is no closing CTA bar.

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/ms_data.json; deploy with deploy_ms.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'alaska'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import ICONS as NUM_ICONS, UPLOADS, add_css, el, find, nid, regen_ids, s, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import G, LINK_JS, a, bh_row, bullets, h2, x  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-mississippi'
M = 'https://www.medcaremso.com/'
MS_HERO = 376853          # placeholder: California's generic doctor banner (no Mississippi banner in the Media Library yet)
MS_THUMB = None           # set when a Mississippi state-card image is uploaded
IMG_TELE = 380216

TITLE = 'Medical Billing Services in Mississippi'
DESC = 'Medical billing services in Mississippi for MississippiCAN, CHIP, Blue Cross & Blue Shield of Mississippi and Medicare. Clean claims, faster payment.'

# ---------------------------------------------------------------- copy (content doc; typos fixed, see README)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Mississippi',
    '5813535': 'There is a whole new world in Mississippi when it comes to medical billing. In recent years, the Division of Medicaid started credentialing healthcare providers for MississippiCAN plans. There are three plans: Magnolia Health, Molina Healthcare and TrueCare (replaced UnitedHealthcare). Healthcare providers are recredentialed in these plans after every three years. The deadlines are important: commercial plans are required to pay within 25 days or 3% per month interest adds up. Around half of the commercial market is covered by Blue Cross Blue Shield of Mississippi. Where do we come in the picture? MedCare MSO helps providers with its medical billing services in Mississippi and help send clean claims to the right plan. We keep the enrollment active with our credentialing experts and help collect payments on time.',
    '2298cbb': 'Talk to a Mississippi Billing Specialist',
    # deadlines (Texas pastel)
    '278105a': 'Mississippi Claim Deadlines and Payment Timelines',
    '5009b5e': 'There are two directions where the deadlines go when we discuss Mississippi medical billing. Commercial insurers have a tight window which is short to pay clean claims. Medicaid and managed care plans set their own limits on how healthcare providers have to submit claims. If a healthcare provider misses the deadline, the claim usually cannot be paid. Missing an insurer deadline adds interest that the insurer owes. Having an idea about the timelines helps your medical practice in Mississippi to keep the payments moving.',
    # CTA box (Texas)
    'ed5af0a': 'Keep Mississippi Claims on the 25-Day Track',
    '03c921a': 'Send us your payer mix and current denials. We\'ll show you where MississippiCAN, BCBSMS and Medicare claims are slowing down.',
    'ef30ad8': 'Get My Free Billing Audit',
    # BCBSMS (Texas d024879)
    '4841009': 'Blue Cross &amp; Blue Shield of Mississippi and the State Plan',
    '0433e22': 'This is the largest commercial insurer in the state of Mississippi. According to the studies of the American Medical Association, it covers about half of the commercial market in the state. For most medical practices in Mississippi, a very large volume of commercial revenue depends on the prior authorization rules and fee schedules of Blue Cross Blue Shield of Mississippi. BCBSMS processes the claims for the ' + x('https://www.dfa.ms.gov/insurance', 'State and School Employees’ Health Insurance Plan') + ', a self-insured plan that covers more than 197,000 state and school employees, retirees, and dependents. Who funds this plan? The state funds it and BCBSMS is its claims administrator, not the insurer. Generally, the federal law governs the self-funded plans, so they are not required to follow every rule that is followed by fully insured BCBSMS policies.',
    '766e9d8': 'Get My Free Billing Audit',
    # EHR (Texas)
    'a9838b4': 'EHR Flexible Billing Solutions in Mississippi',
    # workers' comp (Texas 0d893b1)
    'e4752f1': 'Workers’ Compensation Medical Billing in Mississippi',
    '62d40b9': 'While discussing our part as a medical billing company in Mississippi, it is important to discuss the rules of workers’ comp. If an employee gets hurt, the medical bills are routed to the employer\'s workers’ compensation insurer, not the health plan of the patient. The payments are published in a detailed medical fee schedule by ' + x('https://regulations.justia.com/states/mississippi/title-20/part-2/introduction/', 'Mississippi Workers’ Compensation Commission') + ' (MWCC). There is a maximum amount set under this fee schedule which MWCC considers fair and reasonable for treating work-related injuries and illnesses. There are prior authorization requirements for some services and without approvals, these claims are not paid. If the payer denies a treatment, it must mention the specific fee schedule provision that proves the decision.',
    # regions (California 242f0fb)
    'ae498ae': 'Medical Billing in Mississippi From DeSoto County to Gulf Coast',
    'e6b3a4a': 'Mississippi’s payer mix is relatively less complex but appropriate medical billing and coding are required to submit clean claims to specific payers. MississippiCAN, Blue Cross &amp; Blue Shield of Mississippi, the State and School Employees’ plan and Medicare are almost everywhere in the state. What does change from region to region then? The hospital systems, lines between the borders, and the referral patterns. Here is how the regions compare:',
    # FAQ
    '8c643c4': 'FAQs',
}

CRED_H = 'One Credentialing Door <span>for Mississippi Medicaid</span>'
CRED_P = 'The state of Mississippi eased healthcare providers and streamlined the enrollment process. Unlike other states, Mississippi created a single process. Under the state law, the plans must use a uniform credentialing process. Likewise, the healthcare providers are not meant to credential with each coordinated care organization (CCO) to join MississippiCAN or CHIP. The credentialing process with Mississippi Division of Medicaid (DOM) happens once, through a portal called MESA Provider Portal. The three plans, Magnolia Health, Molina Healthcare, and TrueCare must accept it.'
CRED_CARDS = [
    ('3', 'Years', 'Recredentialing', 'A Centralized Verification Organization (CVO) manages this process. This process happens after every three years. There is only one condition when the CVO does not manage it: the group is credentialed by a DOM-approved delegated entity. In a case where the healthcare providers are not recredentialed, they are terminated from MississippiCAN and CHIP.'),
    ('5', 'Years', 'Revalidation', 'This is the federal requirement under 42 CFR 455.414 completed in the MESA Portal after a notice mail from DOM.'),
]
PLANS = ['Magnolia Health', 'Molina Healthcare', 'TrueCare']

CAN_H = 'MississippiCAN After the <span>July 2025 Plan Change</span>'
CAN_P = 'MississippiCAN is the managed care program of the state of Mississippi. There was a new contract that ' + x('https://medicaid.ms.gov/?p=2161', 'started on July 01, 2025') + ' with three CCOs:'
CAN_ROWS = [('Magnolia Health', 'Magnolia Health', False), ('Molina Healthcare', 'Molina Healthcare', False),
            ('UnitedHealthcare Community Plan', 'TrueCare', True)]
CAN_END = 'Three plans mentioned above cover both MississippiCAN and CHIP. The patients who had UnitedHealthcare and did not decide which plan they chose were assigned to one of these three CCOs. What changed in terms of billing? The claim submitted to UnitedHealthcare for a former member is now sent to the wrong payer. The catch here is that the members of MississippiCAN possess two cards: one is the health plan card and the second is the Medicaid card. Healthcare providers need to see both cards at every visit. Each CCO has its own prior authorization requirements and filing limits. As a medical billing company in Mississippi, our experts check the eligibility of the status of the patients as per their current CCO before every visit.'

DEADLINES = [
    ('Commercial Insurers: 25 or 35 Days', 'Under ' + x('https://www.mid.ms.gov/companies/pdf/accidentandhealthsubmissionrequirements.pdf', 'Miss. Code § 83-9-5') + ', there are 25 days for the insurers to pay an accurate claim if the filing process was electronic. In the case of the paper filing process, the time limit is 35 days. What if the insurer decides that the claim is not accurate? It must tell the reasons to the provider within the limit of 25 or 35 days and what documentation it requires. Once the documentation is sent by the provider to the insurer, there are 20 days for the insurer to pay for the resubmitted claim. Late payments build the 3% per month interest rate which starts from the day when payment was due.'),
    ('Medicaid Fee-for-Service: 365 Days to File', 'There are ' + x('https://www.law.cornell.edu/regulations/mississippi/23-Miss-Code-R-SS-200-1-6', '365 days from the date of service') + ' in which claims must be sent to the Division of Medicaid (DOM). Patients who have both Medicaid and Medicare, the crossover claims in their case are due within 180 days of the Medicare paid date, whichever deadline applies. There are some claims that do not meet the deadlines based on the reasons that were not under the control of medical practices or healthcare providers. For these scenarios, the healthcare provider can request an Administrative Review within the 90 days of claim denial. Supportive documents are required to initiate this review that show why the claim could not be filed on time.'),
    ('MississippiCAN Plans: Set by Each CCO', 'The three CCOs that work in Mississippi have their own deadlines and timelines mentioned in the provider contracts. These timelines are separate from the 365-day deadline of DOM. Each plan’s provider manual sets the filing time limit and the dates are noticed before the claim is sent to their respective route.'),
]

TELE_H = 'Telehealth Pays the Same in Mississippi Until 2028'
TELE_P = 'The state of Mississippi considers telehealth as regular healthcare. It is not considered something that is paid at a lower rate. The laws of the state (' + x('https://www.mid.ms.gov/mississippi-insurance-department/healthcare/telemedicine-telehealth/', 'Miss. Code § 83-9-351') + ') require health insurance and employee benefit plans to cover telehealth the same as in-person visits and they cannot reduce payment for the same service. There are some rural areas in Mississippi where a patient may need many hours to reach the doctor and telehealth is important for those patients.'
TELE_SUB = [
    ('Telehealth for Medicaid Patients', 'Mississippi Medicaid also covers telehealth services the same way it covers the in-person visits of patients. The enrollment of the healthcare provider with the Mississippi Medicaid is essential and working within their license is mandatory. For MississippiCAN patients, each plan has its own billing rules when it comes to virtual visits.'),
    ('The July 2028 Deadline', 'The commercial telehealth law of Mississippi has a date on which it ends. The end date was 2025 but it was extended till July 01, 2028. If the legislature does not renew it, the requirements related to coverage and payment end on that date. Medical practices need to keep an eye on the rules if the renewal bills come in 2027 and 2028.'),
]

REGIONS = [
    ('Jackson Metro and Central Mississippi', 'The University of Mississippi Medical Center (UMMC) in Jackson is the largest hospital in the state. It is the only academic medical center in the state. Another big hospital in Jackson is the Mississippi Baptist Medical Center. The status of the network is important here. The medical practice in central Mississippi has a full mix of MississippiCAN, BCBSMS and State and School Employees’ plan patients.'),
    ('North Mississippi: Tupelo, Oxford and Southaven', 'The second largest hospital in the state is North Mississippi Medical Center in Tupelo. Its health system, North Mississippi Health Services, runs many clinics across north Mississippi and northwest Alabama. The hospitals in Oxford, Columbus and Southaven are operated by Baptist Memorial. Practices in DeSoto County often offer healthcare services to the patients with Tennessee coverage. These claims follow the rules of Tennessee payers.'),
    ('Pine Belt and East: Hattiesburg, Laurel and Meridian', 'Forrest Health, which is based in Hattiesburg, runs Forrest General Hospital, along with other hospitals across the Pine Belt. Medical practices help improve health conditions of patients living in these rural areas who travel to Hattiesburg for specialty care. These patients are often treated with telehealth follow-up visits. Medical practices in Meridian may also see patients that have coverage of Alabama.'),
    ('Gulf Coast: Gulfport, Biloxi and Pascagoula', 'Memorial Health System in Gulfport and Singing River Health System in Pascagoula, Ocean Springs and Gulfport serve the coast. Medical practices located near the Mobile or Louisiana line often bill Alabama or Louisiana plans. Each state has its own rules and timelines.'),
]

FAQ = [
    ('What do Mississippi medical billing services include?', 'The ' + a(M + 'medical-billing-services/', 'medical billing services') + ' we offer help verify eligibility, medical coding, clean claim submissions, payment posting, ' + a(M + 'denial-management-services/', 'denial management') + ' and accounts receivable follow ups. We offer these services to practices of all sizes in Mississippi. Apart from this, we offer ' + a(M + 'medical-credentialing-services/', 'credentialing services') + ' meeting all the requirements as per state laws.'),
    ('Can I bill a Medicaid patient if I miss the 365-day filing deadline?', 'No. Once the deadline is missed, the patient cannot be billed. The only way in this case is the Administrative Review, if the claim meets one of the allowed reasons. The request must contain the documents that act as a proof of why the claim could not be filed on time.'),
    ('What happens if I don\'t submit my revalidation within 60 days?', 'The Division of Medicaid gives healthcare providers 60 days from the date on the notice letter, which is a revalidation notice, to submit their revalidation in the MESA Portal. The revalidation link is present on the MESA Portal for the healthcare providers. If the revalidation is not submitted in time, there is a payment suspension for Medicaid fee-for-service claims. These are suspended until the revalidation is completed. If practices have more than one location, separate notices are sent for each location.'),
    ('Who processes Medicare claims in Mississippi?', 'Mississippi is in Medicare Jurisdiction H, served by ' + x('https://cms.gov/medicare/medicare-contracting/medicare-administrative-contractors/archive-j4-and-j7-now-known-as-jurisdiction-h', 'Novitas Solutions') + ', which also covers Arkansas, Colorado, Louisiana, New Mexico, Oklahoma and Texas. CMS re-awarded the contract to Novitas in June 2026.'),
    ('How much do medical billing services cost in Mississippi?', 'Pricing depends on the specialty and the volume of the claims. Another important aspect for this is the payer mix. The complexity of the billing and the pricing are related. We do not offer a fixed price but we analyze your medical practice and the status of the claims, after that we quote a price.'),
]


# ---------------------------------------------------------------- new sections
LINE = 'var(--SkyBlue)'


def cred_section():
    node = lambda t, sub, bgc, fg, extra='': div(
        [p(t, f'color: {fg}; font-size: 16px; font-weight: 600; line-height: 1.3; text-align: center;'),
         p(sub, f'color: {fg}; opacity: .8; font-size: 12.5px; line-height: 1.4; text-align: center;')],
        f'position: relative; display: flex; flex-direction: column; gap: 4px; padding: 16px 26px; border-radius: 14px; background: {bgc}; ' + extra)
    drop = f'&::after {{ content: ""; position: absolute; left: calc(50% - 1px); top: 100%; width: 2px; height: 28px; background: {LINE}; }}'
    n1 = node('Your providers', 'One application in the MESA Provider Portal', 'var(--AzureMist)', 'var(--DeepSkyBlue)',
              'border: 2px solid var(--DeepSkyBlue); ' + drop)
    n2 = node('Division of Medicaid', 'Credentialed once through the CVO', 'var(--DeepSkyBlue)', 'var(--PureWhite)',
              'margin-top: 28px; box-shadow: 0 10px 24px rgba(3, 103, 161, 0.25); ' + drop)
    plans = [div([div([p(pl, f'color: {NAVY}; font-size: 15px; font-weight: 600; text-align: center;')],
                      'padding: 13px 14px; border-radius: 999px; background: var(--PureWhite); border: 2px solid var(--HealthGreen); ' + HOVER)],
                  f'position: relative; padding-top: 26px; &::before {{ content: ""; position: absolute; left: calc(50% - 1px); top: 0; '
                  f'width: 2px; height: 26px; background: {LINE}; }}',
                  mobile='padding-top: 0; &::before { display: none; }')
             for pl in PLANS]
    row = div(plans, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 28px; position: relative; '
                     f'&::before {{ content: ""; position: absolute; top: 0; left: 16.66%; width: 66.68%; height: 2px; background: {LINE}; }}',
              mobile='grid-template-columns: minmax(0, 1fr); gap: 12px; margin-top: 24px; &::before { display: none; }')
    note = p('All three MississippiCAN and CHIP plans accept DOM credentialing', 'color: var(--DarkGray); font-size: 13px; text-align: center; margin-top: 6px;')
    flow = div([n1, n2, row, note], 'width: 100%; max-width: 640px; display: flex; flex-direction: column; align-items: center;',
               mobile='max-width: 100%;')
    left = div([p('Mississippi Division of Medicaid', f'{LABEL} color: var(--HealthGreen);'),
                h2(CRED_H, 'text-align: start;', tablet='text-align: center;'),
                intro(CRED_P, 'width: 100%; text-align: start;', tablet='text-align: center;')],
               'width: 44%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%; align-items: center;')
    right = div([flow], 'width: 50%; display: flex; justify-content: center; padding: 30px 26px; border-radius: 20px; background: var(--BackGround);',
                tablet='width: 100%;', mobile='padding: 24px 16px;')
    top = div([left, right], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 6%;',
              tablet='flex-direction: column; gap: 30px;')
    cards = []
    for num, unit, title, body in CRED_CARDS:
        cards.append(div([
            div([p(num, 'color: var(--DeepSkyBlue); font-size: 3rem; font-weight: 600; line-height: 1;'),
                 p(unit, f'{LABEL} color: var(--DeepSkyBlue);')], 'flex: 0 0 72px; display: flex; flex-direction: column; align-items: center; gap: 4px;'),
            div([h(title, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;'),
                 p(body, 'color: var(--DarkGray); line-height: 165%;', gclasses=(TEXT,), mobile='font-size: 15px;')],
                'flex: 1 1 auto; display: flex; flex-direction: column; gap: 8px;')],
            'display: flex; flex-direction: row; align-items: flex-start; gap: 20px; padding: 26px; border-radius: 16px; background: var(--PureWhite); '
            'border: 1px solid var(--Lightgray); border-top: 4px solid var(--DeepSkyBlue); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER,
            mobile='flex-direction: column; gap: 10px; padding: 22px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; margin-top: 10px;',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([top, grid], 'background-color: var(--PureWhite); gap: 40px;')


def can_section():
    cols = 'display: grid; grid-template-columns: minmax(0, 1fr) 56px minmax(0, 1fr); align-items: center;'
    head = div([p('Before (ended June 30, 2025)', 'color: var(--PureWhite); font-size: 15px; font-weight: 600;'), p('', ''),
                p('Now (from July 1, 2025)', 'color: var(--PureWhite); font-size: 15px; font-weight: 600;')],
               cols + ' padding: 18px 28px; background: var(--DeepSkyBlue);', mobile='padding: 14px 16px; & p { font-size: 13px; }')
    arrow = stroke_icon("<path d='M5 12h14'/><path d='M13 6l6 6-6 6'/>", '#7EB13E')
    rows = []
    for k, (old, new, changed) in enumerate(CAN_ROWS):
        rows.append(div([
            p(old, f'color: {"var(--DarkGray)" if changed else NAVY}; font-size: 16px; font-weight: 500; line-height: 1.4;'
                   + (' text-decoration: line-through; text-decoration-color: rgba(79, 79, 79, 0.5);' if changed else ''),
              mobile='font-size: 14px;'),
            div([], f'width: 28px; height: 28px; justify-self: center; background: {arrow} center / contain no-repeat;'),
            div([p(new, f'color: {NAVY}; font-size: 16px; font-weight: 600; line-height: 1.4;', mobile='font-size: 14px;')]
                + ([p('New plan', 'font-size: 11px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--PureWhite); '
                                   'background: var(--HealthGreen); border-radius: 999px; padding: 3px 10px;')] if changed else []),
                'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 10px;'),
        ], cols + f' padding: 20px 28px; border-top: 1px solid var(--Lightgray); '
           f'background: {"var(--LightGreenBackground)" if changed else ("var(--PureWhite)" if k % 2 == 0 else "var(--BackGround)")};',
            mobile='padding: 16px;'))
    table = div([head] + rows, 'width: 100%; max-width: 900px; border-radius: 16px; overflow: hidden; border: 1px solid var(--LightSkyBlue); '
                               'background: var(--PureWhite); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);')
    end = div([p(CAN_END, 'color: var(--DarkGray); line-height: 170%;', gclasses=(TEXT,))],
              'width: 100%; max-width: 900px; padding: 22px 26px; border-radius: 14px; background: var(--PureWhite); border-left: 4px solid var(--HealthGreen);',
              mobile='padding: 18px;')
    return section([h2(CAN_H), intro(CAN_P, 'width: 75%; text-align: center; & a { color: var(--DeepSkyBlue); text-decoration: underline; }'),
                    table, end], 'background-color: var(--AzureMist);')


def tele_section():
    kids = [p(TELE_P, '& a { color: var(--DeepSkyBlue); text-decoration: underline; }', gclasses=(G['bh-s22'], TEXT))]
    for t, body in TELE_SUB:
        kids += [h(t, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;'),
                 p(body, '', gclasses=(G['bh-s22'], TEXT))]
    return bh_row(IMG_TELE, 'Telehealth billing in Mississippi', TELE_H, kids, True, 'bh-s69')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4122)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}

    # hero: California split hero + the doc's button (Texas hero button), white form box, white copy on every device
    hero = CA['d8ac86e']
    hero = json.loads(json.dumps(hero).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {MS_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Mississippi'))
    btn = copy.deepcopy(find(TX['3eac846'], '2298cbb'))
    add_css(btn, 'align-self: flex-start; margin-top: 4px;')
    add_css_bp(btn, 'mobile_extra', 'align-self: center;')
    find(hero, '0c15298')['elements'].append(btn)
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

    # deadlines: Texas pastel cards (3)
    dl = TX['f73fb14']
    for card, (title, body) in zip(find(dl, '0efbe0d')['elements'], DEADLINES):
        hd, pp = card['elements']
        hd['settings']['title']['value'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(card, HOVER + ' & a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    add_css_bp(find(dl, '0efbe0d'), 'mobile_extra', 'grid-template-columns: minmax(0, 1fr); grid-template-rows: none;')
    add_css(find(dl, '5009b5e'), 'width: 85%;')
    add_css(dl, 'background-color: var(--PureWhite);')

    # CTA box (Texas 49834db), white box on grey
    cta_box = find(TX['1d90565'], '49834db')
    add_css(cta_box, 'background-color: var(--PureWhite);')
    add_css_bp(cta_box, 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    cta = section([cta_box], 'background-color: var(--BackGround);')

    # BCBSMS (Texas d024879)
    bc = TX['d024879']
    add_css(find(bc, '0433e22'), '& a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    add_css(bc, 'background-color: var(--PureWhite);')

    # specialties
    add_css(CA['ce0a3b8'], 'background-color: var(--BackGround);')

    # EHR: brand blue, white heading + arrows
    ehr = TX['57e694b']
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    # workers' comp (Texas 0d893b1)
    wc = TX['0d893b1']
    add_css(find(wc, '62d40b9'), '& a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    add_css(wc, 'background-color: var(--PureWhite);')

    # regions: California numbered law cards, 5 -> 4, white cards on light blue
    rg = CA['242f0fb']
    rgrid = find(rg, '2264b96')
    cards = rgrid['elements'][:4]
    for k, (card, (title, body)) in enumerate(zip(cards, REGIONS), 1):
        ib, pp = card['elements']
        ib['settings']['title_text'] = title
        ib['settings']['selected_icon']['value'] = {'url': UPLOADS + NUM_ICONS[k][1], 'id': NUM_ICONS[k][0]}
        pp['settings']['paragraph']['value'] = body
        add_css(card, 'background-color: var(--PureWhite); ' + HOVER)
    rgrid['elements'] = cards
    add_css(rgrid, 'grid-template-rows: auto;')
    add_css_bp(rgrid, 'mobile_extra', 'grid-template-columns: minmax(0, 1fr); grid-template-rows: auto;')
    add_css(rg, 'background-color: var(--AzureMist);')

    # testimonials + FAQ (5) white; FAQ carries the external-link script (no closing CTA in the doc)
    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    faq = CA['d303d44']
    acc = find(faq, '912f39b')
    acc['elements'] = acc['elements'][:len(FAQ)]
    acc['settings']['items'] = acc['settings']['items'][:len(FAQ)]
    for item, cont, (q, ans) in zip(acc['settings']['items'], acc['elements'], FAQ):
        item['item_title'] = q
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], '& a { color: var(--DeepSkyBlue); text-decoration: underline; }')
    add_css(faq, 'background-color: var(--PureWhite);')
    faq['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                            'settings': {'html': LINK_JS.replace('ma-links', 'ms-links'), '_css_classes': 'ms-links'}})

    page = [CA['d8ac86e'], cred_section(), can_section(), dl, cta, bc, CA['ce0a3b8'], tele_section(), ehr, wc, rg,
            CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'CalAIM', 'Kaiser', 'Kansas', 'Alaska', 'Massachusetts']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ms_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
