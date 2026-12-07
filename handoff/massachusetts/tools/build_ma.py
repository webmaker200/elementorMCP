"""Build the Massachusetts state page from the content doc "Medical Billing Services in Massachusetts".

Copied sections (by the doc's screenshots):
  hero + form, KPIs, specialties, testimonials, FAQ                         <- California (386954)
  CTA box, "Services We Provide" pastel cards, payer cards, EHR carousel,
  bottom CTA bar                                                             <- Texas (386960)
  Telehealth / Medicare + MassHealth illustrated rows                       <- Behavioral Health (411549), rebuilt from
                                                                               its existing global classes (bh-s69/70/22-26)
New V4 sections (designs in the doc): MassHealth decision tree, claim timeline, credentialing staircase,
"for every practice" cards + "Where we work" band.

No new global classes: sections use parent-container, H2s specialties-heading, body copy global-text; the rest is
per-widget local style.  Writes ../build/ma_data.json; deploy with deploy_ma.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'south-carolina', 'tools'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'new-york', 'tools'))
from build_sc import add_css, el, find, nid, regen_ids, s, set_grid_rows, set_text, walk  # noqa: E402
import build_ny as ny  # noqa: E402
from build_ny import (HOVER, ICON, LABEL, NAVY, PARENT, TEXT, H2, add_css_bp, div, h, intro, p, section, st,  # noqa: E402
                      stroke_icon, svg64)

CA_ID, TX_ID = 386954, 386960
SLUG = 'medical-billing-massachusetts'
M = 'https://medcaremso.com/'
G = {'bh-s69': 'g-4203011', 'bh-s70': 'g-75c3838', 'bh-s22': 'g-daf597e', 'bh-s23': 'g-7d1bb48', 'bh-s24': 'g-87bf82c',
     'bh-s25': 'g-0a82201', 'bh-s26': 'g-8cf2965', 'w-50': 'g-1cfdd56', 'p-0': 'g-77ebbd6'}
MA_HERO = 412239                         # massachusetts-banner.webp (1920x900), uploaded by the client
IMG_TELE, IMG_DUAL = 380216, 380042      # existing illustrations used by the Behavioral Health rows


def a(href, text):
    """Same-site link: same window."""
    return f'<a href="{href}">{text}</a>'


def x(href, text):
    """External link: new window, nofollow."""
    return f'<a href="{href}" target="_blank" rel="nofollow noopener">{text}</a>'


def h2(text, css='text-align: center;', span='var(--DeepSkyBlue)', **bp):
    bp.setdefault('tablet_extra', 'font-size: 2rem;')
    bp.setdefault('mobile', 'font-size: 1.6rem;')
    return h(text, 'h2', 'color: var(--PureBlack); line-height: 120%; ' + css + f' & span {{ color: {span}; }}', gclasses=(H2,), **bp)


def image(att_id, alt, gclasses):
    return el('e-image', {'image': {'$$type': 'image', 'value': {'src': {'$$type': 'image-src', 'value': {
        'id': {'$$type': 'image-attachment-id', 'value': att_id}, 'url': None}}, 'size': s('full')}},
        **({'alt': s(alt)} if alt else {})}, gclasses=gclasses)


def bullets(items, color='var(--DarkGray)', css=''):
    return div([p(t, f'color: {color}; line-height: 165%; position: relative; padding-inline-start: 28px; text-align: start; '
                     f'& strong {{ color: {NAVY}; font-weight: 600; }} '
                     f'&::before {{ content: ""; position: absolute; left: 0; top: 3px; width: 18px; height: 18px; '
                     f'background: {ICON["check"]} center / contain no-repeat; }}', gclasses=(TEXT,)) for t in items],
               'display: flex; flex-direction: column; gap: 12px; width: 100%; ' + css)


# ---------------------------------------------------------------- copy (content doc, verbatim)
TITLE = 'Medical Billing Services in Massachusetts'
DESC = 'Medical billing services in Massachusetts for MassHealth, Medicare and commercial plans. Clean claims, MassHealth deadlines met, monthly reporting.'

TEXTS = {   # California / Texas element id -> text
    '9e08573': 'Medical Billing Services in Massachusetts',
    '5813535': 'Whether it is Boston or Berkshires, medical billing in Massachusetts is what we do to assist practices increase income and reduce denial rates. Medical billing in Massachusetts is all about two things. First is MassHealth, this program has various plans. Second is the commercial payers: Blue Cross Blue Shield of Massachusetts and Point32Health. Our services include helping practices create and submit claims to both and ensure claims are submitted to the right payer.',
    '2cc357f': 'Numbers That Define Our Medical Billing Services in Massachusetts',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    # TX CTA box -> MassHealth CTA
    'ed5af0a': 'Are MassHealth deadlines costing your practice?',
    '03c921a': 'Send us your claims data and we will show you where you lack and how you can improve your overall collections.',
    'ef30ad8': 'Get My Free Billing Audit',
    # TX pastel cards -> services we provide
    '278105a': 'Massachusetts Medical Billing Services We Provide',
    '5009b5e': 'From the insurance check to the last unpaid claim, our Massachusetts medical billing services cover the full revenue cycle.',
    # TX compliance cards -> payers
    '5ef1b33': 'Massachusetts Payers We Bill',
    '92ae833': 'Medical practices in Massachusetts are paid by four kinds of payers. Each payer has its own rules. The law gives HMOs 45 days to pay a clean claim ' + x('https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXXII/Chapter176G/Section6', '(M.G.L. c. 176G §6)') + ', and insurers follow similar rules. After that, interest accrues at 1.5% per month, up to 18% per year.',
    # EHR (Texas)
    'a9838b4': 'EHR Flexible Medical Billing in Massachusetts',
    # FAQ (California)
    '8c643c4': 'FAQs',
    # bottom CTA (Texas)
    '497cf92': 'Talk to a Medical Billing Company in Massachusetts',
    '58b14ce': 'Tell us about your practice. We\'ll show you where your revenue is slipping and what it takes to fix it.',
}

SERVICES = [
    ('Before the visit', ['Checking eligibility and plan coverage, MassHealth plan type and other insurance.',
                          'Taking prior authorization approvals from the plan the patient actually has.',
                          'Credentialing with relevant bodies: Board of Registration in Medicine details, CAQH, PECOS and MassHealth enrollment in POSC.']),
    ('During billing', ['Certified coders handle medical billing and coding. Massachusetts payers expect CPT, ICD-10 and modifiers that match the note supported by our ' + a(M + 'ai-eco-system/ai-medical-coding/', 'AI coding') + '.',
                        'Submitting claims to MassHealth through POSC or our clearinghouse, plans to each health plan, Medicare to National Government Services.']),
    ('After the claim', ['Every payment is checked against your contract.',
                         'We fix the cause of denials, resubmit and appeal. See ' + a(M + 'services/denial-management-services/', 'denial management') + '.',
                         'Oldest claims first, with MassHealth\'s final deadlines in view. See ' + a(M + 'services/ar-recovery-services/', 'A/R recovery') + '.']),
]

PAYERS = [
    ('Medicare and Medicare Advantage', 'Medicare Part A and B claims are sent to National Government Services, this is a Medicare contractor for Jurisdiction K. New England and New York are covered by this. For Medicare Advantage plans, the patients are billed to their plan. In this case, each plan has its own rules related to approvals and the portals. Our experts thoroughly check which plan the patient has before the visit.'),
    ('Blue Cross Blue Shield of Massachusetts', 'This is the largest commercial insurer in Massachusetts, it has its own policies, approval lists and provider portal. Our experts view and understand the terms of your contract with the Blue plan and check every payment against the claims. We try to make sure that underpayments become noticeable. When practices are denied for claims from Blue Cross, we run the appeal through the plan’s own process.'),
    ('Point32Health and other commercial plans', 'Two companies merged to form one, Harvard Pilgrim Health Care and Tufts Health Plan are now Point32Health. However, both of those companies still run their plans with their own rules. We confirm which plan the patient has, so there are lesser chances of errors. We also bill UnitedHealthcare, Fallon Health, Health New England, Mass General Brigham Health Plan and WellSense (formerly BMC HealthNet Plan).'),
    ('State employee and marketplace plans', 'The Group Insurance Commission (GIC) is an insurance coverage for state and many municipal employees, and the Massachusetts Health Connector is the state\'s insurance marketplace. Both of these use commercial carriers, so our team bills the insurance company that actually processes and pays the claim.'),
]

FAQ = [
    ('How much do medical billing services in Massachusetts cost?', 'Before deciding what we charge, our preferred way is to analyze your claims data in Massachusetts. Most practices do not charge a flat rate for the services, they charge a percentage of what you collect from payers. Our billing review decides what we charge practices for billing.'),
    ('How do I choose between medical billing companies in Massachusetts?', 'You can ask some questions like whether they bill every plan type of MassHealth. Also, you can ask how they track 90-day deadlines of MassHealth. There is another important thing you can ask which is reporting. Who will be the contact person and what the billing team reports and how often.'),
    ('How long does MassHealth give you to submit a claim?', 'MassHealth gives 90 days from the date of service. When MassHealth pays second, 90-days from the explanation of benefits of the first payer. When the claims are corrected, they can be submitted in 12 months from the date of service or 18 months when another insurer is billed first.'),
    ('Who handles behavioral health claims for MassHealth members?', 'The behavioral health claims for MassHealth members are handled by MBHP for Primary Care ACO and PCC Plan members. For Partnership Plan and MCO members, the health plans or its vendor handles the behavioral health claims. For fee-for-service members, MassHealth handles most of the behavioral health claims, and MBHP handles some. We check the plan of every patient in POSC before the visit, so the claim goes to the right payer.'),
    ('How fast must commercial insurers pay in Massachusetts?', 'The commercial insurers need to pay within 45 days when they receive an accurate claim. For late payments, interest is applied based on specific rules.'),
    ('Does the No Surprises Act apply in Massachusetts?', 'Yes, it is the federal law for the protection of patients from out-of-network bills for emergency care. There are certain services by out-of-network providers at in-network facilities that come under the law.'),
    ('Is it safe to outsource medical billing in Massachusetts?', 'Yes, it is safe when the billing is outsourced to the right partner that understands the complexities of Massachusetts. According to the HIPAA law, the billing company needs to sign a business associate agreement before the data is exchanged. We sign this agreement with every client.'),
    ('Do we have to change our EHR?', 'No. We work on the system you are already using as it helps to keep the workflow of your team intact.'),
]

MBHP = 'https://www.mass.gov/info-details/provider-handbook-masshealth-managed-care-plans'
TREE_H = 'MassHealth Billing: <span>Who Gets the Claim?</span>'
TREE_P = 'In some states, Medicaid means one payer of claims, but not in Massachusetts. What is MassHealth? MassHealth is the Medicaid and Children\'s Health Insurance Program (CHIP) in Massachusetts managed by the Executive Office of Health and Human Services. Almost all patients are covered by a health plan, and depending on the plan type the claim is submitted to the appropriate payer. The second thing to consider is behavioral health. Send the claim according to the patient\'s coverage:'
TREE_FFS = ('MassHealth fee-for-service', 'Bill MassHealth directly.',
            'Behavioral health goes to MassHealth, or to ' + x(MBHP, 'Massachusetts Behavioral Health Partnership (MBHP)') + ' for some members.')
TREE_PLANS = [
    ('Accountable Care Partnership Plan', 'Bill the partner health plan.', 'Behavioral health goes to the plan or its vendor.'),
    ('Primary Care ACO', 'Bill MassHealth.', 'Behavioral health goes to the Massachusetts Behavioral Health Partnership (MBHP).'),
    ('Managed Care Organization', 'Bill the MCO, including behavioral health.', None),
    ('PCC Plan', 'Bill MassHealth.', 'Behavioral health goes to MBHP.'),
]
TREE_NOTE = ('<strong>Plans change.</strong> ' + x('https://www.mass.gov/doc/all-provider-bulletin-410-changes-to-masshealths-accountable-care-organizations-on-january-1-2026/download',
                                                 'The Tufts Health Together MCO ended on January 1, 2026')
             + ', and its members moved to new plans. We check every patient\'s plan in the Provider Online Service Center (POSC) before the visit.')

TL_H = 'The MassHealth <span>Claim Timeline</span>'
TL_P = 'MassHealth has strict time limits and they are shorter than many commercial plans. Missing one deadline is losing a valid claim.'
TIMELINE = [
    ('Before the visit', 'Day 0', 'Three checks', '#9CD8F6',
     'Confirm the plan type in POSC, check for other insurance, and ' + x('https://www.mass.gov/info-details/aca-section-6401-ordering-referring-and-prescribing-provider-requirements', 'make sure any ordering or referring provider is enrolled with MassHealth') + '. A claim is denied if that provider\'s NPI is missing or the provider isn\'t enrolled.'),
    ('Other coverage', 'Bill them first', 'Other insurance pays first', '#95C59C',
     'MassHealth is the payer of last resort. Under coordination of benefits, Medicare or the commercial plan is billed first, and MassHealth must receive the claim within 90 days of that plan’s explanation of benefits (EOB).'),
    ('First Deadline', 'Day 90', 'MassHealth must have the claim', '#7EB13E',
     'Under ' + x('https://www.mass.gov/info-details/masshealth-billing-and-claims-claims-submission', '130 CMR 450.309') + ' and M.G.L. c. 118E §38, MassHealth must receive the claim within 90 days of the visit. Late claims are denied with error code 296 unless a ' + x('https://www.mass.gov/doc/all-provider-bulletin-179-90-day-waiver-request-and-new-90-day-waiver-request-form/download', '90-day waiver') + ' applies, such as coverage granted after the visit.'),
    ('Last chance to correct', 'Month 12', 'Final resubmission date', '#EDA01C',
     'A claim sent on time can be fixed and resubmitted, but only up to 12 months from the date of service. The final deadline in ' + x('https://www.law.cornell.edu/regulations/massachusetts/130-CMR-450-314', '130 CMR 450.314') + ', except as allowed in 450.313 and 450.323. Claims past it are denied with error code ' + x('https://www.mass.gov/info-details/billing-timelines-and-appeal-procedures', '853 or 855') + '.'),
    ('With other insurance', 'Month 18', 'Final deadline, extended', '#EDA01C',
     'When another insurer is billed first, the final deadline stretches to 18 months from the date of service.'),
]
TL_END = 'We track every MassHealth claim against these dates, so nothing ages past a deadline unnoticed.'

CRED_H = 'Getting Credentialed <span>in Massachusetts</span>'
CRED_P = 'A new provider can\'t bill until every payer has approved them. In Massachusetts, the steps usually run in this order:'
CRED = [
    ('State license', 'Physicians are licensed by the Board of Registration in Medicine; other clinicians go through their own boards.'),
    ('NPI', 'An individual NPI for each provider, and a group NPI for the practice.'),
    ('CAQH profile', 'Most commercial plans pull provider details from CAQH, so it has to be complete and current.'),
    ('Medicare', 'Enrollment through PECOS, approved by National Government Services.'),
    ('MassHealth', 'Enrollment through the Provider Online Service Center. Clinicians who order or refer but don\'t bill can enroll as non-billing providers, so the claims that depend on their orders aren\'t denied.'),
    ('Health plans', 'Separate credentialing with each Partnership Plan, MCO and commercial plan you want to be in-network with, each on its own timeline.'),
]
CRED_END = ('We track every application and re-credentialing date in one place, so no provider goes unpaid while waiting. When a new provider joins your practice, we start with the payers that bring the most patients. See our '
            + a(M + 'services/medical-credentialing-services/', 'medical credentialing') + ' service.')

TELE_H = 'Telehealth Billing in Massachusetts'
TELE_P = 'Massachusetts\' telehealth law, ' + x('https://www.mass.gov/doc/telehealth-use-in-the-commonwealth-and-policy-recommendations/download', 'Chapter 260 of the Acts of 2020') + ', sets the rules for commercial plans, MassHealth and GIC plans.'
TELE_LIST = ['The coverage is permanent and these plans must cover services delivered by telehealth.',
             'Behavioral health is paid at the in-person rate, whether the visit is by video or audio only.',
             'Other services can be paid less. Equal pay for primary care and chronic disease telehealth ended at the end of 2022, so plans may now pay less than in person.',
             'Medicare is separate. State law doesn\'t apply to Medicare, which follows federal telehealth rules.']
TELE_END = 'We bill each telehealth visit with the right place of service and modifiers for that payer, and we flag behavioral health payments that come in below the in-person rate.'

DUAL_H = 'Patients With Both Medicare and MassHealth'
DUAL_P = ['Many patients who are older and disabled have both plans, Medicare and MassHealth. In this case, claims are paid in a fixed order in which Medicare pays first. MassHealth pays what is left and it is done under its own rules. When the explanation of benefits arrives from Medicare, the 90-day clock of MassHealth begins, it is not related to the visit.',
          'Some of these patients are in a plan that combines the benefits of both programs:']
DUAL_LIST = ['<strong>Senior Care Options (SCO):</strong> for patients who have MassHealth and their age is 65 and above, usually with Medicare too. One plan for seniors that cover Medicare and MassHealth benefits.',
             '<strong>One Care:</strong> for MassHealth members aged 21 to 64 with disabilities, including those with Medicare.']
DUAL_END = 'In this exceptional case, the claims are sent to one plan, not to Medicare and MassHealth separately. If the billing is done one by one for these two programs, it leads to denials. We send the claim to the right payer so the chances of denials significantly reduce. This helps practices to send the claims to the right place the first time.'

EVERY_H = 'A Medical Billing Company in Massachusetts <span>for Every Practice</span>'
EVERY_P = 'Practices of all sizes in Massachusetts which are looking for medical billing services should know what we manage for them. Here is a glimpse of what our team does for you:'
EVERY = [
    ('user', 'Solo and small practices', 'Working with a full billing team without hiring it. The experts check the plan at every visit to make sure that MassHealth claims are submitted correctly.'),
    ('building', 'Multi-specialty groups', 'We manage billing for multi-specialty groups and help new providers to get credentialed with MassHealth and commercial plans.'),
    ('heart', 'Behavioral health practices', 'Claims go to MBHP or the right health plan, and video or audio-only telehealth is billed so plans pay it at the in-person rate.'),
    ('calcheck', 'Practices with a high MassHealth share', 'Our team creates correct claims and sends it to the right payer keeping in view all the deadlines.'),
]
CITIES = ['Boston', 'Cambridge', 'Lowell', 'Worcester', 'Springfield', 'across the state']
SYSTEMS = ['Mass General Brigham', 'Beth Israel Lahey Health', 'Boston Medical Center', 'UMass Memorial Health', 'Baystate Health']

ICONS = {
    'user': ICON['user'],
    'building': stroke_icon("<path d='M4 21V5l8-3 8 3v16'/><path d='M9 21v-5h6v5'/><path d='M8 8h.01M12 8h.01M16 8h.01M8 12h.01M12 12h.01M16 12h.01'/>"),
    'heart': stroke_icon("<path d='M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z'/>"),
    'calcheck': stroke_icon("<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M3 10h18M8 3v4M16 3v4'/><path d='M9 15l2 2 4-4'/>"),
}


# ---------------------------------------------------------------- new sections
def tag(t, c):
    return p(t, f'flex: 0 0 auto; font-size: 10px; font-weight: 700; letter-spacing: .06em; color: var(--PureWhite); background: {c}; '
                'border-radius: 5px; padding: 3px 7px; line-height: 1.2;')


def tree_card(title, bill, bh, top):
    rows = [div([tag('BILL', '#1F5F95'), p(bill, f'color: {NAVY}; font-size: 13px; line-height: 1.5;')],
                'display: flex; flex-direction: row; align-items: flex-start; gap: 8px;')]
    if bh:
        rows.append(div([tag('BH', '#7EB13E'), p(bh, 'color: var(--DarkGray); font-size: 13px; line-height: 1.5; '
                                                  '& a { color: var(--DeepSkyBlue); text-decoration: underline; }')],
                        'display: flex; flex-direction: row; align-items: flex-start; gap: 8px;'))
    return div([h(title, 'h3', f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.35;')] + rows,
               'position: relative; display: flex; flex-direction: column; gap: 12px; padding: 18px 16px; border-radius: 12px; '
               f'background: var(--PureWhite); border: 1px solid #E1E9F0; border-top: 4px solid {top}; '
               'box-shadow: 0 10px 26px rgba(15, 45, 78, 0.07); ' + HOVER)


LINE = '#9FB6CB'


def tree_section():
    n1 = p('Start: the patient has MassHealth.', 'position: relative; color: var(--PureWhite); font-size: 15px; font-weight: 600; '
           f'background: {NAVY}; border-radius: 999px; padding: 13px 30px; text-align: center; '
           f'&::after {{ content: ""; position: absolute; left: calc(50% - 1px); top: 100%; width: 2px; height: 22px; background: {LINE}; }}',
           tablet='&::after { display: none; }')
    n2 = p('Are they enrolled in a health plan?', f'position: relative; color: {NAVY}; font-size: 15px; font-weight: 600; margin-top: 22px; '
           'background: #EAF3FA; border: 2px solid #3D7DB8; border-radius: 12px; padding: 12px 28px; text-align: center; '
           f'&::after {{ content: ""; position: absolute; left: calc(50% - 1px); top: 100%; width: 2px; height: 26px; background: {LINE}; }}',
           tablet='margin-top: 14px; &::after { display: none; }')
    chip = lambda t, fg, bgc: p(t, f'font-size: 11px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: {fg}; '
                                   f'background: {bgc}; border-radius: 999px; padding: 4px 12px; position: relative; z-index: 1;')
    drop = f'&::before {{ content: ""; position: absolute; left: calc(50% - 1px); top: 0; width: 2px; height: 22px; background: {LINE}; }}'
    left = div([chip('No', '#C0392B', '#FCE9E6'), div([tree_card(*TREE_FFS, '#D9534F')], 'width: 100%; margin-top: 16px;')],
               'position: relative; display: flex; flex-direction: column; align-items: center; padding-top: 22px; ' + drop,
               tablet='padding-top: 0; &::before { display: none; }')
    cards = [div([tree_card(t, b_, bh, 'var(--HealthGreen)')],
                 f'position: relative; padding-top: 20px; &::before {{ content: ""; position: absolute; left: calc(50% - 1px); top: 0; '
                 f'width: 2px; height: 20px; background: {LINE}; }}',
                 tablet='padding-top: 0; &::before { display: none; }') for t, b_, bh in TREE_PLANS]
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 16px; position: relative; '
                      f'&::before {{ content: ""; position: absolute; top: 0; left: 12.5%; width: 75%; height: 2px; background: {LINE}; }}',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; &::before { display: none; }',
               mobile='grid-template-columns: minmax(0, 1fr);')
    right = div([chip('Yes → which type?', '#3F6E1E', '#EEF6E7'),
                 div([grid], f'width: 100%; position: relative; margin-top: 0; padding-top: 18px; '
                             f'&::before {{ content: ""; position: absolute; left: calc(50% - 1px); top: 0; width: 2px; height: 18px; background: {LINE}; }}',
                     tablet='padding-top: 16px; &::before { display: none; }')],
                'position: relative; display: flex; flex-direction: column; align-items: center; padding-top: 22px; ' + drop,
                tablet='padding-top: 0; &::before { display: none; }')
    branches = div([left, right],
                   'width: 100%; display: grid; grid-template-columns: minmax(0, 22%) minmax(0, 1fr); column-gap: 3%; margin-top: 26px; position: relative; '
                   f'&::before {{ content: ""; position: absolute; top: 0; left: 11%; width: 51.5%; height: 2px; background: {LINE}; }}',
                   tablet='grid-template-columns: minmax(0, 1fr); row-gap: 28px; margin-top: 20px; &::before { display: none; }')
    tree = div([n1, n2, branches], 'width: 100%; display: flex; flex-direction: column; align-items: center;')
    note = div([
        div([], 'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 10px; background: var(--DeepSkyBlue); position: relative; '
                f'&::before {{ content: ""; position: absolute; inset: 0; background: {ICON["alert"]} center / 22px 22px no-repeat; }}'),
        p(TREE_NOTE, 'color: var(--DarkGray); line-height: 170%; & strong { color: var(--DeepSkyBlue); font-weight: 600; } '
                     '& a { color: var(--DeepSkyBlue); text-decoration: underline; }', gclasses=(TEXT,)),
    ], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 18px; padding: 20px 26px; border-radius: 14px; '
       'background: #F2F7FB; border-left: 4px solid var(--HealthGreen); margin-top: 10px;', mobile='align-items: flex-start; padding: 18px;')
    return section([h2(TREE_H), intro(TREE_P, 'width: 80%; text-align: center; & a { color: var(--DeepSkyBlue); }'), tree, note],
                   'background-color: var(--PureWhite);')


def timeline_section(cta_button):
    n = len(TIMELINE)
    kids = []
    for k, (eyebrow, big, sub, c, body) in enumerate(TIMELINE, 1):
        nxt = TIMELINE[k][3] if k < n else c
        kids.append(div([p(eyebrow, f'{LABEL} color: rgba(255, 255, 255, 0.6);'),
                         p(big, 'color: var(--PureWhite); font-size: 1.6rem; font-weight: 600; line-height: 1.2;',
                           tablet='font-size: 1.35rem;')],
                        f'grid-column: {k}; grid-row: 1; display: flex; flex-direction: column; gap: 4px; padding-inline-end: 18px; align-self: end;',
                        tablet=f'grid-column: 2; grid-row: {2 * k - 1}; padding: 0;'))
        kids.append(div([], f'grid-column: {k}; grid-row: 2; position: relative; height: 40px; '
                            f'&::before {{ content: ""; position: absolute; left: 0; right: 0; top: calc(50% - 2px); height: 4px; '
                            f'background: linear-gradient(90deg, {c}, {nxt}); }} '
                            f'&::after {{ content: ""; position: absolute; left: 0; top: calc(50% - 10px); width: 20px; height: 20px; box-sizing: border-box; '
                            f'border-radius: 50%; border: 4px solid {c}; background: var(--DeepSkyBlue); }}',
                        tablet=f'grid-column: 1; grid-row: {2 * k - 1} / span 2; height: auto; '
                               f'&::before {{ left: calc(50% - 2px); right: auto; top: {"10px" if k == 1 else "0"}; bottom: 0; width: 4px; height: auto; '
                               f'background: linear-gradient(180deg, {c}, {nxt}); }} &::after {{ left: calc(50% - 10px); top: 6px; }}'))
        kids.append(div([p(sub, 'color: var(--PureWhite); font-size: 15px; font-weight: 600; line-height: 1.4;'),
                         p(body, 'color: rgba(255, 255, 255, 0.74); font-size: 13.5px; line-height: 1.65; '
                                 '& a { color: #B5DA82; text-decoration: underline; }')],
                        f'grid-column: {k}; grid-row: 3; display: flex; flex-direction: column; gap: 8px; padding-inline-end: 18px;',
                        tablet=f'grid-column: 2; grid-row: {2 * k}; padding: 6px 0 28px;'))
    line = div(kids, 'width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); grid-template-rows: auto 40px auto; '
                     'row-gap: 10px; margin-top: 10px;',
               tablet=f'grid-template-columns: 40px minmax(0, 1fr); grid-template-rows: repeat({2 * n}, auto); column-gap: 16px; row-gap: 0; max-width: 640px;')
    foot = div([p(TL_END, 'color: var(--PureWhite); line-height: 165%; flex: 1 1 auto;', gclasses=(TEXT,),
                  tablet='color: var(--PureWhite);', mobile='color: var(--PureWhite);'), cta_button],
               'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 24px; '
               'padding-top: 28px; border-top: 1px solid rgba(255, 255, 255, 0.14);',
               tablet='flex-direction: column; text-align: center;')
    return section([h2(TL_H, 'text-align: center; color: var(--PureWhite);', span='var(--HealthGreen)'),
                    intro(TL_P, 'width: 70%; text-align: center; color: rgba(255, 255, 255, 0.78);',
                          tablet='width: 100%; color: rgba(255, 255, 255, 0.78);', mobile='color: rgba(255, 255, 255, 0.78);'), line, foot],
                   'background-color: var(--DeepSkyBlue);')


def cred_section():
    shades = [('#9CC4E8', NAVY), ('#5E9CD2', '#FFFFFF'), ('#3F84C4', '#FFFFFF'), ('#2C6CA8', '#FFFFFF'), ('#215A93', '#FFFFFF'), ('#173F6B', '#FFFFFF')]
    cols = []
    for k, ((title, body), (bgc, fg)) in enumerate(zip(CRED, shades)):
        sub = 'rgba(19, 49, 79, 0.8)' if fg == NAVY else 'rgba(255, 255, 255, 0.82)'
        num = 'rgba(19, 49, 79, 0.35)' if fg == NAVY else 'rgba(255, 255, 255, 0.35)'
        kids = [p(f'{k + 1:02d}', f'color: {num}; font-size: 1.9rem; font-weight: 700; line-height: 1;'),
                h(title, 'h3', f'color: {fg}; font-size: 15px; font-weight: 600; line-height: 1.3;'),
                p(body, f'color: {sub}; font-size: 12.5px; line-height: 1.55;')]
        cols.append(div(kids, f'position: relative; display: flex; flex-direction: column; gap: 8px; justify-content: flex-start; '
                              f'min-height: {190 + 46 * k}px; padding: 20px 16px; border-radius: 12px 12px 0 0; background: {bgc}; '
                              'transition: transform .3s ease, box-shadow .3s ease; transform-origin: bottom center; '
                              '&:hover { transform: scale(1.02); box-shadow: 0 12px 30px rgba(3, 103, 161, 0.2); }',
                        tablet='min-height: 0; border-radius: 12px;'))
    stairs = div(cols, 'width: 100%; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); column-gap: 12px; align-items: end; '
                       f'padding-bottom: 0; border-bottom: 6px solid {NAVY}; border-radius: 0 0 4px 4px;',
                 tablet='grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; align-items: stretch; border-bottom: 0;',
                 mobile_extra='grid-template-columns: repeat(2, minmax(0, 1fr));',
                 mobile='grid-template-columns: minmax(0, 1fr);')
    head = div([h2(CRED_H, 'text-align: start;', span='var(--HealthGreen)', tablet='text-align: center;'),
                intro(CRED_P, 'width: 100%; text-align: start;', tablet='text-align: center;')],
               'width: 100%; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 8%; align-items: center;',
               tablet='grid-template-columns: minmax(0, 1fr); row-gap: 14px;')
    btn = el('e-button', {
        'text': {'$$type': 'escaped-html', 'value': 'Explore Medical Credentialing'},
        'link': {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': M + 'services/medical-credentialing-services/'}, 'isTargetBlank': None}},
    }, styles=st('font-family: var(--Poppins); font-weight: 500; font-size: 14px; color: var(--DeepSkyBlue); background-color: var(--PureWhite); '
                 'border: 1.5px solid var(--DeepSkyBlue); border-radius: 100px; padding: 12px 24px; white-space: nowrap; text-align: center; '
                 'transition: background-color .3s ease, color .3s ease; &:hover { background-color: var(--DeepSkyBlue); color: var(--PureWhite); }',
                 mobile='white-space: normal;'))
    note = div([
        div([], 'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 10px; background: var(--HealthGreen); position: relative; '
                f'&::before {{ content: ""; position: absolute; inset: 0; background: {ICONS["calcheck"]} center / 22px 22px no-repeat; }}'),
        p(CRED_END, 'flex: 1 1 auto; color: var(--DarkGray); line-height: 170%; & a { color: var(--DeepSkyBlue); text-decoration: underline; }',
          gclasses=(TEXT,)),
        btn,
    ], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 20px; padding: 22px 26px; border-radius: 14px; '
       'background: #F1F6EC; margin-top: 10px;',
        tablet='flex-direction: column; text-align: center;')
    return section([head, stairs, note], 'background-color: var(--PureWhite);')


def every_section():
    cards = []
    for k, (icon, title, body) in enumerate(EVERY):
        dark = k % 2 == 0
        fg, sub = ('var(--PureWhite)', 'rgba(255, 255, 255, 0.8)') if dark else (NAVY, 'var(--DarkGray)')
        bgc = 'var(--DeepSkyBlue)' if dark else 'var(--PureWhite)'
        ico = ICONS[icon]
        cards.append(div([
            div([div([], f'flex: 0 0 44px; width: 44px; height: 44px; border-radius: 10px; background: {"rgba(255,255,255,0.16)" if dark else "#7EB13E"}; '
                         f'position: relative; &::before {{ content: ""; position: absolute; inset: 0; background: {ico} center / 22px 22px no-repeat; }}'),
                 p(f'{k + 1:02d}', f'color: {"rgba(255, 255, 255, 0.14)" if dark else "rgba(19, 49, 79, 0.1)"}; font-size: 3.2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between;'),
            p('For', f'{LABEL} color: var(--HealthGreen); margin-top: 26px; position: relative; padding-bottom: 8px; '
                     '&::after { content: ""; position: absolute; left: 0; bottom: 0; width: 28px; height: 3px; border-radius: 2px; background: var(--HealthGreen); }'),
            h(title, 'h3', f'color: {fg}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;'),
            p(body, f'color: {sub}; font-size: 14px; line-height: 1.65;'),
        ], f'position: relative; display: flex; flex-direction: column; gap: 10px; padding: 26px 24px 30px; background: {bgc}; '
           'transition: transform .3s ease, box-shadow .3s ease; '
           '&:hover { transform: scale(1.02); box-shadow: 0 12px 30px rgba(3, 103, 161, 0.18); z-index: 2; }'))
    row = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-radius: 18px; '
                     'background: var(--PureWhite); box-shadow: 0 18px 44px rgba(15, 45, 78, 0.1); overflow: visible; '
                     '& > div:first-child { border-radius: 18px 0 0 18px; } & > div:last-child { border-radius: 0 18px 18px 0; }',
              tablet='grid-template-columns: repeat(2, minmax(0, 1fr)); & > div:first-child { border-radius: 18px 0 0 0; } '
                     '& > div:nth-child(2) { border-radius: 0 18px 0 0; } & > div:nth-child(3) { border-radius: 0 0 0 18px; } '
                     '& > div:last-child { border-radius: 0 0 18px 0; }',
              mobile='grid-template-columns: minmax(0, 1fr); & > div:first-child { border-radius: 18px 18px 0 0; } '
                     '& > div:nth-child(2), & > div:nth-child(3) { border-radius: 0; } & > div:last-child { border-radius: 0 0 18px 18px; }')
    head = div([h2(EVERY_H, 'text-align: start;', tablet='text-align: center;'),
                intro(EVERY_P, 'width: 100%; text-align: start;', tablet='text-align: center;')],
               'width: 100%; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 8%; align-items: end;',
               tablet='grid-template-columns: minmax(0, 1fr); row-gap: 14px;')
    return section([head, row], 'background-color: var(--BackGround);')


def where_section():
    sep = ' <span>•</span> '
    cities = sep.join(c if c != 'across the state' else 'Across the state' for c in CITIES)
    systems = 'Near health systems including ' + ', '.join(f'<strong>{x_}</strong>' for x_ in SYSTEMS[:-1]) + f' and <strong>{SYSTEMS[-1]}</strong>.'
    return section([
        div([p('Where We Work', 'flex: 0 0 auto; color: var(--PureWhite); font-size: 11px; font-weight: 700; letter-spacing: .1em; '
                                'text-transform: uppercase; background: rgba(255, 255, 255, 0.2); border-radius: 999px; padding: 6px 14px;'),
             p(cities, 'color: var(--PureWhite); font-size: 1.35rem; font-weight: 600; line-height: 1.4; '
                       '& span { color: rgba(255, 255, 255, 0.6); font-weight: 400; margin: 0 4px; }',
               tablet='font-size: 1.15rem; text-align: center;', mobile='font-size: 1rem;')],
            'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 18px;',
            tablet='justify-content: center; gap: 12px;'),
        p(systems, 'width: 100%; color: rgba(255, 255, 255, 0.9); font-size: 14px; line-height: 1.6; & strong { color: var(--PureWhite); font-weight: 600; }',
          tablet='text-align: center;'),
    ], 'background-color: var(--HealthGreen); gap: 10px; align-items: flex-start; padding-block-start: 26px; padding-block-end: 26px;',
        tablet='align-items: center;')


def bh_row(img_id, alt, title, kids, image_first, gsec):
    text = div([h2(title, 'text-align: start;', mobile='font-size: 1.6rem; text-align: center;')] + kids, gclasses=(G['bh-s25'], G['w-50'], G['p-0']))
    pic = div([image(img_id, alt, (G['bh-s23'] if image_first else G['bh-s26'],))], gclasses=(G['bh-s24'], G['w-50'], G['p-0']))
    return el('e-flexbox', children=[pic, text] if image_first else [text, pic], widget=False, gclasses=(G[gsec], PARENT))


PAYER_ICONS = [
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>",                                       # Medicare
    "<path d='M9 3h6v6h6v6h-6v6H9v-6H3V9h6z'/>",                                                                                # Blue Cross
    "<path d='M4 21V5l8-3 8 3v16'/><path d='M9 21v-5h6v5'/><path d='M8 8h.01M12 8h.01M16 8h.01M8 12h.01M12 12h.01M16 12h.01'/>",  # Point32Health / commercial
    "<circle cx='9' cy='8' r='3.5'/><path d='M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6'/><path d='M16 4.6a3.5 3.5 0 0 1 0 6.8'/><path d='M18 14.4c2.1.7 3.5 2.7 3.5 5.6'/>",  # state employees / marketplace
]


def payers_section():
    """Same card layout as the New York "Our Medical Billing Services in NY" section."""
    cards = []
    for k, ((title, body), icon) in enumerate(zip(PAYERS, PAYER_ICONS), 1):
        cards.append(div([
            div([div([], 'flex: 0 0 48px; width: 48px; height: 48px; border-radius: 12px; background: var(--DeepSkyBlue); position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon)} center / 24px 24px no-repeat; }}'),
                 p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between;'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'),
            p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 165%;', gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], 'position: relative; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px 28px; border-radius: 16px; '
           'background: var(--PureWhite); border: 1px solid var(--Lightgray); border-bottom: 3px solid var(--HealthGreen); '
           'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));',
               mobile='grid-template-columns: minmax(0, 1fr); gap: 16px;')
    return section([h2('Massachusetts Payers We Bill'),
                    intro(TEXTS['92ae833'], 'width: 80%; text-align: center; & a { color: var(--DeepSkyBlue); text-decoration: underline; }'),
                    grid], 'background-color: var(--AzureMist);')


def tele_section():
    kids = [p(TELE_P, '& a { color: var(--DeepSkyBlue); text-decoration: underline; }', gclasses=(G['bh-s22'], TEXT)),
            bullets(TELE_LIST),
            p(TELE_END, '', gclasses=(G['bh-s22'], TEXT))]
    return bh_row(IMG_TELE, 'Telehealth billing in Massachusetts', TELE_H, kids, True, 'bh-s69')


def dual_section():
    kids = [p(t, '', gclasses=(G['bh-s22'], TEXT)) for t in DUAL_P] + [bullets(DUAL_LIST), p(DUAL_END, '', gclasses=(G['bh-s22'], TEXT))]
    return bh_row(IMG_DUAL, 'Billing for patients with Medicare and MassHealth', DUAL_H, kids, False, 'bh-s70')


# V4 text strips rel="" on output, so external links in the page body get rel="nofollow noopener" (and a new tab) here.
LINK_JS = """<style>.elementor-widget.ma-links{display:none}</style>
<script nowprocket>
(function () {
  function run() {
    document.querySelectorAll('[data-elementor-type="wp-post"] a[href^="http"]').forEach(function (a) {
      var h = a.hostname;
      if (h && h !== location.hostname && h.indexOf('medcaremso.com') === -1) {
        a.setAttribute('rel', 'nofollow noopener');
        a.setAttribute('target', '_blank');
      }
    });
  }
  if (document.readyState !== 'loading') run(); else document.addEventListener('DOMContentLoaded', run);
})();
</script>"""


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4120)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    hero = json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {MA_HERO}}}')
    assert str(MA_HERO) in hero, 'hero image id not swapped'
    CA['d8ac86e'] = json.loads(hero.replace('Medical Billing California', 'Medical Billing Massachusetts'))

    for sec in list(CA.values()) + list(TX.values()):
        for i, t in TEXTS.items():
            try:
                set_text(find(sec, i), t)
            except IndexError:
                pass

    add_css(find(CA['d8ac86e'], '8202ebb'), 'background-color: var(--PureWhite);')   # hero form box: solid white
    ehr = TX['57e694b']
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')
    kpi = CA['ad92569']
    kpi['elements'] = [e for e in kpi['elements'] if e['id'] != '476839a']

    # payers (Texas compliance cards); its CTA box becomes the MassHealth CTA section
    pay = TX['1d90565']
    cta_box = pay['elements'].pop()
    assert cta_box['id'] == '49834db'
    ny.BUTTON['src'] = find(cta_box, 'ef30ad8')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    add_css(cta_box, 'background-color: var(--PureWhite);')
    cta = section([cta_box], 'background-color: var(--BackGround);')

    # services we provide (Texas pastel cards): paragraph -> check list
    srv = TX['f73fb14']
    for card, (title, items) in zip(find(srv, '0efbe0d')['elements'], SERVICES):
        card['elements'][0]['settings']['title']['value'] = title
        card['elements'][1] = bullets(items, css='& a { color: var(--DeepSkyBlue); text-decoration: underline; }')
        add_css(card, HOVER)
    add_css_bp(find(srv, '0efbe0d'), 'mobile_extra', 'grid-template-columns: minmax(0, 1fr); grid-template-rows: none;')

    # FAQ 6 -> 8
    acc = find(CA['d303d44'], '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    items = []
    for k, (cont, (q, ans)) in enumerate(zip(conts, FAQ)):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        items.append({'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()})
    acc['settings']['items'] = items
    acc['elements'] = conts

    # bottom CTA (Texas): its button carried another page's utm tag
    bottom = TX['b7c86b8']
    find(bottom, '249933c')['settings']['link']['value']['destination']['value'] = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
    bottom['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                               'settings': {'html': LINK_JS, '_css_classes': 'ma-links'}})

    page = [CA['d8ac86e'], kpi, tree_section(), timeline_section(ny.button('Get My Free Billing Audit')), cta, srv,
            cred_section(), payers_section(), tele_section(), dual_section(), every_section(), where_section(),
            CA['ce0a3b8'], TX['57e694b'], CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=medical-billing-[a-z-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'IPA', 'CalAIM', 'Kaiser', 'New York']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ma_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
