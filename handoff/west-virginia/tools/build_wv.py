"""Build the West Virginia state page from the content doc "Medical Billing Services in West Virginia" (copy is the doc's own text).

  hero (copy + audit form)                                                      <- California d8ac86e   photo overlay
  The Numbers Behind Our Medical Billing Services (4 KPIs) + "Find Out Where Your Practice Stands" CTA   PureWhite
  West Virginia Sets How Fast and How Much You Get Paid (3 rule cards) + "Find Out What Your Payers Still Owe You" CTA   AzureMist
  Shared Prior Authorization Law (deadline flow, our follow-up, carry-over + gold card cards)            PureWhite
  New Enrollment Deadlines and 2027 Medicaid Rules (two dated cards)            native                  LightGreenBackground
  Medical Billing Specialists for Practices on Five State Lines (copy + 3 points | state panel)          PureWhite
  Medical Billing and Coding Services (8 cards) + "Price Your Medical Billing in One Call" CTA          AzureMist
  Where West Virginia Claims Lose Money (table)                                 native                  PureWhite
  What In-House Billing Costs (copy + comparison table)                         native                  LightGreenBackground
  Specialty Billing Across West Virginia                                         <- California ce0a3b8  PureWhite
  Northern Panhandle to the Southern Coalfields (19 city chips on the blue band) <- California 245b176  photo overlay (blue)
  Switching Billing Companies Without Disrupting Cash Flow (illustration + 3 steps)                     AzureMist
  testimonials, FAQs (7)                                                         <- California          PureWhite
  Get Paid What West Virginia Law Says You're Owed (bottom CTA band)            <- California df3702f  BackGround
Hero button left out (hero buttons removed site-wide on Oklahoma). The doc has no EHR section.
Writes ../build/wv_data.json; deploy with deploy_wv.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming', 'iowa', 'arkansas', 'connecticut'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, image  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402
import build_ia as ia  # noqa: E402
import build_ct as ct  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'West Virginia'
SLUG = 'medical-billing-west-virginia'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
HERO_IMG = 376853          # shared placeholder until a West Virginia banner is uploaded
THUMB = None
SWITCH_IMG = 412752        # billing-dashboard illustration (uploaded for North Carolina)
M = 'https://medcaremso.com/'

TITLE = 'Medical Billing Services in West Virginia | MedCare MSO'
DESC = ('West Virginia medical billing services that check every payment against state pay rules, track prior authorization deadlines and recover what '
        'payers owe.')
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.IC
endline, grid, card = ia.endline, ct.grid, ct.card
RED = '#C0392B'


def a(href, t):
    return f'<a href="{href}">{t}</a>'


# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in West Virginia That Check Every Payment'
HERO_P = ('MedCare MSO provides medical billing services in West Virginia to help your practice get paid on time and in full. We submit clean claims, track '
          'applicable prior authorization deadlines and compare each payment with the expected amount under your payer contract or fee schedule. If a payment is '
          'late or short, we follow up. If a payer takes money back, we check the applicable deadline and dispute the takeback when warranted.')

NUM_H = 'The Numbers Behind Our Medical Billing Services <span>in West Virginia</span>'
KPIS = [('98.5%', 'First-Pass Clean Claim Rate', me.KPI_ICONS[0]), ('96%', 'Collection Ratio', me.KPI_ICONS[2]), ('35%', 'Reduction in A/R', me.KPI_ICONS[1]),
        ('50+', 'Specialties', me.KPI_ICONS[3])]
CTA_BENCH = ('Find Out Where Your Practice Stands', 'A free billing audit shows your clean claim rate, collections and A/R side by side with ours.',
             'Get My Billing Benchmark')

PAY_H = 'West Virginia Sets How Fast <span>and How Much You Get Paid</span>'
PAY_P = ('Good West Virginia medical billing services don’t stop when a payment posts. Our billing experts verify what the Public Employees Insurance Agency '
         '(PEIA) allowed and follow up on late claims and missing interest. They also check whether insurers can still take back a payment.')
PAY_RULES = [
    ('110% of Medicare', 'A Pay Floor for the State Employee Plan', 'West Virginia law sets ' + a('https://code.wvlegislature.gov/5-16-5/', 'PEIA’s minimum '
     'provider reimbursement at 110% of the Medicare amount') + ', with an exception for Medicare-primary retiree plans. When a PEIA payment posts, we compare '
     'the allowed amount for each code with the applicable PEIA fee schedule. If it falls short, we request reconsideration and attach the schedule.', IC['cash']),
    ('10% per year', 'Interest When Clean Claims Run Late', 'Under West Virginia’s prompt-pay law, covered insurers have 30 days from receipt to pay or deny a '
     'clean electronic claim and 40 days for a paper claim. They must request any missing information within 30 days of receiving the claim. For qualifying '
     'late payments, interest accrues at 10% per year after day 40. We track receipt dates and information requests and follow up when a claim is overdue. We '
     'also check that the insurer paid the interest with the claim or within 30 days after.', IC['clock']),
    ('One year', 'A One-Year Limit on Takebacks', 'Covered health plans can reverse a paid claim only for specific reasons, such as an incorrect payment or an '
     'ineligible patient, and only within one year of the original payment. Fraud and material misrepresentation have no time limit. When a takeback notice '
     'arrives, we check the payment date and the reason. If there’s a basis to challenge it, we request a written explanation within 40 days of receiving the '
     'notice and submit a written dispute within 30 days of receiving the explanation.', IC['shield'])]
CTA_OWE = ('Find Out What Your Payers Still Owe You', 'We compare recent payments with each payer’s schedule and the state’s late-pay rule.',
           'Start My Free Billing Audit')

PA_H = 'Shared Prior Authorization Law <span>Across West Virginia Payers</span>'
PA_P = ('West Virginia sets parallel prior authorization rules for PEIA, Medicaid, Medicaid managed care plans and state-regulated insurers. The rules give '
        'practices common deadlines to track when submitting requests, responding to missing information notices and appealing denials.')
DL_H = 'Deadlines Payers Must Meet'
DL_P = ('Payers have five business days to decide a complete electronic request and two business days for qualifying urgent requests. If information is '
        'missing, the payer has two business days to notify your practice. Your practice then has three business days to respond and the payer has two business '
        'days after receiving the information to decide. If the practice misses its response deadline, the request is treated as denied and must be resubmitted.')
DL_FLOW = [('5 business days', 'to decide a complete electronic request', 'var(--DeepSkyBlue)'),
           ('2 business days', 'for qualifying urgent requests', 'var(--DeepSkyBlue)'),
           ('2 business days', 'to notify your practice if information is missing', 'var(--Mustard)'),
           ('3 business days', 'for your practice to respond', RED),
           ('2 business days', 'to decide after receiving the information', 'var(--HealthGreen)')]
DL_OURS = ('MedCare MSO submits requests with the required documentation, responds to missing-information notices and follows up on overdue decisions. After '
           'a denial, we track the five-business-day peer-to-peer window from the consultation request and the plan\'s 10-business-day deadline to decide an '
           'appeal.')
CARRY = ('Approvals That Follow the Patient', 'A qualifying approval can carry over for three months when a patient switches to another covered plan and receives '
         'care in West Virginia. Before submitting a new request, we check whether the existing approval still covers the service.', IC['send'], '3 months')
GOLD = ('Earning a Gold Card Exemption', 'Practitioners who average 30 procedures per year and reach a 90% final approval rate during a six-month period can '
        'qualify for a prior authorization exemption of at least six months, subject to payer and service rules. We track approval rates by procedure and payer '
        'so your practice knows when to ask about an exemption.', IC['badge'], '30 · 90%')

EN_H = 'New Enrollment Deadlines <span>and 2027 Medicaid Rules</span>'
EN_P = ('Two changes affect West Virginia practices. Provider enrollment and credentialing deadlines took effect in 2026, and new eligibility requirements for '
        'some Medicaid expansion adults begin in 2027.')
EN_CARDS = [('Since July 1, 2026', 'Since July 1, 2026, West Virginia has five business days to decide a complete Medicaid provider enrollment application and '
             'two business days to flag missing materials. Medicaid managed care plans have 60 calendar days to credential providers after receiving a complete '
             'application. A plan can request one extension of up to 30 days with written justification and notice to the applicant. We submit applications '
             'electronically, use the standard form for plan credentialing and follow up against each deadline.', IC['id'], 'var(--DeepSkyBlue)'),
            ('From January 1, 2027', 'From January 1, 2027, affected adults ages 19 to 64 must meet ' + a('https://bms.wv.gov/new-medicaid-rules-are-coming',
             'community engagement requirements') + ' unless they qualify for an exemption. Completing 80 hours of work or other approved activities in a '
             'qualifying month is one way to meet the requirement. West Virginia identifies March 2027 as the first affected renewal month for current members. '
             'We recheck Medicaid eligibility before each visit and alert your front desk if we find a coverage gap.', IC['users'], 'var(--HealthGreen)')]

SL_H = 'Medical Billing Specialists for Practices <span>on Five State Lines</span>'
SL_P = ('Our medical billing specialists in West Virginia help practices that see patients from Ohio, Pennsylvania, Maryland, Virginia and Kentucky. A '
        'Huntington practice may bill Ohio or Kentucky Medicaid, while practices in Wheeling and Weirton may bill Ohio or Pennsylvania Medicaid. In Martinsburg, '
        'the mix can include Maryland and Virginia. We check the provider enrollment, claim submission and follow-up requirements for each state’s Medicaid '
        'program.')
SL_PTS = [('One team for in-state and out-of-state claims.', 'The same billing team handles your West Virginia and neighboring-state claims, from submission '
           'through payment follow-up.'),
          ('Certified coders who check payer edits.', 'Our AAPC- and AHIMA-certified coders review claims against the receiving payer’s coding rules before '
           'submission.'),
          ('A dedicated billing manager.', 'You have one point of contact and a real-time dashboard showing claim status, denials, payments and unresolved '
           'underpayments by payer.')]
BORDERS = [('Huntington', ['Ohio', 'Kentucky']), ('Wheeling and Weirton', ['Ohio', 'Pennsylvania']), ('Martinsburg', ['Maryland', 'Virginia'])]

SV_H = 'Medical Billing and Coding Services <span>in West Virginia</span>'
SV_P = ('MedCare MSO provides ' + a(M + 'services/revenue-cycle-management/', 'healthcare revenue cycle management') + ' for West Virginia practices from '
        'eligibility verification through the final patient balance. Our team handles PEIA, fee-for-service Medicaid and its managed care plans, Medicare, '
        'commercial insurance and workers’ compensation claims.')
SERVICES = [
    ('Eligibility and Benefits Verification', 'Before each visit, we verify active coverage, the patient’s exact plan and their expected share of the cost. West '
     'Virginia’s Mountain Health Trust plans include Aetna Better Health of West Virginia, The Health Plan, Wellpoint West Virginia and Highmark Health Options. '
     'We also check for Mountain Health Promise coverage for children in foster care and distinguish Highmark’s Medicaid, commercial and Medicare Advantage '
     'products before routing claims.', IC['shield']),
    ('Prior Authorization', 'Requests go to the administrator responsible for the service, such as Acentra Health for applicable fee-for-service Medicaid '
     'services, the member’s managed care plan or UMR for PEIA’s PPB plans. We track each request against its applicable deadline and include the '
     'authorization number on the claim when required.', IC['doc']),
    ('Medical Coding', 'Accurate medical billing and coding in West Virginia starts with documentation. Our AAPC- and AHIMA-certified coders assign CPT, HCPCS and '
     'ICD-10-CM codes, apply modifiers and check NCCI and payer-specific edits. If the documentation leaves a coding question open, we ask your provider to '
     'clarify it before submission.', IC['code']),
    ('Claim Submission', 'We scrub and submit claims electronically. Fee-for-service Medicaid claims go to Gainwell Technologies. Original Medicare Part A and B '
     'claims go to Palmetto GBA, and Medicare DME claims go to CGS. Our team corrects and resubmits clearinghouse rejections before the filing deadline.',
     IC['send']),
    ('Payment Posting and Underpayment Recovery', 'As ERAs arrive, we post payments, adjustments and denials. Each allowed amount is checked against the '
     'applicable contract or fee schedule, including PEIA’s published rates. The team follows up on short payments, checks late claims for interest and reviews '
     'takebacks against the applicable deadline.', IC['cash']),
    ('A/R Follow-Up and Appeals', 'We prioritize open claims by age and payer deadline, so a newer claim close to its filing or appeal limit gets attention in '
     'time. When an appeal is warranted, it typically goes out within 48 hours of the denial. We log denial reasons to spot recurring issues and correct them '
     'before they affect more claims.', IC['clock']),
    ('Credentialing and Provider Enrollment', 'Our experts handle West Virginia Medicaid enrollment, managed care credentialing, Medicare enrollment through '
     'PECOS and applications for PEIA and commercial plans. We track requirements by product line and help with neighboring-state Medicaid enrollment when your '
     'practice needs it.', IC['id']),
    ('Patient Billing', 'We send patient statements, set up payment plans and answer billing questions. Before sending a statement for a service protected by the '
     'No Surprises Act, we check the balance against the applicable patient cost-sharing limit.', IC['users']),
]
CTA_PRICE = ('Price Your Medical Billing in One Call', 'Tell us your specialty and monthly claim volume, and we’ll quote your rate.', 'Get My Pricing')

LOSS_H = 'Where West Virginia Claims <span>Lose Money</span>'
LOSS_P = ('West Virginia\'s payer mix makes some denials and underpayments more likely than others. Our ' + a(M + 'services/denial-management-services/',
          'denial management services') + ' are built to stop each one, with a specific check for each.')
LOSS_HEAD = ('Problem', 'Where it happens', 'Code you\'ll see', 'How we stop it')
LOSSES = [
    ('Authorization missing or expired', 'All payers', 'CARC 197', 'Approval confirmed at scheduling, carried-over approvals checked, approval number on the claim'),
    ('Units billed beyond the approval', 'Medicaid plans, PEIA, commercial', 'CARC 198', 'Coder compares the approval with the claim before release'),
    ('Coverage ended or changed', 'All payers; Medicaid expansion adults from 2027', 'CARC 27', 'Eligibility re-verified before every visit'),
    ('Claim sent to the wrong Highmark product', 'Highmark commercial, Medicaid and Medicare Advantage', 'CARC 109', 'Card matched to the product before billing'),
    ('Provider not enrolled with the plan', 'Medicaid plans, neighbor-state Medicaid', 'CARC B7', 'Enrollment tracked by plan; 60-day credentialing clock enforced'),
    ('Filing limit missed', 'Medicaid, Medicare', 'CARC 29', 'Open claims prioritized by filing deadline'),
    ('Paid below the published schedule', 'PEIA', 'No denial code; short payment', 'Allowed amount compared with PEIA\'s fee schedule at posting'),
    ('Clean claim paid late without interest', 'State-regulated insurers', 'No code; interest missing',
     'Payment date checked; interest requested on clean claims unpaid after day 40'),
    ('Payment taken back after a year', 'State-regulated insurers', 'Recoupment notice',
     'Payment date and reason checked; explanation requested within 40 days, dispute filed within 30 days of the explanation'),
]

IH_H = 'What In-House Billing Costs <span>a West Virginia Practice</span>'
IH_P1 = ('An in-house biller costs more than a salary. AAPC reports a median yearly income of $58,069 for West Virginia medical coders, billers, auditors and '
         'other healthcare business professionals. Payroll taxes, benefits, coding software, clearinghouse fees, continuing education and the cost of covering '
         'leave or turnover all come on top of that.')
IH_P2 = ('Many medical billing companies in West Virginia price as a percentage of collections instead, so the cost rises and falls with your revenue. Here\'s '
         'how in-house billing compares with ' + a(M + 'medical-billing-services/', 'outsourced medical billing services') + ' from MedCare MSO.')
IH_HEAD = ('In-house billing', 'MedCare MSO')
IH = [('Staff', 'Salary, payroll taxes and benefits for each biller and coder', 'Included'),
      ('Leave and turnover', 'Claims can stall while you recruit and train', 'A team with a dedicated billing manager keeps claims moving'),
      ('Certification and training', 'Paid by your practice', 'AAPC- and AHIMA-certified coders'),
      ('Software', 'Separate billing software and clearinghouse subscriptions', 'Works in your EHR; HealUs EHR and Maximus PMS available'),
      ('Payment checks against state rules', 'Depends on staff time', 'Built into payment posting'),
      ('Cost when collections drop', 'Stays fixed', 'Drops with collections'),
      ('Setup', 'Hiring, onboarding and software setup', 'No setup fees')]

SP_H = 'Specialty Billing Across West Virginia'
CT_H = 'Serving Practices From the Northern Panhandle to the Southern Coalfields'
CT_P = ('We provide the medical billing services West Virginia practices need in every region of the state, including the neighboring-state payers each region '
        'sees.')
CITIES = ['Wheeling', 'Weirton', 'Morgantown', 'Fairmont', 'Clarksburg', 'Martinsburg', 'Charles Town', 'Shepherdstown', 'Elkins', 'Petersburg', 'Keyser',
          'Parkersburg', 'Charleston', 'Huntington', 'Lewisburg', 'White Sulphur Springs', 'Beckley', 'Bluefield', 'Princeton']

SW_H = 'Switching Billing Companies <span>Without Disrupting Cash Flow</span>'
SW_P = ('Switching to a new medical billing company in West Virginia shouldn’t interrupt claim submission or payment follow-up. Your practice can go live with '
        'MedCare MSO in as little as 14 days, with no setup fees.')
SW_STEPS = [('Connect Your Systems:', 'We connect to your EHR and clearinghouse, verify payer enrollments and resolve gaps before submitting claims.'),
            ('Take Over Open Claims:', 'During the handoff, we review your outstanding A/R and prioritize claims closest to a filing or appeal deadline.'),
            ('Track Payments and Progress:', 'Your dedicated billing manager reviews claim status, denials, payments and recovered underpayments with you. Your '
             'dashboard shows the same activity in real time.')]

FAQ = [
    ('How much do your medical billing services in West Virginia cost?', 'MedCare MSO charges 3% to 7% of net collections, depending on your specialty and claim '
     'volume. There are no setup or hidden fees, and month-to-month contracts are available.'),
    ('How is MedCare MSO different from a local medical billing company in West Virginia?', 'One team handles West Virginia and neighboring-state payers. AAPC- '
     'and AHIMA-certified coders review your claims, and your dedicated billing manager gives you a single point of contact. You can track claims and payments in '
     'real time, get a billing expert’s response within 12 hours and have each remittance checked against applicable payment rules.'),
    ('Can you work on our old unpaid claims when we switch?', 'Yes. We start with claims closest to a filing, correction or appeal deadline. West Virginia '
     'fee-for-service Medicaid allows 12 months from the date of service for initial filing and up to 24 months from that same date to correct eligible claims '
     'filed on time. Original Medicare allows one year, and Medicaid managed care plans and commercial payers set their own deadlines.'),
    ('Will we have to change our EHR?', 'No. We work in your current EHR. If you’re planning to switch a system, HealUs EHR and Maximus PMS are available.'),
    ('How do you protect patient data?', 'We follow HIPAA-compliant processes when handling patient information. Our security credentials include HITRUST, AICPA '
     'SOC 2 and PCI DSS.'),
    ('Do telehealth visits pay the same as in-person visits in West Virginia?', 'For covered insurers, West Virginia’s ' + a('https://code.wvlegislature.gov/33-57-1/',
     'telehealth coverage law') + ' requires the same rate for telehealth services provided to established patients and for consultations with patients in '
     'acute-care facilities. Virtual encounters outside those categories can be paid at a negotiated rate. The law’s definition of telehealth includes '
     'audio-only calls.'),
    ('What do workers’ compensation carriers pay in West Virginia?', 'The West Virginia Insurance Commissioner sets maximum amounts for covered workers’ '
     'compensation services under the state fee schedule. We check the schedule and any applicable carrier agreement before billing.'),
]
END = ('Get Paid What West Virginia Law Says You’re Owed', 'Book an audit and see where payers paid late, paid below their schedule or took money back after '
       'the legal window closed.', 'Book My Free Billing Audit')


# ================================================================ sections
def num_section():
    cards = [card([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                   p(n, 'color: var(--DeepSkyBlue); font-size: 2.4rem; font-weight: 600; line-height: 1;', mobile='font-size: 2rem;'),
                   p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')], 'gap: 14px; border: 1px solid var(--LightSkyBlue);')
             for n, l, icon in KPIS]
    return section([head(NUM_H), grid(cards, 4), cta_strip(*CTA_BENCH)], 'background-color: var(--PureWhite);')


def pay_section():
    cards = []
    for n, t, b, icon in PAY_RULES:
        cards.append(div([div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                               div([p(n, 'color: var(--DeepSkyBlue); font-size: 1.45rem; font-weight: 700; line-height: 1.15;'),
                                    h(t, 'h3', f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.35;')],
                                   'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 4px;')],
                              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 22px 24px; background: var(--AzureMist);'),
                          small(b, 'font-size: 14.5px; padding: 20px 24px 24px;')],
                         'width: 100%; display: flex; flex-direction: column; border-radius: 20px; overflow: hidden; background: var(--PureWhite); '
                         'border: 1px solid var(--LightSkyBlue); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.06); ' + HOVER))
    return section([head(PAY_H, PAY_P, wide=True), grid(cards, 3, tablet=1, css='align-items: start;'), cta_strip(*CTA_OWE)],
                   'background-color: var(--AzureMist);')


def pa_section():
    steps = [div([p(n, f'color: {c}; font-size: 1.2rem; font-weight: 700; line-height: 1.2;'), p(t, 'color: var(--DarkGray); font-size: 13.5px; line-height: 1.45;')],
                 f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 18px; border-radius: 14px; background: var(--PureWhite); '
                 f'border-top: 4px solid {c}; box-shadow: 0 8px 20px rgba(15, 45, 78, 0.06); ' + HOVER) for n, t, c in DL_FLOW]
    flow = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    dl = div([sub_h(DL_H), body(DL_P), flow, endline(DL_OURS)],
             'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px; border-radius: 22px; background: var(--BackGround);',
             mobile='padding: 20px 14px;')
    side = []
    for k, (t, b, icon, fig) in enumerate((CARRY, GOLD)):
        bgc, accent = (('var(--AzureMist)', 'var(--DeepSkyBlue)'), ('var(--LightGreenBackground)', 'var(--HealthGreen)'))[k]
        side.append(div([div([me.icon_tile(icon, accent, 48), p(fig, f'width: auto; color: {accent}; font-size: 1.35rem; font-weight: 700;')],
                             'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 12px;'),
                         sub_h(t), small(b, 'font-size: 15px;')],
                        f'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px; border-radius: 20px; background: {bgc}; '
                        f'border-top: 4px solid {accent}; ' + HOVER))
    return section([head(PA_H, PA_P, wide=True), dl, grid(side, 2, tablet=1)], 'background-color: var(--PureWhite);')


def enroll_section():
    cards = [div([div([me.icon_tile(icon, c, 48), p(d, f'width: auto; color: var(--PureWhite); background: {c}; font-size: 14px; font-weight: 600; '
                                                       'padding: 6px 14px; border-radius: 999px;')],
                      'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'), small(b, 'font-size: 15px; ' + LINKS)],
                 'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 30px; border-radius: 20px; background: var(--PureWhite); '
                 f'border-left: 5px solid {c}; box-shadow: 0 12px 30px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 22px 18px;')
             for d, b, icon, c in EN_CARDS]
    return section([head(EN_H, EN_P, wide=True), grid(cards, 2, tablet=1)], 'background-color: var(--LightGreenBackground);')


def lines_section():
    pts = [div([check_dot('var(--HealthGreen)', 26), p(f'<strong>{lead}</strong> {t}', f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; '
                                                                               f'line-height: 1.65; & strong {{ color: {NAVY}; font-weight: 600; }}')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 12px;') for lead, t in SL_PTS]
    text = div([wy.h2(SL_H, 'text-align: start;', tablet='text-align: center;'), body(SL_P)] + pts,
               'width: 54%; display: flex; flex-direction: column; gap: 16px;', tablet='width: 100%;')
    rows = [div([div([me.icon_tile(IC['pin'], 'var(--DeepSkyBlue)', 38), p(city, f'color: {NAVY}; font-size: 15.5px; font-weight: 600;')],
                     'display: flex; flex-direction: row; align-items: center; gap: 12px;'),
                 div([p(s_, 'width: auto; color: var(--PureWhite); background: var(--HealthGreen); font-size: 13px; font-weight: 600; padding: 5px 12px; '
                            'border-radius: 999px;') for s_ in states] + [p('Medicaid', 'width: auto; color: var(--DarkGray); font-size: 13px; font-weight: 500;')],
                     'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 6px; padding-left: 50px;', mobile_extra='padding-left: 0;')],
                'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 18px 20px; border-radius: 16px; background: var(--PureWhite); ' + HOVER)
            for city, states in BORDERS]
    panel = div([p('Ohio · Pennsylvania · Maryland · Virginia · Kentucky', f'{LABEL} color: var(--PureWhite); font-size: 12px; text-align: center;')] + rows,
                f'width: 40%; display: flex; flex-direction: column; gap: 12px; padding: 24px; border-radius: 22px; '
                f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2);',
                tablet='width: 100%;', mobile='padding: 16px;')
    r = div([text, panel], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
            tablet='flex-direction: column; gap: 28px;')
    return section([r], 'background-color: var(--PureWhite);')


def services_section():
    cards = [card([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48), nh.h3(t), small(b, 'font-size: 14.5px;')]) for t, b, icon in SERVICES]
    g = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
            tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(SV_H, SV_P, wide=True), g, cta_strip(*CTA_PRICE)], 'background-color: var(--AzureMist);')


def loss_section():
    def cells(r):
        return [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                p(r[1], 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.55;'),
                p(r[2], f'width: auto; align-self: flex-start; color: {RED}; background: #FDF1EF; font-size: 13.5px; font-weight: 700; padding: 5px 12px; '
                        'border-radius: 8px; line-height: 1.4;'),
                div([check_dot('var(--HealthGreen)', 20), p(r[3], f'flex: 1 1 0; color: {NAVY}; font-size: 14.5px; font-weight: 500; line-height: 1.55;')],
                    'display: flex; flex-direction: row; align-items: flex-start; gap: 10px;')]
    return section([head(LOSS_H, LOSS_P, wide=True), table(LOSS_HEAD, LOSSES, '1.2fr 1.1fr 0.8fr 1.7fr', cells_fn=cells)], 'background-color: var(--PureWhite);')


def inhouse_section():
    cols = 'display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.3fr) minmax(0, 1.3fr); column-gap: 14px;'
    cell = 'padding: 18px 22px; display: flex; align-items: center; gap: 10px;'
    hdr = div([p('', ''), p(IH_HEAD[0], f'{cell} color: {NAVY}; font-weight: 600; background: var(--BackGround); border-radius: 14px 14px 0 0;'),
               p(IH_HEAD[1], f'{cell} color: var(--PureWhite); font-weight: 600; background: var(--DeepSkyBlue); border-radius: 14px 14px 0 0;')],
              cols, mobile_extra='display: none;')
    rows = []
    for k, (lbl, inh, mso) in enumerate(IH):
        last = k == len(IH) - 1
        rows.append(div([
            p(lbl, f'{cell} color: {NAVY}; font-weight: 600; border-top: 1px solid var(--Lightgray);', mobile_extra='padding: 14px 16px 4px; border-top: 0;'),
            p(inh, f'{cell} color: var(--DarkGray); font-size: 14.5px; line-height: 1.55; background: var(--BackGround);' + (' border-radius: 0 0 14px 14px;' if last else ''),
              mobile_extra='padding: 8px 16px; border-radius: 10px; &::before { content: "In-house: "; font-weight: 600; white-space: pre; }'),
            div([check_dot('rgba(255, 255, 255, 0.22)'), p(mso, 'color: var(--PureWhite); font-size: 14.5px; font-weight: 600; line-height: 1.55;')],
                f'{cell} background: var(--DeepSkyBlue);' + (' border-radius: 0 0 14px 14px;' if last else ''), mobile_extra='padding: 10px 16px; border-radius: 10px;'),
        ], cols, mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 6px; padding-bottom: 12px; border-bottom: 1px solid var(--Lightgray);'))
    tbl = div([hdr] + rows, 'width: 100%; display: flex; flex-direction: column; padding: 26px; border-radius: 22px; background: var(--PureWhite); '
                            'box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);', mobile='padding: 16px;')
    fig = div([p('$58,069', 'color: var(--PureWhite); font-size: 2.2rem; font-weight: 700; line-height: 1;'),
               p('median yearly income, West Virginia medical coders, billers, auditors and other healthcare business professionals (AAPC)',
                 'color: rgba(255, 255, 255, 0.88); font-size: 14px; line-height: 1.5;')],
              f'width: 34%; display: flex; flex-direction: column; gap: 10px; padding: 28px; border-radius: 20px; '
              f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%);', tablet='width: 100%;')
    text = div([wy.h2(IH_H, 'text-align: start;', tablet='text-align: center;'), body(IH_P1), body(IH_P2)],
               'width: 62%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    top = div([text, fig], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 40px;',
              tablet='flex-direction: column; gap: 24px;')
    return section([top, tbl], 'background-color: var(--LightGreenBackground);')


def spec_section(sec):
    hd = [e for e in sec['elements'] if e.get('widgetType') == 'e-heading'][0]
    set_text(hd, SP_H)
    add_css(sec, 'background-color: var(--PureWhite);')
    return sec


def cities_section(sec):
    set_text(find(sec, '226f454'), CT_H)
    set_text(find(sec, '52b0c66'), CT_P)
    for bp in ALL_BP:
        add_css_bp(find(sec, '52b0c66'), bp, 'color: var(--PureWhite) !important;')
    g = find(sec, '1293631')
    tpl = g['elements'][0]
    chips = []
    for c in CITIES:
        ch = copy.deepcopy(tpl)
        ch['elements'] = [me.icon_tile(IC['pin'], 'var(--DeepSkyBlue)', 30), p(c, f'width: auto; color: {NAVY}; font-size: 15px; font-weight: 600; white-space: nowrap;')]
        add_css(ch, 'flex: 0 0 auto; width: auto; display: flex; flex-direction: row; align-items: center; gap: 10px; padding: 10px 18px 10px 10px; '
                    'border-radius: 999px; ' + HOVER)
        chips.append(ch)
    g['elements'] = chips
    add_css(g, 'display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; width: 100%;')
    return sec


def switch_section():
    steps = [div([p(str(k + 1), 'flex: 0 0 42px; width: 42px; height: 42px; border-radius: 50%; background: var(--HealthGreen); color: var(--PureWhite); '
                                 'font-size: 16px; font-weight: 600; display: flex; align-items: center; justify-content: center; line-height: 1;'),
                  p(f'<strong>{lead}</strong> {t}', f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.7; '
                                                    f'& strong {{ color: {NAVY}; font-weight: 600; }}')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                 'background: var(--PureWhite); ' + HOVER) for k, (lead, t) in enumerate(SW_STEPS)]
    text = div([wy.h2(SW_H, 'text-align: start;', tablet='text-align: center;'), body(SW_P)] + steps,
               'width: 54%; display: flex; flex-direction: column; gap: 14px;', tablet='width: 100%;')
    pic = div([image(SWITCH_IMG, 'Switching medical billing companies in West Virginia', ())],
              'width: 42%; display: flex; justify-content: center; & img { width: 100% !important; height: auto !important; }', tablet='width: 70%;',
              mobile='width: 100%;')
    r = div([pic, text], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
            tablet='flex-direction: column-reverse; gap: 28px;')
    return section([r], 'background-color: var(--AzureMist);')


def end_section(sec):
    t, s_, label = END
    set_text(find(sec, '4391013'), t)
    set_text(find(sec, '4335f5a'), s_)
    set_text(find(sec, '8a33c98'), label)
    find(sec, '8a33c98')['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': DEMO}, 'isTargetBlank': None}}
    return sec


# ================================================================ build
def build(ca, tx):
    random.seed(4154)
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
                            'settings': {'html': LINK_JS.replace('ma-links', 'wv-links'), '_css_classes': 'wv-links'}})

    page = [hero, num_section(), pay_section(), pa_section(), enroll_section(), lines_section(), services_section(), loss_section(), inhouse_section(),
            spec_section(CA['ce0a3b8']), cities_section(CA['245b176']), switch_section(), CA['5f5a6aed'], faq, end_section(CA['df3702f'])]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Alabama', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'Utah', 'Iowa', 'Arkansas', 'Connecticut',
             'Nebraska', 'North Carolina', ' IPA', 'CMIA', 'Los Angeles', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'wv_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
