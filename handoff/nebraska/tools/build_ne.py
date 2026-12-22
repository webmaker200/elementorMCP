"""Build the Nebraska state page from the content doc "Medical Billing Services in Nebraska" (copy and design notes are the doc's own).

  hero (copy + audit form)                                                   <- California d8ac86e     photo overlay
  Nebraska Billing at a Glance (10 rule tiles)                               native                    PureWhite
  Why Do Nebraska Medicaid Claims Deny for Timely Filing? (stat block, timeline with month-5 marker,
    exception, how to avoid, sources)                                        native                    AzureMist
  Heritage Health Plans (pills, sub-line, plans table, note, 2 panels, takeaway + sources)   native    PureWhite
  How BCBS of Nebraska Shapes Commercial Billing (copy + 3 rings, 3 points)  native                    LightGreenBackground
  How Fast Must Nebraska Insurers Pay Claims? (3 rules, exemption, "Clean Claims Past 30 Days?" CTA)   PureWhite
  Nebraska Workers' Comp Fee Schedule and Payment Rules (copy + 4-step flow) native                    AzureMist
  specialties ("This section remains the same")                              <- California ce0a3b8     PureWhite
  Billing for Rural Nebraska Hospitals and Clinics (copy + rural figures, Jurisdiction 5 states)       LightGreenBackground
  EHR Flexible Solutions in Nebraska                                         <- Texas 57e694b          DeepSkyBlue
  How MedCare MSO Handles Nebraska Medical Billing (copy + photo)            <- Kansas e18fdb1         site grey band
  testimonials, FAQs (5)                                                     <- California             PureWhite
  Talk to a Nebraska Billing Specialist (bottom CTA band)                    <- California df3702f     BackGround
The doc has no hero button.
Writes ../build/ne_data.json; deploy with deploy_ne.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming', 'iowa', 'arkansas', 'connecticut'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402
import build_ia as ia  # noqa: E402
import build_ar as ar  # noqa: E402
import build_ct as ct  # noqa: E402

CA_ID, TX_ID, KS_ID = 386954, 386960, 412021
STATE = 'Nebraska'
SLUG = 'medical-billing-nebraska'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
HERO_IMG = 376853          # shared placeholder until a Nebraska banner is uploaded
THUMB = None
WHY_IMG = 412795        # why-choose-medcare-billing-specialist-navy.webp (supplied by the client)

TITLE = 'Medical Billing Services in Nebraska | MedCare MSO'
DESC = ("Medical billing services in Nebraska for Medicaid's filing limit, Heritage Health plans, BCBS of Nebraska claims, prompt pay rules and workers' comp "
        "billing.")
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, pill, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.pill, wy.IC
endline, takeaway, rings, text_row, grid = ia.endline, ar.takeaway, ar.rings, ar.text_row, ct.grid
RED = '#C0392B'

# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Nebraska'
HERO_P = ('There is not much time to submit claims in Nebraska so providers better be quick. Our medical billing services in Nebraska help healthcare '
          'practices meet deadlines and send claims to the right route. Medicaid fee-for-service claims in Nebraska are due within 6 months of the date of '
          'service. Most Medicaid claims are processed by one of the three Heritage plans: Nebraska Total Care, UnitedHealthcare Community Plan of Nebraska or '
          'Molina Healthcare of Nebraska. Each plan has its own manual and rules around time limits. Most large employer group plans are covered by Blue Cross '
          'and Blue Shield of Nebraska. For the rural areas, More than a third of Nebraskans live in nonmetro areas, served by Critical Access Hospitals and '
          'Rural Health Clinics.')

GL_H = 'Nebraska Billing <span>at a Glance</span>'
GL_HEAD = ('Rule', 'Nebraska number')
GLANCE = [('Medicaid fee-for-service filing limit', '6 months from the date of service', IC['clock']),
          ('Medicare crossover (Medicaid portion)', '6 months from the Medicare remittance advice', IC['doc']),
          ('Outer limit when other insurance is involved', '12 months from the date of service', IC['clock']),
          ('Heritage Health plans', '3, all statewide', IC['medicaid']),
          ('Heritage Health clean-claim payment', '90% within 15 business days', IC['send']),
          ('Commercial prompt pay', '30 days (electronic) / 45 days (paper)', IC['cash']),
          ('Late-payment interest', '12% per year (unless the insurer is exempt)', IC['cash']),
          ('BCBS of Nebraska, large-group market share', 'About 80%', IC['bc']),
          ('Workers\' comp payment', 'Lower of fee schedule or billed charge', IC['hard']),
          ('Medicare contractor', 'WPS (Jurisdiction 5)', IC['medicare'])]

TF_H = 'Why Do Nebraska Medicaid Claims <span>Deny for Timely Filing?</span>'
STAT = ('6 months', 'from the date of service, Nebraska Medicaid fee-for-service', 'Half the 12 months many states allow')
TF_LEAD = 'The short answer: Nebraska\'s deadline is shorter than practices expect.'
TF_P = ('Under 471 NAC 3, Nebraska Medicaid fee-for-service claims must be received within 6 months of the date of service. Practices used to 12-month Medicaid '
        'deadlines in other states often miss it.')
COR_H = 'The 6-Month Rule Also Covers Corrections'
TL_LABELS = [('Date of service', 0), ('Month 2', 2), ('Month 4', 4), ('Month 5', 5), ('Month 6', 6)]
TL_MARK = 'Claim bounces back here'
COR_NOTE = ('Nebraska DHHS tells providers that if a claim is returned, rejected or deleted, the new or corrected claim must be submitted within 6 months of the '
            'date of service. A claim that bounces back at month five leaves very little time to fix and resend it.')
EXC_H = 'One exception'
EXC_P = ('The Department may pay a claim received more than 6 months after the date of service if the circumstances that delayed it were beyond the provider\'s '
         'control. Keep records that show what caused the delay.')
AV_H = 'How to Avoid Timely Filing Denials in Nebraska'
AVOID = ['Submit Medicaid claims soon after the visit, not near the deadline.',
         'Track rejections daily, so corrected claims go out well inside the 6-month window.',
         'Keep proof of submission, rejection notices and remittance advice for every claim.',
         'Document any delay that was beyond your control, in case you need the exception.']
TF_SRC = '471 NAC 3-003; Nebraska DHHS Medicaid Claims Processing FAQ.'

HH_H = 'Heritage Health Plans: <span>Who Pays Nebraska Medicaid Claims</span>'
HH_P = ('Heritage Health is Nebraska\'s Medicaid managed care program. It combines physical health, behavioral health, dental and pharmacy services into one '
        'program for Nebraska Medicaid and CHIP members.')
PILLS = ['Physical health', 'Behavioral health', 'Dental', 'Pharmacy', 'Medicaid + CHIP members']
HH_SUB = 'Medicaid expansion adults joined the program when expansion eligibility began on October 1, 2020.'
PL_H = 'Three Plans, All Statewide'
PL_HEAD = ('#', 'Plan', 'Filing limit for claims')
PLANS = [('1', 'Nebraska Total Care', '180 calendar days from the date of service (Verify in NTC billing guide)'),
         ('2', 'UnitedHealthcare Community Plan of Nebraska', 'Check the UHC Nebraska provider manual'),
         ('3', 'Molina Healthcare of Nebraska', '180 calendar days from the date of service')]
PL_NOTE = ('Plan rules go beyond the filing limit. Molina, for example, allows 180 calendar days after the primary payer\'s final decision when Molina is the '
           'secondary payer, and 90 calendar days from the remittance advice to dispute how a claim was processed.')
PANEL1 = ('Patients can change plans', '90 days', 'Heritage Health members can switch health plans within the first 90 days of enrollment, so the plan on file '
          'at the first visit may not be the plan at the next one.')
PANEL2 = ('What Nebraska requires of the plans', 'Heritage Health plans must process clean claims on time:',
          [('90% of clean claims', '15 business days'), ('99% of clean claims', '60 calendar days')])
HH_MEAN = ('Check each Medicaid patient\'s Heritage Health plan at every visit, and bill to that plan\'s own filing limit and prior authorization rules.')
HH_SRC = ('Nebraska DHHS Heritage Health pages and FAQs; 482 NAC 4-004; Molina Healthcare of Nebraska provider materials; Nebraska Total Care provider billing '
          'guide.')

BC_H = 'How BCBS of Nebraska Shapes <span>Commercial Billing</span>'
BC_P = ('Blue Cross and Blue Shield of Nebraska covers most fully insured large employer plans in Nebraska. It holds about 80% of Nebraska’s large-group market '
        'and about 46% of the small-group market. For the individual marketplace, Centene runs through its Ambetter plans, holding about 58% of the market. The '
        'timely filing limit of Ambetter in Nebraska is 180 days from the date of service. What does it mean for medical practices?')
BC_LIST = ['For BCBS of Nebraska patients, follow its medical policies and prior authorization rules on commercial claims.',
           'A patient who wants to buy the insurance coverage on the exchange is more likely to have Ambetter or Medica than Blue Cross.',
           'These market shares are for fully insured plans only. Self-funded employer plans are not included.']
BC_RINGS = [('BCBS of Nebraska', 'large-group market', 80), ('BCBS of Nebraska', 'small-group market', 46), ('Ambetter (Centene)', 'individual marketplace', 58)]

PP_H = 'How Fast Must Nebraska Insurers <span>Pay Claims?</span>'
PP_P = ('Nebraska\'s Health Care Prompt Payment Act (Neb. Rev. Stat. 44-8001 to 44-8010) sets payment deadlines for insurers that cover Nebraska patients.')
PP_RULES = [('30 / 45 days', 'The insurer needs to pay, deny or settle a clean claim within 30 calendar days of receipt if it was submitted electronically. For '
             'other types of claim submission, it is 45 calendar days.', IC['clock']),
            ('30 days', 'If the insurer needs more information before processing the claim, it needs to explain what it wants within 30 days of receiving the '
             'claim.', IC['doc']),
            ('12% per year', 'An insurer misses the deadline, what happens now? It pays 12% interest per year on the amount allowed, starting from the date '
             'payment was due.', IC['cash'])]
PP_EXEMPT = ('There is a thing that needs special attention here: there is a way insurers get exempted from the interest requirement if it files a valid Prompt '
             'Payment Act Compliance Statement with the Nebraska Department of Insurance by December 1 of each year. As a medical billing company in Nebraska, '
             'we keep an eye on every deadline to send claims on the right route within deadline.')
PP_CTA = ('Clean Claims Past 30 Days?', 'We find Nebraska claims that are stuck past the payment deadline and follow up until the payer pays.',
          'Check My Unpaid Claims')

WC_H = 'Nebraska Workers\' Comp Fee Schedule <span>and Payment Rules</span>'
WC_P = ('The fee schedule for workers’ comp claims in this state are set by the Nebraska Workers’ Compensation Court. There are some rules on how this payment '
        'works. Services are paid at the lower of the fee schedule amount or the provider\'s billed charge. Another rule is that healthcare providers cannot '
        'take the amount higher than the fee schedule amount from the insurer, employer, government or the injured employee. There are 15 business days after '
        'receiving the claim for the insurer to ask the healthcare provider for more information. The insurer needs to pay within 30 business days of getting '
        'all the information required. For state employees, the rules for claims fall under the Prompt Payment Act. Our medical billing services in Nebraska '
        'caters to all the rules to create and submit a clean claim.')
WC_FLOW = [('Lower of', 'the fee schedule amount or the provider\'s billed charge', 'var(--DeepSkyBlue)'),
           ('15 business days', 'for the insurer to ask the healthcare provider for more information', 'var(--DeepSkyBlue)'),
           ('30 business days', 'to pay after getting all the information required', 'var(--HealthGreen)'),
           ('No balance', 'nothing above the fee schedule amount from the insurer, employer, government or the injured employee', RED)]

RU_H = 'Billing for Rural Nebraska <span>Hospitals and Clinics</span>'
RU_P1 = ('There is a population of Nebraskans who live in nonmetro areas, about 34%. There is a large rural network that serves these areas: more than 60 '
         'Critical Access Hospitals (CAHs), a Rural Emergency Hospital and 127 Rural Health Clinics (RHCs). These facilities bill in a different way as '
         'compared to large urban hospitals and clinics. Critical Access Hospitals are paid by Medicare on the cost basis. The standard prospective payment '
         'system is not applicable. Rural Emergency Hospital provides emergency care services and outpatient care services without inpatient beds.')
RU_P2 = ('The Medicare Administrative Contractor for Jurisdiction 5 is Wisconsin Physicians Service (WPS) and providers send Medicare claims to WPS. '
         'Jurisdiction 5 covers Nebraska, Iowa, Kansas and Missouri. As a medical billing company in Nebraska, we help medical practices in the state to send '
         'claims on the right time to the right payer.')
RU_FIGS = [('About 34%', 'of Nebraskans live in nonmetro areas', IC['users']), ('60+', 'Critical Access Hospitals (CAHs)', IC['hospital']),
           ('1', 'Rural Emergency Hospital', IC['amb']), ('127', 'Rural Health Clinics (RHCs)', IC['clinic'])]
J5 = ('Jurisdiction 5 · WPS', ['Nebraska', 'Iowa', 'Kansas', 'Missouri'])

EHR_H = 'EHR Flexible Solutions in Nebraska'

HW_H = 'How MedCare MSO Handles Nebraska Medical Billing'
HW_P = ('Based on our experience with Nebraska’s healthcare practices, we submit Medicaid claims inside the 6-month limit. Our medical billing services in '
        'Nebraska help providers improve revenue growth. We check the Heritage Health Plan before the visit. Our experts check the Medicare crossover claims as '
        'well and follow other deadlines related to commercial payers. From workers’ comp claims to following up on commercial payments, we manage the Nebraska '
        'medical billing for healthcare providers.')

FAQ = [
    ('Does the 6-month Medicaid limit apply to Heritage Health plans?', 'The 6-month rule in 471 NAC is applicable to Nebraska Medicaid fee-for-service claims. '
     'Heritage Health plans set their own limits in their provider manuals and those need to be followed while submitting claims. Molina Healthcare of '
     'Nebraska, for instance, allows 180 calendar days from the date of service. The current manual of the plan must be checked.'),
    ('Can a Nebraska Medicaid claim be paid after 6 months?', 'Yes. But there are only limited cases for this. If the claim was late due to reasons that are '
     'beyond provider\'s control, the Department may pay it after 6 months. The portion of Medicaid in a Medicare claim has a separate rule which is 6 months '
     'from Medicare remittance advice. So, taking care of the rules is important.'),
    ('How do I know if an insurer owes prompt pay interest in Nebraska?', 'Some payers are exempt from the interest and it needs to be checked. If the payer has '
     'filed a Prompt Payment Act Compliance Statement with the Nebraska Department of Insurance, it is exempted from the interest. Secondly, check whether a '
     'clean claim went unpaid past 30 days for electronic claim and 45 days for paper claims.'),
    ('Can I bill an injured worker for the rest of a workers’ comp charge in Nebraska?', 'No. The law in Nebraska does not allow providers to collect more than '
     'the fee schedule amount from the employer, insurer or injured employee. The fee schedule amount or the lesser billed charge, is the complete payment.'),
    ('Can a Heritage Health member change plans?', 'Yes. The members can change health plans within the first 90 days of enrollment. So, there is a need to '
     'check the patient’s health plan at every visit.'),
]
END = ('Talk to a Nebraska Billing Specialist', 'Working against Nebraska\'s 6-month Medicaid deadline? Request a billing assessment and we\'ll review your '
       'Medicaid, Heritage Health, commercial and workers\' comp claims.', 'Request Free Audit')


# ================================================================ sections
def glance_section():
    tiles = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 42), p(n, f'color: {NAVY}; font-size: 1.12rem; font-weight: 700; line-height: 1.3;'),
                  p(r, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                 'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 22px 20px; border-radius: 18px; background: var(--AzureMist); ' + HOVER)
             for r, n, icon in GLANCE]
    g = div(tiles, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 16px; align-items: stretch;',
            tablet_extra='grid-template-columns: repeat(3, minmax(0, 1fr));', tablet='grid-template-columns: repeat(2, minmax(0, 1fr));',
            mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(GL_H), g], 'background-color: var(--PureWhite);')


def tf_section():
    n, s1, s2 = STAT
    stat = div([p(n, 'color: var(--PureWhite); font-size: 3.2rem; font-weight: 700; line-height: 1;', mobile='font-size: 2.6rem;'),
                p(s1, 'color: rgba(255, 255, 255, 0.92); font-size: 15px; font-weight: 500; line-height: 1.5;'),
                p(s2, 'width: auto; align-self: flex-start; color: #4E7A1F; background: var(--PureWhite); font-size: 13.5px; font-weight: 600; padding: 6px 14px; '
                      'border-radius: 999px;')],
               f'width: 34%; display: flex; flex-direction: column; gap: 12px; padding: 30px; border-radius: 22px; '
               f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2);',
               tablet='width: 100%;')
    text = div([wy.h2(TF_H, 'text-align: start;', tablet='text-align: center;'),
                p(f'<strong>{TF_LEAD}</strong>', f'color: {NAVY}; font-size: 1.08rem; line-height: 1.55; & strong {{ font-weight: 600; }}'), body(TF_P)],
               'width: 60%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    top = div([text, stat], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
              tablet='flex-direction: column; gap: 24px;')

    # timeline: 6-month bar, labels at months 0/2/4/5/6, marker at month 5
    marks = []
    for lbl, m in TL_LABELS:
        left = m / 6 * 100
        marks.append(div([div([], f'width: 14px; height: 14px; border-radius: 50%; background: {RED if m == 5 else "var(--PureWhite)"}; '
                                  f'border: 3px solid {RED if m == 5 else "var(--DeepSkyBlue)"};'),
                          p(lbl, f'color: {RED if m == 5 else NAVY}; font-size: 13.5px; font-weight: 600; white-space: nowrap;')],
                         'position: absolute; top: -5px; display: flex; flex-direction: column; gap: 8px; width: auto; '
                         + ('left: 0; align-items: flex-start;' if m == 0 else 'right: 0; align-items: flex-end;' if m == 6
                            else f'left: {left}%; transform: translateX(-50%); align-items: center;')))
    flag = p(TL_MARK, f'position: absolute; left: {5 / 6 * 100}%; top: -48px; transform: translateX(-50%); width: auto; white-space: nowrap; color: var(--PureWhite); '
                      f'background: {RED}; font-size: 12.5px; font-weight: 600; padding: 5px 12px; border-radius: 8px;')
    bar = div([div([], f'position: absolute; left: {5 / 6 * 100}%; width: {100 / 6:.3f}%; height: 100%; top: 0; background: repeating-linear-gradient(135deg, #F8DAD4 0 8px, '
                       '#FCEBE7 8px 16px); border-radius: 0 6px 6px 0;'), flag] + marks,
              'width: 100%; height: 6px; position: relative; border-radius: 6px; background: linear-gradient(90deg, var(--DeepSkyBlue), var(--SkyBlue)); '
              'margin: 56px 0 44px;', mobile_extra='display: none;')
    mob = div([div([p(lbl, f'width: auto; color: {RED if m == 5 else NAVY}; font-size: 14px; font-weight: 600;'),
                    p(TL_MARK if m == 5 else '', f'width: auto; color: {RED}; font-size: 13px; font-weight: 600;')],
                   'width: 100%; display: flex; flex-direction: row; justify-content: space-between; gap: 10px; padding: 10px 0; '
                   'border-bottom: 1px solid var(--LightSkyBlue);') for lbl, m in TL_LABELS],
              'width: 100%; display: none; flex-direction: column;', mobile_extra='display: flex;')
    note = div([me.icon_tile(IC['doc'], 'var(--DeepSkyBlue)', 40), p(f'<strong>Note:</strong> {COR_NOTE}', f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); '
                                                                       f'font-size: 14.5px; line-height: 1.65; & strong {{ color: {NAVY}; font-weight: 600; }}')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px;')
    tl = div([sub_h(COR_H), bar, mob, note], 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 22px; '
                                             'background: var(--PureWhite); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.06);', mobile='padding: 22px 18px;')
    exc = div([div([me.icon_tile(IC['shield'], 'var(--HealthGreen)', 44), sub_h(EXC_H)], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
               small(EXC_P, 'font-size: 15px;')],
              'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px; border-radius: 20px; background: var(--LightGreenBackground); ' + HOVER)
    avoid = div([sub_h(AV_H)] + [div([check_dot('var(--HealthGreen)', 24), p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.55;')],
                                     'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 12px;') for t in AVOID],
                'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px; border-radius: 20px; background: var(--PureWhite); '
                'box-shadow: 0 12px 30px rgba(15, 45, 78, 0.06); ' + HOVER)
    two = div([exc, avoid], 'width: 100%; display: grid; grid-template-columns: 1fr 1.3fr; gap: 22px; align-items: stretch;',
              tablet='grid-template-columns: minmax(0, 1fr);')
    src = p(f'<strong>Sources:</strong> {TF_SRC}', f'width: 100%; color: var(--DarkGray); font-size: 13px; & strong {{ color: {NAVY}; font-weight: 600; }}')
    return section([top, tl, two, src], 'background-color: var(--AzureMist);')


def heritage_section():
    pills = div([p(t, f'width: auto; color: {"var(--PureWhite)" if k == len(PILLS) - 1 else NAVY}; '
                      f'background: {"var(--HealthGreen)" if k == len(PILLS) - 1 else "var(--AzureMist)"}; font-size: 14px; font-weight: 600; padding: 8px 18px; '
                      'border-radius: 999px;') for k, t in enumerate(PILLS)],
                'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; justify-content: center; gap: 10px;')
    sub = p(HH_SUB, 'width: 100%; color: var(--DarkGray); font-size: 14px; font-style: italic; text-align: center;')

    def cells(r):
        return [p(r[0], 'width: 34px; height: 34px; border-radius: 50%; background: var(--DeepSkyBlue); color: var(--PureWhite); font-size: 14px; font-weight: 700; '
                        'display: flex; align-items: center; justify-content: center;'),
                p(r[1], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                p(r[2], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.55;')]
    plans = div([sub_h(PL_H), table(PL_HEAD, PLANS, '0.3fr 1.4fr 2fr', cells_fn=cells),
                 div([me.icon_tile(IC['doc'], 'var(--Mustard)', 40), p(f'<strong>Note:</strong> {PL_NOTE}', f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 14.5px; '
                                                                         f'line-height: 1.65; & strong {{ font-weight: 600; }}')],
                     'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 18px 22px; border-radius: 16px; '
                     'background: var(--LightYellowBG); border-left: 4px solid var(--Mustard);')],
                'width: 100%; display: flex; flex-direction: column; gap: 16px;')
    t1, n1, b1 = PANEL1
    p1 = div([p(t1, f'{LABEL} color: var(--DeepSkyBlue); font-size: 12px;'), p(n1, 'color: var(--DeepSkyBlue); font-size: 2.6rem; font-weight: 700; line-height: 1;'),
              small(b1, 'font-size: 15px;')],
             'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px; border-radius: 20px; background: var(--AzureMist); ' + HOVER)
    t2, lead, rows = PANEL2
    p2 = div([p(t2, f'{LABEL} color: #4E7A1F; font-size: 12px;'), small(lead, 'font-size: 15px;'),
              div([div([p(a_, f'color: {NAVY}; font-size: 14.5px; font-weight: 500;'), p(b_, 'color: #4E7A1F; font-size: 1.35rem; font-weight: 700; line-height: 1.2;')],
                       'width: 100%; display: flex; flex-direction: column; gap: 4px; padding: 16px 18px; border-radius: 14px; background: var(--PureWhite);')
                   for a_, b_ in rows], 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;',
                  mobile_extra='grid-template-columns: minmax(0, 1fr);')],
             'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px; border-radius: 20px; background: var(--LightGreenBackground); ' + HOVER)
    panels = div([p1, p2], 'width: 100%; display: grid; grid-template-columns: 1fr 1.4fr; gap: 22px; align-items: stretch;',
                 tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(HH_H, HH_P, wide=True), pills, sub, plans, panels, takeaway('What this means for your practice:', HH_MEAN, HH_SRC)],
                   'background-color: var(--PureWhite);')


def bcbs_section():
    items = []
    for name, lbl, pct in BC_RINGS:
        items.append(div([div([p(f'{pct}%', 'color: var(--DeepSkyBlue); font-size: 1.7rem; font-weight: 700; line-height: 1;')],
                              f'width: 124px; height: 124px; border-radius: 50%; display: flex; align-items: center; justify-content: center; '
                              f'background: radial-gradient(closest-side, #FFFFFF 78%, transparent 79%), conic-gradient(#0367A1 0 {pct}%, #D9ECF8 {pct}% 100%);'),
                          p(name, f'color: {NAVY}; font-size: 14px; font-weight: 600; text-align: center; line-height: 1.3;'),
                          p(lbl, 'color: var(--DarkGray); font-size: 13px; text-align: center; line-height: 1.3;')],
                         'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 8px;'))
    card = div([div(items, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px;', mobile_extra='grid-template-columns: minmax(0, 1fr);')],
               'width: 44%; padding: 30px 22px; border-radius: 22px; background: var(--PureWhite); box-shadow: 0 14px 34px rgba(15, 45, 78, 0.08); ' + HOVER,
               tablet='width: 100%;')
    pts = [div([check_dot('var(--HealthGreen)', 24), p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.55;')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 12px;') for t in BC_LIST]
    text = div([wy.h2(BC_H, 'text-align: start;', tablet='text-align: center;'), body(BC_P)] + pts, 'width: 52%; display: flex; flex-direction: column; gap: 14px;',
               tablet='width: 100%;')
    r = div([text, card], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
            tablet='flex-direction: column; gap: 28px;')
    return section([r], 'background-color: var(--LightGreenBackground);')


def pp_section():
    cards = [div([div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 46), p(n, 'color: var(--DeepSkyBlue); font-size: 1.45rem; font-weight: 700; line-height: 1.15;')],
                      'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'), small(t, 'font-size: 15px;')],
                 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 24px; border-radius: 18px; background: var(--AzureMist); ' + HOVER)
             for n, t, icon in PP_RULES]
    return section([head(PP_H, PP_P, wide=True), grid(cards, 3, tablet=1), endline(PP_EXEMPT), cta_strip(*PP_CTA)], 'background-color: var(--PureWhite);')


def wc_section():
    steps = [div([p(n, f'color: {c}; font-size: 1.3rem; font-weight: 700; line-height: 1.2;'), p(t, 'color: var(--DarkGray); font-size: 14px; line-height: 1.5;')],
                 f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 22px 20px; border-radius: 16px; background: var(--PureWhite); '
                 f'border-top: 4px solid {c}; box-shadow: 0 10px 24px rgba(15, 45, 78, 0.06); ' + HOVER) for n, t, c in WC_FLOW]
    return section([head(WC_H, WC_P, wide=True), grid(steps, 4, 18)], 'background-color: var(--AzureMist);')


def rural_section():
    figs = [div([me.icon_tile(icon, 'var(--HealthGreen)', 44), p(n, 'color: #4E7A1F; font-size: 1.7rem; font-weight: 700; line-height: 1.1;'),
                 p(t, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                'width: 100%; display: flex; flex-direction: column; gap: 8px; padding: 20px; border-radius: 16px; background: var(--PureWhite); ' + HOVER)
            for n, t, icon in RU_FIGS]
    lbl, states = J5
    j5 = div([p(lbl, f'{LABEL} color: var(--PureWhite); font-size: 12px;'),
              div([p(s_, f'width: auto; color: {NAVY}; background: var(--PureWhite); font-size: 14px; font-weight: 600; padding: 7px 14px; border-radius: 999px;')
                   for s_ in states], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px;')],
             f'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 22px; border-radius: 16px; '
             f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); grid-column: span 2;', mobile_extra='grid-column: span 1;')
    panel = div(figs + [j5], 'width: 44%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px;', tablet='width: 100%;',
                mobile_extra='grid-template-columns: minmax(0, 1fr);')
    text = div([wy.h2(RU_H, 'text-align: start;', tablet='text-align: center;'), body(RU_P1), body(RU_P2)], 'width: 52%; display: flex; flex-direction: column; gap: 16px;',
               tablet='width: 100%;')
    r = div([text, panel], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
            tablet='flex-direction: column; gap: 28px;')
    return section([r], 'background-color: var(--LightGreenBackground);')


def how_section(ks_sec):
    """Kansas "Why ... Practices Choose MedCare MSO" layout (e18fdb1): heading + copy left, photo right. The doc's copy is one paragraph, so no list."""
    sec = ks_sec
    set_text(find(sec, '18265c0'), HW_H)
    set_text(find(sec, '2bb7ff9'), HW_P)
    col = find(sec, '83bf197')
    col['elements'] = [e for e in col['elements'] if e['id'] != 'b844adb']
    add_css(find(sec, 'eccfe21'), '& img { max-height: 620px !important; width: auto !important; margin: 0 auto; display: block; }')
    add_css(sec, 'align-items: center;')
    add_css(col, 'align-self: center; justify-content: center;')
    img = find(sec, 'e2c0929')
    src = img['settings']['image']['value']['src']['value']
    src['id']['value'] = WHY_IMG
    src['url'] = None
    src['alt'] = {'$$type': 'string', 'value': 'MedCare MSO billing specialist with a headset ready to support Nebraska practices'}
    add_css(find(sec, 'eccfe21'), 'align-self: flex-end;')
    return sec


def end_section(ca_sec):
    sec = ca_sec
    t, s_, label = END
    set_text(find(sec, '4391013'), t)
    set_text(find(sec, '4335f5a'), s_)
    set_text(find(sec, '8a33c98'), label)
    find(sec, '8a33c98')['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': DEMO}, 'isTargetBlank': None}}
    return sec


# ================================================================ build
def build(ca, tx, ks):
    random.seed(4153)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    KS = {e['id']: copy.deepcopy(e) for e in ks}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {HERO_IMG}}}')
                      .replace('Medical Billing California', f'Medical Billing {STATE}'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    set_text(find(hero, '9e08573'), HERO_H)
    set_text(find(hero, '5813535'), HERO_P)
    for bp in ALL_BP:
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')

    spec = CA['ce0a3b8']
    add_css(spec, 'background-color: var(--PureWhite);')

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'
    set_text(find(ehr, 'a9838b4'), EHR_H)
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
                            'settings': {'html': LINK_JS.replace('ma-links', 'ne-links'), '_css_classes': 'ne-links'}})

    page = [hero, glance_section(), tf_section(), heritage_section(), bcbs_section(), pp_section(), wc_section(), spec, rural_section(), ehr,
            how_section(KS['e18fdb1']), CA['5f5a6aed'], faq, end_section(CA['df3702f'])]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'Utah', 'Arkansas', 'Connecticut',
             'North Carolina', ' IPA', 'CMIA', 'KanCare', 'Kansas Practices', 'Ops:']
    ids = []
    for e in out:
        walk(e, lambda x_: ids.append(x_['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    return [w for w in words if w in t], len(ids)


if __name__ == '__main__':
    ca = json.load(open(f'/tmp/claude-0/src_{CA_ID}.json'))
    tx = json.load(open(f'/tmp/claude-0/src_{TX_ID}.json'))
    ks = json.load(open(f'/tmp/claude-0/src_{KS_ID}.json'))
    out = build(ca, tx, ks)
    bad, n = check(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ne_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
