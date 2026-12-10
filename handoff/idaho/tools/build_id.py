"""Build the Idaho state page from the content doc "Medical Billing Services in Idaho".

Layouts follow the doc's screenshots; the copy is the doc's own text.
  hero (copy + audit form)                                   <- California d8ac86e    (image1)
  numbers (3 KPI cards)                                      new, native              (image13)
  Gainwell enrollment: steps, start-date timeline, behavioral health panel   new, native   (image5)
  two Blues and an Intermountain plan (3 cards)             New Hampshire services-card style (image2)
  30/45-day prompt pay: clock table, example timeline, denial steps, late pay, exclusions   new (image9)
  365 days to file + CTA, one section (stat tiles, two cards, CTA card)  new        (image7, image4)
  workers' comp (infographic left + copy + list)             new row                  (image11)
  specialties ("This section will remain the same")          <- California ce0a3b8    (image6)
  Lewiston to Pocatello (3 regions + illustration)           new row                  (image8)
  EHR carousel (5 per view)                                  <- Texas 57e694b         (image3)
  testimonials, FAQ (5)                                      <- California 5f5a6aed, d303d44
Left out: the hero button (hero buttons were removed site-wide on Oklahoma) and the doc's AI-detector screenshot (image10).
Writes ../build/id_data.json; deploy with deploy_id.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, bullets, h2  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_vt as vt  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-idaho'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
ID_HERO = 376853          # placeholder until an Idaho banner is uploaded
ID_THUMB = None
WC_IMG = 412556           # lowest-of-three infographic (tools/make_wc.py)
REGION_IMG = 412557       # Idaho regions map (tools/make_regions.py)

TITLE = 'Medical Billing Services in Idaho'
DESC = ("Idaho medical billing for Gainwell Medicaid, Blue Cross of Idaho, Regence, Magellan and workers' comp, "
        "built around Idaho's own claim rules.")
LINKS = vt.LINKS
ALL_BP = vt.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, row_with_image = vt.body, vt.sub_h, vt.row_with_image
RED = '#C0392B'

TEXTS = {
    '9e08573': 'Medical Billing Services in Idaho',
    '5813535': 'MedCare MSO offers medical billing services in Idaho staying aligned with Medicaid rules where claims go to Gainwell Technologies and behavioral health claims go to Magellan. For commercial plans, our experts handle claims with both Blue plans: Blue Cross of Idaho and Regence BlueShield of Idaho. Both have their independent portals and contracts. The state law has specific deadlines and limits for sending claims for payments.',
    # numbers (California ad92569)
    '2cc357f': 'Numbers That Define Our Medical Billing Services <span>in Idaho</span>',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    # who pays (Texas f73fb14)
    '278105a': 'Two Blues and an Intermountain Plan: Who Pays in Idaho',
    '5009b5e': 'There are two Blue Cross Blue Shield companies in Idaho. Both have separate rules for claim submission and sending to the wrong one leads to denial.',
    '8fd3cc3': 'Blue Cross of Idaho',
    'ac71b46': 'This is the largest commercial insurer of the state of Idaho. In the large group market, it covers 48% of the enrollment. Blue Cross of Idaho has separate plans, contracts, fee schedules and rules for prior authorization. These rules are separate from the other Blue plan in Idaho which is called Regence.',
    '9eb333c': 'Regence BlueShield of Idaho',
    '3923930': 'This is the unique part of the state of Idaho and it is a not-for-profit mutual insurer owned by Cambia Health Solutions. Cambia holds a considerable share of Idaho\'s large group market which is 35%. There is an employee medical plan in Idaho that Regence runs but the dental plan of the state is managed by Blue Cross of Idaho. This implies that a state worker can carry Blue Cross of Idaho dental card and Regence medical card at the same time. Our medical billing company in Idaho takes care of these claims to avoid payment delays.',
    'c78d802': 'SelectHealth and Other Commercial Plans',
    'd2a6d49': 'As far as the individual market is concerned, Intermountain Health\'s group, which includes SelectHealth, holds 32% of the market. Our medical billing experts in Idaho are well-versed with the insurer-specific rules and timelines to help practices get paid on time.',
    # 365 days (Texas d024879)
    '4841009': '365 Days to File, 6 Months After Medicare',
    '0433e22': 'Medical practices are given one year to submit clean claims to Idaho Medicaid. The state of Idaho gives 12 months from the date of service to submit claims to Idaho Medicaid, the rule is simple. This time limit is more than many commercial payers and the time starts from the date of service. Our medical billing services in Idaho are meant to meet these deadlines and help providers avoid claim denials.',
    # CTA (Texas 49834db)
    'ed5af0a': 'Are your claims meeting Idaho deadlines?',
    '03c921a': 'We check your claims against Idaho\'s filing limits, prompt pay windows and Medicaid enrollment dates, and show you where revenue is slipping. Find out with a free billing audit.',
    'ef30ad8': 'Get a Free Claims Review',
    'a9838b4': 'EHR Flexible Billing Solutions in Idaho',
    '8c643c4': 'FAQs',
}

# ---------------------------------------------------------------- Gainwell enrollment
GW_EYEBROW = 'Idaho Medicaid'
GW_H = 'Gainwell Enrollment: Where Idaho Medicaid Claims Start'
GW_P = 'Every Idaho Medicaid claim depends on enrollment, and Idaho generally doesn\'t backdate it. Enrollment runs through Gainwell Technologies, the state\'s claims contractor.'
GW_STEPS = [('Register a Trading Partner Account', 'Create your account at idmedicaid.com before anything else.'),
            ('Submit a complete application', 'Include the signed Medicaid Provider Enrollment Agreement and a signed W-9.'),
            ('Enrollment starts on receipt', 'Your effective date is generally the day Gainwell receives the complete, acceptable application.')]
TL_H = 'Why the start date matters'
TL_P = 'Example: a new physician starts seeing Medicaid patients before the clean application arrives.'
TL_BAR = ('Visits can\'t be billed', 'Visits can be billed')
TL_MARKS = [('March 1', 'First Medicaid visit'), ('April 10', 'Complete application received = enrollment effective')]
TL_NOTE = '<strong>An incomplete application doesn\'t start the clock.</strong> Missing signatures or documents push the effective date later, and every visit before it stays unbillable.'
BH_H = 'Behavioral health providers need two enrollments'
BH_SUB = 'Idaho Behavioral Health Plan'
BH_ROWS = [('Gainwell', 'Active Idaho Medicaid enrollment through Gainwell is still required.'),
           ('Magellan Healthcare', 'Magellan manages Medicaid behavioral health. Providers bill Magellan and must join its network.'),
           ('If either lapses', 'Claims can be denied. In 2026, Magellan reported denials tied to Gainwell enrollment status.')]

# ---------------------------------------------------------------- prompt pay
PP_EYEBROW = 'Commercial claims'
PP_H = 'Idaho’s 30/45-Day Prompt Pay Rule Has a Catch'
PP_P = 'Idaho\'s prompt pay law sets firm deadlines for commercial insurers, with one condition: the deadline protects the practice only if the claim was sent soon after the visit.'
CLOCK_H = 'How the clock works'
CLOCK_HEAD = ('Claim type', 'If you submit within', 'The insurer must pay or deny within')
CLOCK_ROWS = [('Electronic', ('30 days', 'of the date of service'), ('30 days', 'after receiving the claim')),
              ('Paper', ('45 days', 'of the date of service'), ('45 days', 'after receiving the claim'))]
EX_H = 'Example: One visit, two submission dates'
EX_LABEL = '30-day submission window'
# (date, text, position % on a 0-55 day scale, colour)
EX_MARKS = [('March 3', 'Patient visit', 0, NAVY), ('March 10', 'Claim sent electronically', 12.7, NAVY),
            ('April 2', 'Window closes', 54.5, 'var(--HealthGreen)'), ('April 20', 'Claim sent 48 days after the visit', 87.3, RED)]
EX_OUT = [('Sent March 10', 'The claim falls inside the window, so the insurer must pay or deny it within 30 days of receiving it.', 'var(--HealthGreen)'),
          ('Sent April 20', 'The 30-day deadline in this section no longer applies. The practice has given up its strongest tool for chasing a late payment.', RED)]
DN_H = 'Denials and requests for more information'
DN_P = 'An insurer can\'t stay silent. Each side has its own deadline.'
DN_STEPS = [('Step 1: Insurer · 30 or 45 days', 'Written notice', 'If the insurer denies the claim or needs more information, it must tell the practice and the patient in writing and state the reason. The notice must list all information and documents it needs.', 'var(--DeepSkyBlue)'),
            ('Step 2: Practice · 30 days', 'Send the information', 'The practice has 30 days from receiving the notice to send what the insurer asked for.', 'var(--DeepSkyBlue)'),
            ('Step 3: Insurer · 30 days', 'Pay or deny', 'The insurer must pay the claim within 30 days of receiving the information, or deny it if appropriate.', 'var(--HealthGreen)')]
LATE_H = 'What happens when an insurer pays late'
LATE = [('Interest owed', 'Contract statutory rate', 'Set under Idaho Code § 28-22-104. It runs from the date payment was due until the claim is paid.'),
        ('Small amounts', 'Under $4.00', 'Insurers don\'t have to pay interest totaling less than $4.00.'),
        ('How it\'s paid', 'Future payment', 'Interest can be added to a later payment, so check remittances for interest lines.')]
EXCL_H = 'Which claims the law does not cover'
EXCL_P = 'These coverage types fall outside Idaho\'s prompt pay law.'
EXCL = ['Workers\' compensation', 'Automobile medical payment', 'Medicare supplement', 'Disability income', 'Short-term coverage (12 months or less)',
        'Specific disease', 'Accident-only', 'Hospital confinement indemnity', 'Credit']
EXCL_NOTE = '<strong>Medicaid</strong> follows its own rules through Gainwell.'
PP_CLOSE = 'We submit clean claims electronically within days of the visit, so the 30-day clock is working for the practice from the start.'

# ---------------------------------------------------------------- 365 days (rest of the section)
CROSS_H = 'Medicare Crossovers are the exception'
CROSS_P = 'Some patients have both Medicare and Medicaid, the rules followed for these patients are different, so is the time clock. Medicare is the insurer that pays first, then comes Idaho Medicaid which pays its share. The limit of 12 months for claims does not apply to crossover claims. To manage this, Idaho Medicaid provides a six-month window that starts when Medicare finishes. If the claim is submitted within the time limit of Medicare, Medicaid gives six months of the date of payment or the date of the EOB of the Medicare claim.'
CROSS_LEAD = 'Two important things to consider:'
CROSS_LIST = ['If the Medicare claim is filed late, the six-month crossover window does not apply. So, timely filing is important.',
              'The Medicaid claim must follow the six-month deadline after Medicare’s share.']
MAC_H = 'Where Medicare claims go'
MAC_P = 'Noridian is the Medicare Administrative Contractor for Jurisdiction F that processes the Medicare Part A and Part B claims for the state of Idaho. Noridian covers Idaho and nine other western states: Alaska, Arizona, Montana, North Dakota, Oregon, South Dakota, Utah, Washington and Wyoming.'

# ---------------------------------------------------------------- workers' comp
WC_H = 'Workers’ Comp Pays <span>the Lowest of Three Numbers</span>'
WC_P = 'Idaho Industrial Commission has set fee rules for the workers’ comp claims in Idaho and the payer pays the lowest amounts among these three:'
WC_LIST = ['Amount of fee schedule', 'Provider’s billed charge', 'Agreed rate in writing']
WC_END = 'What does it show? It shows that the practices that bill below the fee schedule get payments below it. Workers\' comp payments for physician services are based on Medicare relative value units, multiplied by Idaho\'s own conversion factors. Healthcare providers who outsource medical billing services in Idaho get to work with experienced teams that help improve their revenue cycle process.'

# ---------------------------------------------------------------- regions
RG_H = 'Medical Billing Services <span>from Lewiston to Pocatello</span>'
RG_P = 'The billing scenarios in Idaho change from one region to the other. Medical practices work with different payers, different contracts and different team sizes.'
REGIONS = [('North and North-Central Idaho', 'Regence has its hold in this area. When Regence started in 1946, its initial service area had six counties: Nez Perce, Latah, Idaho, Clearwater and Lewis counties in north central Idaho and Asotin County in southeastern Washington. Regence is based in Lewiston but practices near the border may see patients who have a Washington plan. Checking the insurance plan before the visit is important in this case.'),
           ('Boise and the Treasure Valley', 'This commercial market is the most crowded in Idaho. Blue Cross of Idaho, Regence, SelectHealth, PacificSource and national carriers compete here. Each insurer has its own rules for prior authorization and contracts, so most claim denials here come down to verifying the right insurance plan.'),
           ('Rural and Frontier Idaho', 'The most part of the state of Idaho is rural, there are 44 counties out of which 35 are rural. There are several critical access hospitals, rural health clinics, and FQHC sites. These various facilities follow their own payment methods defined by Medicare. From eligibility verification to managing denials, our medical billing services in Idaho are meant to help all facility types.')]

FAQ = [
    ('Who processes Medicare claims in Idaho?', 'Idaho comes in Jurisdiction F and the Medicare Part A and Part B claims are processed by Noridian Healthcare Solutions. Noridian is the Medicare Administrative Contractor and it got the contract again in 2025.'),
    ('Do I bill Blue Cross of Idaho or Regence for state employees?', 'Regence manages the state of Idaho employee health plan for the medical services. For dental plans, Blue Cross of Idaho is the one that handles them. The best way to manage it is to check the card of the patient before the visit.'),
    ('Where do I bill Idaho Medicaid behavioral health services?', 'Most Medicaid behavioral health services are billed to Magellan Healthcare under the Idaho Behavioral Health Plan. Healthcare providers also need another thing which is an active enrollment of Idaho Medicaid through Gainwell. Otherwise there are chances of claim denials.'),
    ('How will Medicaid work requirements affect my practice?', 'January 01, 2027 is the date when adults who are covered through Medicaid expansion must report work or community engagement to keep the coverage. The coverage can end in the middle of the year, so checking the eligibility is important.'),
    ('Does Idaho’s prompt pay law apply to workers’ comp?', 'No. Idaho’s prompt pay chapter does not include workers’ compensation or any other coverage types like automobile medical payment coverage.'),
]


def eyebrow(t, color='var(--HealthGreen)'):
    return p(t, f'{LABEL} color: {color};')


def big_h2(t):
    return h(t, 'h2', f'color: {NAVY}; font-size: 2.1rem; font-weight: 600; line-height: 1.25;', tablet='font-size: 1.7rem;', mobile='font-size: 1.5rem;')


def circle(n, color):
    return div([p(n, 'color: var(--PureWhite); font-size: 1.1rem; font-weight: 700;')],
               f'width: 52px; height: 52px; align-self: center; border-radius: 50%; display: flex; align-items: center; justify-content: center; '
               f'background: {color}; box-shadow: 0 0 0 5px var(--PureWhite), 0 0 0 7px {color}; position: relative; z-index: 1;')


# ---------------------------------------------------------------- Gainwell section
def gw_section():
    head = div([eyebrow(GW_EYEBROW), big_h2(GW_H), small(GW_P, 'font-size: 16px;')],
               'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 10px; & > * { text-align: center !important; }')
    steps = []
    for k, (t, s) in enumerate(GW_STEPS):
        c = 'var(--HealthGreen)' if k == 2 else 'var(--DeepSkyBlue)'
        steps.append(div([circle(str(k + 1), c), p(t, f'color: {NAVY}; font-size: 1.02rem; font-weight: 600; text-align: center; margin-top: 8px;'),
                          p(s, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6; text-align: center;')],
                         'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 0 10px;'))
    track = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; position: relative; '
                       '&::before { content: ""; position: absolute; left: 16.6%; width: 66.8%; top: 26px; height: 2px; background: var(--LightSkyBlue); }',
                mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 28px; &::before { display: none; }')

    seg = 'display: flex; align-items: center; justify-content: center; text-align: center; padding: 10px 12px; font-size: 14px; font-weight: 600; line-height: 1.3;'
    bar = div([p(TL_BAR[0], f'width: 45%; {seg} color: {RED}; background: repeating-linear-gradient(135deg, #F8DAD4 0 10px, #FCEBE7 10px 20px);'),
               p(TL_BAR[1], f'width: 55%; {seg} color: var(--PureWhite); background: var(--HealthGreen);')],
              'width: 100%; display: flex; flex-direction: row; border-radius: 10px; overflow: hidden;')
    marks = div([div([p(d, f'color: {NAVY}; font-size: 14px; font-weight: 700;'), p(t, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                     f'width: {w}; display: flex; flex-direction: column; gap: 2px; padding-left: 10px; border-left: 2px solid {c};')
                 for (d, t), w, c in zip(TL_MARKS, ('45%', '55%'), (RED, NAVY))],
                'width: 100%; display: flex; flex-direction: row;')
    note = small(TL_NOTE, f'font-size: 14.5px; & strong {{ color: {RED}; font-weight: 600; }}')
    tl = div([sub_h(TL_H), p(TL_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 10px;'), bar, marks, note],
             'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 32px; border-radius: 18px; background: var(--PureWhite); '
             'border: 1px solid var(--LightSkyBlue);', mobile='padding: 22px 18px;')

    rows = []
    for k, (lbl, t) in enumerate(BH_ROWS):
        last = k == len(BH_ROWS) - 1
        rows.append(div([p(lbl, f'width: 190px; flex: 0 0 190px; color: {"var(--HealthGreen)" if last else "var(--DeepSkyBlue)"}; font-size: 14.5px; font-weight: 600;',
                           mobile_extra='width: 100%; flex: 0 0 auto;'),
                         p(t, 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 14.5px; line-height: 1.55;')],
                        'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 18px; padding: 18px 22px;'
                        + (' background: var(--LightGreenBackground);' if last else ' border-bottom: 1px solid var(--Lightgray);'),
                        mobile_extra='flex-direction: column; align-items: flex-start; gap: 4px;'))
    bh = div([div([white(h(BH_H, 'h3', 'font-size: 1.2rem; font-weight: 600; line-height: 1.35;')),
                   p(BH_SUB, 'color: rgba(255, 255, 255, 0.75); font-size: 13.5px;')],
                  f'width: 28%; display: flex; flex-direction: column; justify-content: center; gap: 8px; padding: 28px; background: {NAVY};',
                  tablet='width: 100%;'),
              div(rows, 'width: 72%; display: flex; flex-direction: column; background: var(--PureWhite);', tablet='width: 100%;')],
             'width: 100%; display: flex; flex-direction: row; border-radius: 18px; overflow: hidden; border: 1px solid var(--LightSkyBlue);',
             tablet='flex-direction: column;')
    wrap = div([head, track, tl, bh], 'width: 100%; display: flex; flex-direction: column; gap: 40px;')
    return section([wrap], 'background-color: var(--BackGround);')


# ---------------------------------------------------------------- prompt pay section
def pp_section():
    head = div([eyebrow(PP_EYEBROW), big_h2(PP_H), small(PP_P, 'font-size: 16px;')],
               'width: 100%; display: flex; flex-direction: column; gap: 10px;')

    cols = 'width: 100%; display: grid; grid-template-columns: 1fr 1.6fr 40px 1.6fr; align-items: center; gap: 12px; padding: 16px 8px;'
    mob = 'grid-template-columns: 0.8fr 1.2fr 1.2fr; gap: 8px; & > div:nth-child(3), & > p:nth-child(3) { display: none; }'

    def val(n, s):
        return div([p(n, f'color: {NAVY}; font-size: 1.6rem; font-weight: 700; line-height: 1.1;', mobile='font-size: 1.25rem;'),
                    p(s, 'color: var(--DarkGray); font-size: 13px;')], 'display: flex; flex-direction: column; gap: 2px;')
    hdr = div([p(t, f'{LABEL} color: var(--DarkGray); font-size: 11px;') for t in (CLOCK_HEAD[0], CLOCK_HEAD[1], '', CLOCK_HEAD[2])],
              cols + f' border-bottom: 2px solid {NAVY};', mobile_extra=mob)
    trs = [div([p(t, 'color: var(--DeepSkyBlue); font-size: 15px; font-weight: 600;'), val(*a), p('→', 'color: var(--HealthGreen); font-size: 20px; text-align: center;'), val(*b)],
               cols + ' border-bottom: 1px solid var(--Lightgray);', mobile_extra=mob) for t, a, b in CLOCK_ROWS]
    b1 = div([sub_h(CLOCK_H), hdr] + trs, 'width: 100%; display: flex; flex-direction: column; gap: 0;')

    # example timeline
    lab = p(EX_LABEL, f'position: absolute; left: 0; top: 0; width: 54.5%; text-align: center; color: var(--HealthGreen); font-size: 12.5px; font-weight: 600;',
            mobile_extra='position: static; width: 100%; text-align: start;')
    bar = div([div([], 'position: absolute; left: 0; top: 0; width: 54.5%; height: 100%; border-radius: 4px; background: var(--HealthGreen);')],
              'width: 100%; height: 8px; position: relative; border-radius: 4px; background: var(--Lightgray);')
    marks = []
    for d, t, pos, c in EX_MARKS:
        marks.append(div([p(d, f'color: {c}; font-size: 14px; font-weight: 700;'), p(t, 'color: var(--DarkGray); font-size: 13px; line-height: 1.4;')],
                         f'position: absolute; left: {pos}%; top: 0; width: 140px; display: flex; flex-direction: column; gap: 2px; padding: 8px 0 0 8px; border-left: 2px solid {c};',
                         mobile_extra='position: static; width: 100%;'))
    mk = div(marks, 'width: 100%; height: 86px; position: relative;', mobile_extra='height: auto; display: flex; flex-direction: column; gap: 10px;')
    line = div([lab, div([bar, mk], 'width: 100%; display: flex; flex-direction: column; gap: 0;')],
               'width: 100%; position: relative; padding-top: 24px; display: flex; flex-direction: column; gap: 8px;', mobile_extra='padding-top: 0;')
    outs = div([div([p(t, f'color: {c}; font-size: 14.5px; font-weight: 600;'), p(s, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6;')],
                    'width: 100%; display: flex; flex-direction: column; gap: 4px;' + ('' if k == 0 else ' padding-left: 24px; border-left: 1px solid var(--Lightgray);'),
                    mobile_extra='padding-left: 0; border-left: 0;')
                for k, (t, s, c) in enumerate(EX_OUT)],
               'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; padding-top: 18px; border-top: 1px solid var(--Lightgray);',
               mobile_extra='grid-template-columns: minmax(0, 1fr); gap: 16px;')
    b2 = div([sub_h(EX_H), line, outs], 'width: 100%; display: flex; flex-direction: column; gap: 18px; padding: 32px 36px; border-radius: 18px; '
                                         'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue);', mobile='padding: 22px 18px;')

    # denials
    dsteps = [div([p(l, f'{LABEL} color: {c}; font-size: 11.5px;'), p(t, f'color: {NAVY}; font-size: 1.02rem; font-weight: 600;'),
                   p(s, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6;')],
                  f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 6px 4px 6px 18px; border-left: 4px solid {c};')
              for l, t, s, c in DN_STEPS]
    b3 = div([sub_h(DN_H), p(DN_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 10px;'),
              div(dsteps, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px;',
                  tablet='grid-template-columns: minmax(0, 1fr); gap: 20px;')],
             'width: 100%; display: flex; flex-direction: column; gap: 4px;')

    # late payment
    late = div([div([p(l, 'color: rgba(255, 255, 255, 0.7); font-size: 11.5px; letter-spacing: .1em; text-transform: uppercase; font-weight: 600;'),
                     p(v, f'color: {"#A8D46F" if k == 0 else "var(--PureWhite)"}; font-size: 1.3rem; font-weight: 700;'),
                     p(s, 'color: rgba(255, 255, 255, 0.85); font-size: 14px; line-height: 1.6;')],
                    'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 26px 28px;'
                    + ('' if k == 0 else ' border-left: 1px solid rgba(255, 255, 255, 0.15);'),
                    tablet='border-left: 0;' + ('' if k == 0 else ' border-top: 1px solid rgba(255, 255, 255, 0.15);'))
                for k, (l, v, s) in enumerate(LATE)],
               f'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-radius: 16px; overflow: hidden; background: {NAVY};',
               tablet='grid-template-columns: minmax(0, 1fr);')
    b4 = div([sub_h(LATE_H), late], 'width: 100%; display: flex; flex-direction: column; gap: 14px;')

    # exclusions
    chips = div([p(t, f'width: auto; color: {RED}; font-size: 13.5px; font-weight: 500; padding: 7px 16px; border-radius: 20px; background: #FDF1EF; border: 1px solid #F3C9C1;')
                 for t in EXCL], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px;')
    b5 = div([sub_h(EXCL_H), p(EXCL_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 8px;'), chips,
              small(EXCL_NOTE, f'font-size: 14px; margin-top: 6px; & strong {{ color: var(--DeepSkyBlue); font-weight: 600; }}')],
             'width: 100%; display: flex; flex-direction: column; gap: 6px;')

    close = div([check_dot('var(--HealthGreen)', 40), p(PP_CLOSE, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.55;')],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 18px; padding-top: 24px; border-top: 2px solid var(--HealthGreen);')
    wrap = div([head, b1, b2, b3, b4, b5, close], 'width: 100%; display: flex; flex-direction: column; gap: 44px;')
    return section([wrap], 'background-color: var(--AzureMist);')


# ---------------------------------------------------------------- who pays (new card style)
SHIELD = "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"
BLDG = "<rect x='5' y='3' width='14' height='18' rx='1.5'/><path d='M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2'/>"
USERS = "<circle cx='9' cy='8' r='3.2'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><circle cx='17' cy='9' r='2.6'/><path d='M16 14.2c2.9.3 5 2.6 5 5.8'/>"


def who_section():
    """New Hampshire services-card style: pastel card, coloured top border, icon tile, H3, copy."""
    t = TEXTS
    cards = []
    for k, ((hid, pid), icon) in enumerate(zip((('8fd3cc3', 'ac71b46'), ('9eb333c', '3923930'), ('c78d802', 'd2a6d49')), (SHIELD, BLDG, USERS))):
        bgc, accent = me.PASTEL[k % 3]
        cards.append(div([me.icon_tile(icon, accent, 48), nh.h3(t[hid]), small(t[pid])],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(t['278105a']), intro(t['5009b5e'], 'width: 80%; text-align: center;'), grid], 'background-color: var(--PureWhite);')


# ---------------------------------------------------------------- numbers (KPI cards)
KPIS = [('98.5%', 'First-pass clean claims', me.KPI_ICONS[0]), ('96%', 'Collection ratio', me.KPI_ICONS[2]), ('50+', 'Specialties', me.KPI_ICONS[3])]


def kpi_section():
    cards = []
    for k, (num, label, icon) in enumerate(KPIS):
        bgc, accent = me.PASTEL[k % 3]
        cards.append(div([me.icon_tile(icon, accent, 56),
                          div([p(num, f'color: {NAVY}; font-size: 2.6rem; font-weight: 700; line-height: 1;', mobile='font-size: 2.1rem;'),
                               p(label, 'color: var(--DarkGray); font-size: 15.5px; font-weight: 500; line-height: 1.4;')],
                              'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
                         f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 20px; padding: 28px 28px; border-radius: 20px; '
                         f'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); border-left: 5px solid {accent}; '
                         f'box-shadow: 0 12px 30px rgba(15, 45, 78, 0.07); ' + HOVER, mobile='padding: 22px 20px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([h2(TEXTS['2cc357f']), grid], 'background-color: var(--PureWhite);')


# ---------------------------------------------------------------- 365 days + CTA (one section)
FD_TILES = [('12 months', 'from the date of service', 'var(--DeepSkyBlue)'),
            ('six months', 'of the date of payment or the date of the EOB of the Medicare claim', 'var(--HealthGreen)')]


def fd_section(btn):
    t = TEXTS
    tiles = div([div([p(n, f'color: {c}; font-size: 1.9rem; font-weight: 700; line-height: 1.1;'), p(s, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                     f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 20px 22px; border-radius: 16px; background: var(--BackGround); border-left: 5px solid {c};')
                 for n, s, c in FD_TILES],
                'width: 34%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    head = div([div([big_h2(t['4841009']), small(t['0433e22'], 'font-size: 15.5px;')], 'width: 62%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;'),
                tiles], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
               tablet='flex-direction: column; gap: 24px;')
    card = 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 18px; background: var(--BackGround); border: 1px solid var(--Lightgray);'
    cross = div([sub_h(CROSS_H), small(CROSS_P, 'font-size: 14.5px;'), p(f'<strong>{CROSS_LEAD}</strong>', f'color: {NAVY}; font-size: 15px; & strong {{ font-weight: 600; }}'),
                 bullets(CROSS_LIST)], card, mobile='padding: 22px 18px;')
    mac = div([sub_h(MAC_H), small(MAC_P, 'font-size: 14.5px;')], card, mobile='padding: 22px 18px;')
    add_css(btn, 'align-self: flex-start;')
    add_css_bp(btn, 'mobile', 'align-self: center;')
    cta = div([white(h(t['ed5af0a'], 'h3', 'font-size: 1.4rem; font-weight: 600; line-height: 1.3;')),
               p(t['03c921a'], 'color: var(--PureWhite); opacity: .9; font-size: 14.5px; line-height: 1.7;'), btn],
              f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 18px; '
              f'background: linear-gradient(135deg, var(--DeepSkyBlue), {NAVY}); box-shadow: 0 16px 36px rgba(19, 49, 79, 0.16); ' + HOVER,
              mobile='padding: 24px 20px; align-items: center; text-align: center;')
    grid = div([cross, div([mac, cta], 'width: 100%; display: flex; flex-direction: column; gap: 24px;')],
               'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    wrap = div([head, grid], 'width: 100%; display: flex; flex-direction: column; gap: 40px;')
    return section([wrap], 'background-color: var(--PureWhite);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4133)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {ID_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Idaho'))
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

    kpi = kpi_section()


    fd = fd_section(me.btn(TEXTS['ef30ad8'], DEMO))

    wc = row_with_image([body(WC_P), bullets(WC_LIST), body(WC_END)], WC_IMG, 'Workers\' comp medical billing in Idaho', 'var(--BackGround)',
                        img_left=True, h2text=WC_H)

    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')

    rtexts = [body(RG_P)]
    for t, b in REGIONS:
        rtexts += [nh.h3(t, mobile_extra='text-align: center;'), body(b)]
    regions = row_with_image(rtexts, REGION_IMG, 'Medical billing services across Idaho regions', 'var(--LightGreenBackground)', h2text=RG_H)

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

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
                            'settings': {'html': LINK_JS.replace('ma-links', 'id-links'), '_css_classes': 'id-links'}})

    page = [CA['d8ac86e'], kpi, gw_section(), who_section(), pp_section(), fd, wc, CA['ce0a3b8'], regions, ehr, CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Vermont', 'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'id_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
