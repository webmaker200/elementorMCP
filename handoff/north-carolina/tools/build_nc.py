"""Rebuild the North Carolina state page (post 399918) on the current state-page layout.
Copy and links come from the live page https://medcaremso.com/states/medical-billing-north-carolina/ (it is the source of truth;
the demo's old V3 copy had drifted: Why-Choose-Us paragraph, specialty-experts paragraph, one FAQ answer and the bottom CTA).
Existing media on the page are reused.

  hero: California d8ac86e layout, NC copy (H1 + 5 checks) and NC form card copy, form button "Submit Now"   photo overlay
  What Makes Us the Top ... (6 KPI cards + "Ready to Grow Revenue" CTA strip)          PureWhite
  Why North Carolina Providers Must Outsource Their Billing? (copy + key problems | illustration)   AzureMist
  How MedCare MSO Actually Helps North Carolina Providers? (illustration | copy + 4 checks)        PureWhite
  Our Specialties (California ce0a3b8, same 10 specialties and links as live)          BackGround
  Why North Carolina Providers Choose Us? (copy + 4 feature cards)                     LightGreenBackground
  EHR-Compatible Billing Solutions for North Carolina Providers (Texas 57e694b)        DeepSkyBlue
  We Cover Every Specialty with 1200+ Certified Experts (copy | photo)                 AzureMist
  testimonials, FAQs (5)                                                               PureWhite
  bottom CTA band (California df3702f): "Stop Losing North Carolina Revenue ..." + Schedule a Free Demo   BackGround
Writes ../build/nc_data.json; deploy with deploy_nc.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming', 'iowa'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, bullets, image  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402

CA_ID, TX_ID = 386954, 386960
POST = 399918
SLUG = 'medical-billing-north-carolina'
M = 'https://medcaremso.com/'
DEMO = f'{M}request-demo/?utm_source={SLUG}'
OUTSOURCE_IMG, HELPS_IMG, EXPERTS_IMG = 399943, 399944, 412388        # images already on the page
FEATURE_ICONS = [399945, 399946, 399947, 399948]
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, head, IC = wy.body, wy.sub_h, wy.head, wy.IC
RED = '#C0392B'
CHECK = wy.stroke_icon("<path d='M4 12.5l5 5L20 6.5'/>", '#7EB13E')     # plain green check for the hero list


def a(href, t):
    return f'<a href="{href}">{t}</a>'


# ================================================================ copy (live page, verbatim)
HERO_H = 'Medical Billing Services North Carolina'
HERO_LIST = ['NC Medicaid, Medicare, and commercial payer billing expertise', 'NC-compliant CPT, ICD-10, HCPCS coding with audit-ready accuracy',
             'Clean-claim submission aligned with North Carolina payer rules', 'Proactive denial management and A/R follow-ups for NC practices',
             'Seamless EHR/PM integration with NC-focused reporting and analytics']
FORM_H = 'Ready To Maximize Your Reimbursements?'
FORM_P1 = 'A member of our team will get back to you within 15 minutes.'
FORM_P2 = 'For immediate service, give us a call at <a target="_self" href="tel:8006406409">(800)-640-6409</a>'
FORM_BTN = 'Submit Now'

TOP_H = 'What Makes Us the Top Medical Billing Company <span>in North Carolina?</span>'
KPIS = [('7-14', 'Days Turnaround Time', IC['clock']), ('35%', 'Reduction in A/R', me.KPI_ICONS[1]), ('Up to 35%', 'Revenue Increase', IC['cash']),
        ('96%', 'Collection Ratios', me.KPI_ICONS[2]), ('98.5%', 'First Pass Clean Claims Rate', me.KPI_ICONS[0]), ('50+', 'Billing Specialties', me.KPI_ICONS[3])]
GROW_H = 'Ready to Grow Revenue with Smarter Billing Strategies?'
GROW_P = 'By outsourcing your billing services to us, you can expect revenue growth of up to 35%'
GROW_BTN = 'Request a Demo'

OUT_H = 'Why North Carolina Providers Must Outsource <span>Their Billing?</span>'
OUT_P1 = ('The accounts receivable cycle for medical billing services in North Carolina averages 15–25% longer than national benchmarks. The constant changes in '
          'payer policies, along with complex coding requirements, increase the risk of errors and denials, draining both time and revenue. Practices often '
          'spend excessive resources trying to navigate these complexities, leaving little room for growth.')
OUT_P2 = ('Additionally, long accounts receivable (AR) days and limited in-house staffing contribute to delayed payments and strained cash flow. Providers need '
          'to focus on patient care, not administrative burdens. Failing to address these issues can have a direct negative impact on profitability and '
          'sustainability.')
PROB_H = 'Key Problems:'
PROBLEMS = ['Constantly changing payer rules and coding requirements', 'Denial rates which are higher than average 11.8% nationally',
            'AR days often extend beyond industry averages', 'In-house staffing challenges result in burnout and distraction']

HELP_H = 'How MedCare MSO Actually Helps <span>North Carolina Providers?</span>'
HELP_P1 = ('MedCare MSO incorporates automated eligibility verification, payer‑specific coding rules, and real‑time error‑checking to dramatically reduce '
           'denials and rework before claims are even submitted.')
HELP_P2 = ('Our teams also manage timely follow‑ups and appeals, correct claim rejections with root‑cause analysis, and keep your practice compliant with state '
           'and federal regulations, reducing resource drain while improving cash flow and audit resilience.')
SOL_H = 'How Our Medical Billing Services North Carolina Resolve Challenges:'
SOLUTIONS = ['Automated eligibility and benefits checks to prevent denials before submission.',
             'Payer‑specific coding and documentation optimization to minimize inaccuracies.',
             'Dedicated denial management and appeal workflows to speed up reimbursements.',
             'Compliance oversight with ongoing updates to payer, CMS, and Medicaid rules.']

WHY_H = 'Why North Carolina Providers <span>Choose Us?</span>'
WHY_P = ('MedCare MSO is the trusted partner for North Carolina healthcare providers looking to streamline their revenue cycle. As part of our '
         + a(M + 'services/revenue-cycle-management/', 'healthcare revenue cycle management services') + ', we offer end-to-end North Carolina medical '
         'billing services that combine expert knowledge of local payer rules with advanced technology to maximize collections, reduce denials, and ensure '
         'compliance.')
FEATURES = [('Comprehensive RCM Support', 'One partner for claims, denials, AR management, and credentialing, making your revenue cycle seamless.'),
            ('AI‑Enhanced Billing', 'Real-time connections with major payers to ensure accurate and up-to-date claim processing.'),
            ('AI-Powered Coding', 'CPT, ICD-10-CM, HCPCS coding for specialties; modifier application &amp; NC procedure code audits'),
            ('Denial Management &amp; Appeals (NC A/R Focus)', 'Denial review, root-cause analysis, appeals prep, and trend tracking per NC payer policies.')]

EHR_H = 'EHR-Compatible Billing Solutions for North Carolina Providers'

EXP_H = 'We Cover Every Specialty with 1200+ Certified Experts <span>Ready to Support Your Practice</span>'
EXP_P = ('As your medical billing company in North Carolina, ' + a(M, 'MedCare MSO') + ' specializes in billing for 50+ healthcare specialties, with a dedicated '
         'team of 1200+ certified experts ensuring your practice gets the attention it deserves. From accurate coding to denial management and compliance, we '
         'handle the complexities of your specialty so you can focus on providing top-notch patient care.')

FAQ = [
    ('What specific services does MedCare MSO offer to healthcare providers?', 'MedCare MSO delivers a full suite of revenue cycle services, including medical '
     'billing, coding, RCM, aging AR recovery, laboratory billing, hospital billing, imaging center billing, physician billing, and practice management support '
     'to streamline your financial operations and improve cash flow.'),
    ('Does MedCare MSO offer customized revenue cycle management (RCM) solutions?', 'Yes. Our RCM services are customized to your practice’s unique workflows '
     'and goals. We start with a detailed assessment, identify inefficiencies, and implement scalable RCM solutions that maximize reimbursements and reduce '
     'administrative burden.'),
    ('Can MedCare MSO support practices of all sizes, including small practices and large hospitals?', 'Yes. We provide reliable, scalable medical billing '
     'services in North Carolina for small practices, group practices, large specialty clinics and hospitals.'),
    ('Are your billing and RCM services fully HIPAA compliant?', 'Yes. MedCare MSO’s billing, coding, claims submission, revenue cycle management (RCM), and '
     'reporting workflows are designed to meet HIPAA privacy and security requirements. This ensures all PHI is handled securely, from patient registration '
     'through claim adjudication and payment posting. We also maintain documented policies and procedures to support compliance across all service areas.'),
    ('How transparent is your pricing?', 'We use competitive, transparent pricing tailored to your practice size and needs, with no hidden fees. Our fee '
     'structure aligns our success with yours by focusing on net collections and performance improvements.'),
]
END_H = 'Stop Losing North Carolina Revenue to Billing Mistakes with Expert NC Medicaid Billing'
END_BTN, END_URL = 'Schedule a Free Demo', M + 'contact/'

# ================================================================ new sections (doc "Medical Billing Services in North Carolina - Changes")
SWITCH_IMG = 412752                     # nc-switching-billing-partner.webp (illustration from the live Maryland page)
NUM_ICONS = [404840, 404841, 404842, 404843, 404844, 408016]   # icon-number01..06 (same set as the California laws section)
NUM_URL = 'https://medcaredemo.online/medcare/wp-content/uploads/2026/{}/icon-number0{}.svg'
META_TITLE = 'Medical Billing Services North Carolina | MedCare MSO'
META_DESC = ('Looking for a medical billing company in North Carolina? MedCare MSO offers medical billing services with a 98.5% clean claim rate and '
             'faster payments.')

PAY_H = 'How Our Medical Billing Services in North Carolina Handle Every Payer'
PAY_P = ('In the same week, your practice might bill a Medicaid Standard Plan, submit fee-for-service claims through NCTracks and follow up on payments from '
         'Medicare, the State Health Plan and commercial insurers. MedCare MSO verifies coverage, checks authorization requirements and sends each claim to the '
         'payer responsible for the date of service.')
PAYERS = [
    ('NC Medicaid Standard Plans', 'North Carolina has four Standard Plans following the April 1, 2026 merger of WellCare of North Carolina and Carolina Complete '
     'Health. They are AmeriHealth Caritas North Carolina, Carolina Complete Health, Healthy Blue and UnitedHealthcare Community Plan. Before each visit, we '
     'confirm the member’s plan, check its prior authorization requirements and route the claim to that plan.'),
    ('Specialty Plans for Behavioral Health and Developmental Disabilities', 'Tailored Plans serve eligible members with serious mental illness, severe '
     'substance use disorders, intellectual or developmental disabilities or traumatic brain injury. Alliance Health, Trillium Health Resources and Vaya '
     'Partners serve different counties. Vaya Partners formed when Vaya Health and Partners Health Management merged on October 1, 2026. We verify the '
     'member’s plan and your practice’s network status before the visit.'),
    ('NC Medicaid Direct', 'For services billed through NC Medicaid Direct, our team uses NCTracks to submit, track and correct fee-for-service claims. We also '
     'use NCTracks for applicable physical health prior approval requests.'),
    ('North Carolina State Health Plan', 'Aetna has administered the State Health Plan’s commercial coverage since January 1, 2025. Blue Cross NC is scheduled '
     'to take over on January 1, 2028. We route claims based on the date of service and track network and authorization changes through the transition.'),
    ('Commercial Insurance', 'For Blue Cross NC, Aetna, Cigna, UnitedHealthcare and other commercial plans, we verify benefits and prior authorization '
     'requirements before the visit. After submission, we track payment deadlines and follow up on overdue claims.'),
    ('Medicare and TRICARE', 'Original Medicare Part A and B claims go to Palmetto GBA, the Jurisdiction M contractor. Most TRICARE claims for North Carolina '
     'military families go through Humana Military, the East Region contractor. When a patient has more than one plan, we verify which pays first and submit '
     'the secondary claim as needed.'),
]

RULE_H = 'North Carolina Payment Rules <span>We Hold Payers To</span>'
RULE_P = ('North Carolina sets deadlines for insurers covered by its prompt-pay and utilization review laws. We confirm which rules apply before following up, '
          'since NC Medicaid and federal programs have their own requirements, and federal law limits how state rules apply to self-funded employer plans.')
RULES = [
    ('Thirty Days to Pay or Respond', 'Covered insurers have 30 calendar days from receipt to pay, deny or notify you that a claim needs more information. '
     'Electronic claims count as received on the transmission date, and mailed claims are presumed received five business days after mailing. We log those '
     'dates, respond to information requests and track the insurer’s 30-day deadline after it receives our response. If the claim is denied because the '
     'requested information didn\'t arrive within 90 days, we can send that information within one year of the denial notice to reopen the claim.', 'clock'),
    ('18% Annual Interest on Late Payments', 'Interest on qualifying late payments starts the day after payment was due. If the insurer requested more '
     'information, interest starts on day 31 after it receives that information. We check the remittance and request any interest the insurer owes.', 'cash'),
    ('A 180-Day Floor and a Two-Year Limit', 'Covered insurers must allow at least 180 days to file, measured from the date of care or, for facility claims, '
     'discharge. Insurers have two years from the original payment to recover or offset an overpayment and must give at least 30 calendar days’ written '
     'notice. We check the payment date, notice and reason for recovery, including whether an exception applies for suspected fraud, intentional misconduct '
     'or payment for the same service by a government payer.', 'doc'),
    ('3 Business Days for Review Decisions', 'For prospective reviews, including prior authorization, covered insurers must notify the provider of their '
     'decision within three business days of receiving all necessary information. For expedited appeals, the insurer must communicate its decision within four '
     'days of receiving the information that justifies expedited review. We submit the required documentation, track when the insurer receives it and follow '
     'up when a decision is overdue.', 'shield'),
]
RULE_CTA = ('Find Out What North Carolina Payers Still Owe You', 'We check recent claims against the 30-day deadline and the interest owed.',
            'Get a Free Billing Audit')

CHG_H = 'What’s Changing for North Carolina Practices <span>From 2026 to 2028</span>'
CHG_P = ('Four changes affect where we send your claims, which authorizations we verify and how far back a new patient’s Medicaid coverage can reach.')
CHANGES = [
    ('April 1, 2026 – Carolina Complete Health Expands Statewide', 'WellCare of North Carolina merged into Carolina Complete Health. We verify the member’s '
     'plan ID and any open authorizations before routing claims to the combined plan.'),
    ('October 1, 2026 – Vaya Partners Launches', 'Vaya Health and Partners Health Management merged, and members kept their existing providers. We update payer '
     'records and confirm how the transition affects your contract and active authorizations.'),
    ('January 1, 2027 – Medicaid Expansion Rules Change', 'Expansion adults move to six-month renewals, and retroactive coverage for expansion applicants drops '
     'to one month before the application month. Current members who otherwise qualify won’t lose coverage solely for missing the new work requirement through '
     'June 30, 2027. We recheck eligibility before each visit and confirm whether earlier services fall within the patient’s covered dates before billing.'),
    ('January 1, 2028 – Blue Cross Takes Over State Health Plan Administration', 'The initial contract runs through December 31, 2031. We route claims by date '
     'of service and track network and authorization changes ahead of the switch from Aetna.'),
]

REG_H = 'A Medical Billing Company in North Carolina From the Mountains to the Coast'
REG_P = ('MedCare MSO works as a medical billing company in North Carolina for practices in every region of the state. The payer mix shifts by region: '
         'Tailored Plan coverage depends on the patient’s county, and practices near military installations see more TRICARE patients. We set up each account '
         'around the payers your region actually bills.')
REG_HEAD = ('Region', 'Cities we serve')
REGIONS = [('Charlotte Metro', 'Charlotte, Concord, Gastonia'), ('Research Triangle', 'Raleigh, Durham, Chapel Hill, Cary'),
           ('Piedmont Triad', 'Greensboro, Winston-Salem, High Point'), ('Sandhills', 'Fayetteville, Southern Pines, Pinehurst'),
           ('Southeastern Coast', 'Wilmington, Jacksonville'), ('Eastern North Carolina', 'Greenville, Rocky Mount, New Bern'),
           ('Foothills', 'Hickory, Morganton'), ('Western Mountains', 'Asheville, Hendersonville, Boone')]

SW_H = 'Switching to Our Medical Billing Services North Carolina Practices Trust'
SW_P = ('Changing billing partners shouldn\'t stop your claims. Practices can go live with MedCare MSO in as little as 14 days, with no setup fees and '
        'month-to-month contracts available.')
SW_STEPS = [
    ('Connect.', 'We link to your EHR and clearinghouse, confirm your NCTracks enrollment and health plan contracts and fix any gaps before claims move.'),
    ('Take over open claims.', 'Your outstanding A/R comes with the account, sorted so claims closest to their filing limits are worked first. State-regulated '
     'insurers must allow at least 180 days to file, while Medicaid health plans and Medicare set their own limits.'),
    ('Track results.', 'A dedicated billing manager reviews claims, denials and payments with you, and a real-time dashboard shows the same numbers between calls.'),
]

FAQ_NEW = [
    ('Do you work with practices that are new to North Carolina?', 'Yes. We enroll your providers through NCTracks, contract and credential them with each '
     'health plan you plan to accept, and handle Medicare enrollment through PECOS and commercial credentialing in parallel. Billing starts payer by payer as '
     'each approval comes through, so you aren\'t waiting on the slowest one.'),
    ('Can you take over billing in the middle of a plan transition?', 'Yes. We bill each claim to the payer in place on its date of service, carry open '
     'authorizations forward and update payer records as plans merge or change administrators. Claims from before a transition are worked to completion with '
     'the original payer.'),
    ('How do you keep up with North Carolina payer changes?', 'We follow NC Medicaid bulletins, health plan notices and state law changes, and update payer '
     'rules in our claim edits when they change. Your dedicated billing manager tells you when a change affects your claims and what we\'re doing about it.'),
]


# ================================================================ helpers
def pic(att, alt, width='42%', **bp):
    bp.setdefault('tablet', 'width: 70%;')
    bp.setdefault('mobile', 'width: 100%;')
    return div([image(att, alt, ())], f'width: {width}; display: flex; justify-content: center; & img {{ width: 100% !important; height: auto !important; }}', **bp)


def row(kids, gap=48, align='center', reverse_tablet=False):
    return div(kids, f'width: 100%; display: flex; flex-direction: row; align-items: {align}; justify-content: space-between; gap: {gap}px;',
               tablet=f'flex-direction: {"column-reverse" if reverse_tablet else "column"}; gap: 28px;')


def col(kids, width='54%', gap=16):
    return div(kids, f'width: {width}; display: flex; flex-direction: column; gap: {gap}px;', tablet='width: 100%;')


def h2l(t):
    return wy.h2(t, 'text-align: start;', tablet='text-align: center;')


def link_btn(label, url):
    b = me.btn(label, url)
    return b


# ================================================================ sections
def hero_section(CA):
    hero = json.loads(json.dumps(CA['d8ac86e']))
    set_text(find(hero, '9e08573'), HERO_H)
    left = find(hero, '0c15298')
    items = []
    for t in HERO_LIST:
        txt = p(t, 'flex: 1 1 0; min-width: 0; font-size: 16.5px; font-weight: 500; line-height: 1.5;')
        for bp in ALL_BP:
            add_css_bp(txt, bp, 'color: var(--PureWhite) !important;')
        mark = div([], f'flex: 0 0 22px; width: 22px; height: 22px; margin-top: 2px; background: {CHECK} center / contain no-repeat;')
        items.append(div([mark, txt], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 12px;'))
    lst = div(items, 'width: 100%; display: flex; flex-direction: column; gap: 14px;')
    left['elements'] = [e if e['id'] != '5813535' else lst for e in left['elements']]
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    set_text(find(hero, 'b8aaf19'), FORM_H)
    set_text(find(hero, 'b3461d5'), FORM_P1)
    set_text(find(hero, 'c1d8832'), FORM_P2)
    fs = find(hero, '91506d6')['settings']
    fs['button_text'] = FORM_BTN
    fs['email_subject'] = fs['email_subject'].replace('Medical Billing California', 'Medical Billing North Carolina')
    return hero


def top_section():
    cards = [div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 48),
                  p(n, 'color: var(--DeepSkyBlue); font-size: 2.3rem; font-weight: 600; line-height: 1;', mobile='font-size: 1.9rem;'),
                  p(l, 'color: var(--DarkGray); font-size: 15px; font-weight: 500; line-height: 1.4;')],
                 'width: 100%; display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding: 26px 24px; border-radius: 18px; '
                 'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER)
             for n, l, icon in KPIS]
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);', mobile='gap: 14px;')
    b = link_btn(GROW_BTN, DEMO)
    add_css(b, 'flex: 0 0 auto; align-self: center;')
    strip = div([div([h(GROW_H, 'h3', 'color: var(--PureWhite); font-size: 1.45rem; font-weight: 600; line-height: 1.3;', tablet='text-align: center;'),
                      p(GROW_P, 'color: rgba(255, 255, 255, 0.9); font-size: 15.5px; line-height: 1.65;', tablet='text-align: center;')],
                     'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;', tablet='flex: 0 0 auto; width: 100%; align-items: center;'), b],
                 f'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 28px; padding: 30px 36px; '
                 f'border-radius: 20px; background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2); ' + HOVER,
                 tablet='flex-direction: column; gap: 18px; text-align: center;', mobile='padding: 24px 20px;')
    return section([head(TOP_H), grid, strip], 'background-color: var(--PureWhite);')


def outsource_section():
    probs = [div([p('✕', f'flex: 0 0 30px; width: 30px; height: 30px; border-radius: 50%; background: {RED}; color: var(--PureWhite); font-size: 14px; '
                         'font-weight: 700; display: flex; align-items: center; justify-content: center; line-height: 1;'),
                  p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.55;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                 'background: var(--PureWhite); border-left: 4px solid #C0392B; box-shadow: 0 8px 20px rgba(15, 45, 78, 0.05); ' + HOVER) for t in PROBLEMS]
    box = div([sub_h(PROB_H), div(probs, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;',
                                  mobile_extra='grid-template-columns: minmax(0, 1fr);')],
              'width: 100%; display: flex; flex-direction: column; gap: 14px; margin-top: 6px;')
    text = col([h2l(OUT_H), body(OUT_P1), body(OUT_P2), box], '56%')
    return section([row([text, pic(OUTSOURCE_IMG, 'Why North Carolina providers outsource medical billing', '40%')])], 'background-color: var(--AzureMist);')


def helps_section():
    sols = [div([check_dot('var(--HealthGreen)', 28), p(t, f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 15px; font-weight: 500; line-height: 1.55;')],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                'background: var(--LightGreenBackground); ' + HOVER) for t in SOLUTIONS]
    box = div([sub_h(SOL_H), div(sols, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;',
                                 mobile_extra='grid-template-columns: minmax(0, 1fr);')],
              'width: 100%; display: flex; flex-direction: column; gap: 14px; margin-top: 6px;')
    text = col([h2l(HELP_H), body(HELP_P1), body(HELP_P2), box], '56%')
    return section([row([pic(HELPS_IMG, 'How MedCare MSO helps North Carolina providers', '40%'), text], reverse_tablet=True)],
                   'background-color: var(--PureWhite);')


def why_section():
    cards = []
    for (t, s), icon in zip(FEATURES, FEATURE_ICONS):
        ic = div([image(icon, t.replace('&amp;', '&'), ())], 'width: 64px; height: 64px; border-radius: 18px; background: var(--AzureMist); display: flex; '
                                                              'align-items: center; justify-content: center; & img { width: 38px !important; height: 38px !important; object-fit: contain; }')
        cards.append(div([ic, h(t, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;'), small(s, 'font-size: 14.5px;')],
                         'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; background: var(--PureWhite); '
                         'border-top: 4px solid var(--HealthGreen); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.07); ' + HOVER, mobile='padding: 22px 18px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([head(WHY_H, WHY_P, wide=True), grid], 'background-color: var(--LightGreenBackground);')


def experts_section():
    """Photo sits on the section's bottom edge: no bottom padding, row aligned to the bottom, text centred against the photo."""
    text = div([h2l(EXP_H), body(EXP_P)], 'width: 52%; display: flex; flex-direction: column; gap: 16px; align-self: center; padding-bottom: 40px;',
               tablet='width: 100%; padding-bottom: 0;')
    photo = div([image(EXPERTS_IMG, 'MedCare MSO certified medical billing expert', ())],
                'width: 40%; display: flex; justify-content: center; align-items: flex-end; line-height: 0; '
                '& img { display: block; width: 100% !important; height: auto !important; max-width: 520px; margin: 0 !important; }',
                tablet='width: 70%;', mobile='width: 100%;')
    r = div([text, photo], 'width: 100%; display: flex; flex-direction: row; align-items: flex-end; justify-content: space-between; gap: 48px;',
            tablet='flex-direction: column; align-items: center; gap: 28px;')
    bp = {k: 'padding-bottom: 0 !important; padding-block-end: 0 !important;' for k in ('tablet', 'mobile_extra', 'mobile')}
    return section([r], 'background-color: var(--PureWhite); padding-bottom: 0 !important; padding-block-end: 0 !important;', **bp)


def end_section(CA):
    sec = CA['df3702f']
    set_text(find(sec, '4391013'), END_H)
    txt = find(sec, '9dbe4ab')
    txt['elements'] = [e for e in txt['elements'] if e['id'] != '4335f5a']      # the live CTA has no paragraph
    btn = find(sec, '8a33c98')
    set_text(btn, END_BTN)
    btn['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': END_URL}, 'isTargetBlank': None}}
    return sec


PAYER_STYLE = [(IC['medicaid'], 'var(--DeepSkyBlue)', 'var(--AzureMist)'), (IC['mind'], 'var(--HealthGreen)', 'var(--LightGreenBackground)'),
               (IC['send'], 'var(--DeepSkyBlue)', 'var(--AzureMist)'), (IC['bldg'], 'var(--Mustard)', 'var(--LightYellowBG)'),
               (IC['bc'], 'var(--DeepSkyBlue)', 'var(--AzureMist)'), (IC['medicare'], 'var(--HealthGreen)', 'var(--LightGreenBackground)')]


def payers_section():
    """Split layout: sticky heading + intro on the left, the six payers as a stacked route list on the right."""
    rows = []
    for k, ((t, b), (icon, c, bg)) in enumerate(zip(PAYERS, PAYER_STYLE)):
        last = k == len(PAYERS) - 1
        rows.append(div([
            div([me.icon_tile(icon, c, 52)], 'flex: 0 0 52px; display: flex; flex-direction: column; align-items: center; position: relative; z-index: 1;'),
            div([div([p(f'{k + 1:02d}', f'width: auto; color: {c}; font-size: 13px; font-weight: 700; letter-spacing: .08em; padding: 3px 10px; border-radius: 999px; '
                                        f'background: {bg};'),
                      h(t, 'h3', f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;')],
                     'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 12px; flex-wrap: wrap;'),
                 small(b, 'font-size: 14.5px;')],
                'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px; padding: 22px 24px; border-radius: 18px; background: var(--PureWhite); '
                f'border-left: 4px solid {c}; box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER, mobile='padding: 18px;'),
        ], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 18px; position: relative; '
           + ('' if last else '&::before { content: ""; position: absolute; left: 25px; top: 56px; bottom: -22px; width: 2px; background: var(--LightSkyBlue); }'),
           mobile_extra='gap: 12px;'))
    lst = div(rows, 'width: 58%; display: flex; flex-direction: column; gap: 22px;', tablet='width: 100%;')
    left = div([h2l(PAY_H), body(PAY_P)],
               'width: 38%; display: flex; flex-direction: column; gap: 18px; position: sticky; top: 120px; padding: 32px; border-radius: 22px; '
               f'background: linear-gradient(160deg, var(--PureWhite) 0%, var(--AzureMist) 100%); border: 1px solid var(--LightSkyBlue);',
               tablet='width: 100%; position: static; padding: 0; background: none; border: 0;')
    r = div([left, lst], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between; gap: 44px;',
            tablet='flex-direction: column; gap: 28px;')
    return section([r], 'background-color: var(--BackGround);')


RULE_FIG = ['30 days', '18%', '180 days · 2 years', '3 business days']     # the figure each rule's heading is about
RULE_COL = [('var(--DeepSkyBlue)', 'var(--AzureMist)'), ('var(--HealthGreen)', 'var(--LightGreenBackground)'),
            ('var(--DeepSkyBlue)', 'var(--AzureMist)'), ('var(--HealthGreen)', 'var(--LightGreenBackground)')]   # (accent, light header tint)


def rule_card(k):
    t, b, ic = RULES[k]
    c, tint = RULE_COL[k]
    top = div([me.icon_tile(IC[ic], c, 48),
               div([p(RULE_FIG[k], f'color: {c}; font-size: 1.5rem; font-weight: 700; line-height: 1.15;'),
                    h(t, 'h3', f'color: {NAVY}; font-size: 1.02rem; font-weight: 600; line-height: 1.35;')],
                   'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 4px;')],
              f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 22px 26px; background: {tint};')
    return div([top, small(b, 'font-size: 15px; padding: 22px 26px 26px;')],
               'width: 100%; flex: 1 1 auto; display: flex; flex-direction: column; border-radius: 20px; overflow: hidden; background: var(--PureWhite); '
               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 12px 30px rgba(15, 45, 78, 0.07); ' + HOVER)


def rules_section():
    """Two balanced columns (long + short rule each); cards stretch to the column height, so no card ends in empty space."""
    colcss = 'width: 100%; display: flex; flex-direction: column; gap: 22px;'
    grid = div([div([rule_card(0), rule_card(1)], colcss), div([rule_card(2), rule_card(3)], colcss)],
               'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(RULE_H, RULE_P, wide=True), grid, wy.cta_strip(*RULE_CTA)], 'background-color: var(--PureWhite);')


def changes_section():
    cards = []
    for k, (t, b) in enumerate(CHANGES):
        c = 'var(--DeepSkyBlue)' if k % 2 == 0 else 'var(--HealthGreen)'
        cards.append(div([div([p(str(k + 1), f'flex: 0 0 38px; width: 38px; height: 38px; border-radius: 50%; border: 2px solid {c}; color: {c}; font-size: 17px; '
                                             'font-weight: 500; display: flex; align-items: center; justify-content: center; line-height: 1;'),
                               h(t, 'h3', f'flex: 1 1 0; min-width: 0; color: {NAVY}; font-size: 1.08rem; font-weight: 600; line-height: 1.35;')],
                              'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                          small(b, 'font-size: 14.5px;')],
                         'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 18px; background: var(--PureWhite); '
                         'border: 1px solid var(--LightSkyBlue); box-shadow: 0 8px 22px rgba(15, 45, 78, 0.04); ' + HOVER, mobile='padding: 20px 18px;'))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(CHG_H, CHG_P, wide=True), grid], 'background-color: var(--AzureMist);')


def regions_section(ca_sec):
    """California city-card grid (245b176). No North Carolina city photos exist yet, so each card shows a pin, the region and its cities."""
    sec = ca_sec
    set_text(find(sec, '226f454'), REG_H)
    set_text(find(sec, '52b0c66'), REG_P)
    for bp in ALL_BP:
        add_css_bp(find(sec, '52b0c66'), bp, 'color: var(--PureWhite) !important; & a { color: var(--PureWhite) !important; }')
    grid = find(sec, '1293631')
    tpl = grid['elements'][0]
    pin = wy.stroke_icon(IC['pin'], '#FFFFFF')
    cards = []
    for name, cities in REGIONS:
        card = copy.deepcopy(tpl)
        card['elements'] = [me.icon_tile(IC['pin'], 'var(--DeepSkyBlue)', 48),
                            h(name, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; text-align: center; line-height: 1.3;'),
                            p(cities, 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.55; text-align: center;')]
        add_css(card, 'flex: 0 0 auto; width: calc(25% - 15px); display: flex; flex-direction: column; align-items: center; justify-content: flex-start; '
                      'gap: 10px; padding: 26px 18px; ' + HOVER)
        add_css_bp(card, 'tablet', 'width: calc(50% - 10px);')
        add_css_bp(card, 'mobile_extra', 'width: 100%;')
        cards.append(card)
    grid['elements'] = cards
    add_css(grid, 'display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; width: 100%;')
    return sec


def switch_section():
    steps = [div([p(str(k + 1), 'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 50%; background: var(--HealthGreen); color: var(--PureWhite); '
                                 'font-size: 15px; font-weight: 600; display: flex; align-items: center; justify-content: center; line-height: 1;'),
                  p(f'<strong>{lead}</strong> {t}', f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.7; '
                                                    f'& strong {{ color: {NAVY}; font-weight: 600; }}')],
                 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 16px 18px; border-radius: 14px; '
                 'background: var(--PureWhite); ' + HOVER) for k, (lead, t) in enumerate(SW_STEPS)]
    text = col([h2l(SW_H), body(SW_P)] + steps, '52%', 14)
    return section([row([pic(SWITCH_IMG, 'Switching medical billing companies in North Carolina', '44%'), text], reverse_tablet=True)],
                   'background-color: var(--AzureMist);')


# ================================================================ build
def build(ca, tx):
    random.seed(399918)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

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
    set_text(find(faq, '8c643c4'), 'Frequently Asked Questions')
    acc = find(faq, '912f39b')
    faqs = FAQ + FAQ_NEW
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(faqs) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(faqs)]
    for cont, (_, ans) in zip(conts, faqs):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], LINKS)
    acc['elements'] = conts[:len(faqs)]
    add_css(faq, 'background-color: var(--PureWhite);')
    faq['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                            'settings': {'html': LINK_JS.replace('ma-links', 'nc-links'), '_css_classes': 'nc-links'}})

    page = [hero_section(CA), top_section(), outsource_section(), helps_section(), payers_section(), rules_section(), changes_section(),
            spec, why_section(), ehr, experts_section(), regions_section(CA['245b176']), switch_section(), CA['5f5a6aed'], faq, end_section(CA)]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', ' IPA', 'Dental', 'dental', 'Leaking', 'one business day', 'AB 3275', 'CMIA', 'Los Angeles']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'nc_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
