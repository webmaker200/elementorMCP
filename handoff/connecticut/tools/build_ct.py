"""Build the Connecticut state page from the content doc "Medical Billing Services in Connecticut" (copy is the doc's own text).

  hero (copy + audit form)                                                  <- California d8ac86e      photo overlay
  The Numbers Behind Our Medical Billing Services in Connecticut (3 KPIs)   native                     PureWhite
  One Claims System, Five Places to Send Prior Authorizations
    (copy, authorization routes, example, 4 steps, "Not Sure Where..." CTA) native                     AzureMist
  Connecticut's 2027 Coverage Changes (copy + key-figure panel)             native                     PureWhite
  How We Handle Connecticut Billing Laws (8 numbered cards)                 native, CA laws style      BackGround
  Medical Billing Experts for Connecticut Practices (3 specialist cards)    native                     PureWhite
  Medical Billing and Coding Services (7 cards + quote CTA card)            native                     AzureMist
  Connecticut Denials We Prevent (table)                                    native                     LightGreenBackground
  Specialties We Bill in Connecticut                                         <- California ce0a3b8      PureWhite
  All Nine Planning Regions (region cards on the city-grid band)            <- California 245b176      photo overlay (blue)
  In-House vs Outsourcing (comparison table)                                native                     PureWhite
  How Your Connecticut Billing Moves to MedCare MSO (illustration + 3 steps) native                    AzureMist
  testimonials, FAQs (7)                                                     <- California              PureWhite
  Hand Off Authorizations and Claim Follow-Up (bottom CTA band)             <- California df3702f      BackGround
The hero button is left out (hero buttons were removed site-wide on Oklahoma); the doc has no EHR section.
Writes ../build/ct_data.json; deploy with deploy_ct.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming', 'iowa'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, image  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402
import build_ia as ia  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'Connecticut'
SLUG = 'medical-billing-connecticut'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
HERO_IMG = 376853          # shared placeholder until a Connecticut banner is uploaded
THUMB = None
MOVE_IMG = 412752          # billing-dashboard illustration (uploaded for North Carolina)
M = 'https://medcaremso.com/'

TITLE = 'Medical Billing Services in Connecticut | MedCare MSO'
DESC = 'Connecticut medical billing services from MedCare MSO: HUSKY authorizations sent to the right administrator, claims tracked until paid.'
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, pill, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.pill, wy.IC
endline = ia.endline


def a(href, t):
    return f'<a href="{href}">{t}</a>'


# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Connecticut'
HERO_P = ('MedCare MSO offers medical billing services in Connecticut for practices that work with HUSKY Health, Medicare and commercial plans. HUSKY uses a '
          'central claims system, while prior authorization requests go to different administrators depending on the service. We route each request before '
          'the visit and track payment deadlines after submission. For clean electronic claims subject to Connecticut’s prompt-pay law, insurers have 20 days '
          'from receipt to pay. If a claim is still open when its payment window closes, our team follows up.')

NUM_H = 'The Numbers Behind Our Medical Billing Services <span>in Connecticut</span>'
KPIS = [('Up to 35%', 'Revenue Increase', IC['cash']), ('96%', 'Collection Ratios', me.KPI_ICONS[2]), ('50+', 'Billing Specialties', me.KPI_ICONS[3])]

PA_H = 'One Claims System, Five Places to Send <span>Prior Authorizations</span>'
PA_P1 = ('HUSKY A, B, C and D make up Connecticut’s Medicaid and CHIP programs. Since 2012, the Department of Social Services (DSS) has funded claims directly '
         'and contracted with administrators to manage different types of care.')
PA_P2 = ('Your practice submits claims electronically to Gainwell Technologies through the ' + a('https://www.ctdssmap.com/', 'Connecticut Medical Assistance '
         'Program (CMAP)') + '. The standard filing deadline is 365 days from the date of service. Limited exceptions to electronic filing apply, including '
         'certain claims Gainwell handles separately.')
RT_H = 'Where to Send Prior Authorization Requests'
ROUTES = [('Medical services', 'Community Health Network of Connecticut (CHNCT)', IC['medicare']),
          ('Advanced imaging', 'EviCore for applicable radiology requests. CHNCT handles certain requests for members with limited benefits.', IC['id']),
          ('Behavioral health', 'Carelon Behavioral Health, through the Connecticut Behavioral Health Partnership', IC['mind']),
          ('Dental care', 'BeneCare, through the Connecticut Dental Health Partnership', IC['badge']),
          ('Prescription drugs', 'DSS pharmacy program, with prior authorization support from DSS pharmacy program', IC['doc'])]
RT_HEAD = ('Service', 'Authorization Route')
EXAMPLE = ('Example: If a patient needs an MRI and behavioral health care, any required approvals may go to two different administrators. Sending a request '
           'to the wrong place can delay approval, and a missing approval can lead to a claim denial.')
STEP_LEAD = 'As part of our Connecticut medical billing services,'
STEPS = ['our team checks whether authorization is required', 'sends the request to the right administrator', 'tracks it to a decision.',
         'verify the approval details before submitting the claim to Gainwell.']
PA_CTA = ('Not Sure Where a Prior Authorization Goes?', 'Tell us the services you bill most, and we’ll show which HUSKY route each one takes.',
          'Map My HUSKY Routes')

CV_H = 'Connecticut\'s 2027 Coverage Changes <span>for Adults Without Children</span>'
CV_P1 = ('Starting January 1, 2027, HUSKY D members renew every six months, according to the ' + a('https://portal.ct.gov/dss/all-programs/dss-benefits-and-hr1/'
         'hr1-for-members', 'Department of Social Services') + '. Adults subject to the work rules can qualify through 80 hours a month of work, training or '
         'volunteering, at least $580 in monthly earnings, or half-time school enrollment. Connecticut begins checking with February renewals, but otherwise '
         'eligible members won’t lose coverage solely for missing the work requirement through June 30.')
CV_P2 = ('For applications filed on or after January 1, retroactive coverage drops from three months to one for HUSKY D and to two for other HUSKY coverage. '
         'That gives patients less time to apply after a visit and still have it covered. MedCare MSO verifies eligibility before every HUSKY visit, checks '
         'coverage end dates and alerts your front desk to gaps so patients can apply sooner.')
CV_TILES = [('Every six months', 'HUSKY D members renew', IC['clock'], 'var(--DeepSkyBlue)'),
            ('80 hours a month', 'of work, training or volunteering', IC['users'], 'var(--DeepSkyBlue)'),
            ('$580', 'in monthly earnings, at least', IC['cash'], 'var(--DeepSkyBlue)'),
            ('June 30', 'no loss of coverage solely for missing the work requirement', IC['shield'], 'var(--HealthGreen)'),
            ('3 → 1 month', 'retroactive coverage for HUSKY D', IC['doc'], 'var(--HealthGreen)'),
            ('3 → 2 months', 'retroactive coverage for other HUSKY coverage', IC['doc'], 'var(--HealthGreen)')]

LAW_H = 'How We Handle Connecticut Billing Laws <span>for Your Practice</span>'
LAW_P = ('Medical billing in Connecticut follows state rules that national billing playbooks often miss. Connecticut\'s commercial insurance rules generally '
         'apply to fully insured plans, so we confirm the plan type during eligibility checks and track the rules that apply to each claim.')
LAWS = [
    ('Prompt Payment Rules', 'Insurers have 20 days from receipt to pay a clean electronic claim and 60 days for paper. Once requested information arrives, '
     'those windows are 10 and 30 days, respectively. We track receipt dates, follow up on overdue claims and check for the 15% annual interest owed on '
     'qualifying late payments.'),
    ('Recoupment Rules From January 1, 2027', 'Under ' + a('https://prdext3.cga.ct.gov/2026/act/pa/pdf/2026PA-00056-R00HB-05377-PA.pdf', 'Public Act 26-56')
     + ', the takeback window for administrative or eligibility errors on covered plans drops from 18 to 12 months from receipt of the clean claim. Insurers '
     'must give at least 30 days’ notice and offer electronic appeals. We audit takebacks, file eligible appeals within 30 days of receiving notice and track '
     'the insurer’s 30-business-day response deadline.'),
    ('Prior Authorization Deadlines', 'Fully insured plans have 24 hours for urgent requests and seven calendar days for non-urgent requests. Certain higher '
     'levels of mental health and substance use care count as urgent, and medically necessary ambulance transport to a hospital is exempt from prior '
     'authorization. We track requests against the applicable deadline.'),
    ('Telehealth Rules', 'Connecticut made several telehealth provisions permanent, including audio-only visits. Medicare’s telehealth flexibilities extend '
     'through December 31, 2027. Our coders check the payer’s coverage rules, place-of-service codes and modifiers before submission.'),
    ('Surprise Billing and Good Faith Estimates', 'For protected out-of-network services, we limit patient bills to the applicable in-network cost share. We '
     'also flag scheduled visits for uninsured and self-pay patients who need a Good Faith Estimate.'),
    ('Medical Debt Reporting Ban', 'Since July 1, 2024, Public Act 24-6 has barred medical debt reporting to credit bureaus and required collection agency '
     'contracts to prohibit it. We follow up on balances through patient statements and payment plans.'),
    ('Facility Fee Limits', 'Connecticut restricts hospital facility fees for evaluation and management or assessment and management services. We check the '
     'service, site and applicable exceptions before billing a facility fee.'),
    ('Workers’ Compensation Fee Schedule', 'We bill private carriers or self-insured employers under the practitioner fee schedule effective July 15, 2026. '
     'Non-physician practitioners generally receive 70% of the physician fee, with an exception for physical medicine.'),
]

EX_H = 'Medical Billing Experts for <span>Connecticut Practices</span>'
EX_P = ('A HUSKY authorization and an overdue commercial claim need different follow-up. MedCare MSO assigns each task to a specialist who knows what to check '
        'and when to act.')
EXPERTS = [
    ('State Plan Authorization Specialists', 'Our team routes requests to CHNCT, EviCore, Carelon, BeneCare or the DSS pharmacy program, as applicable. We '
     'include the required records and track each request through a decision.', IC['send']),
    ('Commercial Payment and Takeback Follow-Up', 'Our A/R team tracks the state payment window on every commercial claim. When a takeback notice arrives, we '
     'check which recoupment rules apply and track the appeal deadline.', IC['cash']),
    ('Authorization Checks Before Billing', 'Before submission, our coders compare the procedure codes and dates of service with the approval on file. If '
     'something doesn’t match, we flag it for correction before sending the claim.', IC['code']),
]

SV_H = 'Medical Billing and Coding Services <span>in Connecticut</span>'
SV_P = ('MedCare MSO handles ' + a(M + 'services/revenue-cycle-management/', 'revenue cycle management') + ' from eligibility verification through payment '
        'follow-up. Our team applies the billing rules for HUSKY Health, Medicare and commercial plans at each step.')
SERVICES = [
    ('Eligibility and Benefits Verification', 'Before each visit, we use the Connecticut Medical Assistance Program (CMAP) portal to confirm whether the patient '
     'has active HUSKY A, B, C, or D coverage. For commercial plans, we verify benefits, copays and authorization requirements. For 2027 individual and family '
     'coverage, Access Health CT lists Anthem and ConnectiCare Benefits, Inc. Our team confirms the patient’s specific plan before billing.', IC['shield']),
    ('Prior Authorization', 'HUSKY requests go to the administrator that handles the service. Each commercial plan keeps its own list of services that need '
     'approval. Our team sends the clinical records the plan requires, tracks the state decision deadline and follows up when a decision is overdue.', IC['doc']),
    ('Medical Coding', 'Certified coders use your documentation to assign CPT, HCPCS and ICD-10-CM codes and apply the appropriate modifiers. Before submission, '
     'they check applicable NCCI edits and payer policies. If the record needs clarification, the coder sends a query to your provider before the claim goes '
     'out.', IC['code']),
    ('Claim Submission', 'After scrubbing claims for payer edits, our team submits them electronically. HUSKY claims go to Gainwell Technologies. Original '
     'Medicare Part B claims go to Wellpoint Federal, the operating name of National Government Services, Connecticut’s Jurisdiction K contractor. If the '
     'clearinghouse rejects a claim, we correct and resubmit it.', IC['send']),
    ('Payment Posting and A/R Follow-Up', 'As ERAs arrive, we post payments, adjustments and denials. We compare the payer’s allowed amount with the applicable '
     'contract rate or fee schedule and follow up on short payments. We prioritize claims closest to filing or appeal deadlines, including HUSKY’s standard '
     '365-day filing limit and Original Medicare’s one-calendar-year filing limit. The denial reason guides the next step, whether that’s correcting the claim, '
     'sending records or filing an appeal.', IC['cash']),
    ('Credentialing and Provider Enrollment', 'Our team handles ' + a(M + 'services/medical-credentialing-services/', 'credentialing and CMAP enrollment')
     + ' for providers who bill HUSKY. We track re-enrollment dates from each CMAP approval letter and manage Medicare enrollment through PECOS. We also help '
     'credential your providers with commercial plans such as Anthem, ConnectiCare, Aetna, Cigna and UnitedHealthcare.', IC['id']),
    ('Patient Billing', 'For patient balances, our team sends clear statements, sets up payment plans and follows up on unpaid amounts within Connecticut\'s '
     'medical debt rules.', IC['users']),
]
QUOTE = ('See What Full-Service Billing Would Cost', 'Share your monthly claim count and payer mix. Your quote lists each service separately.',
         'Get My Connecticut Quote')

DN_H = 'Connecticut Denials <span>We Prevent</span>'
DN_P = ('Connecticut’s payer rules make some denials more likely than others. These are the ones our ' + a(M + 'services/denial-management-services/',
        'denial management services') + ' are built to stop, with the step that stops each one.')
DN_HEAD = ('Denial', 'Where it happens', 'Typical CARC', 'How we prevent it')
DENIALS = [
    ('Authorization missing or sent to the wrong route', 'HUSKY', '197', 'Route checked when the service is scheduled; approval attached to the claim'),
    ('Billed units exceed the approval', 'HUSKY and commercial', '198', 'Coder compares the approval to the claim before release'),
    ('Provider not enrolled or re-enrollment lapsed', 'HUSKY', 'B7', 'Re-enrollment due dates tracked from each CMAP approval letter'),
    ('Filing limit missed', 'HUSKY (365 days) and Medicare (12 months)', '29', 'Claims worked against each payer\'s limit, oldest first'),
    ('Coverage ended or changed', 'All payers, HUSKY D members from July 2027', '27', 'Eligibility re-verified before every visit'),
    ('Service bundled into another', 'Medicare and HUSKY', '97', 'Claims scrubbed against NCCI edits before submission'),
    ('Paper claim returned', 'HUSKY', 'None; returned unprocessed', 'Every eligible HUSKY claim submitted electronically'),
    ('Recoupment outside the legal window', 'Fully insured commercial plans, from 2027', 'Recoupment notice',
     'Notice date checked against the 12-month limit; appeal filed within 30 days'),
]

SP_H = 'Specialties We Bill in Connecticut'
SP_P = 'Connecticut medical billing changes by specialty because each one sends authorizations to a different place.'

RG_H = 'A Medical Billing Company in Connecticut for All Nine Planning Regions'
RG_P = ('Connecticut’s counties stopped functioning as governments in 1960, and since 2022 the Census Bureau has counted the state by its '
        + a('https://portal.ct.gov/opm/igpp/org/planning-regions/planning-regions---overview', 'nine planning regions') + ' instead. We provide medical billing '
        'services in CT from Greenwich to Putnam:')
REGIONS = ['Capitol', 'Greater Bridgeport', 'Lower Connecticut River Valley', 'Naugatuck Valley', 'Northeastern Connecticut', 'Northwest Hills',
           'South Central Connecticut', 'Southeastern Connecticut', 'Western Connecticut']

VS_H = 'In-House vs Outsourcing Medical Billing Services <span>in Connecticut</span>'
VS_P = ('Keeping billing in-house works for some practices, while others get better results from outsourced ' + a(M + 'medical-billing-services/',
        'medical billing services') + '. Here is how the two compare on what decides whether Connecticut claims get paid.')
VS_HEAD = ('In-house billing team', 'Outsourcing to MedCare MSO')
VS = [('Cost', 'Salaries, benefits, software, clearinghouse fees and training, paid whether claims are paid or not', 'A percentage of what we collect, so cost follows revenue'),
      ('Coverage', 'Billing slows when a biller is out or leaves', 'A dedicated billing manager with a team behind them'),
      ('Authorization routing', 'Staff learn each HUSKY route as denials come back', 'Every route checked before the visit'),
      ('Connecticut rule changes', 'Your team tracks 2027 changes on its own, from six-month HUSKY D renewals to new recoupment limits',
       'Tracked centrally and applied to every client'),
      ('Coding', 'Depends on who you hire', 'AAPC- and AHIMA-certified coders'),
      ('Reporting', 'Whatever your practice management system produces', 'Real-time KPI dashboards'),
      ('Data security', 'Your own HIPAA program', 'HIPAA, HITRUST, SOC 2 and PCI DSS')]

MV_H = 'How Your Connecticut Billing Moves <span>to MedCare MSO</span>'
MV_P = ('Switching to a new medical billing company in CT takes three steps, from checking provider enrollment to reviewing your first billing report.')
MOVES = [('Confirm Enrollment and Set Up Access', 'Our team verifies each provider’s CMAP enrollment and re-enrollment due date, then sets up access to your '
          'EHR, clearinghouse and payer portals.'),
         ('Confirm Where Authorization Requests Go', 'For the services you bill most often, we identify which HUSKY administrator or commercial plan handles '
          'prior authorization. Your scheduling team knows where to send a request when approval is required.'),
         ('Submit Claims and Review Your First Report', 'Once billing goes live, we submit new claims and follow up on the open accounts receivable (A/R) you '
          'transfer to us. Your first report shows what we billed, what payers paid or denied, and what still needs follow-up.')]

FAQ = [
    ('What does outsourcing medical billing services in Connecticut cost?', 'Most practices pay 3% to 7% of net collections, depending on specialty, monthly '
     'claim volume, payer mix and the services you need. There are no setup fees or hidden fees, and month-to-month contracts are available. MedCare MSO '
     'itemizes each service in your quote, so you know what\'s included before you sign.'),
    ('What should I ask medical billing companies in Connecticut before signing?', 'Ask which HUSKY Health prior authorization requests they submit and which '
     'your staff still handles. Find out how they submit claims to Gainwell through CMAP, what their monthly reports show by payer and how much notice you need '
     'to end the contract.'),
    ('Can you work my old unpaid claims when we start?', 'Yes. We start with open HUSKY claims closest to the 365-day filing deadline and follow up on '
     'commercial claims already past their payment window. During onboarding, we confirm which balances will transfer to our team.'),
    ('Will I need to change my EHR or practice management system?', 'No. Our team works inside your existing EHR and practice management system, so your '
     'providers can keep their current charting workflow.'),
    ('How do you protect patient data?', 'MedCare MSO is HIPAA-compliant and holds HITRUST and SOC 2 badges, which cover both patient records and payment data. '
     'Our coders are AAPC- and AHIMA- certified.'),
    ('Does Connecticut’s 20-day payment rule apply to self-funded employer plans?', 'The 20-day deadline for clean electronic claims applies to fully insured '
     'plans regulated by Connecticut. Self-funded employer plans fall outside that rule and the state’s 2027 recoupment limits. During eligibility checks, we '
     'confirm how the plan is funded so our team follows the right payment and appeal deadlines.'),
    ('Can a Connecticut practice report unpaid patient balances to credit bureaus?', 'No. Since July 1, 2024, Connecticut has barred healthcare providers from '
     'reporting medical debt to credit bureaus and required their collection agency contracts to prohibit it. We use patient statements, payment plans and '
     'balance follow-up to help resolve unpaid balances within that rule.'),
]
END = ('Hand Off Authorizations and Claim Follow-Up', 'One team for authorizations, claims and appeals across Connecticut.', 'Talk to a Billing Specialist')


# ================================================================ helpers
def btn(label):
    return me.btn(label, DEMO)


def card(kids, css='', **bp):
    return div(kids, 'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 26px 24px; border-radius: 18px; background: var(--PureWhite); '
                     'box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER + ' ' + css, **bp)


def grid(kids, cols, gap=22, tablet=2, css=''):
    return div(kids, f'width: 100%; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: {gap}px; align-items: stretch; {css}',
               tablet=f'grid-template-columns: repeat({tablet}, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')


# ================================================================ sections
def kpi_section():
    cards = [card([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                   p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 2rem;'),
                   p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')], 'gap: 14px; border: 1px solid var(--LightSkyBlue);')
             for n, l, icon in KPIS]
    return section([head(NUM_H), grid(cards, 3, tablet=3)], 'background-color: var(--PureWhite);')


def pa_section():
    routes = []
    for k, (svc, route, icon) in enumerate(ROUTES):
        routes.append(div([div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 44), p(svc, f'color: {NAVY}; font-size: 15.5px; font-weight: 600; line-height: 1.35;')],
                               'width: 34%; flex: 0 0 34%; display: flex; flex-direction: row; align-items: center; gap: 14px;',
                               mobile_extra='width: 100%; flex: 0 0 auto;'),
                           p('→', 'width: auto; color: var(--HealthGreen); font-size: 22px; font-weight: 700; line-height: 1;', mobile_extra='display: none;'),
                           p(route, 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.6;')],
                          'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 18px; padding: 18px 22px; border-radius: 16px; '
                          'background: var(--PureWhite); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER,
                          mobile_extra='flex-direction: column; align-items: flex-start; gap: 10px;'))
    rt = div([div([sub_h(RT_H), p(f'{RT_HEAD[0]} → {RT_HEAD[1]}', f'{LABEL} color: var(--DarkGray);')],
                  'width: 100%; display: flex; flex-direction: row; align-items: baseline; justify-content: space-between; gap: 12px; flex-wrap: wrap;')] + routes,
             'width: 100%; display: flex; flex-direction: column; gap: 12px;')
    example = div([me.icon_tile(IC['clinic'], 'var(--Mustard)', 44), p(EXAMPLE, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; line-height: 1.65;')],
                  'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 20px 24px; border-radius: 16px; '
                  'background: var(--LightYellowBG); border-left: 4px solid var(--Mustard);', mobile_extra='flex-direction: column; align-items: flex-start;')
    steps = [div([p(f'{k + 1:02d}', 'color: var(--HealthGreen); font-size: 1.3rem; font-weight: 700; line-height: 1;'),
                  p(t, f'color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.55;')],
                 'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 20px; border-radius: 16px; background: var(--PureWhite); '
                 'border-top: 4px solid var(--HealthGreen); ' + HOVER) for k, t in enumerate(STEPS)]
    flow = div([p(STEP_LEAD, f'color: {NAVY}; font-size: 1.1rem; font-weight: 600;'), grid(steps, 4, 16)],
               'width: 100%; display: flex; flex-direction: column; gap: 14px;')
    top = div([wy.h2(PA_H, 'text-align: center;'), intro(PA_P1, 'width: 100%; text-align: center;'), intro(PA_P2, 'width: 100%; text-align: center; ' + LINKS)],
              'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 12px;')
    return section([top, rt, example, flow, cta_strip(*PA_CTA)], 'background-color: var(--AzureMist);')


def coverage_section():
    tiles = [div([me.icon_tile(icon, c, 40), div([p(n, f'color: {c}; font-size: 1.25rem; font-weight: 700; line-height: 1.2;'),
                                                  p(t, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                                                 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 2px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                 'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); ' + HOVER) for n, t, icon, c in CV_TILES]
    panel = div([grid(tiles, 2, 12, tablet=2)], 'width: 46%; padding: 22px; border-radius: 22px; background: var(--AzureMist);', tablet='width: 100%;',
                mobile='padding: 14px;')
    text = div([wy.h2(CV_H, 'text-align: start;', tablet='text-align: center;'), body(CV_P1), body(CV_P2)],
               'width: 50%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    r = div([text, panel], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
            tablet='flex-direction: column; gap: 28px;')
    return section([r], 'background-color: var(--PureWhite);')


def laws_section():
    cards = []
    for k, (t, b) in enumerate(LAWS):
        cards.append(div([div([p(f'{k + 1:02d}', 'flex: 0 0 44px; width: 44px; height: 44px; border-radius: 10px; background: var(--DeepSkyBlue); '
                                                 'color: var(--PureWhite); font-size: 15px; font-weight: 400; display: flex; align-items: center; '
                                                 'justify-content: center; line-height: 1;'),
                               h(t, 'h3', 'flex: 1 1 0; min-width: 0; color: var(--DeepSkyBlue); font-size: 1.25rem; font-weight: 500; line-height: 1.3;')],
                              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                          small(b, 'font-size: 14.5px;')],
                         'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 28px; border-radius: 22px; background: #E8EEF4; ' + HOVER,
                         mobile='padding: 22px 18px;'))
    return section([head(LAW_H, LAW_P, wide=True), grid(cards, 2, 20, tablet=1)], 'background-color: var(--BackGround);')


def experts_section():
    cards = []
    for k, (t, b, icon) in enumerate(EXPERTS):
        bgc, accent = me.PASTEL[k % 3]        # AzureMist / LightYellowBG / LightGreenBackground with matching accents
        cards.append(card([me.icon_tile(icon, accent, 50), h(t, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;'), small(b)],
                          f'gap: 14px; padding: 30px 26px; background: {bgc}; border-top: 4px solid {accent}; box-shadow: none;'))
    return section([head(EX_H, EX_P, wide=True), grid(cards, 3, tablet=1)], 'background-color: var(--PureWhite);')


def services_section():
    cards = [card([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48), nh.h3(t), small(b, 'font-size: 14.5px;')]) for t, b, icon in SERVICES]
    t, s_, label = QUOTE
    b = btn(label)
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'mobile_extra', 'align-self: center;')
    quote = div([me.icon_tile(IC['mail'], 'var(--DeepSkyBlue)', 48), h(t, 'h2', f'color: {NAVY}; font-size: 1.35rem; font-weight: 600; line-height: 1.3;'),
                 small(s_, 'font-size: 14.5px;'), b],
                'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 24px; border-radius: 18px; background: var(--LightGreenBackground); '
                'border: 1px dashed var(--HealthGreen); ' + HOVER, mobile_extra='align-items: center; text-align: center;')
    g = div(cards + [quote], 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
            tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(SV_H, SV_P, wide=True), g], 'background-color: var(--AzureMist);')


def denials_section():
    def cells(r):
        return [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                p(r[1], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.55;'),
                p(r[2], 'width: auto; align-self: flex-start; color: #C0392B; background: #FDF1EF; font-size: 13.5px; font-weight: 700; padding: 5px 12px; '
                        'border-radius: 8px; line-height: 1.4;'),
                div([check_dot('var(--HealthGreen)', 20), p(r[3], f'flex: 1 1 0; color: {NAVY}; font-size: 14.5px; font-weight: 500; line-height: 1.55;')],
                    'display: flex; flex-direction: row; align-items: flex-start; gap: 10px;')]
    return section([head(DN_H, DN_P, wide=True), table(DN_HEAD, DENIALS, '1.3fr 1.1fr 0.8fr 1.6fr', cells_fn=cells)],
                   'background-color: var(--LightGreenBackground);')


def specialties_section(ca_sec):
    sec = ca_sec
    heading = find(sec, [e for e in walk_ids(sec) if e[1] == 'e-heading'][0][0])
    set_text(heading, SP_H)
    idx = sec['elements'].index(heading) if heading in sec['elements'] else 0
    sec['elements'].insert(idx + 1, intro(SP_P, 'width: 80%; text-align: center;'))
    add_css(sec, 'background-color: var(--PureWhite);')
    return sec


def walk_ids(e):
    out = []
    walk(e, lambda x: out.append((x['id'], x.get('widgetType') or x.get('elType'))))
    return out


def regions_section(ca_sec):
    """California city-card grid (245b176) with region cards (no city photos for Connecticut yet)."""
    sec = ca_sec
    set_text(find(sec, '226f454'), RG_H)
    set_text(find(sec, '52b0c66'), RG_P)
    add_css(find(sec, '52b0c66'), '& a { color: var(--PureWhite); text-decoration: underline; }')
    for bp in ALL_BP:
        add_css_bp(find(sec, '52b0c66'), bp, 'color: var(--PureWhite) !important; & a { color: var(--PureWhite) !important; }')
    g = find(sec, '1293631')
    tpl = g['elements'][0]
    cards = []
    for name in REGIONS:
        c = copy.deepcopy(tpl)
        c['elements'] = [me.icon_tile(IC['pin'], 'var(--DeepSkyBlue)', 46),
                         h(name, 'h3', f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; text-align: center; line-height: 1.35;')]
        add_css(c, 'flex: 0 0 auto; width: calc(20% - 16px); display: flex; flex-direction: column; align-items: center; justify-content: center; '
                   'gap: 12px; padding: 24px 16px; ' + HOVER)
        add_css_bp(c, 'tablet', 'width: calc(33.333% - 14px);')
        add_css_bp(c, 'mobile_extra', 'width: calc(50% - 10px);')
        cards.append(c)
    g['elements'] = cards
    add_css(g, 'display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; width: 100%;')
    return sec


def vs_section():
    cols = 'display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.3fr) minmax(0, 1.3fr); column-gap: 14px;'
    cell = 'padding: 18px 22px; display: flex; align-items: center; gap: 10px;'
    hdr = div([p('', ''), p(VS_HEAD[0], f'{cell} color: {NAVY}; font-weight: 600; background: var(--BackGround); border-radius: 14px 14px 0 0;'),
               p(VS_HEAD[1], f'{cell} color: var(--PureWhite); font-weight: 600; background: var(--DeepSkyBlue); border-radius: 14px 14px 0 0;')],
              cols, mobile_extra='display: none;')
    rows = []
    for k, (lbl, inh, mso) in enumerate(VS):
        last = k == len(VS) - 1
        rows.append(div([
            p(lbl, f'{cell} color: {NAVY}; font-weight: 600; border-top: 1px solid var(--Lightgray);', mobile_extra='padding: 14px 16px 4px; border-top: 0;'),
            p(inh, f'{cell} color: var(--DarkGray); font-size: 14.5px; line-height: 1.55; background: var(--BackGround);' + (' border-radius: 0 0 14px 14px;' if last else ''),
              mobile_extra='padding: 8px 16px; border-radius: 10px; &::before { content: "In-house: "; font-weight: 600; white-space: pre; }'),
            div([check_dot('rgba(255, 255, 255, 0.22)'), p(mso, 'color: var(--PureWhite); font-size: 14.5px; font-weight: 600; line-height: 1.55;')],
                f'{cell} background: var(--DeepSkyBlue);' + (' border-radius: 0 0 14px 14px;' if last else ''), mobile_extra='padding: 10px 16px; border-radius: 10px;'),
        ], cols, mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 6px; padding-bottom: 12px; border-bottom: 1px solid var(--Lightgray);'))
    tbl = div([hdr] + rows, 'width: 100%; display: flex; flex-direction: column; padding: 26px; border-radius: 22px; background: var(--PureWhite); '
                            'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);', mobile='padding: 16px;')
    return section([head(VS_H, VS_P, wide=True), tbl], 'background-color: var(--PureWhite);')


def move_section():
    steps = [div([p(str(k + 1), 'flex: 0 0 42px; width: 42px; height: 42px; border-radius: 50%; background: var(--HealthGreen); color: var(--PureWhite); '
                                 'font-size: 16px; font-weight: 600; display: flex; align-items: center; justify-content: center; line-height: 1;'),
                  div([h(t, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'), small(b, 'font-size: 14.5px;')],
                      'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 6px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 18px 20px; border-radius: 16px; '
                 'background: var(--PureWhite); ' + HOVER) for k, (t, b) in enumerate(MOVES)]
    text = div([wy.h2(MV_H, 'text-align: start;', tablet='text-align: center;'), body(MV_P)] + steps,
               'width: 54%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    pic = div([image(MOVE_IMG, 'Moving Connecticut billing to MedCare MSO', ())],
              'width: 42%; display: flex; justify-content: center; & img { width: 100% !important; height: auto !important; }', tablet='width: 70%;',
              mobile='width: 100%;')
    r = div([pic, text], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
            tablet='flex-direction: column-reverse; gap: 28px;')
    return section([r], 'background-color: var(--AzureMist);')


def end_section(ca_sec):
    sec = ca_sec
    t, s_, label = END
    set_text(find(sec, '4391013'), t)
    set_text(find(sec, '4335f5a'), s_)
    set_text(find(sec, '8a33c98'), label)
    find(sec, '8a33c98')['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': DEMO}, 'isTargetBlank': None}}
    return sec


# ================================================================ build
def build(ca, tx):
    random.seed(4152)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {HERO_IMG}}}')
                      .replace('Medical Billing California', f'Medical Billing {STATE}'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    set_text(find(hero, '9e08573'), HERO_H)
    set_text(find(hero, '5813535'), HERO_P)
    for bp in ALL_BP:
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')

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
                            'settings': {'html': LINK_JS.replace('ma-links', 'ct-links'), '_css_classes': 'ct-links'}})

    page = [hero, kpi_section(), pa_section(), coverage_section(), laws_section(), experts_section(), services_section(), denials_section(),
            specialties_section(CA['ce0a3b8']), regions_section(CA['245b176']), vs_section(), move_section(), CA['5f5a6aed'], faq, end_section(CA['df3702f'])]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'Utah', 'Iowa', 'Arkansas',
             'North Carolina', ' IPA', 'CMIA', 'Los Angeles', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ct_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
