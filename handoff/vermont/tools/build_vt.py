"""Build the Vermont state page from the content doc "Medical Billing Services in Vermont".

Layouts follow the doc's screenshots; the copy is the doc's own text.
  hero (copy + audit form)                                   <- California d8ac86e    (image2)
  DVHA is the health plan (illustration + copy + list)       <- Texas 0d893b1         (image4)
  Medicaid timely filing infographic (doc blocks 1-5)        new, native elements     (image6)
  BCBSVT and MVP (copy + illustration)                       new (BH row)             (image7)
  prompt pay infographic (4 circles, 3 notes)                new                      (image12)
  CTA box                                                    <- Texas 49834db         (image3)
  workers' comp (illustration + copy)                        <- Texas d024879, reversed (image11)
  specialties                                                <- California ce0a3b8    (image9)
  why most seniors have Original Medicare (copy + list + illustration)  new           (image13)
  EHR carousel (5 per view)                                  <- Texas 57e694b         (image1)
  rural hospital billing (copy + illustration)               new                      (image8)
  testimonials, FAQ (5)                                      <- California 5f5a6aed, d303d44
Left out: the stray "How Do You Bill PEHP for Utah Public Employees?" heading (no content, another state) and the two "[Ops: confirm.]" draft notes.
The doc has no bottom CTA copy, so the page ends with the FAQ.
Writes ../build/vt_data.json; deploy with deploy_vt.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section, stroke_icon  # noqa: E402
from build_ma import G, LINK_JS, a, bullets, h2, image, x  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-vermont'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
VT_HERO = 376853          # placeholder until a Vermont banner is uploaded
VT_THUMB = None
BCBS_IMG = 412531         # commercial market infographic (tools/make_market.py)
WC_IMG = 390015           # insurance umbrella / payments illustration
MEDICARE_IMG = 387073     # billing team illustration
RURAL_IMG = 412111        # billing technology illustration

TITLE = 'Medical Billing Services in Vermont'
DESC = ("Medical billing services in Vermont for DVHA Medicaid's 180-day filing limit, BCBSVT and MVP claims, Rule 40 workers' comp bills "
        "and NGS Medicare claims.")
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')
h3, small, white, check_dot = nh.h3, nh.small, nh.white, nh.check_dot
RED = '#C0392B'

TEXTS = {
    '9e08573': 'Medical Billing Services in Vermont',
    '5813535': 'Medicaid runs in an entirely different way in Vermont as compared to other states. There are no private Medicaid plans in the state but the Department of Vermont Health Access (DVHA) acts as the health plan. Gainwell Technologies is the one that processes the claims for Medicaid. The commercial side is covered by Blue Cross and Blue Shield of Vermont (BCBSVT) and it covers more than 50% of the market. The state has its own fee schedule for workers’ comp claims. MedCare MSO helps medical practices in Vermont submit claims within the deadline of each payer and send claims to the right payer for timely reimbursements.',
    # DVHA (Texas 0d893b1)
    'e4752f1': 'Vermont Medicaid Billing: DVHA Is the Health Plan',
    '62d40b9': 'DVHA works as the health plan for Vermont Medicaid. There is no private Medicaid plan that runs in the state of Vermont. The state uses a public model which is like any other managed care plan.',
    # CTA (Texas 49834db)
    'ed5af0a': 'Need Medical Billing Services for Vermont Practices?',
    '03c921a': 'Vermont has one Medicaid payer, a two-carrier commercial market and short filing windows. MedCare MSO reviews your Medicaid aging, payer mix and denial patterns, then shows you where claims are slowing down.',
    'ef30ad8': 'Request a Free Billing Review',
    # workers' comp (Texas d024879)
    '4841009': 'Workers\' Comp Medical Billing in Vermont',
    '0433e22': 'Rule 40, set by the Vermont Department of Labor, <strong>is</strong> the Workers\' Compensation Medical Fee Schedule. As a medical billing company in Vermont, our experts follow the 30-day clock. Under 21 V.S.A. § 640a, the employer or insurer has 30 days to pay the bill or send written notice that it is contested or denied. The medical coding rules should follow the National Correct Coding Initiative (NCCI) to keep the codes accurate. Vermont Medicaid rules are unique: when you are billing workers’ comp, you cannot bill Medicaid at the same time. If the claim is denied in case of workers’ comp, practices have one year to bill Medicaid from the date of service.',
    'a9838b4': 'EHR Flexible Billing Solutions in Vermont',
    '8c643c4': 'FAQs',
}
DVHA_LEAD = 'How this impacts your claims:'
DVHA_LIST = ['There is only one payer that pays Medicaid claims and it has to follow the rules of DVHA and Gainwell Technologies is the fiscal agent that processes the claims.',
             'One rulebook to follow to understand the billing rules which is Vermont Medicaid General Billing and Forms Manual.',
             'Medicaid pays at the last as the rule book says that Medicaid is the payer of the last resort, so commercial insurance, Medicare, and workers’ comp claims are billed first.']
DVHA_END = 'Our medical billing company in Vermont checks patient’s coverage before billing Medicaid to ensure that claims go to the right payer.'

# timely filing infographic
TF_H = 'Vermont Medicaid Timely Filing: 180 Days and Exceptions'
TF_RULE = 'A Vermont Medicaid claim must be received within 180 days of the first date of service.'
TF_P = 'Most claims get 180 days, but the clock doesn\'t always start on the same day. Some claims get a full year.'
TF_NUMS = [('180', 'days for most Medicaid claims'), ('365', 'days when other insurance or retro coverage applies'),
           ('90', 'days to ask Medicaid to reconsider a late claim')]
CLOCK_H = 'Where does the clock start?'
CLOCK_P = 'Five different starting points. Find the claim, then count from its start.'
CLOCKS = [('Begin date of service', '180', ['Medicaid primary claims', 'Global maternity', 'Orthodontia']),
          ('Discharge date', '180', ['Inpatient claims (through date of service)']),
          ('Medicare processing date', '180', ['Medicare primary (crossover) claims']),
          ('Date of service', '365', ['Other insurance (not Medicare) primary', 'Retroactive member eligibility', 'Retroactive provider enrollment',
                                      "Workers' comp or auto denied (1 year)"]),
          ('Denial or adjustment date', '180', ['Corrected claims (from first Medicaid denial)', 'Adjusted or recouped claims'])]
RECON_H = 'Missed the deadline? The reconsideration route'
RECON_P = 'One chance only: a request without the right documents is denied and can\'t be sent again.'
RECON = [('Timely filing denial', 'The 90-day clock starts'), ('Fill in the form', 'Timely Filing Reconsideration Form'),
         ('Attach proof', 'Show what happened and that you acted on time'), ('Email to Gainwell', 'Within 90 days of the denial'),
         ('If approved', 'Resubmit by the date in the letter, with the letter attached')]
NOTICE_TAG = 'Since July 1, 2026'
NOTICE = 'Vermont Medicaid no longer accepts paper reconsideration or timely filing appeal requests. Send them by email.'
PROOF_H = 'What counts and what doesn\'t'
PROOF_P = 'Records made at the time count. Explanations written later don\'t.'
PROOF_COLS = [('Counts as proof', 'var(--HealthGreen)', '✓', ['Billing account notes', 'Gainwell call reference numbers', 'Other insurance correspondence',
                                                               'Emails with the Department or fiscal agent']),
              ('Doesn\'t count as proof', RED, '✕', ['Phone calls', 'Clearinghouse reports', 'A written summary of events alone']),
              ('Never accepted as a reason', 'var(--DarkGray)', '–', ['Employee negligence', 'Billing service failures', 'Software or clearinghouse problems',
                                                                       'Waiting for prior authorization'])]
TF_CLOSE = 'MedCare MSO tracks the <strong>180-day clock</strong> on every open Vermont Medicaid claim and keeps the call notes you\'d need for a reconsideration.'
TF_SRC = 'Sources: Vermont Medicaid General Billing and Forms Manual, Section 3.3 (Nov 2026); Vermont Medicaid Banner (Dec 5, 2025).'

BCBS_H = 'Billing BCBSVT and MVP <span>Claims in Vermont</span>'
BCBS_P = 'The commercial market of Vermont is small and concentrated. BCBSVT covers about one third of all Vermonters and it is the only health insurer based in the state. About a quarter of the market is collectively covered by MVP, UnitedHealthcare and Cigna together. The individual and small group plans are sold through the state marketplace. BCBSVT and MVP are the only two options. These options imply that the claim has two sets of rules for most patients. If the claims miss the timely filing limit, there are separate rules for review. Large employers can use other plans like Cigna and UnitedHealthcare. Our medical billing company in Vermont helps practices keep the claims separate, based on the rules of BCBSVT and MVP.'

PP_H = 'How Fast Must Vermont Health Plans Pay Claims?'
PP_P = 'Vermont\'s prompt pay law (18 V.S.A. § 9418) gives commercial health plans 30 days to pay a claim or explain in writing why they\'re contesting or denying it.'
PP = [('24h', 'Claim acknowledged', 'Electronic claims must be acknowledged within 24 hours of the start of the next business day.'),
      ('30', 'Pay or explain', 'Within 30 days, the plan pays or sends written notice with specific reasons and the information it needs.'),
      ('30', 'Info received', 'The plan has 30 days after it receives the requested information to finish the claim.'),
      ('12%', 'Late payment', 'Interest is owed at 12% per year on claims paid late.')]
PP_NOTES = [('Medicaid isn\'t covered', 'The law excludes DVHA from its definition of payer, so it doesn\'t apply to Vermont Medicaid.'),
            ('Take-backs are limited', 'Plans must give 30 days\' written notice before a retrospective denial and generally can\'t reach back more than 12 months.'),
            ('Pre-authorized means paid', 'Plans must pay for services they approved in advance, with limited exceptions, such as no coverage on the date of service.')]
PP_CLOSE = 'We log claim receipt and every request for information, so late payments and improper take-backs are easy to challenge.'
PP_SRC = 'Sources: 18 V.S.A. § 9418; 18 V.S.A. § 9418b.'

MC_H = 'Why Do Most Vermont Seniors <span>Have Original Medicare?</span>'
MC_P = 'Under Jurisdiction K, the Medicare Administrative Contractor for Vermont is National Government Services (NGS). This MAC processes the Medicare Part A and Part B claims. According to the 2026 updates, Blue Cross Blue Shield of Vermont left the Medicare Advantage market, so did MVP And UnitedHealth. The only insurer left for Medicare Advantage is Humana, only in Bennington, Windham, Windsor, Orange, Caledonia and Essex counties. What impact does it have on your medical claims?'
MC_LIST = ['Many patients who had Medicare Advantage are likely back on Original Medicare. Medical practices need to update it on their end to avoid billing errors.',
           'Many patients will also have Medicare supplement or Medicaid. However, you need to bill Medicare first, as primary payer and then the secondary payer.',
           'For Medicaid crossover claims, the 180-day timeline starts on the processing date of Medicare.']

RURAL_H = 'Rural Hospital Billing <span>in Vermont</span>'
RURAL_P = 'Being a medical billing company in Vermont, MedCare MSO’s team of RCM experts help rural clinics in nonmetro areas to help streamline their billing and coding. About 65% of the population live in the nonmetro areas. The state of Vermont has 8 Critical Access Hospitals and 10 Rural Health Clinics. Critical Access Hospitals are not paid on a fixed rate by Medicare but they are paid based on their costs. Each year, a cost report needs to be sent to Medicare for the calculation of what they owe and what they will take back. Our experts know that rural clinics and hospitals bill under different Medicare rules as compared to medical practices in the city. Referrals and authorization details are important when the patients are referred to larger centers. These details should be part of the claim.'

FAQ = [
    ('Who is the Medicare contractor for Vermont?', 'National Government Services (NGS) is the one that processes the claims of Medicare Part A and Part B for Vermont under the jurisdiction K.'),
    ('Who processes Vermont Medicaid claims?', 'Gainwell Technologies is the fiscal agent for Vermont Medicaid which means that it will process the Medicaid claims. The enrollment of the healthcare providers is done by Gainwell and it processes and pays the claims for DVHA.'),
    ('Does Vermont’s prompt pay law apply to Medicaid?', 'No. This law is only for the commercial health plans and specifically excludes DVHA.'),
    ('Can a health plan deny a claim it pre-authorized?', 'Generally no. Vermont law requires the plans to pay for the services they approved in advance, with limited exceptions.'),
    ('How long do I have to ask Vermont Medicaid to accept a late claim?', 'There are ninety days for this and the time starts from the timely filing denial. It is done by using the Timely Filing Reconsideration Form, with proof that you worked on the medical claim.'),
]


def body(t, **bp):
    return p(t, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,), **bp)


def sub_h(t):
    return h(t, 'h3', f'color: {NAVY}; font-size: 1.35rem; font-weight: 600; line-height: 1.3;')


def row_with_image(texts, img_id, alt, bg, img_left=False, h2text=None):
    text = div(([h2(h2text, 'text-align: start;', tablet='text-align: center;')] if h2text else []) + texts,
               'width: 54%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    pic = div([image(img_id, alt, ())], 'width: 42%; display: flex; justify-content: center;', tablet='width: 60%;', mobile='width: 90%;')
    add_css(pic['elements'][0], 'width: 100%; height: auto;')
    kids = [pic, text] if img_left else [text, pic]
    row = div(kids, 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 48px;',
              tablet='flex-direction: column; gap: 28px;')
    return section([row], f'background-color: {bg};')


# ---------------------------------------------------------------- timely filing infographic
def tf_section():
    rule = div([p('The rule', f'flex: 0 0 auto; {LABEL} color: var(--PureWhite); background: var(--HealthGreen); padding: 14px 16px; display: flex; align-items: center;'),
                p(TF_RULE, f'color: {NAVY}; font-size: 15.5px; font-weight: 500; line-height: 1.55; padding: 12px 16px;')],
               'width: 100%; display: flex; flex-direction: row; align-items: stretch; border-radius: 10px; overflow: hidden; background: var(--LightGreenBackground);',
               mobile='flex-direction: column;')
    left = div([h(TF_H, 'h2', f'color: {NAVY}; font-size: 2.1rem; font-weight: 600; line-height: 1.25;', tablet='font-size: 1.7rem;'), rule, small(TF_P, 'font-size: 15.5px;')],
               'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 16px;')
    nums = div([div([p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 700; line-height: 1;'),
                     p(t, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                    'display: flex; flex-direction: column; gap: 4px; padding: 12px 0;' + ('' if k == 2 else ' border-bottom: 1px solid var(--Lightgray);'))
                for k, (n, t) in enumerate(TF_NUMS)],
               'flex: 0 0 260px; width: 260px; display: flex; flex-direction: column; padding-left: 22px; border-left: 4px solid var(--DeepSkyBlue);',
               tablet='flex: 0 0 auto; width: 100%;')
    b1 = div([left, nums], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 48px;', tablet='flex-direction: column; gap: 24px;')

    cols = []
    for k, (start, days, types) in enumerate(CLOCKS):
        cols.append(div([
            div([p('Clock starts', 'color: rgba(255, 255, 255, 0.7); font-size: 11px; letter-spacing: .08em; text-transform: uppercase;'),
                 white(p(start, 'font-size: 15px; font-weight: 600; line-height: 1.35;'))],
                f'display: flex; flex-direction: column; gap: 4px; padding: 16px; background: {NAVY}; min-height: 92px;', mobile_extra='min-height: 0;'),
            p(f'{days} <span>days</span>', 'color: var(--DeepSkyBlue); font-size: 1.8rem; font-weight: 700; line-height: 1; padding: 16px; '
                                          'border-bottom: 1px solid var(--Lightgray); & span { font-size: 14px; font-weight: 500; color: var(--DarkGray); }'),
            div([div([div([], 'flex: 0 0 7px; width: 7px; height: 7px; margin-top: 8px; border-radius: 50%; background: var(--HealthGreen);'),
                      p(t, 'color: var(--DarkGray); font-size: 14px; line-height: 1.55;')], 'display: flex; flex-direction: row; gap: 8px;') for t in types],
                'display: flex; flex-direction: column; gap: 8px; padding: 16px;'),
        ], 'width: 100%; display: flex; flex-direction: column; background: var(--PureWhite);' + ('' if k == 0 else ' border-left: 1px solid var(--Lightgray);'),
            mobile_extra='border-left: 0; border-top: 1px solid var(--Lightgray);'))
    table = div(cols, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); border-radius: 12px; overflow: hidden; '
                      'border: 1px solid var(--Lightgray); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06);',
                tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    b2 = div([sub_h(CLOCK_H), p(CLOCK_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 8px;'), table], 'width: 100%; display: flex; flex-direction: column; gap: 4px;')

    steps = []
    for k, (t, s) in enumerate(RECON, 1):
        hot = k == 4
        steps.append(div([p(f'Step {k}', f'{LABEL} color: {"var(--PureWhite)" if hot else "var(--DeepSkyBlue)"};'),
                          p(t, f'color: {"var(--PureWhite)" if hot else NAVY}; font-size: 14.5px; font-weight: 600; line-height: 1.35;'),
                          p(s, f'color: {"rgba(255, 255, 255, 0.9)" if hot else "var(--DarkGray)"}; font-size: 13px; line-height: 1.45;')],
                         f'width: 100%; display: flex; flex-direction: column; gap: 4px; padding: 16px 30px 16px {"16px" if k == 1 else "30px"}; '
                         f'background: {"var(--DeepSkyBlue)" if hot else "var(--AzureMist)"}; '
                         f'clip-path: polygon(0 0, calc(100% - 18px) 0, 100% 50%, calc(100% - 18px) 100%, 0 100%{", 18px 50%" if k > 1 else ""});',
                         tablet='clip-path: none; padding: 14px 16px; border-radius: 10px;'))
    chev = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 0 2px;',
               tablet='grid-template-columns: minmax(0, 1fr); gap: 8px;')
    notice = div([p(NOTICE_TAG, 'flex: 0 0 auto; color: var(--PureWhite); background: var(--HealthGreen); font-size: 12.5px; font-weight: 600; padding: 5px 12px; border-radius: 6px;'),
                  white(p(NOTICE, 'font-size: 14.5px; line-height: 1.5;'))],
                 f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 14px 18px; border-radius: 10px; background: {NAVY};',
                 mobile_extra='flex-direction: column; align-items: flex-start;')
    b3 = div([sub_h(RECON_H), p(RECON_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 8px;'), chev, notice],
             'width: 100%; display: flex; flex-direction: column; gap: 10px;')

    pcols = []
    for title, color, mark, items in PROOF_COLS:
        pcols.append(div([white(p(title, f'font-size: 14.5px; font-weight: 600; padding: 12px 16px; background: {color};'))] +
                         [p(f'<span>{mark}</span> {t}', f'color: var(--DarkGray); font-size: 14px; line-height: 1.5; padding: 11px 16px; '
                                                       f'border-bottom: 1px solid var(--Lightgray); & span {{ color: {color}; font-weight: 700; margin-right: 4px; }}')
                          for t in items], 'width: 100%; display: flex; flex-direction: column;'))
    ptable = div(pcols, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0;',
                 tablet='grid-template-columns: minmax(0, 1fr); gap: 16px;')
    b4 = div([sub_h(PROOF_H), p(PROOF_P, 'color: var(--DarkGray); font-size: 14px; margin-bottom: 8px;'), ptable], 'width: 100%; display: flex; flex-direction: column; gap: 4px;')

    b5 = div([p(TF_CLOSE, f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.6; text-align: center; & strong {{ color: var(--HealthGreen); }}'),
              p(TF_SRC, 'color: #8A97A6; font-size: 12.5px; text-align: center;')], 'width: 100%; display: flex; flex-direction: column; gap: 8px; align-items: center;')
    wrap = div([b1, b2, b3, b4, b5], 'width: 100%; max-width: 1120px; display: flex; flex-direction: column; gap: 46px;')
    return section([wrap], 'background-color: var(--PureWhite);')


# ---------------------------------------------------------------- prompt pay infographic
def pp_section():
    steps = []
    for k, (n, t, s) in enumerate(PP):
        last = k == len(PP) - 1
        steps.append(div([
            div([p(n, 'color: var(--PureWhite); font-size: 1.15rem; font-weight: 700;')],
                f'width: 64px; height: 64px; align-self: center; border-radius: 50%; display: flex; align-items: center; justify-content: center; '
                f'background: {"var(--HealthGreen)" if last else "var(--DeepSkyBlue)"}; box-shadow: 0 0 0 5px var(--PureWhite), 0 0 0 7px '
                f'{"var(--HealthGreen)" if last else "var(--DeepSkyBlue)"}; position: relative; z-index: 1;'),
            p(t, f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; text-align: center; margin-top: 8px;'),
            p(s, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6; text-align: center;'),
        ], 'width: 100%; display: flex; flex-direction: column; gap: 8px; padding: 0 8px;'))
    track = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px; position: relative; '
                       '&::before { content: ""; position: absolute; left: 12.5%; width: 75%; top: 32px; height: 2px; background: var(--LightSkyBlue); }',
                tablet='grid-template-columns: repeat(2, minmax(0, 1fr)); row-gap: 32px; &::before { display: none; }',
                mobile_extra='grid-template-columns: minmax(0, 1fr);')
    notes = div([div([p(t, f'color: {NAVY}; font-size: 1rem; font-weight: 600;'), small(s, 'font-size: 14px;')],
                     'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 20px 24px;' + ('' if k == 0 else ' border-left: 1px solid var(--Lightgray);'),
                     tablet='border-left: 0;' + ('' if k == 0 else ' border-top: 1px solid var(--Lightgray);'))
                 for k, (t, s) in enumerate(PP_NOTES)],
                'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 1px solid var(--Lightgray); '
                'border-bottom: 1px solid var(--Lightgray);', tablet='grid-template-columns: minmax(0, 1fr);')
    close = div([p(PP_CLOSE, f'color: var(--DeepSkyBlue); font-size: 1.1rem; font-weight: 600; line-height: 1.6;'),
                 p(PP_SRC, 'color: #8A97A6; font-size: 12.5px;')], 'width: 100%; display: flex; flex-direction: column; gap: 8px;')
    head = div([h(PP_H, 'h2', f'color: {NAVY}; font-size: 2.1rem; font-weight: 600; line-height: 1.25;', tablet='font-size: 1.7rem;'), small(PP_P, 'font-size: 16px;')],
               'width: 100%; display: flex; flex-direction: column; gap: 12px;')
    wrap = div([head, track, notes, close, pp_cta()], 'width: 100%; max-width: 1120px; display: flex; flex-direction: column; gap: 36px;')
    return section([wrap], 'background-color: var(--PureWhite);')


REVIEW_ICON = "<circle cx='11' cy='11' r='7'/><path d='M20 20l-4-4'/><path d='M8 11h6M11 8v6'/>"
CTA_CHIPS = ['Medicaid aging', 'Payer mix', 'Denial patterns']


def pp_cta():
    """Split CTA card: blue panel with the pitch, white panel with what we review and the button."""
    t = TEXTS
    left = div([me.icon_tile(REVIEW_ICON, 'var(--HealthGreen)', 56),
                h(t['ed5af0a'], 'h3', 'color: var(--PureWhite); font-size: 1.6rem; font-weight: 600; line-height: 1.3;', mobile='font-size: 1.3rem;'),
                p(t['03c921a'], 'color: var(--PureWhite); opacity: .9; font-size: 15px; line-height: 1.7;')],
               f'width: 62%; display: flex; flex-direction: column; gap: 14px; padding: 36px 40px; background: linear-gradient(135deg, var(--DeepSkyBlue), {NAVY});',
               tablet='width: 100%;', mobile='padding: 28px 22px;')
    chips = [div([check_dot('var(--HealthGreen)', 22), p(c, f'color: {NAVY}; font-weight: 600; font-size: 15px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 12px; padding: 12px 16px; border-radius: 12px; '
                 'background: var(--AzureMist);') for c in CTA_CHIPS]
    b = me.btn(t['ef30ad8'])
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'tablet', 'align-self: center;')
    right = div([p('We review', f'{LABEL} color: var(--DeepSkyBlue);')] + chips + [b],
                'width: 38%; display: flex; flex-direction: column; justify-content: center; gap: 12px; padding: 32px 36px; background: var(--PureWhite);',
                tablet='width: 100%;', mobile='padding: 26px 22px;')
    return div([left, right], 'width: 100%; display: flex; flex-direction: row; border-radius: 22px; overflow: hidden; '
                              'border: 1px solid var(--LightSkyBlue); box-shadow: 0 18px 40px rgba(19, 49, 79, 0.10); ' + HOVER,
               tablet='flex-direction: column;')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4132)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {VT_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Vermont'))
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

    # DVHA: Texas illustration (handshake) + copy + list
    dvha = TX['0d893b1']
    col = find(dvha, '08d7371')
    col['elements'] = [find(dvha, 'e4752f1'), find(dvha, '62d40b9'), body(f'<strong>{DVHA_LEAD}</strong>'), bullets(DVHA_LIST), body(DVHA_END)]
    add_css(col, 'display: flex; flex-direction: column; gap: 14px;')
    add_css(dvha, 'background-color: var(--BackGround);')

    bcbs = row_with_image([body(BCBS_P)], BCBS_IMG, 'BCBSVT and MVP commercial claims in Vermont', 'var(--LightGreenBackground)', h2text=BCBS_H)


    # workers' comp: Texas copy + illustration, image on the left, no button
    wc = TX['d024879']
    find(wc, '1c2f452')['elements'] = [e for e in find(wc, '1c2f452')['elements'] if e['id'] != '766e9d8']
    add_css(find(wc, '0433e22'), '& strong { font-weight: 700; color: var(--PureBlack); }')
    pic = find(wc, '3a9297e')
    pic['settings']['image']['value']['src']['value']['id']['value'] = WC_IMG
    add_css(wc, 'background-color: var(--BackGround); flex-direction: row-reverse;')
    add_css_bp(wc, 'mobile_extra', 'flex-direction: column;')

    add_css(CA['ce0a3b8'], 'background-color: var(--PureWhite);')

    medicare = row_with_image([body(MC_P), bullets(MC_LIST)], MEDICARE_IMG, 'Original Medicare billing for Vermont seniors', 'var(--AzureMist)', h2text=MC_H)

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    rural = row_with_image([body(RURAL_P)], RURAL_IMG, 'Rural hospital and clinic billing in Vermont', 'var(--AzureMist)', img_left=True, h2text=RURAL_H)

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
                            'settings': {'html': LINK_JS.replace('ma-links', 'vt-links'), '_css_classes': 'vt-links'}})

    page = [CA['d8ac86e'], dvha, tf_section(), bcbs, pp_section(), wc, CA['ce0a3b8'], medicare, ehr, rural, CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Dakota', 'Utah', 'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'vt_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
