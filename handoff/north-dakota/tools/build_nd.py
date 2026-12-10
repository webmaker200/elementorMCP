"""Build the North Dakota state page from the content doc "Medical Billing Services in North Dakota".

Layouts follow the doc's screenshots; the copy is the doc's own text.
  hero (copy + audit form)                                 <- California d8ac86e      (image11)
  who pays for Medicaid Expansion (2 H3 + illustration)    new (BH row)               (image5)
  ND Medicaid timely filing infographic (blocks 1-7)       new, native elements       (image8)
  billing Sanford and BCBSND (copy + illustration)         <- Texas d024879           (image3)
  CTA box                                                  <- Texas 49834db           (image9)
  WSI workers' comp (copy + list + illustration)           <- Texas 0d893b1           (image2)
  specialties                                              <- California ce0a3b8      (image6)
  rural, tribal and border care (3 pastel cards)           new                        (image4)
  EHR carousel                                             <- Texas 57e694b           (image1)
  testimonials, FAQ (4)                                    <- California 5f5a6aed, d303d44
The doc has no bottom CTA copy, so the page ends with the FAQ (the external-link script rides on it).
Writes ../build/nd_data.json; deploy with deploy_nd.py.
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
SLUG = 'medical-billing-north-dakota'
M = 'https://www.medcaremso.com/'
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
ND_HERO = 376853          # placeholder until a North Dakota banner is uploaded
ND_THUMB = None
WHO_IMG = 387073          # billing team illustration
PAYER_IMG = 390009        # provider / payer handshake illustration (Texas d024879)
WSI_IMG = 390015          # insurance umbrella illustration

TITLE = 'Medical Billing Services in North Dakota'
DESC = ("Medical billing services in North Dakota for Medicaid's 180-day filing limit, BCBSND Expansion claims, "
        "Sanford state employee plans and WSI workers' comp.")
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'
ALL_BP = ('desktop', 'tablet', 'mobile_extra', 'mobile')
h3, small, white, check_dot = nh.h3, nh.small, nh.white, nh.check_dot
RED = '#C0392B'

# ---------------------------------------------------------------- copy (content doc, verbatim)
TEXTS = {
    '9e08573': 'Medical Billing Services in North Dakota',
    '5813535': "North Dakota's payer market is small but there are strict rules that govern the billing rules. For Medicaid, the practices have 180 days to file a claim. Medicaid Expansion members are not billed to the state but a private plan. The large group market is covered by two insurers, Blue Cross Blue Shield of North Dakota and Sanford Health Plan. The work injury claims have their own route and they go to the state fund. MedCare MSO helps medical practices in North Dakota submit claims on time and to the right payer.",
    # BCBSND / Sanford (Texas d024879)
    '4841009': 'Billing Sanford and BCBSND Claims in North Dakota',
    # CTA box (Texas 49834db)
    'ed5af0a': 'Medical Billing Services for North Dakota Practices',
    '03c921a': 'Short filing windows and a two-insurer market leave little room for rework. MedCare MSO reviews your Medicaid aging, payer mix and denial patterns, then shows you where claims are slowing down.',
    'ef30ad8': 'Request a Free Billing Review',
    # WSI (Texas 0d893b1)
    'e4752f1': 'WSI Workers’ Comp Medical Billing in North Dakota',
    '62d40b9': 'Workforce Safety and Insurance (WSI) is the state fund that pays for the workers’ compensation. WSI is an employer-funded, no-fault state fund which means it caters to injury claims regardless of who was responsible for the injury. As a medical billing company in North Dakota, we keep checking these claims, find errors, and keep the revenue cycle of practices smooth. How WSI billing works:',
    'a9838b4': 'EHR Flexible Billing Solutions in North Dakota',
    '8c643c4': 'FAQs',
}

WHO_H = 'Who Pays for Medicaid Expansion Patients <span>in North Dakota?</span>'
WHO_P = 'The state of North Dakota has two tracks for Medicaid. Each track is based on its own rules and different paths.'
WHO = [
    ('Medicaid Expansion', 'The low-income adults from the age of 19 to 64 are covered by Medicaid Expansion. A private insurance carrier called Sanford Health Plan managed these claims but since January 1, 2022, Blue Cross Blue Shield of North Dakota (BCBSND) has managed Medicaid Expansion claims under its own rules. These claims are not managed by the claim systems of the state.'),
    ('Traditional Medicaid', 'Children, pregnant women, people having disabilities and other groups come under the umbrella of traditional Medicaid. The state pays the claims directly, fee-for-service, through the ND Health Enterprise MMIS. For young adults, the insurance must be checked carefully as the 19 and 20-year old were moved from Expansion to traditional Medicaid. Any claim on the wrong track is rejected and it needs to be sent again after correction.'),
]

TF_EYEBROW = 'ND Medicaid Timely Filing'
TF_H = 'Why Is ND Medicaid Timely Filing Only 180 Days?'
TF_P = 'Many state Medicaid programs give you a year. North Dakota gives you half that for first-time claims. The limit is set in the ND Medicaid Billing and Policy Manual, and the clock counts from the date of service, not from when coding is finished.'
TF_SHORT = ('<strong>Short answer:</strong> ND Medicaid must <strong>receive</strong> an original claim within <strong>180 days</strong> of the date of service. '
            'Claims with other insurance get <strong>365 days</strong>. Medicare crossovers get <strong>180 days from the Medicare EOB date</strong>.')
CHART_H = 'Every ND Medicaid filing deadline on one scale'
CHART_P = 'Bars show days allowed. Watch the starting point: most clocks start at the date of service, but not all.'
BARS = [   # (label, small text, days, bar text, dark, crossover)
    ('Original claim', 'Medicaid primary · starts at date of service', 180, '180 days', False, False),
    ('Claim with third-party payment', 'Other insurance paid first · starts at date of service', 365, "365 days · include the other payer's payment info", True, False),
    ('Medicare crossover', 'Starts at the Medicare EOB date', 180, 'Submit by day 180', False, True),
    ('Replacement, resubmission or void', 'Original must have been on time · starts at date of service', 365, '365 days · include the original TCN and RA date', True, False),
    ('Retroactive member eligibility', 'Starts at the eligibility determination', 180, '180 days', False, False),
    ('Newly enrolled provider', 'Starts when retro provider eligibility is authorized', 180, '180 days · keep the letter', False, False),
]
STRIP = [('Date of service', 'Jan 10', 'Patient visit'), ('180-day clock running', None, None),
         ('Last safe day', 'Jul 9', 'ND Medicaid must receive it'), ('Too late without an override', None, None),
         ('Crossovers', '60–90 days', 'Typical Medicare crossover time')]
PROOF_H = 'Proving you filed on time'
PROOF_P = 'If a claim is questioned, ND Medicaid looks for outside proof, not your own records.'
PROOF_OK = ['TCN and remittance advice (RA) date from the earlier claim', 'Medicare or other insurer EOB', 'Retroactive eligibility letter',
            'Returned claim with a date stamp']
PROOF_NO = ['Your own office or billing system reports', 'A claim already denied for timely filing', 'A note saying the claims were held']
TRAP_LABEL = 'The holding trap'
TRAP_H = 'Holding claims doesn\'t pause the clock'
TRAP_P = ("Some offices stop billing while a provider's enrollment is being added or updated. ND Medicaid says holding claims during an enrollment "
          "change does <strong>not</strong> extend timely filing. The 180 days keep counting from each date of service, so a two-month enrollment "
          "delay can use up a third of your window.")
OVR_H = 'Missed the deadline? The override route'
OVR_P = "Late claims can only be reviewed through ND Medicaid's Timely Filing Override Request Form."
OVR_STEPS = ['Fill in the Timely Filing Override Request Form.',
             'Attach the proof that shows why the claim is late, such as an EOB or retro eligibility letter.',
             "Send it to ND Medicaid and track the decision with the claim's TCN."]
OVR_PANEL_H = "Reasons ND Medicaid won't consider"
OVR_CHIPS = ['Incorrect member ID or name', 'Rejected claims', 'Provider system errors', 'Staff or human errors']
OVR_PANEL_P = 'Because these reasons are ruled out, the best fix is catching the deadline before it passes.'
TF_CLOSE = 'MedCare MSO tracks the <strong>180-day clock</strong> on every open ND Medicaid claim and flags aging claims before the deadline.'
TF_SOURCE = 'Source: North Dakota Medicaid Billing and Policy Manual, Timely Filing (updated October 2025).'

PAYERS_PS = [
    'The patients who have private insurance in the state of North Dakota are mostly covered by Blue Cross Blue Shield of North Dakota (BCBSND) or Sanford Health Plan. According to the data of Kaiser Family Foundation (KFF), BCBSND has about 50% of the large group market and 46% belongs to Sanford Health Plan. But there is something more important than this data which is when to bill BCBSND and when to bill Sanford.',
    "If the patient has a BCBSND insurance plan or the patient is on Medicaid Expansion (adults from the age of 19 to 64), you bill to the BCBSND. A clean electronic claim is paid within 30 days as per BCBSND's policy, unless the provider contract says otherwise. Now, when to bill Sanford? If the patient has a Sanford Health Plan insurance plan, you bill Sanford. In another case, if the patient is a state employee or retiree of North Dakota, the plan is called NDPERS Dakota Plan, but the claims are processed by Sanford, so you bill Sanford in this case.",
    'We help medical practices submit accurate claims to the right payer and keep checking for mistakes. Some common mistakes are: the insurance card has the company name, but that name is not the payer always. For instance, NDPERS Dakota Plan on the card, Sanford pays in this case. Our medical billing company in North Dakota checks exactly who is going to pay for the claim to send it on the accurate route.',
]

WSI_LIST = ['The fee schedule of WSI is its own and the fees are non-negotiable. The fee schedule is followed.',
            'If a worker covered by North Dakota WSI is treated in another state, the fee schedule of North Dakota still applies.',
            'If the patient needs therapy, there is a referral required when the primary treating provider is not a physical therapist.',
            'WSI is the only payer for the workers’ comp claims, so there is a need to create and submit accurate claims in the first go.']

RURAL_H = 'Rural and Tribal Medical Billing Services <span>in North Dakota</span>'
RURAL_P = 'Different rules govern the payment mechanism for rural hospitals and tribal clinics in the state of North Dakota. This state has 37 Critical Access Hospitals and two Indian Health Service units. Outsourcing medical billing services in North Dakota helps providers to work with experts who are well-versed with the ND rules.'
RURAL = [
    ('Rural Care', 'As far as general acute care hospitals are concerned, North Dakota has 47 general acute care hospitals and 37 Critical Access Hospitals. Most hospitals are paid a fixed price by Medicare regardless of what the treatment actually costs. Critical Access Hospitals are paid based on their costs: Medicare sends estimated payments during the year. When the year ends, the hospitals send a cost report to Medicare about the details of spending, and Medicare takes back or pays the difference. Patients are referred to large health centers by rural hospitals and clinics. Sanford in Fargo and Bismarck, Essentia Fargo, CommonSpirit, Altru in Grand Forks and Trinity in Minot are some examples. A patient is checked at a rural center and referred to a larger health center in the same week at times. In this case, referral and authorization details must be documented with the medical claim.',
     "<path d='M4 21V7l8-4 8 4v14'/><path d='M12 8v6M9 11h6'/><path d='M4 21h16'/>"),
    ('Tribal Care', 'There are two Indian Health Service units in North Dakota. A separate billing policy is followed by North Dakota Medicaid for IHS facilities. The same policy covers tribal health programs that run under the Indian Self-Determination and Education Assistance Act, and tribal FQHCs. These sites are paid one all-inclusive rate per visit instead of a separate fee based on codes.',
     "<path d='M3 10.5L12 4l9 6.5'/><path d='M5 9.5V20h14V9.5'/><path d='M10 20v-5h4v5'/>"),
    ('Border Care', 'Many patients in North Dakota are treated in Minnesota, South Dakota or the state of Montana. If the healthcare provider is more than 50 miles away from the state border, it is considered out of state according to North Dakota Medicaid rules. For referrals to the providers out of the state, prior authorization is needed and if the service is available in North Dakota, ND Medicaid won’t enroll them.',
     "<path d='M12 21s-6-5.3-6-11a6 6 0 0 1 12 0c0 5.7-6 11-6 11z'/><circle cx='12' cy='10' r='2.2'/>"),
]

FAQ = [
    ('Who is the Medicare contractor for North Dakota?', 'Noridian Healthcare Solutions is the Medicare Administrative Contractor in North Dakota and it processes Medicare Part A and Part B claims. This comes under the Jurisdiction F. Noridian was awarded the contract in August 2025 again.'),
    ('How do I enroll as a North Dakota Medicaid provider?', 'You need to apply online on the ND Health Enterprise MMIS portal. The enrollments are processed by Noridian. At least every five years, there is a need to revalidate the enrollment.'),
    ('Can out-of-state providers bill North Dakota Medicaid?', 'Healthcare providers who are more than 50 miles away from the border are considered out of the state. For these providers, referrals and prior authorizations are required. Also, ND Medicaid only enrolls these providers if the service is not available in North Dakota.'),
    ('Which Medicare Advantage plans serve dual-eligible patients in North Dakota?', 'For 2026, Medica, Sanford Health Plan and UnitedHealthcare offer Dual Eligible Special Needs Plans in North Dakota. Medicaid becomes the secondary payer on these claims.'),
]


# ---------------------------------------------------------------- sections
def body(t, **bp):
    return p(t, 'color: var(--DarkGray); line-height: 170%; ' + LINKS, gclasses=(TEXT,), **bp)


def who_section():
    text = div([d for t, b in WHO for d in (h3(t, 'font-size: 1.3rem; font-weight: 500;'), body(b))],
               'display: flex; flex-direction: column; gap: 14px;', gclasses=(G['bh-s25'], G['w-50'], G['p-0']))
    pic = div([image(WHO_IMG, 'North Dakota Medicaid Expansion and traditional Medicaid billing', (G['bh-s26'],))],
              gclasses=(G['bh-s24'], G['w-50'], G['p-0']))
    row = div([text, pic], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 5rem;',
              tablet='gap: 3rem;', mobile_extra='flex-direction: column;')
    return section([h2(WHO_H), intro(WHO_P, 'width: 70%; text-align: center;'), row], 'background-color: var(--BackGround);')


def infographic_section():
    # block 1: ring + heading
    ring = div([p('180', f'color: {NAVY}; font-size: 4rem; font-weight: 700; line-height: 1;', mobile='font-size: 3.2rem;'),
                p('days from the date of service', 'color: var(--DarkGray); font-size: 13px; line-height: 1.3;'),
                p('About half of a 365-day year', 'color: var(--DeepSkyBlue); font-size: 12.5px; font-weight: 600; line-height: 1.3;')],
               'flex: 0 0 240px; width: 240px; height: 240px; border-radius: 50%; display: flex; flex-direction: column; align-items: center; '
               'justify-content: center; gap: 6px; text-align: center; padding: 0 34px; '
               'background: radial-gradient(closest-side, #ffffff 78%, transparent 79%), conic-gradient(var(--DeepSkyBlue) 0 49.3%, var(--AzureMist) 49.3% 100%);',
               mobile='flex-basis: 200px; width: 200px; height: 200px; padding: 0 26px;')
    head = div([p(TF_EYEBROW, f'{LABEL} color: var(--HealthGreen);'),
                h(TF_H, 'h2', f'color: {NAVY}; font-size: 2.1rem; font-weight: 600; line-height: 1.25;', tablet='font-size: 1.7rem;'),
                small(TF_P, 'font-size: 15.5px;'),
                p(TF_SHORT, f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; padding: 16px 20px; border-radius: 0 12px 12px 0; '
                            f'background: var(--AzureMist); border-left: 4px solid var(--HealthGreen); & strong {{ color: {NAVY}; font-weight: 600; }}')],
               'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 12px;')
    b1 = div([ring, head], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 48px;',
             tablet='flex-direction: column; gap: 24px; text-align: left;')

    # block 2: bar chart
    LBL = 'flex: 0 0 30%; width: 30%; display: flex; flex-direction: column; gap: 2px;'
    scale = div([div([], LBL), div([div([p(s, 'color: #8A97A6; font-size: 11px;')],
                                        f'position: absolute; width: auto; left: {k * 25}%; transform: translateX({0 if k == 0 else (-100 if k == 4 else -50)}%);')
                                    for k, s in enumerate(['0', '90', '180', '270', '365'])],
                                   'flex: 1 1 0; position: relative; height: 18px;')],
                'width: 100%; display: flex; flex-direction: row; gap: 20px;', mobile_extra='display: none;')
    rows = []
    for label, sub, days, txt, dark, cross in BARS:
        pct = round(days / 365 * 100, 1)
        if cross:
            bar = div([div([p('Wait 60 days', f'color: {NAVY}; font-size: 12px; font-weight: 600; white-space: nowrap;')],
                           'position: absolute; left: 0; top: 0; bottom: 0; width: 16.4%; display: flex; align-items: center; padding: 0 8px; '
                           'border-radius: 6px 0 0 6px; background: repeating-linear-gradient(135deg, var(--LightSkyBlue) 0 6px, var(--AzureMist) 6px 12px);',
                           mobile_extra='width: 38%;'),
                       div([p(txt, 'color: var(--PureWhite); font-size: 12px; font-weight: 600; white-space: nowrap;')],
                           'position: absolute; left: 16.4%; top: 0; bottom: 0; width: 32.9%; display: flex; align-items: center; padding: 0 10px; '
                           'border-radius: 0 6px 6px 0; background: var(--DeepSkyBlue);', mobile_extra='left: 38%; width: 62%;')],
                      'position: relative; width: 100%; height: 30px;')
        else:
            bar = div([div([p(txt, 'color: var(--PureWhite); font-size: 12px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;')],
                           f'width: {pct}%; height: 30px; display: flex; align-items: center; padding: 0 10px; border-radius: 6px; '
                           f'background: {NAVY if dark else "var(--DeepSkyBlue)"};', mobile_extra='min-width: 100%;' if dark else '')],
                      'width: 100%;')
        track = div([bar], 'flex: 1 1 0; min-width: 0; padding: 4px 0; '
                           'background: linear-gradient(90deg, transparent calc(25% - 1px), var(--Lightgray) 25%, transparent calc(25% + 1px), '
                           'transparent calc(50% - 1px), var(--Lightgray) 50%, transparent calc(50% + 1px), transparent calc(75% - 1px), '
                           'var(--Lightgray) 75%, transparent calc(75% + 1px));', mobile_extra='width: 100%; flex: none; background: none;')
        rows.append(div([div([p(label, f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.35;'),
                              p(sub, 'color: var(--DarkGray); font-size: 13px; line-height: 1.45;')], LBL, mobile_extra='width: 100%; flex: none;'),
                         track],
                        'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 20px; padding: 14px 0; '
                        'border-top: 1px solid var(--Lightgray);', mobile_extra='flex-direction: column; align-items: stretch; gap: 8px;'))
    b2 = div([h(CHART_H, 'h3', f'color: {NAVY}; font-size: 1.35rem; font-weight: 600; line-height: 1.3;'),
              p(CHART_P, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6; margin-bottom: 10px;'), scale] + rows,
             'width: 100%; display: flex; flex-direction: column; gap: 4px;')

    # block 3: example strip
    items = []
    for lbl, big, sm in STRIP:
        if big is None:
            items.append(div([p(lbl, 'color: rgba(255, 255, 255, 0.8); font-size: 12.5px; text-align: center;'),
                              div([], 'width: 100%; height: 2px; background: var(--HealthGreen);')],
                             'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 6px; align-items: center;',
                             mobile_extra='display: none;'))
        else:
            items.append(div([p(lbl, f'{LABEL} color: var(--HealthGreen);'),
                              white(p(big, 'font-size: 1.6rem; font-weight: 700; line-height: 1.1;')),
                              p(sm, 'color: rgba(255, 255, 255, 0.8); font-size: 13px;')],
                             'flex: 0 0 auto; width: auto; display: flex; flex-direction: column; gap: 4px;'))
    b3 = div(items, f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 22px; padding: 24px 28px; border-radius: 14px; '
                    f'background: {NAVY};', mobile_extra='flex-direction: column; align-items: flex-start; gap: 16px;')

    # block 4: proof columns
    def plist(items_, ok):
        return div([div([check_dot() if ok else div([p('✕', 'color: #fff; font-size: 11px; font-weight: 700; line-height: 22px; text-align: center;')],
                                                    f'flex: 0 0 22px; width: 22px; height: 22px; border-radius: 50%; background: {RED};'),
                         p(t, 'color: var(--DarkGray); font-size: 14.5px; line-height: 1.5;')],
                        'display: flex; flex-direction: row; align-items: center; gap: 10px; padding: 10px 0; border-bottom: 1px solid var(--Lightgray);')
                    for t in items_], 'display: flex; flex-direction: column;')
    cols = div([div([p('Accepted as proof', 'color: var(--HealthGreen); font-size: 15px; font-weight: 600;'), plist(PROOF_OK, True)],
                    'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px; padding: 22px 24px 10px 0;',
                    mobile_extra='padding-right: 0;'),
                div([p('Not accepted', f'color: {RED}; font-size: 15px; font-weight: 600;'), plist(PROOF_NO, False)],
                    'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px; padding: 22px 0 10px 24px; '
                    'border-left: 1px solid var(--Lightgray);', mobile_extra='padding-left: 0; border-left: 0;')],
               'width: 100%; display: flex; flex-direction: row; border-top: 3px solid var(--DeepSkyBlue);', mobile_extra='flex-direction: column;')
    b4 = div([h(PROOF_H, 'h3', f'color: {NAVY}; font-size: 1.35rem; font-weight: 600; line-height: 1.3;'),
              p(PROOF_P, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6; margin-bottom: 8px;'), cols],
             'width: 100%; display: flex; flex-direction: column; gap: 4px;')

    # block 5: warning box
    b5 = div([div([div([], 'width: 22px; height: 26px; border-left: 7px solid var(--Mustard); border-right: 7px solid var(--Mustard);'),
                   p(TRAP_LABEL, 'color: #9A6A0C; font-size: 13px; font-weight: 600; text-align: center; line-height: 1.3;')],
                  'flex: 0 0 110px; display: flex; flex-direction: column; align-items: center; gap: 8px;', mobile_extra='flex: 0 0 auto;'),
              div([h(TRAP_H, 'h3', f'color: {NAVY}; font-size: 1.2rem; font-weight: 600; line-height: 1.35;'),
                   p(TRAP_P, f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; & strong {{ color: {NAVY}; }}')],
                  'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
             'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 20px; padding: 26px 28px; border-radius: 14px; '
             'background: var(--LightYellowBG); border: 2px dashed var(--Mustard);', mobile_extra='flex-direction: column; text-align: center;')

    # block 6: override
    steps = div([div([p(str(k), 'flex: 0 0 auto; width: 30px; height: 30px; border-radius: 8px; background: var(--DeepSkyBlue); color: #fff; '
                                'display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700;'),
                      p(t, 'color: var(--DarkGray); font-size: 15px; line-height: 1.55;')],
                     'display: flex; flex-direction: row; align-items: flex-start; gap: 12px;') for k, t in enumerate(OVR_STEPS, 1)],
                'display: flex; flex-direction: column; gap: 14px;')
    left = div([h(OVR_H, 'h3', f'color: {NAVY}; font-size: 1.35rem; font-weight: 600; line-height: 1.3;'),
                p(OVR_P, 'color: var(--DarkGray); font-size: 15px; line-height: 1.6;'), steps],
               'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 14px;')
    chips = div([p(c, f'color: {NAVY}; font-size: 13px; padding: 6px 14px; border-radius: 999px; background: #fff; border: 1px solid var(--Lightgray);')
                 for c in OVR_CHIPS], 'display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px;')
    panel = div([p(OVR_PANEL_H, f'color: {NAVY}; font-size: 15px; font-weight: 600;'), chips,
                 p(OVR_PANEL_P, 'color: var(--DarkGray); font-size: 14px; line-height: 1.6;')],
                'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 14px; padding: 24px; border-radius: 14px; background: var(--LightSkyBlue);')
    b6 = div([left, panel], 'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 40px;',
             tablet='flex-direction: column; gap: 24px;')

    # block 7: closing
    b7 = div([p(TF_CLOSE, f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.6; text-align: center; '
                          '& strong { color: var(--HealthGreen); }'),
              p(TF_SOURCE, 'color: #8A97A6; font-size: 12.5px; text-align: center;')],
             'width: 100%; display: flex; flex-direction: column; gap: 8px; align-items: center;')
    wrap = div([b1, b2, b3, b4, b5, b6, b7], 'width: 100%; max-width: 1100px; display: flex; flex-direction: column; gap: 44px;')
    return section([wrap], 'background-color: var(--PureWhite);')


def rural_section():
    """Rural Care full width on top (text in two columns), Tribal and Border Care side by side below."""
    cards = []
    for k, ((t, b, icon), (bgc, accent)) in enumerate(zip(RURAL, me.PASTEL)):
        wide = k == 0
        text = small(b, 'column-count: 2; column-gap: 40px;' if wide else '', tablet='column-count: 1;')
        head = (div([me.icon_tile(icon, accent, 48), h3(t, 'font-size: 1.25rem;')], 'display: flex; flex-direction: row; align-items: center; gap: 14px;')
                if wide else None)
        kids = [head, text] if wide else [me.icon_tile(icon, accent, 48), h3(t, 'font-size: 1.25rem;'), text]
        cards.append(div(kids, f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px 26px; border-radius: 20px; background: {bgc}; '
                               f'border-top: 4px solid {accent}; ' + HOVER + (' grid-column: 1 / -1;' if wide else ''),
                         mobile='padding: 22px 20px;'))
    g = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
            mobile_extra='grid-template-columns: minmax(0, 1fr);')
    return section([h2(RURAL_H), intro(RURAL_P, 'width: 80%; text-align: center;'), g], 'background-color: var(--PureWhite);')


# ---------------------------------------------------------------- build
def build(ca, tx):
    random.seed(4130)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {ND_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing North Dakota'))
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

    # BCBSND / Sanford: Texas copy + handshake illustration, three paragraphs, no button
    pay = TX['d024879']
    col = find(pay, '1c2f452')
    col['elements'] = [find(pay, '4841009')] + [body(t) for t in PAYERS_PS]
    add_css(col, 'display: flex; flex-direction: column; gap: 14px;')
    add_css(pay, 'background-color: var(--AzureMist);')   # same light blue as the CTA below it

    cta_box = find(TX['1d90565'], '49834db')
    find(cta_box, 'ef30ad8')['settings']['link']['value']['destination']['value'] = DEMO
    add_css(cta_box, 'background-color: var(--PureWhite);')
    add_css_bp(cta_box, 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(cta_box, 'mobile', 'width: 100%; background-image: none;')
    cta = section([cta_box], 'background-color: var(--AzureMist);')

    # WSI: Texas illustration + copy, list of how WSI billing works
    wsi = TX['0d893b1']
    col = find(wsi, '08d7371')
    col['elements'] = [find(wsi, 'e4752f1'), find(wsi, '62d40b9'), bullets(WSI_LIST)]
    add_css(col, 'display: flex; flex-direction: column; gap: 16px;')
    pic = find(wsi, 'f784443')
    pic['settings']['image']['value']['src']['value']['id']['value'] = WSI_IMG
    add_css(wsi, 'background-color: var(--PureWhite);')

    add_css(CA['ce0a3b8'], 'background-color: var(--BackGround);')

    ehr = TX['57e694b']
    find(ehr, 'ec88f6c')['settings']['slides_to_show'] = '5'   # 5 logos per view on desktop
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
                            'settings': {'html': LINK_JS.replace('ma-links', 'nd-links'), '_css_classes': 'nd-links'}})

    page = [CA['d8ac86e'], who_section(), infographic_section(), pay, cta, wsi, CA['ce0a3b8'], rural_section(), ehr,
            CA['5f5a6aed'], faq]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Wisconsin', 'Maine', 'Hampshire', 'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'nd_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
