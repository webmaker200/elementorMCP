"""Build the Utah state page from the content doc "Medical Billing Services in Utah" (copy is the doc's own text).

  hero (copy + audit form)                                     <- California d8ac86e
  Our Medical Billing Results (3 KPI cards)                    native              PureWhite
  Utah Medical Billing at a Glance (5-col table + sources)     native              AzureMist
  Medicaid: ACOs, behavioral health by county, 365-day clock   native              PureWhite
  Get Medical Billing Services in Utah (CTA)                   native              LightGreenBackground
  Select Health and Regence: market bars, prompt pay rules     native              PureWhite
  specialties ("This section will remain the same")            <- California ce0a3b8  BackGround
  PEHP                                                          native              PureWhite
  workers' comp                                                 native              LightGreenBackground
  EHR carousel                                                  <- Texas 57e694b    DeepSkyBlue
  What Changes in 2027 (3 cards)                                native              AzureMist
  testimonials, FAQs (5)                                        <- California       PureWhite
Left out: the hero button (hero buttons were removed site-wide on Oklahoma).
Writes ../build/ut_data.json; deploy with deploy_ut.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, bullets  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'Utah'
SLUG = 'medical-billing-utah'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
HERO_IMG = 376853          # shared placeholder until a Utah banner is uploaded
THUMB = None

TITLE = 'Medical Billing Services in Utah'
DESC = ("Medical billing services in Utah for Medicaid ACO and PRISM claims, Select Health, Regence and PEHP plans, workers' comp bills and "
        "Noridian Medicare claims.")
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, pill, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.pill, wy.IC

# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Utah'
HERO_P = ('Medical practices in Utah submit claims to a small number of payers. However, each payer has its own set of rules. Most members in Medicaid are a '
          'part of the health plan instead of state fee-for-service. Most commercial patients are enrolled in two large insurers which are Select Health and '
          'Regence. Public employees have PEHP and injury claims follow the fee rules of the Labor Commission. MedCare MSO helps medical practices in Utah to '
          'submit every claim to the right payer and within the deadline mentioned by the payer. We follow up on claims to help get paid for every service '
          'offered to patients.')

RES_H = 'Our Medical Billing Results'
KPIS = [('98.5%', 'First Pass Clean Claims Rate', me.KPI_ICONS[0]), ('35%', 'Reduction in A/R', me.KPI_ICONS[1]), ('96%', 'Collection Ratio', me.KPI_ICONS[2])]

GL_H = 'Utah Medical Billing <span>at a Glance</span>'
GL_P = 'Every major payer in the state of Utah is mentioned in the table. You can use it to check a deadline before the claim goes out to the payer.'
GL_HEAD = ('Payer', 'Who it covers', 'Filing limit', 'Late-claim review', 'Late-payment rule')
GL_ROWS = [
    ('Utah Medicaid (FFS and ACOs)', 'Low-income children, adults, pregnant members, people with disabilities', '365 days from date of service',
     'Request within 30 days of the denial', 'Not covered by the insurance prompt pay law'),
    ('Select Health, Regence, other commercial plans', 'Employer and individual plans', 'Set by your contract', 'Set by the plan',
     '30 days to pay or deny; late fee of 0.033% per day'),
    ('PEHP', 'State and local public employees', '12 months (15 for COB)', 'Through PEHP\'s appeal process', '—'),
    ('Workers\' comp', 'Injured workers', '1 year from date of service', 'Reevaluation request to the payor', '45 days to pay; 8% interest on awarded care'),
    ('Medicare (Noridian)', 'Medicare Part A and B', '12 months from date of service', 'Medicare appeals process', 'Federal Medicare rules'),
]
GL_SRC = ('<strong>Sources:</strong> Utah Medicaid Provider Manual Section I; Utah Code 31A-26-301.6; pehp.org; Utah Admin. Code R612-300-7; '
          '42 CFR 424.44.')

MD_H = 'Medicaid Billing in Utah: <span>ACOs, PRISM and 365 Days</span>'
MD_P1 = ('Most Medicaid members in the state of Utah get physical health care through one of four Accountable Care Organizations (ACOs): Health Choice Utah, '
         'Healthy U, Molina Healthcare, and Select Health Community Care. If the patient is enrolled in the plan, the claim is submitted to the plan. In case '
         'the claims are sent to the Utah Medicaid but the services are covered by the plan, these are denied.')
ACOS = ['Health Choice Utah', 'Healthy U', 'Molina Healthcare', 'Select Health Community Care']
MD_P2 = ('Behavioral health claims are dependent on the county. Adult Expansion members in Weber, Davis, Salt Lake, Utah and Washington counties are in Utah '
         'Medicaid Integrated Care (UMIC) plans. This covers both physical and behavioral health. In areas other than these, mental health and substance abuse '
         'services are routed to the county’s Prepaid Mental Health Plan (PMHP).')
UMIC = ('Utah Medicaid Integrated Care (UMIC)', ['Weber', 'Davis', 'Salt Lake', 'Utah', 'Washington'])
PMHP = 'Prepaid Mental Health Plan (PMHP)'
CLK_H = 'What is the 365-day clock and its exceptions?'
CLOCK = [
    ('365 days', 'Most medical claims have 365 days from the date of service. For institutional claims with a span of dates, the 365 days start from the end date.'),
    ('6 months', 'Medicare crossovers have 365 days from the date of service or 6 months after the decision of Medicare.'),
    ('TCN', 'Corrections in the claims should be made on the basis of rules. Whether it is replacement or void, it should carry the original claim’s TCN or it gets rejected.'),
    ('180 days', 'For late prior authorization cases, a retroactive authorization must be requested within 180 days of service.'),
    ('30 days', 'If a claim denial occurs due to late submission, you have 30 days to ask for a review.'),
]
MD_END = 'As a medical billing company in Utah, we check the eligibility of the patients before the visit and send the claim on the accurate route.'

CTA_H = 'Get Medical Billing Services in Utah'
CTA_P = ('Four ACOs, two leading commercial carriers, PEHP and a fee-standard workers\' comp system each come with their own deadlines. MedCare MSO reviews '
         'your payer mix, aging and denial patterns, then shows you where claims are slowing down.')
CTA_BTN = 'Request a Free Billing Review'

SR_H = 'Billing Select Health and Regence <span>Claims in Utah</span>'
SR_P = ('There are two major commercial insurance carriers in Utah. Select Health has about 44% and Regence BlueCross BlueShield of Utah about 30%, and '
        'UnitedHealthcare at 13% in the large group market. There is a prompt pay law in Utah (Utah Code 31A-26-301.6) which says:')
SHARES = [('Select Health', 44, 'var(--DeepSkyBlue)'), ('Regence BlueCross BlueShield of Utah', 30, 'var(--HealthGreen)'), ('UnitedHealthcare', 13, '#8A97A6')]
SHARE_LBL = 'large group market'
PROMPT = [
    ('30 days', 'The insurer has 30 days to pay or deny the claim, if it is denied, a written reason must be there.'),
    ('15 days', 'The insurer can have a 15-day extension if the matters were out of its control along with a written notice before day 30.'),
    ('45 / 20 days', 'The insurer must clearly say what it needs and give 45 days at least to medical practices to send these details. Once the details are '
     'received, the insurer has to pay within 20 days.'),
    ('0.033% per day', 'The rule for late fee is: the amount owed × days late × 0.033% per day. This is separately listed on the payment.'),
    ('1 or 2 years', 'The take back limits are based on this rule: an insurer can generally take back overpayment within one year or two years for '
     'coordination of benefits errors. The same timelines are there for underpayments, so medical practices should follow the rules.'),
]
SR_END = 'Our medical billing services in Utah are meant to work according to the payer rules for Select Health and Regence. We track every claim against its time window.'

PE_H = 'How Do You Bill PEHP <span>for Utah Public Employees?</span>'
PE_P = ('PEHP (Public Employees Health Program) is a health plan for state employees and many local governments and school districts. Some rules that are '
        'needed to watch here are:')
PEHP = [('12 / 15 months', 'Healthcare providers who are contracted must submit within 12 months of the date of service. They can submit in 15 months when '
         'coordination of benefits applies.', IC['clock']),
        ('MultiPlan', 'Out-of-state care is handled by PEHP through MultiPlan.', IC['pin'])]
PE_END = ('Outsourcing medical billing services in Utah allows medical practices to let experts manage all types of medical claims. We verify the details of '
          'the PEHP members to make sure that the route of the claims stays accurate.')

WC_H = 'Workers\' Comp Medical Billing <span>in Utah</span>'
WC_P = ('The employers in Utah buy workers’ comp from private carriers or the Workers Compensation Fund (WCF), or self-insure. Fees follow the Labor '
        'Commission\'s Medical Fee Standards. This is updated every year. There are some rules that matter for medical practices. The first one is that the '
        'practices need to bill within one year of the date of service. This should include all the supportive documents. The insurance payer has 45 days to '
        'pay the bill and if part of the bill is disputed, the undisputed part still has to be paid within 45 days. For disputes, medical practices need to send '
        'a written request for reevaluation. If this request fails, the Labor Commission can be asked for a hearing. Our experts manage these claims within the '
        'deadlines.')
WC_FLOW = [('1 year', 'bill within one year of the date of service', 'var(--DeepSkyBlue)'),
           ('45 days', 'the payer has 45 days to pay the bill', 'var(--DeepSkyBlue)'),
           ('Reevaluation', 'written request for reevaluation', 'var(--Mustard)'),
           ('Hearing', 'the Labor Commission can be asked for a hearing', 'var(--HealthGreen)')]

CH_H = 'What Changes in Utah Medical Billing <span>in 2027?</span>'
CH_P = ('From January 01, 2027, many adults in the Utah Medicaid must meet a community engagement requirement to keep their insurance coverage. The '
        'eligibility will be checked more often after this. There are chances that patients lose their insurance between the visits, so practices should '
        'verify the coverage before every visit.')
CHANGES = [
    ('Who it applies to', 'It applies to adults from the age of 19 to 64 who are in Adult Expansion and Targeted Adult Medicaid (TAM) programs. There is an '
     'exclusion criteria in certain cases. American Indians or Alaska Native are exempt from this. Others are excluded based on specific reasons like caretaker '
     'of a child under 14 years of age or individuals with certain medical conditions.', IC['users'], '19 to 64'),
    ('What members must show', '80 hours per month are needed to show in terms of work, going to school, volunteering or a job program. Earning at least $580 '
     'per month also counts in this. Different activities can be combined to show 80 hours.', IC['clock'], '80 hours'),
    ('Why it matters for billing', 'Eligibility must be checked at every visit because there is a chance that the patient may not have the coverage in the '
     'next visit. Our medical billing experts in Utah check eligibility before the visit to avoid any errors.', IC['shield'], 'Every visit'),
]

FAQ = [
    ('Do Utah Medicaid ACOs follow the state\'s 365-day filing limit?', 'This does not always happen. Each accountable care organization sets its own claim '
     'and appeal rules. These rules are mentioned in the provider’s contract. The provider manual of the plan must be checked because the limits of the ACOs '
     'can be shorter than the limits of the state.'),
    ('Is Utah Medicaid covered by the insurance prompt pay law?', 'No. The 30-day rule and late fee in Utah Code 31A-26-301.6 apply to insurers, not to the '
     'state Medicaid program.'),
    ('Can a Utah insurer take back a payment years later?', 'Generally no. Most recoupments are limited to 12 months and 24 months for the errors related to '
     'coordination of benefits. The limit is 36 months when the improper payment resulted from a recovery by Medicaid, Medicare or another government program.'),
    ('Do Medicaid claims have to be sent electronically in Utah?', 'Yes. Utah Medicaid accepts claims only electronically, through a clearinghouse or by direct '
     'data entry in PRISM.'),
    ('Can MedCare MSO handle billing for all of these Utah payers?', 'Yes. Our medical billing services in Utah are meant to help providers manage Utah Medicaid '
     'plans, commercial insurers, PEHP, workers’ comp payers and Medicare.'),
]


# ================================================================ sections
def kpi_section():
    cards = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                  p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 2rem;'),
                  p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')],
                 'width: 100%; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding: 26px 24px; border-radius: 18px; '
                 'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER)
             for n, l, icon in KPIS]
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px;', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(RES_H), grid], 'background-color: var(--PureWhite);')


def glance_section():
    def cells(r):
        return [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                p(r[1], 'color: var(--DarkGray); font-size: 14px; line-height: 1.55;'),
                pill(r[2], 'var(--DeepSkyBlue)', 'var(--AzureMist)'),
                p(r[3], 'color: var(--DarkGray); font-size: 14px; line-height: 1.55;'),
                p(r[4], f'color: {NAVY}; font-size: 14px; font-weight: 500; line-height: 1.55;')]
    tbl = table(GL_HEAD, GL_ROWS, '1.15fr 1.3fr 1fr 1fr 1.25fr', cells_fn=cells)
    src = p(GL_SRC, f'width: 100%; color: var(--DarkGray); font-size: 13px; line-height: 1.6; & strong {{ color: {NAVY}; font-weight: 600; }}')
    return section([head(GL_H, GL_P), tbl, src], 'background-color: var(--AzureMist);')


def medicaid_section():
    chip = lambda t, c, bg: p(t, f'width: auto; color: {c}; background: {bg}; font-size: 14px; font-weight: 600; padding: 8px 16px; border-radius: 999px; '
                                 'transition: transform .3s ease; &:hover { transform: scale(1.05); }')
    aco = div([me.icon_tile(IC['clinic'], 'var(--DeepSkyBlue)', 52), body(MD_P1),
               div([chip(a, 'var(--PureWhite)', 'var(--DeepSkyBlue)') for a in ACOS], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px;')],
              'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px; border-radius: 20px; background: var(--AzureMist); ' + HOVER,
              mobile='padding: 24px 20px;')
    bh = div([me.icon_tile(IC['mind'], 'var(--HealthGreen)', 52), body(MD_P2),
              div([div([p(UMIC[0], f'{LABEL} color: #4E7A1F; font-size: 11.5px;'),
                        div([chip(c, '#4E7A1F', 'var(--PureWhite)') for c in UMIC[1]], 'display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px;')],
                       'width: 100%; display: flex; flex-direction: column; gap: 10px;'),
                   div([p(PMHP, f'{LABEL} color: var(--DarkGray); font-size: 11.5px;')], 'width: 100%; padding-top: 12px; border-top: 1px dashed var(--PastelGreen);')],
                  'width: 100%; display: flex; flex-direction: column; gap: 12px;')],
             'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px; border-radius: 20px; background: var(--LightGreenBackground); ' + HOVER,
             mobile='padding: 24px 20px;')
    grid = div([aco, bh], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    items = []
    for k, (badge, t) in enumerate(CLOCK):
        items.append(div([p(badge, f'flex: 0 0 140px; width: 140px; color: var(--PureWhite); background: {"var(--HealthGreen)" if k == 0 else "var(--DeepSkyBlue)"}; '
                                   'font-size: 1.05rem; font-weight: 700; text-align: center; padding: 14px 10px; border-radius: 12px;',
                            mobile_extra='flex: 0 0 auto; width: auto; align-self: flex-start; padding: 8px 14px;'),
                          p(t, 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.65;')],
                         'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 20px; padding: 16px; border-radius: 16px; background: var(--PureWhite); '
                         'border: 1px solid var(--Lightgray); ' + HOVER, mobile_extra='flex-direction: column; align-items: flex-start; gap: 10px;'))
    clock = div([sub_h(CLK_H)] + items, 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 22px; background: var(--BackGround);',
                mobile='padding: 20px 14px;')
    end = div([check_dot('var(--HealthGreen)', 32), p(MD_END, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.55;')],
              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding-top: 22px; border-top: 2px solid var(--HealthGreen);')
    return section([head(MD_H), grid, clock, end, cta_strip(CTA_H, CTA_P, CTA_BTN)], 'background-color: var(--PureWhite);')


def cta_section():
    return section([cta_strip(CTA_H, CTA_P, CTA_BTN)], 'background-color: var(--LightGreenBackground);')


def sr_section():
    bars = []
    for name, pct, c in SHARES:
        bars.append(div([div([p(name, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 600;'),
                              p(f'{pct}%', f'width: auto; color: {c}; font-size: 1.4rem; font-weight: 700;')],
                             'width: 100%; display: flex; flex-direction: row; align-items: baseline; justify-content: space-between; gap: 12px;'),
                         div([], f'width: 100%; height: 12px; border-radius: 6px; background: var(--Lightgray); position: relative; overflow: hidden; '
                                 f'&::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: {pct * 2}%; border-radius: 6px; background: {c}; }}')],
                        'width: 100%; display: flex; flex-direction: column; gap: 8px;'))
    share = div([p(SHARE_LBL, f'{LABEL} color: var(--DarkGray);')] + bars,
                'width: 40%; display: flex; flex-direction: column; gap: 20px; padding: 30px; border-radius: 20px; background: var(--PureWhite); '
                'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 34px rgba(15, 45, 78, 0.07); ' + HOVER, tablet='width: 100%;', mobile='padding: 22px 18px;')
    text = div([wy.h2(SR_H, 'text-align: start;', tablet='text-align: center;'), body(SR_P, tablet='text-align: center;')],
               'width: 56%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    top = div([text, share], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
              tablet='flex-direction: column; gap: 28px;')
    cards = []
    for k, (badge, t) in enumerate(PROMPT):
        accent = 'var(--HealthGreen)' if k == 3 else 'var(--DeepSkyBlue)'
        cards.append(div([p(f'{k + 1:02d}', f'{LABEL} color: #8A97A6;'),
                          p(badge, f'color: {accent}; font-size: 1.45rem; font-weight: 700; line-height: 1.15;'),
                          small(t, 'font-size: 14.5px;')],
                         f'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 24px 22px; border-radius: 18px; background: var(--PureWhite); '
                         f'border-top: 4px solid {accent}; box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; align-items: stretch;',
               tablet_extra='grid-template-columns: repeat(3, minmax(0, 1fr));', tablet='grid-template-columns: repeat(2, minmax(0, 1fr));',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    end = div([check_dot('var(--HealthGreen)', 32), p(SR_END, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.55;')],
              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 16px; background: var(--PureWhite);')
    return section([top, grid, end], 'background-color: var(--AzureMist);')


def pehp_section():
    rules = []
    for k, (badge, t, icon) in enumerate(PEHP):
        rules.append(div([me.icon_tile(icon, 'rgba(255, 255, 255, 0.14)', 52),
                          div([p(badge, 'color: #A8D46F; font-size: 1.7rem; font-weight: 700; line-height: 1.1;'),
                               p(t, 'color: rgba(255, 255, 255, 0.88); font-size: 15px; line-height: 1.65;')],
                              'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
                         'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 18px; padding: 24px 0;'
                         + ('' if k == 0 else ' border-top: 1px solid rgba(255, 255, 255, 0.16);'),
                         mobile_extra='flex-direction: column; gap: 12px;'))
    panel = div(rules, f'width: 44%; display: flex; flex-direction: column; padding: 14px 34px; border-radius: 22px; '
                       f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 18px 40px rgba(3, 103, 161, 0.22); ' + HOVER,
                tablet='width: 100%;', mobile='padding: 8px 22px;')
    end = div([check_dot('var(--HealthGreen)', 32), p(PE_END, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15.5px; font-weight: 500; line-height: 1.65;')],
              'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 20px 22px; border-radius: 16px; '
              'background: var(--AzureMist); border-left: 4px solid var(--HealthGreen);')
    text = div([wy.h2(PE_H, 'text-align: start;', tablet='text-align: center;'), body(PE_P, tablet='text-align: center;'), end],
               'width: 52%; display: flex; flex-direction: column; gap: 20px;', tablet='width: 100%;')
    row = div([text, panel], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], 'background-color: var(--PureWhite);')


def wc_section():
    steps = []
    for k, (n, t, c) in enumerate(WC_FLOW):
        steps.append(div([p(n, f'color: {c}; font-size: 1.35rem; font-weight: 700; line-height: 1.15;'),
                          p(t, 'color: var(--DarkGray); font-size: 14px; line-height: 1.5;')],
                         f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 20px; border-radius: 16px; background: var(--PureWhite); '
                         f'border-top: 4px solid {c}; box-shadow: 0 10px 24px rgba(15, 45, 78, 0.06); position: relative; ' + HOVER
                         + ('' if k == len(WC_FLOW) - 1 else ' &::after { content: "→"; position: absolute; right: -17px; top: 50%; transform: translateY(-50%); '
                                                              'color: var(--HealthGreen); font-size: 18px; font-weight: 700; z-index: 2; }'),
                         tablet='&::after { display: none; }'))
    flow = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(WC_H), intro(WC_P, 'width: 100%; text-align: center;', tablet='width: 100%;'), flow], 'background-color: var(--LightGreenBackground);')


def changes_section():
    cards = []
    for k, (t, b, icon, badge) in enumerate(CHANGES):
        bgc, accent = me.PASTEL[k % 3]
        if k == 0:
            bgc = 'var(--PureWhite)'
        cards.append(div([div([me.icon_tile(icon, accent, 50), p(badge, f'width: auto; color: {accent}; font-size: 1.3rem; font-weight: 700;')],
                              'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 12px;'),
                          h(t, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;'), small(b)],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 22px 18px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(CH_H, CH_P), grid], 'background-color: var(--AzureMist);')


# ================================================================ build
def build(ca, tx):
    random.seed(4149)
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

    spec = CA['ce0a3b8']
    add_css(spec, 'background-color: var(--BackGround);')

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'
    set_text(find(ehr, 'a9838b4'), f'EHR Flexible Billing Solutions in {STATE}')
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    faq = CA['d303d44']
    set_text(find(faq, '8c643c4'), 'FAQs')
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
                            'settings': {'html': LINK_JS.replace('ma-links', 'ut-links'), '_css_classes': 'ut-links'}})

    page = [hero, kpi_section(), glance_section(), medicaid_section(), sr_section(), spec, pehp_section(), wc_section(), ehr,
            changes_section(), CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ut_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
