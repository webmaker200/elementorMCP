"""Build the Wisconsin state page from the content doc "Medical Billing Services in Wisconsin".

Sections follow the doc's screenshots:
  hero (copy + audit form)                         <- California d8ac86e              (doc image13)
  KPIs (3)                                         <- California ad92569              (image11)
  health systems own health plans (table)          new, like Missouri's clocks table   (image7)
  ForwardHealth: HMO or fee-for-service (3 cards)  new, pastel cards like Texas f73fb14 (image14)
  claim deadlines (5 numbered cards)               <- California 242f0fb              (image2)
  deadlines CTA box                                <- Texas 49834db                   (image1)
  workers' comp (copy + illustration)              <- Texas d024879                   (image5)
  specialties                                      <- California ce0a3b8              (image10)
  telehealth + surprise billing (illustration)     <- Texas 0d893b1                   (image3)
  EHR carousel                                     <- Texas 57e694b                   (image6)
  regions (5 columns)                              new                                (image12)
  testimonials, FAQ (5), bottom CTA bar            <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/wi_data.json; deploy with deploy_wi.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, h2, x  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-wisconsin'
M = 'https://www.medcaremso.com/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
WI_HERO = 376853          # placeholder until a Wisconsin banner is uploaded
WI_THUMB = None

TITLE = 'Medical billing services in Wisconsin'
DESC = ('Medical billing services in Wisconsin for ForwardHealth, BadgerCare Plus HMOs, Medicare, Anthem and provider-owned plans. '
        'Clean claims, fewer denials.')
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')

# ---------------------------------------------------------------- copy (content doc, verbatim)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Wisconsin',
    '5813535': 'Unlike other states, Wisconsin billing rules are different. But what are those differences that make it unique with respect to billing. The providers have 365 days to create and submit an accurate claim for ForwardHealth. The members of the BadgerCare are mostly enrolled in health maintenance organizations (HMOs). The HMOs have their own rules for paying the claims. In Wisconsin, health systems own many of the largest health plans. MedCare MSO offers medical billing services in Wisconsin that address the ins and outs of clean claims submission and help providers get accurate payments on time while reducing denials.',
    # KPIs (California)
    '2cc357f': 'Numbers That Define Our Medical Billing Services',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    # deadlines (California 242f0fb)
    'ae498ae': 'Wisconsin Medical Billing Claim Deadlines',
    'e6b3a4a': 'Every payer in the state of Wisconsin has its own deadlines and if the claim misses the deadline, it is usually lost. Here is how each one works:',
    # CTA box (Texas)
    'ed5af0a': 'Are deadlines costing your practice in Wisconsin?',
    '03c921a': 'Send us your claims data and we will show you where revenue is slipping and how you can improve overall collections.',
    'ef30ad8': 'Get My Free Billing Audit',
    # workers' comp (Texas d024879)
    '4841009': 'Workers’ Comp Medical Billing in Wisconsin',
    '0433e22': 'The state of Wisconsin has no workers’ compensation fee schedule. What happens in Wisconsin then? The charges are sent normally to the insurer and it decides what it pays, which may be less than what you charged. ' + x('https://dwd.wisconsin.gov/wc/insurance/training/workshops/pdf/2024-fall/hcd-full.pdf', 'Department of Workforce Development') + ' (DWD) is the one that makes the decision whether your fee was reasonable or not under Wisconsin\'s laws. This department acts as a middle ground or the decision maker about the payments, if you think the payment is low, you can ask DWD to settle it. How does DWD decide? Obviously, it does not guess but compares the same service in large data collections like FAIR Health, Optum, Rising Medical Solutions, WHA Information Center. There is a short time window of six months, after the insurer first refuses to pay, in which a healthcare provider needs to file the dispute. Our experts help providers manage these time windows for accurate payments.',
    # telehealth (Texas 0d893b1)
    'e4752f1': 'Telehealth Billing in Wisconsin and Payment Rules',
    # EHR (Texas)
    'a9838b4': 'EHR Flexible Billing Solutions in Wisconsin',
    # FAQ
    '8c643c4': 'FAQs',
    # bottom CTA (Texas)
    '497cf92': 'Looking for a Medical Billing Company in Wisconsin',
    '58b14ce': 'Tell us about your practice. We\'ll show you where you are losing revenue and how it can be fixed.',
    '249933c': 'Get My Free Billing Audit',
}

PLANS_H = 'Health Systems Own <span>Health Plans in Wisconsin</span>'
PLANS_P = 'The insurer and the hospital are separate entities in most of the states in the United States. However, Wisconsin is a different case where several major health plans are owned by the health systems, so these insurance companies belong to hospital systems. The table shows the details which health system owns which health plan.'
PLANS = [
    ('Quartz', 'Advocate Aurora Health, Emplify Health, UnityPoint Health, University Health Care'),
    ('Security Health Plan', 'Marshfield Clinic Health System'),
    ('Network Health Plan', 'Froedtert ThedaCare Health and Network Health, Inc.'),
    ('Group Health Cooperative of South Central Wisconsin', 'Member cooperative, no controlling interest'),
    ('Anthem Blue Cross and Blue Shield', 'Elevance Health'),
    ('iCare', 'Humana'),
    ('MHS Health Wisconsin', 'Centene'),
]

FH_H = 'ForwardHealth Billing: <span>HMO or Fee-for-Service</span>'
FH_P = x('https://www.forwardhealth.wi.gov/', 'ForwardHealth') + ' is the roof on the head of Wisconsin Medicaid, BadgerCare Plus and SeniorCare. How can you check where the claim needs to go? ForwardHealth card provides the information that the patient has the coverage. This card does not tell you where the claim should go for getting accurate payment.'
FH = [
    ('When the Patient is in a BadgerCare Plus HMO', 'In this case where the patient is a member of BadgerCare Plus HMO, the claim’s correct route is that it goes to HMO. The rules followed are the rules of the HMO. The members who get SSI (low-income people who are aged, blind or disabled) are Medicaid SSI members and they can be enrolled in SSI HMOs. The medical claims should be sent to the HMO, not ForwardHealth. HMOs have their own distinct rules for prior authorization and limits for filing.'),
    ('When the Member is in Fee-for-Service', 'The accurate route of the claim is that it goes to ForwardHealth directly when the member is not enrolled in an HMO. But this is based on a price list, which is BadgerCare Plus maximum allowable fee schedule. In a case where a patient has both Medicare and Medicaid, the state of Wisconsin requires the provider to accept the Medicare’s approved amount as full payment. The claim is sent to Medicare first. Whatever the amount is left, such as coinsurance, Medicaid may pay it up to its own limits. But the claim gets rejected if sent to Medicaid in the beginning.'),
    ('Keeping ForwardHealth Enrollment Active', x('https://www.forwardhealth.wi.gov/WIPortal/Subsystem/Certification/RevalidationHome.aspx', 'Revalidation after every three years') + ' is a must for healthcare providers who are enrolled in Medicaid. If a provider misses the deadline, what happens. The termination of enrollment is done and the provider needs to re-enroll. The providers need to go through the screening process again if they want to re-enroll. There is an application fee that organizations pay for revalidation. Our experts are vigilantly checking the dates for every NPI in your group so the enrollment does not lapse.'),
]
FH_ICONS = [
    "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/><path d='M10 20v-5h4v5'/>",              # HMO (building)
    "<rect x='3' y='6' width='18' height='13' rx='2'/><path d='M3 10h18'/><path d='M7 15h4'/>",           # fee-for-service (card)
    "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5'/><path d='M9 12l2 2 4-4'/>",               # revalidation
]
FH_TONES = [('var(--AzureMist)', 'var(--DeepSkyBlue)'), ('var(--LightYellowBG)', 'var(--Mustard)'),
            ('var(--LightGreenBackground)', 'var(--HealthGreen)')]

DEADLINES = [
    ('ForwardHealth (Medicaid)', 'From the date of service, a complete and accurate claim must reach ForwardHealth within 365 days. If the claim is sent late, it is not paid. However, there are ' + x('https://www.forwardhealth.wi.gov/kw/pdf/2018-30.pdf', 'eight exceptions') + ' allowed by the state and federal law. Two major exceptions are: a patient whose approval for Medicaid coverage comes after the visit. The second one is that the Medicare decision came back too late to send the claim to Medicaid in time. Each exception needs to be backed up by accurate documents.'),
    ('Medicare', 'The filing time is one calendar year for Medicare claims from the date of service. The patients who have both Medicare and Medicaid, in this scenario, Medicare is billed first. So, if Medicare claims are delayed, they impact Medicaid claims too.'),
    ('Commercial Insurers', 'According to the laws in Wisconsin, the deadline is on the insurer and the healthcare provider both. A medical claim is overdue if it is not paid by the insurer within 30 days. These 30 days start after receiving the written notice of the loss and the amount owed. When it comes to medical billing in Wisconsin, the clock begins when the insurer receives a complete and accurate claim. It does not start from the date of the visit or when the claim is sent. For overdue claims, 12% simple interest per year is owed on top of the claim itself.'),
    ('BadgerCare Plus HMOs', 'Each BadgerCare Plus HMO has its own filing limit which they set themselves in the provider contract. If there is a medical practice which has to deal with Quartz, Network Health and iCare can be working with three distinct deadlines for the same type of patient.'),
    ('How We Keep Claims Inside the Window', 'Our experts build clean claims within the time limits and keep tracking them as well. If the claim qualifies any condition in the exception, we file the timely filing appeal with supportive documents.'),
]

TELE = [
    ('Telehealth Coverage', 'Wisconsin Medicaid covers telehealth the same as in-person visit based on the state laws. The law ' + x('https://docs.legis.wisconsin.gov/2019/related/lcactmemo/act056', '(2019 Wisconsin Act 56)') + ' says that ForwardHealth cannot pay a lesser amount just because the services were provided via video. The members can join the online visit from home or school rather than doing it from a clinic. The law also allows remote patient monitoring and store-and-forward services (sending images and records to providers for review) into Medicaid coverage. Wisconsin has no matching law for commercial insurers, so telehealth coverage and payment depend on each plan\'s policy. Our billing experts are adept at managing telehealth claims but we check the rules and modifiers before submission to help ensure accuracy in the claim submission process.'),
    ('Surprise Billing', 'The state of Wisconsin follows the federal rules and relies on the No Surprises Act. However, there are some parts of this Act enforced by the ' + x('https://oci.wi.gov/Pages/Consumers/NoSurprisesAct.aspx', 'Office of the Commissioner of Insurance') + '. This office refers some cases to the CMS as well. We help providers manage the out-of-network claims and good faith estimates for uninsured and self-pay patients to keep the administrative work off your head. So, you are able to attend and manage the patients in a better way.'),
]

REG_H = 'Medical Billing Services in <span>Wisconsin Regions</span>'
REG_P = 'The payer mix changes across the regions, which means practices in various parts of Wisconsin bill different payers. The hospital markets are highly concentrated and mergers are making them more so. Medical practices submit claims to payers depending on where the practice is located in Wisconsin.'
REGIONS = [   # (region, cities, health systems, billing note): the doc's H3 "Region: cities" split for the column label
    ('Southeast', 'Milwaukee, Waukesha, Kenosha and Racine', 'Aurora Health Care, Froedtert ThedaCare, Ascension Wisconsin, Children\'s Wisconsin, ProHealth Care.', 'Many systems are present, so check network status at every visit.'),
    ('South Central', 'Madison', 'UW Health, SSM Health Wisconsin, GHC of South Central Wisconsin', 'GHC\'s BadgerCare Plus HMO covers 7 counties; Quartz is tied to UW Health'),
    ('Northeast', 'Green Bay, Appleton, Oshkosh', 'Emplify Health (Bellin), Froedtert ThedaCare', 'Network Health is partly owned by Froedtert ThedaCare'),
    ('Central & North', 'Wausau, Marshfield', 'Aspirus, Marshfield Clinic Health System', 'Security Health Plan is owned by Marshfield Clinic, so credentialing with it matters'),
    ('West', 'La Crosse, Eau Claire', 'Emplify Health (Gundersen)', 'Practices near the border often bill Minnesota plans too'),
]

FAQ = [
    ('What do Wisconsin medical billing services include?', 'Our ' + a(M + 'medical-billing-services/', 'medical billing services') + ' in Wisconsin helps providers manage eligibility verification, claim submission process, medical coding, ' + a(M + 'denial-management-services/', 'denial management') + ', and accounts receivable follow-up. If you want to get ' + a(M + 'medical-credentialing-services/', 'credentialed') + ' in Wisconsin or go through a revalidation process for ForwardHealth, our experts help you do these.'),
    ('I\'m licensed in another state. Can I bill BadgerCare Plus patients?', 'Yes. There is one thing you need to do first. Getting enrolled in Wisconsin Medicaid is compulsory for an out-of-state provider who treats BadgerCare Plus, Medicaid or SeniorCare members. ' + x('https://www.forwardhealth.wi.gov/WIPortal/Subsystem/Certification/EnrollmentCriteria.aspx?topic=13', 'ForwardHealth requires') + ' out-of-state providers to revalidate every three years in the same way as the in-state providers do.'),
    ('Can I bill the injured worker if the workers\' comp insurer pays less?', 'No, it cannot be done once you receive the notice of the dispute. This applies once the insurer has notified you that it is disputing the fee and telling that it is unreasonable. ' + x('https://docs.legis.wisconsin.gov/statutes/statutes/102/16', 'Wis. Stat. 102.16(2)(b)') + ' does not allow you to collect the disputed amount from the employee and you cannot sue them either. The way to dispute this is the fee dispute filed with the Wisconsin Department of Workforce Development (DWD).'),
    ('Why was my ForwardHealth claim denied after I submitted it on time?', 'There is a chance of front end errors, like wrong member ID or any information missed on the claim. A claim can be submitted on time but still get denied due to reasons mentioned in the previous sentence, because ForwardHealth counts only a correct and complete claim as filed. If the 365 days pass before the claim is fixed, resubmission can be done only if it meets one of the exceptions. So, checking the claim before it goes out is the most important thing you can do.'),
    ('How much do medical billing services cost in Wisconsin?', 'The rate is not fixed, every billing service provider in Wisconsin has its own pricing. Largely, it depends on specialty, volume of claims, and payer mix. As the state of Wisconsin has a large payer mix with various rules and deadlines, the billing services pricing depends on the practice and the insurance plans the patients have. We quote the pricing after reviewing the status of current claims, we do not offer a flat rate for every practice.'),
]


# ---------------------------------------------------------------- new sections
COLS = 'display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.35fr); column-gap: 32px;'


def plans_section():
    """Two-column ownership table: navy header row, alternating rows, green accent on the left."""
    head = div([p(c, 'color: var(--PureWhite); font-size: 14px; font-weight: 600;') for c in ('Health plan', 'Owned or controlled by')],
               COLS + ' padding: 18px 28px; background: var(--DeepSkyBlue);', mobile_extra='display: none;')
    lbl = ('&::before { content: "Owned or controlled by"; display: block; margin-bottom: 4px; font-family: var(--Poppins); '
           'font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: #8A97A6; }')
    rows = []
    for k, (plan, owner) in enumerate(PLANS):
        rows.append(div([
            p(plan, f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
            p(owner, 'color: var(--DarkGray); font-size: 15px; line-height: 1.55;', mobile_extra=lbl),
        ], COLS + ' align-items: center; padding: 18px 28px; border-top: 1px solid var(--Lightgray); '
           f'background: {"var(--PureWhite)" if k % 2 == 0 else "var(--AzureMist)"}; transition: background-color .3s ease; '
           '&:hover { background: var(--LightSkyBlue); }',
           tablet='padding: 16px 20px; column-gap: 18px;',
           mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 8px;' + (' border-top: 0;' if k == 0 else '')))
    table = div([head] + rows, 'width: 100%; border-radius: 16px; overflow: hidden; border: 1px solid var(--LightSkyBlue); '
                               'border-left: 5px solid var(--HealthGreen); background: var(--PureWhite); '
                               'box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);')
    return section([h2(PLANS_H), intro(PLANS_P, 'width: 80%; text-align: center;'), table], 'background-color: var(--BackGround);')


def forwardhealth_section():
    cards = []
    for (title, body), icon, (bgc, accent) in zip(FH, FH_ICONS, FH_TONES):
        cards.append(div([
            div([], f'flex: 0 0 52px; width: 52px; height: 52px; border-radius: 14px; background: {accent}; position: relative; '
                    f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon)} center / 24px 24px no-repeat; }}'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;', mobile='font-size: 1.1rem;'),
            p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 1.7; ' + LINKS),
        ], f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px 26px; border-radius: 20px; background: {bgc}; '
           f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([h2(FH_H), intro(FH_P, 'width: 80%; text-align: center; ' + LINKS), grid], 'background-color: var(--PureWhite);')


def regions_section():
    """Five region columns hanging off one rule line, as in the doc's screenshot."""
    cols = []
    for k, (region, cities, systems, note) in enumerate(REGIONS):
        accent = 'var(--HealthGreen)' if k % 2 == 0 else 'var(--DeepSkyBlue)'
        cols.append(div([
            p(region, f'{LABEL} color: {accent};'),
            h(cities, 'h3', f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.35;'),
            div([p('Health systems', f'{LABEL} color: var(--DarkGray);'),
                 p(systems, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6;')], 'display: flex; flex-direction: column; gap: 4px;'),
            div([p('Billing note', f'{LABEL} color: var(--DarkGray);'),
                 p(note, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6;')],
                'display: flex; flex-direction: column; gap: 4px; padding-top: 14px; border-top: 1px dashed var(--SkyBlue);'),
        ], f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 20px; border-radius: 0 0 16px 16px; '
           f'background: var(--PureWhite); border-top: 4px solid {accent}; box-shadow: 0 10px 26px rgba(15, 45, 78, 0.07); ' + HOVER))
    grid = div(cols, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 16px; align-items: stretch;',
               tablet_extra='grid-template-columns: repeat(3, minmax(0, 1fr));',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(REG_H), intro(REG_P, 'width: 80%; text-align: center;'), grid], 'background-color: var(--AzureMist);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4125)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}

    # hero: white form box; copy white on every device
    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {WI_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Wisconsin'))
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

    # deadlines: California numbered cards, white cards on light blue, hover
    dl = CA['242f0fb']
    for card, (title, body) in zip(find(dl, '2264b96')['elements'], DEADLINES):
        card['elements'][0]['settings']['title_text'] = title
        card['elements'][0]['settings']['title_size'] = 'h3'
        card['elements'][1]['settings']['paragraph']['value'] = body
        add_css(card['elements'][1], LINKS)
        add_css(card, 'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); ' + HOVER)
    add_css(dl, 'background-color: var(--AzureMist);')
    add_css(find(dl, 'e6b3a4a'), 'width: 75%; text-align: center;')
    add_css_bp(find(dl, 'e6b3a4a'), 'tablet', 'width: 100%;')

    # CTA box (Texas): white box on light grey
    cta_box = find(TX['1d90565'], '49834db')
    add_css(cta_box, 'background-color: var(--PureWhite);')
    add_css_bp(cta_box, 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    cta = section([cta_box], 'background-color: var(--BackGround);')

    # workers' comp (Texas copy + illustration): the doc has no button here
    wc = TX['d024879']
    find(wc, '1c2f452')['elements'] = [e for e in find(wc, '1c2f452')['elements'] if e['id'] != '766e9d8']
    add_css(find(wc, '0433e22'), LINKS)
    add_css(wc, 'background-color: var(--LightSkyBlue);')

    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')

    # telehealth (Texas illustration + copy): H2 then the doc's two H3 blocks
    tele = TX['0d893b1']
    col = find(tele, '08d7371')
    col['elements'] = [find(tele, 'e4752f1')]
    for title, body in TELE:
        col['elements'] += [h(title, 'h3', f'color: {NAVY}; font-size: 1.3rem; font-weight: 500; line-height: 1.35;', tablet='font-size: 1.15rem;',
                              mobile_extra='text-align: center;'),
                            p(body, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,))]
    add_css(col, 'display: flex; flex-direction: column; gap: 16px;')
    add_css(tele, 'background-color: var(--BackGround);')

    # EHR: brand blue, white heading + arrows
    ehr = TX['57e694b']
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    # testimonials + FAQ (5) white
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
                               'settings': {'html': LINK_JS.replace('ma-links', 'wi-links'), '_css_classes': 'wi-links'}})

    page = [CA['d8ac86e'], kpi, plans_section(), forwardhealth_section(), dl, cta, wc, CA['ce0a3b8'], tele, ehr,
            regions_section(), CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'Alabama', 'Oklahoma', 'Massachusetts', 'Missouri', 'IPA ', 'CMIA']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'wi_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
