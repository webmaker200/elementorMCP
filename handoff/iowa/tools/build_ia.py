"""Build the Iowa state page from the content doc "Medical Billing Services in Iowa" (copy is the doc's own text).

  hero (copy + audit form)                                          <- California d8ac86e
  Our Medical Billing Results (3 KPI cards)                         native               PureWhite
  Iowa Medical Billing Myths vs Facts                               native               AzureMist
  Does Iowa Medicaid Have One Set of Billing Rules? (split diagram,
    filing-limits table, "Not Sure Which Iowa Filing Limit" CTA)     native               PureWhite
  Workers' Comp Without a Fee Schedule (5 rule cards)              native               LightGreenBackground
  Why Wellmark Policies Shape Iowa Commercial Billing (share bars)  native               AzureMist
  specialties ("This section will remain the same")                <- California ce0a3b8 BackGround
  Verify Iowa Medicaid Eligibility at Every Visit                   native               PureWhite
  EHR carousel                                                      <- Texas 57e694b     DeepSkyBlue
  How MedCare MSO Handles Iowa Medical Billing (7 checks)           native               LightGreenBackground
  testimonials, FAQs (6)                                            <- California        PureWhite
The doc has no hero button.
Writes ../build/ia_data.json; deploy with deploy_ia.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'Iowa'
SLUG = 'medical-billing-iowa'
HERO_IMG = 376853          # shared placeholder until an Iowa banner is uploaded
THUMB = None

TITLE = 'Medical billing services in Iowa'
DESC = ("Medical billing services in Iowa for IA Health Link MCOs, Medicaid's 180- and 365-day filing limits, Wellmark and workers' comp claims.")
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, pill, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.pill, wy.IC
RED = '#C0392B'

# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Iowa'
HERO_P = ('Medical billing in Iowa has its own complexities that we manage for medical practices. The problems start when the denial comes back. Most of '
          'the Medicaid patients are associated with IA Health Link and they are covered by one of three managed care plans: Wellpoint Iowa, Iowa Total Care '
          'or Molina Healthcare of Iowa. Other patients are in Iowa Medicaid fee-for-service, where the state pays directly. Each payer in Iowa has its own '
          'rules related to prior authorization and filing limits. Commercial billing has its own shape where Wellmark Blue Cross Blue Shield covers most of the '
          'Iowans with fully insured employer plans. Our medical billing services in Iowa help medical practices avoid the errors that lead to claim denials.')

RES_H = 'Our Medical Billing Results'
KPIS = [('98.5%', 'First Pass Clean Claims Rate', me.KPI_ICONS[0]), ('35%', 'Reduction in A/R', me.KPI_ICONS[1]), ('96%', 'Collection Ratio', me.KPI_ICONS[2])]

MF_H = 'Iowa Medical Billing <span>Myths vs Facts</span>'
MYTHS = [
    ('Iowa Medicaid is one payer with one rulebook.', 'Most members are in one of three MCOs. Others stay in fee-for-service. Each has its own manual.'),
    ('Every Iowa Medicaid claim gets 365 days.', 'Fee-for-service gets 365 days. In-network MCO claims get no more than 180.'),
    ('Iowa workers\' comp pays from a fee schedule.', 'Iowa has no fee schedule. Payers pay reasonable charges or per contract.'),
    ('If workers\' comp underpays, bill the patient.', 'During a fee dispute, you can\'t seek payment from the injured worker.'),
    ('Eligibility checked once stays good all year.', 'Renewals and work rules mean coverage can change between visits.'),
]

MD_H = 'Does Iowa Medicaid Have <span>One Set of Billing Rules?</span>'
MD_P1 = ('This is not the case. There is not a single set of rules that govern medical billing in Iowa. Most members of the Iowa Medicaid are enrolled in IA '
         'Health Link. It is a managed care program of the state. There is a split that is crucial here: members of IA Health Link have to choose one of three '
         'managed care organizations (MCOs): Wellpoint Iowa, Iowa Total Care, Molina Healthcare of Iowa. There is a relatively smaller group of people that has '
         'the Iowa Medicaid fee-for-service (FFS). All Providers Manual defines the rules how FFS claims are paid.')
MD_P2 = ('What is important here for the medical practices? Before every medical claim, practices need to check whether the patient is in FFS or an MCO. If '
         'the patient is in MCO, find which MCO and then send the claims on the right track. In the same way, medical practices need to follow the rules of '
         'that specific MCO in this case.')
SPLIT_TOP = 'Iowa Medicaid'
SPLIT = [('IA Health Link', ['Wellpoint Iowa', 'Iowa Total Care', 'Molina Healthcare of Iowa'], 'var(--DeepSkyBlue)', 'var(--AzureMist)'),
         ('Iowa Medicaid fee-for-service (FFS)', ['All Providers Manual'], 'var(--HealthGreen)', 'var(--LightGreenBackground)')]
TF_H = 'Iowa Medicaid Timely Filing Limits by Payer'
TF_P = ('Medicaid timely filing limits depend on who pays the claim. Medical practices lose money due to this as they assume that every Medicaid claim has '
        'one year.')
TF_HEAD = ('Payer', 'Filing limit', 'Counted from')
TF_ROWS = [('Iowa Medicaid fee-for-service', '365 days', 'Date of service to the date Iowa Medicaid receives the claim'),
           ('IA Health Link MCOs (state rule)', 'No more than 180 days for in-network providers', 'Date of service'),
           ('Wellpoint Iowa', '180 days participating; 365 days non-participating', 'Date of service'),
           ('Molina Healthcare of Iowa', '180 days', 'Date of service')]
CTA = ('Not Sure Which Iowa Filing Limit Applies?',
       'A claim within 365 days for Iowa Medicaid fee-for-service can still be too late for Wellpoint, Iowa Total Care or Molina. We can review your open '
       'Iowa Medicaid claims and flag the ones closest to their payer\'s limit.', 'Review my Iowa Claims')

WC_H = 'Iowa Workers\' Comp Billing <span>Without a Fee Schedule</span>'
WC_P = ('The state of Iowa has not published any schedule for the workers’ comp claims. Under Iowa Code 85.27, employers must provide reasonable medical care '
        'for the injuries that occur at work. Payers pay reasonable charges or rates as per contract. Submitting claims carefully becomes a natural '
        'responsibility here which our medical billing company in Iowa is expert at. Here is how the rules work:')
WC_RULES = [
    ('Healthcare providers have to agree to the charges that the Workers\' Compensation Commissioner allows.', IC['badge']),
    ('In case of a dispute, the insurance company or the employer pays the part that is undisputed.', IC['cash']),
    ('Disputes start informally where providers can notify the employer or carrier in writing. If there is no agreement on a reviewer, each side recommends '
     'one person to the commissioner within 90 days.', IC['mail']),
    ('Medical practices should keep clean records to show the charges are reasonable and track payments. Also, put the disputes in writing.', IC['doc']),
    ('The disputed balance of workers’ comp cannot be sent to the patient.', IC['shield']),
]

WM_H = 'Why Wellmark Policies Shape <span>Iowa Commercial Billing</span>'
WM_P = ('The commercial market in Iowa is concentrated to an unusual level. About 85% of the large group market is captured by Wellmark Blue Cross Blue '
        'Shield and it holds 89% of the small group market. This implies that most commercial claims are based on the medical policies, prior authorization '
        'rules and reimbursement scenarios of one insurance carrier. When the policy updates happen at the end of Wellmark, the larger share of the commercial '
        'revenue gets affected. The figures are shared based on the data available and these market share figures are based on fully insured plans. Some '
        'plans are self-funded, especially larger employers\' health plans. Those plans can have different sets of rules even in cases where Wellmark manages '
        'them. As a medical billing company in Iowa, our experts help medical practices create and submit commercial claims accurately.')
WM_SHARES = [('Large group market', 85), ('Small group market', 89)]
WM_LBL = 'Wellmark Blue Cross Blue Shield'

EL_H = 'Verify Iowa Medicaid Eligibility <span>at Every Visit</span>'
EL_P = ('Checking eligibility beforehand helps avoid errors and payment delays for medical practices in Iowa. The changes occur rapidly due to rule changes '
        'for instance, a patient had Medicaid last month but may not have it today. Due to the changes by Iowa HHS, the medical coverage has become less '
        'stable. So, there is a need to check the eligibility before every visit and our medical billing services in Iowa verify the coverage for healthcare '
        'providers.')
EL_ITEMS = [
    ('Community engagement requirements are monthly work or community engagement commitments that members have to achieve to enroll in and keep their '
     'coverage. This is for certain adults in the Iowa Health and Wellness Plan (IHAWP). There are exemptions too for some people already meeting SNAP and FIP '
     'work requirements. Veterans with a total disability rating, American Indians and Alaska Natives are also exempted.', IC['users']),
    ('The six-month renewals are listed by Iowa HHS for Medicaid changes. So, regular checking of the eligibility is important to keep the claims cycle smooth.',
     IC['clock']),
    ('Iowa HHS lists changes to the retroactive coverage and the eligibility changes should be taken care of.', IC['doc']),
]
EL_END = ('The crucial part is that these changes can occur between the patient visits. The same patient should be checked at every visit to avoid errors. '
          'The tricky part is that there are cases where the patient does not even know that the coverage is changed. So, the claim gets denied and payments '
          'get delayed. What is the most important thing for medical practices? Checking the eligibility of the patient and MCO assignment at every visit '
          'instead of doing it once a year.')

HW_H = 'How MedCare MSO Handles <span>Iowa Medical Billing</span>'
HW = [
    'Our medical billing services in Iowa are meant to check the eligibility of the patients before every visit.',
    'For insurers in Iowa, like Iowa Medicaid FFS and Wellpoint, we follow the rules of each payer to avoid errors.',
    'The billing experts at MedCare MSO not only create accurate claims but also follow the timely filing limits to avoid denials.',
    'We manage the Wellmark denials against the latest medical policies of Wellmark.',
    'Our team of experts document workers’ comp claims and manage the disputes as per rules for health care providers.',
    'End-to-end revenue cycle management services are provided to the medical practices based in Iowa.',
    'We follow compliance rules and align the claims with the payers’ rules to avoid claim denials.',
]
HW_ICONS = ['shield', 'bldg', 'send', 'doc', 'hard', 'cash', 'badge']

FAQ = [
    ('Can I resubmit a denied Iowa Medicaid fee-for-service claim?', 'Yes. Adjustments are accepted by Medicaid and the resubmissions of denied claims is '
     'possible too. These claims must reach Medicaid within one year of the date the claim was last adjudicated. This timeline is separate from the 365-day '
     'timeline for the first claim which is counted from the date of service. This rule is specifically applied to the fee-for-service claims. The claim '
     'denials from Wellpoint, Iowa Total Care or Molina, should be dealt with their specific resubmission and appeal rules.'),
    ('What is Hawki?', 'Hawki (Healthy and Well Kids in Iowa) is Iowa\'s Children\'s Health Insurance Program (CHIP). It covers eligible children whose families '
     'earn too much for regular Medicaid. Hawki is part of Iowa\'s managed care program alongside IA Health Link, so children are enrolled with one of the same '
     'health plans. Bill the child\'s assigned plan, not Iowa Medicaid fee-for-service. Wellpoint\'s Iowa timely filing policy, for example, applies to both IA '
     'Health Link and Hawki claims. Dental coverage for Hawki runs through a separate dental plan, so dental claims follow different billing rules.'),
    ('Who decides a workers’ comp fee dispute if we cannot agree on a reviewer?', 'Under IAC 876-10.3, both parties first try to agree on one reviewer. Who '
     'are those parties? One party is a healthcare provider and the other one is the employer or insurer. What if they do not agree on one reviewer? Both '
     'parties send their recommended person to the Workers’ Compensation Commissioner within 90 days of the provider giving notice of disagreement. Now, it '
     'is the discretion of the commissioner to finalize the reviewer. The reviewer can be one of those persons or a new person.'),
    ('Do Wellpoint’s filing limits change if we are out of network?', 'Yes. There are 365 days for non-participating providers allowed by the Wellpoint Iowa '
     'as compared with 180 days for participating providers. Wellpoint counts the days this way: it subtracts the date of service from the date it receives the '
     'claim. There is another aspect of the Wellpoint policy, it says that provider contracts or a state or federal rule can set a different limit. So, '
     'checking the Wellpoint agreement is important for healthcare providers.'),
    ('Does a self-funded employer plan follow Wellmark’s rules?', 'It does not always happen. Many large employers hire a carrier to run the self-funded '
     'health plan. A self-funded plan sets its own benefits and exclusions and it generally falls under the federal rules instead of the Iowa insurance law. '
     'This implies that a plan administered by Wellmark may not follow the same benefits as a fully insured Wellmark policy.'),
    ('Which IHAWP members are exempt from community engagement requirements?', 'Iowa HHS lists exemptions for people who already meet SNAP or FIP work '
     'requirements. Veterans with a total disability rating, American Indians, Alaska Natives and members who are medically frail. Practices do not decide who '
     'is exempt, Iowa HHS decides it. The only practical way is to check Medicaid eligibility before every visit and as a medical billing company in Iowa, we '
     'do that for healthcare practices.'),
]


# ================================================================ helpers
def mark(sym, bg, size=34):
    return p(sym, f'flex: 0 0 {size}px; width: {size}px; height: {size}px; border-radius: 50%; background: {bg}; color: var(--PureWhite); '
                  'font-size: 16px; font-weight: 700; display: flex; align-items: center; justify-content: center; line-height: 1;')


def endline(t, bg='var(--AzureMist)'):
    return div([check_dot('var(--HealthGreen)', 32), p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.02rem; font-weight: 500; line-height: 1.65;')],
               f'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 22px 26px; border-radius: 16px; background: {bg}; '
               'border-left: 4px solid var(--HealthGreen);', mobile='padding: 18px;')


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


def myths_section():
    hdr = div([div([mark('✕', RED, 28), p('Myth', f'{LABEL} color: {RED}; font-size: 12px;')], 'display: flex; flex-direction: row; align-items: center; gap: 10px;'),
               div([mark('✓', 'var(--HealthGreen)', 28), p('Fact', f'{LABEL} color: #4E7A1F; font-size: 12px;')], 'display: flex; flex-direction: row; align-items: center; gap: 10px;')],
              'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; padding: 0 6px;', mobile_extra='display: none;')
    rows = []
    for myth, fact in MYTHS:
        rows.append(div([
            div([mark('✕', RED), p(myth, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15.5px; font-weight: 500; line-height: 1.55; '
                                           'text-decoration: line-through; text-decoration-color: rgba(192, 57, 43, 0.45);')],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 20px 22px; background: #FDF3F1;'),
            div([mark('✓', 'var(--HealthGreen)'), p(fact, 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.6;')],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 20px 22px; background: var(--PureWhite);'),
        ], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); border-radius: 16px; overflow: hidden; '
           'border: 1px solid var(--LightSkyBlue); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER,
           mobile_extra='grid-template-columns: minmax(0, 1fr);'))
    return section([head(MF_H), hdr] + rows, 'background-color: var(--AzureMist); gap: 16px; & > div:first-child { margin-bottom: 14px; }')


def medicaid_section():
    top = div([p(SPLIT_TOP, f'color: var(--PureWhite); font-size: 1.15rem; font-weight: 700; text-align: center;')],
              f'width: auto; align-self: center; padding: 14px 30px; border-radius: 14px; background: {NAVY};')
    branches = []
    for name, kids, c, bg in SPLIT:
        branches.append(div([p(name, f'color: {c}; font-size: 1.05rem; font-weight: 700; text-align: center;'),
                             div([p(k, f'width: auto; color: {NAVY}; background: var(--PureWhite); font-size: 14px; font-weight: 600; padding: 8px 14px; '
                                       f'border-radius: 10px; border: 1px solid {c}; text-align: center;') for k in kids],
                                 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; justify-content: center; gap: 8px;')],
                            f'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px; padding: 22px; border-radius: 16px; '
                            f'background: {bg}; border-top: 4px solid {c}; ' + HOVER))
    line = 'background: var(--SkyBlue);'
    stub = div([], f'width: 2px; height: 18px; align-self: center; {line}', mobile_extra='display: none;')
    bar = div([div([], f'width: 2px; height: 18px; {line}'), div([], f'width: 2px; height: 18px; {line}')],
              f'width: 50%; margin-left: 29%; display: flex; flex-direction: row; justify-content: space-between; border-top: 2px solid var(--SkyBlue);',
              mobile_extra='display: none;')
    tree = div([top, stub, bar, div(branches, 'width: 100%; display: grid; grid-template-columns: 1.4fr 1fr; gap: 20px;',
                                    mobile_extra='grid-template-columns: minmax(0, 1fr); margin-top: 16px;')],
               'width: 46%; display: flex; flex-direction: column; padding: 30px; border-radius: 22px; background: var(--PureWhite); '
               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 34px rgba(15, 45, 78, 0.07);', tablet='width: 100%;', mobile='padding: 20px 14px;')
    text = div([wy.h2(MD_H, 'text-align: start;', tablet='text-align: center;'), body(MD_P1), endline(MD_P2)],
               'width: 50%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')
    row = div([text, tree], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
              tablet='flex-direction: column; gap: 28px;')

    def cells(r):
        long = 'No more' in r[1] or ';' in r[1]
        return [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                p(r[1], f'width: auto; align-self: flex-start; color: {"var(--DeepSkyBlue)" if long else "var(--PureWhite)"}; '
                        f'background: {"var(--AzureMist)" if long else ("var(--HealthGreen)" if r[1] == "365 days" else "var(--DeepSkyBlue)")}; '
                        'font-size: 14px; font-weight: 700; padding: 6px 14px; border-radius: 999px; line-height: 1.45;'),
                p(r[2], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;')]
    tf = div([div([sub_h(TF_H), small(TF_P)], 'width: 100%; display: flex; flex-direction: column; gap: 8px;'),
              table(TF_HEAD, TF_ROWS, '1.2fr 1.3fr 1.5fr', cells_fn=cells)],
             'width: 100%; display: flex; flex-direction: column; gap: 20px;')
    return section([row, tf, cta_strip(*CTA)], 'background-color: var(--PureWhite);')


def wc_section():
    cards = []
    for k, (t, icon) in enumerate(WC_RULES):
        last = k == len(WC_RULES) - 1
        c = RED if last else 'var(--DeepSkyBlue)'
        cards.append(div([div([me.icon_tile(icon, c, 46), p(f'{k + 1:02d}', f'width: auto; color: {c}; font-size: 1.5rem; font-weight: 700; opacity: .35;')],
                              'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between;'),
                          p(t, f'color: {NAVY if last else "var(--DarkGray)"}; font-size: 15px; font-weight: {600 if last else 400}; line-height: 1.65;')],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 24px 22px; border-radius: 18px; '
                         f'background: {"#FDF3F1" if last else "var(--PureWhite)"}; border-top: 4px solid {c}; '
                         'box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; align-items: stretch;',
               tablet_extra='grid-template-columns: repeat(3, minmax(0, 1fr));', tablet='grid-template-columns: repeat(2, minmax(0, 1fr));',
               mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(WC_H, WC_P, wide=True), grid], 'background-color: var(--LightGreenBackground);')


def wellmark_section():
    rings = []
    for lbl, pct in WM_SHARES:
        rings.append(div([div([p(f'{pct}%', f'color: var(--DeepSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                              f'width: 150px; height: 150px; border-radius: 50%; display: flex; align-items: center; justify-content: center; position: relative; '
                              f'background: radial-gradient(closest-side, #FFFFFF 78%, transparent 79%), '
                              f'conic-gradient(#0367A1 0 {pct}%, #D9ECF8 {pct}% 100%);'),
                          p(lbl, f'color: {NAVY}; font-size: 15px; font-weight: 600; text-align: center;')],
                         'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px;'))
    card = div([p(WM_LBL, f'{LABEL} color: var(--DarkGray); text-align: center;'),
                div(rings, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px;')],
               'width: 40%; display: flex; flex-direction: column; gap: 24px; padding: 34px 28px; border-radius: 22px; background: var(--PureWhite); '
               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 34px rgba(15, 45, 78, 0.08); ' + HOVER, tablet='width: 100%;', mobile='padding: 24px 16px;')
    text = div([wy.h2(WM_H, 'text-align: start;', tablet='text-align: center;'), body(WM_P)], 'width: 56%; display: flex; flex-direction: column; gap: 16px;',
               tablet='width: 100%;')
    row = div([text, card], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], 'background-color: var(--AzureMist);')


def elig_section():
    cards = []
    for k, (t, icon) in enumerate(EL_ITEMS):
        bgc, accent = me.PASTEL[k % 3]
        cards.append(div([me.icon_tile(icon, accent, 50), small(t)],
                         f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 28px 24px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 22px 18px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(EL_H, EL_P, wide=True), grid, endline(EL_END)], 'background-color: var(--PureWhite);')


def how_section():
    items = [div([me.icon_tile(IC[ic], 'var(--HealthGreen)', 44), p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.6;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 20px 22px; border-radius: 16px; background: var(--PureWhite); '
                 'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER)
             for t, ic in zip(HW, HW_ICONS)]
    grid = div(items, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; align-items: stretch; '
                      '& > div:last-child { grid-column: span 2; justify-self: center; width: calc(50% - 8px); }',
               tablet='grid-template-columns: minmax(0, 1fr); & > div:last-child { grid-column: span 1; width: 100%; }')
    return section([head(HW_H), grid], 'background-color: var(--LightGreenBackground);')


# ================================================================ build
def build(ca, tx):
    random.seed(4150)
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
                            'settings': {'html': LINK_JS.replace('ma-links', 'ia-links'), '_css_classes': 'ia-links'}})

    page = [hero, kpi_section(), myths_section(), medicaid_section(), wc_section(), wellmark_section(), spec, elig_section(), ehr, how_section(),
            CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'Utah', 'IPA ',
             'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ia_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
