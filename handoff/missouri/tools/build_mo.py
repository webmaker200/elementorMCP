"""Build the Missouri state page from the content doc "Medical Billing Services in Missouri".

Sections follow the doc's screenshots:
  hero (copy + audit form)                       <- California d8ac86e            (doc image6)
  KPIs (3)                                       <- California ad92569            (image10)
  Missouri's claim clocks table                  new                              (image3)
  MO HealthNet two lanes                         <- Texas b289cf6                 (image8)
  Two Blue Cross plans (text + illustration)     Behavioral Health row classes    (image4)
  deadlines CTA box                              <- Texas 49834db                 (image12)
  specialties                                    <- California ce0a3b8            (image11)
  other payers and rules (5 numbered cards)      <- California 242f0fb            (image7)
  EHR carousel                                   <- Texas 57e694b                 (image5)
  St. Louis / Kansas City (2 cards + line)       <- California d4a5b2b            (image13)
  testimonials, FAQ (9), bottom CTA bar          <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/mo_data.json; deploy with deploy_mo.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, el, find, nid, regen_ids, s, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import G, LINK_JS, a, h2, image, x  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-missouri'
M = 'https://medcaremso.com/'
DEMO = f'{M}request-demo/?utm_source={SLUG}'
MO_HERO = 376853          # placeholder until a Missouri banner is uploaded
MO_THUMB = None
BLUE_IMG = 390009         # Texas handshake illustration (provider and payer), d024879

TITLE = 'Medical Billing Services in Missouri | MedCare MSO'
DESC = 'Medical billing services in Missouri for MO HealthNet, Medicare, Anthem and Blue KC. Every Missouri claim deadline tracked, from St. Louis to Kansas City.'
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'

# ---------------------------------------------------------------- copy (content doc; typos fixed, see README)
TEXTS = {
    # hero (California)
    '9e08573': 'Medical Billing Services in Missouri',
    '5813535': 'Whether you are located in St. Louis or Kansas City, we help providers with medical billing services in Missouri. We understand the complexities related to Missouri’s Medicaid program called MO HealthNet, where almost 80% of its members are enrolled in managed care plans. When it comes to medical billing, MO HealthNet has two separate systems and the state of Missouri has two different plans for Blue Cross Blue Shield. The commercial payers in the state have relatively smaller windows for filing claims than MO HealthNet. Our experts create accurate claims and send them on the correct routes to avoid denials and payment delays.',
    # KPIs (California)
    '2cc357f': 'Numbers That Define Our Medical Billing Services in Missouri',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    # MO HealthNet lanes (Texas b289cf6)
    'd01a58e': 'MO HealthNet Billing: Two Lanes, Different Rules',
    '2541eef': 'About 8 out of 10 people are a part of a managed care plan in Missouri’s Medicaid program which is MO HealthNet. The rest are covered in fee-for-service and the two routes are billed in a different manner.',
    '0b0a69d': 'About 2 in 10 members', '532db1c': 'Fee-for-service lane',
    '65f4cd7': 'About 8 in 10 members', 'c88757c': 'Managed care lane',
    '680f3a9': 'The trap: MMAC enrollment is not a plan network',
    'f0ff24f': 'If you get enrolled with MMAC, it makes you a MO HealthNet provider, but this ' + x('https://oembed-dss.mo.gov/sites/mydss/files/media/file/2026/08/20260825-Participation-Requirements-for-MO-HealthNet-Managed-Care-Participation-49-12docx.docx', 'does not put you in any network of managed care plan') + '. The contract with each plan is done separately. For clinicians who only refer or order, enrolling with MMAC as non-billing providers is essential. If this enrollment is not done, the claims that depend on their orders can be denied.',
    # CTA box (Texas)
    'ed5af0a': 'Are Missouri deadlines costing your practice?',
    '03c921a': 'Send us your claims data and we will show you where revenue is slipping and how you can improve financial outcomes.',
    'ef30ad8': 'Get My Free Billing Audit',
    # other payers (California 242f0fb)
    'ae498ae': 'Other Missouri Payers and Rules',
    'e6b3a4a': 'Here are some other payers and rules that govern them, we manage all types of claims for healthcare providers in Missouri.',
    # EHR (Texas)
    'a9838b4': 'EHR Flexible Billing Solutions in Missouri',
    # cities (California d4a5b2b)
    'c86391c': 'A Medical Billing Company in Missouri, From St. Louis to Kansas City',
    '29080ac': 'The two biggest markets in the state of Missouri are at the opposite ends and they have different payers. Anthem mostly works in St. Louis and Blue KC works in Kansas City. Our medical billing company in Missouri knows both.',
    # FAQ
    '8c643c4': 'FAQs',
    # bottom CTA (Texas)
    '497cf92': 'Talk to a Medical Billing Company in Missouri',
    '58b14ce': 'Tell us about your practice, your payers and where claims get stuck. We\'ll show you where your revenue is slipping and what it takes to fix it.',
    '249933c': 'Get My Free Billing Audit',
}

LANES = {
    '9e131f0': 'Enroll with Missouri Medicaid Audit and Compliance (MMAC).',
    '195517c': 'Bill MO HealthNet directly through ' + x('https://www.emomed.com', 'eMOMED') + ', the state\'s billing portal.',
    '7dc9990': 'File within 12 months of the date of service.',
    '28d9303': 'Bill the patient\'s plan: Healthy Blue, Home State Health or UnitedHealthcare Community Plan.',
    '178d042': 'Children in foster care are in Show Me Healthy Kids, run by Home State Health.',
    '00f1f53': 'Each plan sets its own credentialing, prior authorization, portal and filing limit.',
}
LANES_END = 'We check every patient’s claim in-depth to determine the exact route and the plan, so the claim goes to the correct payer that will accurately pay for it.'

CLOCK_H = 'Missouri’s <span>Claim Clocks</span>'
CLOCK_P = 'Every Missouri payer runs on its own deadline, and practices lose money when they apply one payer\'s clock to another. Here is every clock we track for you.'
R383 = x('https://revisor.mo.gov/main/OneSection.aspx?section=376.383', 'RSMo 376.383')
R384 = x('https://revisor.mo.gov/main/OneSection.aspx?section=376.384', 'RSMo 376.384')
CSR = x('https://regulations.justia.com/states/missouri/title-13/division-70/chapter-3/section-13-csr-70-3-100', '13 CSR 70-3.100')
CLOCKS = [
    ('MO HealthNet claims', '12 months from the date of service', CSR),
    ('Medicare crossover to MO HealthNet', '6 months from Medicare\'s EOMB, or 12 months from the date of service', 'Same rule'),
    ('Commercial, in-network provider', 'Up to 6 months from the date of service, unless your contract says otherwise', R384),
    ('Commercial, out-of-network provider', 'Up to 1 year from the date of service', 'Same law'),
    ('Payer must pay a clean claim', 'By the 45th processing day; after that, 1% interest per month plus a daily penalty', R383),
    ('Payer asks for money back', 'Not more than 12 months after paying, except for fraud or misrepresentation', 'RSMo 376.384'),
]
CLOCK_NOTE = 'Most practices never collect the late-payment interest they\'re owed, because nobody tracks the 45th processing day. We do, and we follow up the day a claim passes it.'

BLUE_H = 'Two Blue Cross Plans <span>in One State</span>'
BLUE_P = 'The state of Missouri has two Blue Cross plans and the patient’s card is the deciding factor which one the provider bills.'
BLUES = [
    ('Blue Cross and Blue Shield of Kansas City (Blue KC)', 'The insurances cover the areas when it comes to Blue KC. It covers greater Kansas City and northwest Missouri, a ' + x('https://www.bluekc.com/frequently-asked-questions/', '32-county area') + ': 30 counties in Missouri plus Johnson and Wyandotte counties in Kansas. This is a not-for-profit plan and the policies are its own. The provider portal and the approval lists are also its own. As the area crosses the line between the states, a practice based in Kansas City can see patients from two states, one is Missouri and the other is Kansas. Each claim should be submitted on the basis of the rules defined by the respective states.'),
    ('Anthem Blue Cross and Blue Shield', 'The rest of the state is covered by Anthem and it covers every place outside 30 Kansas City counties. It also includes St. Louis, Springfield and Columbia. This comes under Elevance Health’s umbrella and runs on its portal, medical policies. The prior authorization lists are also separate from Blue KC’s lists. Anthem is the main commercial Blue plan for most of the medical practices located in southern, eastern, and central Missouri. So, the rules of this commercial plan are followed for a major share of their claims.'),
]

OTHERS = [
    ('Medicare', 'There is a contractor for Jurisdiction 5 that covers Iowa, Kansas, Missouri and Nebraska. The name of this contractor is WPS Government Health Administrators and the Medicare Part A and B claims go there. There is a catch, every Medicare claim does not go to WPS. There is a separate contractor for hospice and home health claims, which is CGS. Patients who have a Medicare Advantage plan have a claim route that goes to that plan. In a case where patients possess both Medicare and MO HealthNet, Medicare is the primary payer. Most crossover claims are routed to MO HealthNet automatically, and the ones that don’t cross over must be filed by the practice within MO HealthNet’s crossover deadline.<br><br>Our experts check the entire journey of the claim, its creation and where it should go for accurate payment.'),
    ('Workers’ Compensation', 'There are a few states in the US that do not have the medical fee schedule of workers’ comp. Missouri is one of them. There is a rule ' + x('https://labor.mo.gov/dwc/healthcare-providers', 'RSMo 287.140') + ', which says that the fees must be “fair and reasonable”, and this allows the insurer to decide. The insurer considers, in this case, what is the reasonable fee and often the payments are less than billed. The authorization requirements are also a part of this process and the employer or the insurer it has, authorizes for treatment. Where do our experts play their part? We keep track of claims and authorizations. Our experts analyze the claims and see where the disputes are possible for underpayments.'),
    ('Surprise Billing', x('https://insurance.mo.gov/health-insurance/external-arbitration-process-out-network-surprise-bills', 'Missouri’s surprise billing law') + ' (RSMo 376.690) says that the emergency care at an in-network facility by an out-of-network professional is covered. The professional who performs the procedure submits the claim to the insurer of the patient. Now, the insurer receives the claim and has to offer a reasonable payment within 45 processing days. If the professional is enrolled with any of the insurer’s networks, the network’s highest rate is offered. Both sides can negotiate if the offer is declined but the parties have 60 days to do it. When this time passes, arbitration can be initiated by either party and this is done through a state-designated arbitrator. What does the patient pay? The patient pays only the in-network cost sharing. Our experts keep an eye on the claims, bill these claims accurately and track negotiation deadlines.'),
    ('Telehealth', 'Under RSMo 376.1900, commercial plans must cover telehealth on the same basis as in-person care. They cannot charge patients a higher amount for deductible, co-pay or coinsurance. In the same way, they cannot put annual or lifetime limits on telehealth benefits that don’t apply to in-person care. In the state of Missouri, commercial plans are not required to pay telehealth at the in-person rate. The payments depend on each contract, so the rate can differ from one plan to another. MO HealthNet pays telehealth the same way it pays in-person visits. How does Medicare pay? It pays telehealth claims as per federal rules. We understand the complexities in the telehealth rules and take care while submitting claims, so the claim goes the right way and accurate payments are received.'),
    ('State Employee Plans', 'Missouri Consolidated Health Care Plan (MCHCP) is what covers the state employees. It also covers the retirees. We check the patient’s card and decide which insurer should be billed as the benefits are administered by commercial carriers. We follow the specific rules of the carrier to avoid errors and help ensure accurate claim submissions.'),
]

CITIES = [
    ('Medical Billing in St. Louis', 'The practices in St. Louis work with the biggest health systems of the state. BJC HealthCare, SSM Health and Mercy, and most commercial patients carry Anthem. Our experts submit clean claims to MO HealthNet, Medicare, and commercial plans for primary care, specialty practices, and behavioral health practices.'),
    ('Medical Billing in Kansas City', 'Medical practices in Kansas City offer services to patients with Blue KC more than anywhere else in Missouri. We take care of the state line to help ensure clean claim submissions by sorting the Missouri and Kansas sides. So, the claim goes to the payer that will pay for it accurately.'),
]
CITIES_END = '<strong>Across the state:</strong> Springfield practices near CoxHealth and Mercy, Columbia practices near MU Health Care, and rural practices from the Bootheel to northwest Missouri.'

FAQ = [
    ('How much do medical billing services in Missouri cost?', 'There are various factors that determine the rate of medical billing services in Missouri. But it is not a formal or declared method. It varies from one billing provider to another. The rate depends on the percentage of collections and the specialty. Other factors are payer mix and claim volume of a practice. If the billing provider has to manage diverse claims with MO HealthNet and workers’ comp cases, the rates can be higher, because these claims need more follow-up. We quote the pricing after reviewing your practice and analyze the claims.'),
    ('How do I choose between medical billing companies in Missouri?', 'Ask questions that test Missouri knowledge, not just general billing:<br>• Do they bill both MO HealthNet lanes, fee-for-service through eMOMED and all three managed care plans?<br>• Do they work with both Blue plans, Anthem and Blue KC?<br>• How do they track Missouri’s filing limits and the 45-processing-day payment rule?<br>• How do they handle workers’ comp claims when there’s no fee schedule?<br>• What reports will you see each month, and who is your contact?<br>Specific answers show a company knows Missouri billing; vague ones show where claims will slip.'),
    ('What do Missouri medical billing services include?', 'The full revenue cycle management is included. Eligibility verification and checking the plan, prior authorization checks and approvals, medical billing and coding supported by ' + a(M + 'ai-eco-system/ai-medical-coding/', 'AI coding') + ', claim submission through eMOMED and each payer’s route. The payment posting is done against the contracts you have, ' + a(M + 'services/denial-management-services/', 'denial management') + ', ' + a(M + 'services/ar-recovery-services/', 'A/R recovery') + ' and ' + a(M + 'services/medical-credentialing-services/', 'medical credentialing') + ' with MMAC, Medicare and each managed care plan.'),
    ('What is the filing limit for MO HealthNet?', 'The limit for filing is 12 months from the date of service in the case of MO HealthNet and this is for fee-for-service claims. For patients having Medicare insurance, most claims cross over automatically as Medicare pays first. When a claim does not cross over, the practice must file it within 6 months of Medicare’s Explanation of Medicare Benefits (EOMB), or within 12 months of the date of service. The managed care plans have their own limits for filing. Some managed care plans are: Healthy Blue, Home State Health, UnitedHealthcare and Show Me Healthy Kids.'),
    ('Does MMAC enrollment cover MO HealthNet managed care plans?', 'No, this is not the case. When you get enrolled with Missouri Medicaid Audit and Compliance (MMAC), it makes you a MO HealthNet provider as it is already mentioned in the page. You can only see the fee-for-service patients in this case. If you want to treat the patients having Healthy Blue, Home State Health, UnitedHealthcare or Show Me Healthy Kids in-network, you need to get credentialed and contracted with each plan separately. Around 8 in 10 MO HealthNet members are in managed care, so the healthcare provider enrolled with MMAC can be out-of-network for most of the state’s Medicaid patients. There is also a catch that is important to address here which is enrolling as non-billing providers with MMAC if the clinicians only order or refer.'),
    ('How fast must commercial insurers pay in Missouri?', 'Under RSMo 376.383, electronic claims must be acknowledged by the insurer within 48 hours. Apart from this, 30 processing days are given to send the status of the claims. By the 45th processing day, it is supposed to pay a clean claim which is error-free. The 1% interest adds every month for late payments along with a daily penalty. We track the payments so we can avoid the delays.'),
    ('Can an insurer take back a payment in Missouri?', 'Only within limits. Under RSMo 376.384, a commercial insurer can’t request a refund or offset more than 12 months after it paid the claim, except in cases of fraud or misrepresentation by the provider. We track every recoupment request against that date and challenge the ones that come too late.'),
    ('Does Missouri require equal pay for telehealth?', 'For the commercial plans, the answer is no. Missouri law requires commercial plans to cover telehealth on the same basis as in-person care, but it does not require them to pay the same rate. MO HealthNet pays the telehealth the same way it pays physical visits. Medicare, in this scenario, follows the federal rules. Our experts check the route of the telehealth claims and the payers involved to avoid errors and compare payments with the contract.'),
    ('Is it safe to outsource medical billing in Missouri?', 'Yes, if the setup is accurate, it is safe. Under the HIPAA law, a billing company needs to have a business associate agreement before the work starts. The reason is that the billing company has to handle patient data when you hire them. Once you are outsourcing medical billing services in Missouri, ask how the data is handled and how they control data breach. We sign a business associate agreement with every client before we touch patient data.'),
]


# ---------------------------------------------------------------- new / rebuilt sections
COLS = 'display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1.6fr) minmax(0, 0.8fr); column-gap: 28px;'


def clocks_section():
    head = div([p(c, 'color: var(--PureWhite); font-size: 14px; font-weight: 600;') for c in ('Clock', 'Deadline', 'Rule')],
               COLS + ' padding: 18px 28px; background: var(--DeepSkyBlue);', mobile_extra='display: none;')
    lbl = lambda t: (f'&::before {{ content: "{t}"; display: block; position: static; margin-bottom: 4px; font-family: var(--Poppins); '
                     'font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: #8A97A6; }')
    rows = []
    for k, (clock, deadline, rule) in enumerate(CLOCKS):
        rows.append(div([
            p(clock, f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
            p(deadline, 'color: var(--DarkGray); font-size: 15px; line-height: 1.55;', mobile_extra=lbl('Deadline')),
            p(rule, 'color: var(--DeepSkyBlue); font-size: 14px; font-weight: 500; line-height: 1.5; & a { color: var(--DeepSkyBlue); }',
              mobile_extra=lbl('Rule')),
        ], COLS + ' align-items: start; padding: 20px 28px; border-top: 1px solid var(--Lightgray); '
           f'background: {"var(--PureWhite)" if k % 2 == 0 else "var(--BackGround)"}; transition: background-color .3s ease; '
           '&:hover { background: var(--AzureMist); }',
           tablet='padding: 18px 20px; column-gap: 18px;',
           mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 10px;' + (' border-top: 0;' if k == 0 else '')))
    table = div([head] + rows, 'width: 100%; border-radius: 16px; overflow: hidden; border: 1px solid var(--LightSkyBlue); '
                               'background: var(--PureWhite); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);')
    note = div([p(CLOCK_NOTE, 'color: var(--DarkGray); line-height: 170%;', gclasses=(TEXT,))],
               'width: 100%; padding: 18px 24px; border-radius: 12px; background: var(--PureWhite); border-left: 4px solid var(--HealthGreen);')
    return section([h2(CLOCK_H), intro(CLOCK_P, 'width: 75%; text-align: center;'), table, note], 'background-color: var(--BackGround);')


def blue_section():
    text = div([d for t, body in BLUES for d in (
        h(t, 'h3', f'color: {NAVY}; font-size: 1.3rem; font-weight: 500; line-height: 1.35;', tablet='font-size: 1.15rem;'),
        p(body, LINKS, gclasses=(G['bh-s22'], TEXT)))],
        gclasses=(G['bh-s25'], G['w-50'], G['p-0']))
    pic = div([image(BLUE_IMG, 'Two Blue Cross plans in Missouri', (G['bh-s26'],))], gclasses=(G['bh-s24'], G['w-50'], G['p-0']))
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 6rem;',
              tablet='gap: 3rem;', mobile_extra='flex-direction: column;')
    return section([h2(BLUE_H), intro(BLUE_P, 'width: 75%; text-align: center;'), row], 'background-color: var(--AzureMist);')


OTHER_ICONS = [
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>",                       # Medicare
    "<path d='M14 4l6 6-9 9H5v-6z'/><path d='M12 6l6 6'/>",                                                      # workers' comp (tool)
    "<path d='M12 3v18'/><path d='M5 7h14'/><path d='M5 7l-3 7h6z'/><path d='M19 7l-3 7h6z'/>",                  # surprise billing (scales)
    "<rect x='3' y='5' width='14' height='11' rx='2'/><path d='M17 9l4-2v9l-4-2'/><path d='M7 20h6'/>",           # telehealth
    "<path d='M4 21V8l8-5 8 5v13'/><path d='M9 21v-6h6v6'/><path d='M4 21h16'/>",                                # state employee plans
]
OTHER_TAGS = ['Payer', 'Rule', 'Rule', 'Rule', 'Payer']
# bento: (grid-column span, tone)
OTHER_LAYOUT = [(1, 'blue'), (1, 'white'), (1, 'white'), (1, 'green'), (2, 'white')]   # 2-column grid, last card full width


def others_section():
    """Bento grid: wide and narrow cards with colour accents instead of five equal tall boxes."""
    cards = []
    for k, ((title, body), icon, tag, (span, tone)) in enumerate(zip(OTHERS, OTHER_ICONS, OTHER_TAGS, OTHER_LAYOUT), 1):
        dark = tone == 'blue'
        bgc = {'blue': 'var(--DeepSkyBlue)', 'green': 'var(--LightGreenBackground)', 'white': 'var(--PureWhite)'}[tone]
        fg, sub = ('var(--PureWhite)', 'rgba(255, 255, 255, 0.85)') if dark else (NAVY, 'var(--DarkGray)')
        ibg = 'rgba(255, 255, 255, 0.18)' if dark else 'var(--DeepSkyBlue)'
        chip = ('color: var(--PureWhite); background: rgba(255, 255, 255, 0.18);' if dark else
                'color: var(--DeepSkyBlue); background: var(--AzureMist);')
        link = 'color: var(--PureWhite) !important;' if dark else 'color: var(--DeepSkyBlue);'
        cards.append(div([
            div([div([], f'flex: 0 0 46px; width: 46px; height: 46px; border-radius: 12px; background: {ibg}; position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon)} center / 22px 22px no-repeat; }}'),
                 div([p(tag, f'font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; border-radius: 999px; '
                             f'padding: 3px 10px; width: fit-content; {chip}'),
                      h(title, 'h3', f'color: {fg}; font-size: 1.15rem; font-weight: 600; line-height: 1.3;')],
                     'display: flex; flex-direction: column; gap: 6px;'),
                 p(f'{k:02d}', f'margin-left: auto; color: {"rgba(255, 255, 255, 0.25)" if dark else "var(--LightSkyBlue)"}; '
                               'font-size: 2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: center; gap: 14px;'),
            p(body, f'color: {sub}; font-size: 14.5px; line-height: 1.65; & a {{ {link} text-decoration: underline; }}'
                    + (' column-count: 2; column-gap: 40px;' if span == 2 else ''),
              tablet='column-count: 1;'),
        ], f'grid-column: span {span}; display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 18px; '
           f'background: {bgc}; ' + ('' if dark else 'border: 1px solid var(--Lightgray); ')
           + 'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.06); ' + HOVER,
            mobile_extra='grid-column: span 1; padding: 22px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2('Other Missouri Payers <span>and Rules</span>'),
                    intro('Here are some other payers and rules that govern them, we manage all types of claims for healthcare providers in Missouri.',
                          'width: 75%; text-align: center;'), grid], 'background-color: var(--AzureMist);')


CITY_TAGS = [('Main commercial Blue plan', 'Anthem', 'var(--DeepSkyBlue)'), ('Main commercial Blue plan', 'Blue KC', 'var(--HealthGreen)')]
PIN = stroke_icon("<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>")


def cities_section():
    cards = []
    for (title, body), (lbl, plan, accent) in zip(CITIES, CITY_TAGS):
        cards.append(div([
            div([div([], f'flex: 0 0 54px; width: 54px; height: 54px; border-radius: 50%; background: {accent}; position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {PIN} center / 26px 26px no-repeat; }}'),
                 h(title, 'h3', f'color: {NAVY}; font-size: 1.3rem; font-weight: 600; line-height: 1.3;', mobile='font-size: 1.15rem;')],
                'display: flex; flex-direction: row; align-items: center; gap: 16px;'),
            div([p(lbl, f'{LABEL} color: var(--DarkGray);'),
                 p(plan, f'color: {accent}; font-size: 15px; font-weight: 600; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 12px; '
                'padding: 12px 16px; border-radius: 10px; background: var(--BackGround);'),
            p(body, 'color: var(--DarkGray); line-height: 170%;', gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], f'display: flex; flex-direction: column; gap: 18px; padding: 30px 28px; border-radius: 20px; background: var(--PureWhite); '
           f'border-top: 5px solid {accent}; box-shadow: 0 12px 30px rgba(15, 45, 78, 0.08); ' + HOVER,
            mobile='padding: 24px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 26px;',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    strip = div([div([], f'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 10px; background: var(--DeepSkyBlue); position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {PIN} center / 20px 20px no-repeat; }}'),
                 p(CITIES_END, 'color: var(--DarkGray); line-height: 165%; & strong { color: var(--DeepSkyBlue); font-weight: 600; }', gclasses=(TEXT,))],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 18px 24px; border-radius: 14px; '
                'background: var(--PureWhite); border: 1px dashed var(--SkyBlue);', mobile='align-items: flex-start;')
    return section([h2('A Medical Billing Company in Missouri, <span>From St. Louis to Kansas City</span>'),
                    intro(TEXTS['29080ac'], 'width: 80%; text-align: center;'), grid, strip], 'background-color: var(--BackGround);')



# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4124)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}

    # hero: no button in the doc; white form box; copy white on every device
    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {MO_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Missouri'))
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

    kpi = CA['ad92569']
    kpi['elements'] = [e for e in kpi['elements'] if e['id'] != '476839a']
    add_css(kpi, 'background-color: var(--PureWhite);')

    # MO HealthNet lanes (Texas two tracks): no "which plan" pill; closing line under the trap box
    lanes = TX['b289cf6']
    lanes['elements'] = [e for e in lanes['elements'] if e['id'] != '5d0524e']
    for i, t in LANES.items():
        find(lanes, i)['settings']['description_text'] = t
    for card in find(lanes, '79520b2')['elements']:
        add_css(card, 'background-color: var(--AzureMist); border: 1px solid var(--LightSkyBlue); ' + HOVER)
    lanes['elements'].append(intro(LANES_END, 'width: 85%; text-align: center;'))
    add_css(find(lanes, '2541eef'), 'width: 80%; align-self: center; text-align: center;')
    add_css_bp(find(lanes, '2541eef'), 'tablet', 'width: 100%;')
    add_css(find(lanes, 'f0ff24f'), '& a { color: var(--PureWhite) !important; text-decoration: underline; }')
    for bp in ('desktop', 'tablet', 'mobile_extra', 'mobile'):
        add_css_bp(find(lanes, 'f0ff24f'), bp, 'color: var(--PureWhite) !important;')
    add_css(lanes, 'background-color: var(--PureWhite); background-image: none; & .elementor-icon-box-description a { color: var(--DeepSkyBlue); text-decoration: underline; }')

    # CTA box (Texas), white box on light grey
    cta_box = find(TX['1d90565'], '49834db')
    add_css(cta_box, 'background-color: var(--PureWhite);')
    add_css_bp(cta_box, 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    cta = section([cta_box], 'background-color: var(--BackGround);')

    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')

    oth = others_section()

    # EHR: brand blue, white heading + arrows
    ehr = TX['57e694b']
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    ct = cities_section()

    # testimonials + FAQ (9) white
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
                               'settings': {'html': LINK_JS.replace('ma-links', 'mo-links'), '_css_classes': 'mo-links'}})

    page = [CA['d8ac86e'], kpi, clocks_section(), lanes, blue_section(), cta, CA['ce0a3b8'], oth, ehr, ct,
            CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'Alabama', 'Oklahoma', 'Massachusetts', 'IPA ']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'mo_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
