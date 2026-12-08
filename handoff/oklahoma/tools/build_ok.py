"""Build the Oklahoma state page from the content doc "Medical Billing Services in Oklahoma".

Sections follow the doc's screenshots:
  hero (copy + audit form; no button, per client)   <- California d8ac86e
  KPIs (4) + "Find Out What's Holding Up..." box      <- Texas d2e03a9 (KPI grid + callback box), doc image5/8
  outsourced services (8 icon boxes, 2 per row)       <- Texas 0497ce3, image2
  prompt pay / filing / refund rules (4) + CTA box    <- Texas 1d90565, image3
  five SoonerCare / SoonerSelect steps                blue step band (Alaska medicaid layout, from Alabama), image1
  rural and tribal encounter billing (3)              <- Texas c8217cf (icon list + photo), image11
  specialties carousel (6, linked)                    <- Alabama 1d236f4 + b7cc19d nested carousel, image4
  six-step process                                    <- Alabama 3779db1 numbered cards, image7
  EHR carousel (+ intro)                              <- Texas 57e694b
  reasons to move (check list + photo)                <- Kansas e18fdb1 (as on Alaska)
  testimonials, FAQ (7), bottom CTA                   <- California 5f5a6aed, d303d44; Texas b7c86b8

No new global classes: sections use parent-container, H2 specialties-heading, body copy global-text.
Writes ../build/ok_data.json; deploy with deploy_ok.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'alaska'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, NAVY, TEXT, add_css_bp, div, h, intro, p, stroke_icon  # noqa: E402
from build_ma import LINK_JS, a, x  # noqa: E402
import build_ak as ak  # noqa: E402

CA_ID, TX_ID, AL_ID, KS_ID = 386954, 386960, 411310, 412021
SLUG = 'medical-billing-oklahoma'
M = 'https://medcaremso.com/'
DEMO = f'{M}request-demo/?utm_source={SLUG}'
OK_HERO = 376853          # placeholder until the Oklahoma banner is in the Media Library
OK_THUMB = None
WHY_IMG = 412384           # medcare-doctor-blue-curve-transparent.webp (800x900), uploaded by the client

TITLE = 'Medical Billing Services in Oklahoma | MedCare MSO'
DESC = 'Are you looking for a medical billing company in Oklahoma? MedCare MSO bills SoonerSelect, Novitas Medicare and BCBSOK. Get a free Oklahoma revenue audit.'

# ---------------------------------------------------------------- copy (content doc)
TEXTS = {
    # hero (California + Texas button)
    '9e08573': 'Medical Billing Services in Oklahoma That Collect What Payers Owe',
    '5813535': 'MedCare MSO offers reliable medical billing services in Oklahoma, serving tribal health programs, physician groups, rural health clinics, critical access hospitals and specialty health practices. Our professional billing team handles the claims from SoonerCare, all three SoonerSelect plans, Medicare (Novitas) and commercial plans (BCBSOK). We keep track of each payer’s filing and payment deadline, specifically the two set by Oklahoma state law. We follow up in case of payment delay. Or if there is a denial, our team efficiently works to resolve it. You only pay the percentage of what we collect.',
    '2298cbb': 'Book a Free Billing Audit',
    # KPIs + callback box (Texas d2e03a9)
    '4723a59': 'The Numbers Behind Cleaner Oklahoma Claims',
    '88f9a76': 'Find Out What’s Holding Up Your Claims',
    'd3ae281': 'We’ll look at your recent claims and show you where the money is stuck. You can also call us at <a href="tel:8006406409">800-640-6409</a>.',
    'bbcf569': 'Book a Free Billing Audit',
    # outsourced (Texas 0497ce3)
    '982952f': 'What Outsourced Medical Billing Services in Oklahoma Cover',
    '798352e': 'When you outsource billing to MedCare MSO, one team runs your revenue cycle management start to finish. Every service below is built around the payers Oklahoma practices bill most.',
    # laws (Texas 1d90565)
    '5ef1b33': 'Oklahoma Prompt Pay, Filing and Refund Rules We Track',
    '92ae833': 'In Oklahoma, insurers have 30 days to pay a clean electronic claim and 45 days to pay a paper one. SoonerSelect plans face a tight rule and must pay 90% of clean claims within 14 days. We track both deadlines for you.',
    'ed5af0a': 'Book a Free Oklahoma Claims Review',
    '03c921a': 'Some of your claims may already be close to a deadline. We’ll review them and show you what Oklahoma payers still owe.',
    'ef30ad8': 'Book a Free Review',
    # rural / tribal (Texas c8217cf)
    'c34a0b8': 'Encounter-Based Billing for Rural and Tribal Oklahoma',
    '967b148': 'About a third of Oklahomans live outside a metro area. For them, the nearest care is often a critical access hospital, a rural health clinic or a tribal health program.',
    # specialties (Alabama 1d236f4)
    'c292601': 'A Medical Billing Company in Oklahoma Built Around Your Specialty',
    'bf3e60d': 'What you bill and who you bill depend on the kind of practice you run. These are the Oklahoma practices we work with most.',
    # process (Alabama 3779db1)
    'bdce08a': 'From Free Audit to Monthly Report: Our Oklahoma Medical Billing Process',
    'f4ce75d': 'Starting from reviewing unpaid claims to tracking what you collect every month, here’s how we handle your Oklahoma medical billing.',
    # EHR (Texas)
    'a9838b4': 'EHR and Practice Management Systems We Work In',
    # FAQ (California)
    '8c643c4': 'Frequently Asked Questions',
    # bottom CTA (Texas)
    '497cf92': 'Ready to Get Paid Faster by Oklahoma Payers?',
    '58b14ce': 'Send us your recent claims. We’ll show you which SoonerCare, Medicare and commercial payments have stalled and which deadlines are coming up. Then we’ll tell you what it takes to collect. We work with practices in Oklahoma City, Tulsa, Norman, Broken Arrow, Lawton, Edmond and rural towns statewide.',
    '249933c': 'Book a Free Billing Audit',
}
KPIS = [('96%', 'Net Collection Ratio'), ('98.5%', 'First-Pass Clean Claim Rate'), ('35%', 'Average Revenue Increase'), ('50+', 'Specialties Served')]

SERVICES = [
    ('far fa-check-circle', 'Eligibility and SoonerSelect Plan Verification', 'Wrong-plan claims deny. Our eligibility verification confirms SoonerCare status before each visit and whether the member uses Aetna Better Health, Humana Healthy Horizons or Oklahoma Complete Health.'),
    ('far fa-clipboard', 'Prior Authorization for Oklahoma Payers', 'Prior authorization rules differ across SoonerSelect plans, BCBSOK and Medicare Advantage. We send complete requests the first time. A SoonerSelect plan then has 72 hours to decide an urgent one.'),
    ('far fa-file-code', 'Medical Billing and Coding for Oklahoma Practices', 'Certified coders assign CPT, ICD-10 and modifiers from your documentation, then check them against OHCA rules for SoonerCare and each commercial payer’s policy. Our ' + a(M + 'ai-eco-system/ai-medical-coding/', 'AI medical coding') + ' tools support that review.'),
    ('far fa-paper-plane', 'Claim Scrubbing and Submission', 'After charge entry, claim scrubbing catches coding and data errors so first-pass acceptance stays high. Claims then go to OHCA, the member’s SoonerSelect plan, Novitas or a clearinghouse for commercial payers.'),
    ('far fa-money-bill-alt', 'Payment Posting and Underpayment Recovery', 'We post each payment against your fee schedule and flag underpayments and late payments. Commercial insurers have 30 days for clean electronic claims. SoonerSelect plans must pay 90% of clean claims within 14 days.'),
    ('far fa-edit', 'Denial Management and Appeals', 'Our ' + a(M + 'services/denial-management-services/', 'denial management') + ' team groups claim denials by payer and reason code, then fixes the cause. Appeals go out on time, including inside the six months SoonerSelect plans allow after a denial.'),
    ('far fa-clock', 'A/R Follow-Up and Recovery', 'We work accounts receivable by age and dollar value. SoonerCare claims close to the 12-month resubmission limit come first. Anything older than 120 days moves to our ' + a(M + 'ar-recovery-services/', 'AR recovery') + ' team.'),
    ('far fa-id-card', 'Credentialing and SoonerCare Enrollment', 'Provider enrollment starts with OHCA. You then sign a contract with each SoonerSelect plan, but credentialing happens once through a shared process. We keep your CAQH, PECOS and Oklahoma license records current.'),
]

LAWS = [
    ('30- and 45-Day Prompt Payment Under 36 O.S. § 1219', 'Under ' + x('https://oid.ok.gov/consumers/insurance-basics/prompt-pay-information', '36 O.S. § 1219') + ', the 30- and 45-day clocks start when the insurer receives a clean claim. If the claim has a defect, the insurer has 30 days to explain it in writing. Late payments earn 10% simple interest a year. Self-funded ERISA plans fall outside this law.'),
    ('6-Month SoonerCare Filing Limit', 'SoonerCare claims must be filed within six months of the date of service under ' + x('https://www.oklahoma.gov/ohca/policies-and-rules/xpolicy/medical-providers-fee-for-service/general-provider-policies/general-scope-and-administration/timely-filing-limitation.html', 'OAC 317:30-3-11') + ', and SoonerSelect plans use the same timely filing window. A denied claim can be resubmitted, but only within 12 months of the date of service. We work claims close to either limit first.'),
    ('12-Month Limit on Insurer Refund Requests', 'Oklahoma law lists it as an unfair claim settlement practice when an insurer asks a provider to refund a claim more than 12 months after paying it. ' + x('https://www.oklegislature.gov/cf_pdf/2025-26%20ENR/SB/SB1050%20ENR.PDF', 'SB 1050') + ' cut that window from 18 months on November 1, 2025, with exceptions. We check the payment date on every refund request.'),
    ('Surprise Billing and Telehealth Rules in Oklahoma', 'Oklahoma hasn’t passed its own surprise billing law, so the federal ' + x('https://www.oid.ok.gov/nsa/', 'No Surprises Act') + ' applies and CMS enforces it here. Telehealth is different. ' + x('https://oklegislature.gov/cf_pdf/2021-22%20ENR/SB/SB674%20ENR.PDF', 'SB 674') + ' requires insurers to pay for telemedicine on the same basis as in-person care, at no lower rate. Our telehealth billing holds payers to that.'),
]

STEPS_H = 'Five Steps to Getting Paid by <span>SoonerCare and SoonerSelect</span>'
STEPS_P = 'Since April 1, 2024, ' + x('https://oklahoma.gov/ohca/soonerselect/about', 'SoonerSelect') + ' has covered most SoonerCare members through managed care. Getting paid now takes five steps, and missing any one of them holds up the claim.'
STEPS = [
    ('Enroll With OHCA as a SoonerCare Provider', 'Every provider who sees SoonerCare members needs an OHCA provider contract first, even if every patient they see is in a SoonerSelect plan. OHCA has said a contracting backlog is slowing SoonerSelect credentialing. We send complete applications and follow each one until it’s approved.'),
    ('Contract With Each SoonerSelect Plan, Credential Once', 'SoonerSelect has three health plans. Aetna Better Health of Oklahoma, Humana Healthy Horizons in Oklahoma and Oklahoma Complete Health each need their own contract, and Oklahoma Complete Health also covers children in foster care. Credentialing though runs once through a consolidated process. We handle both.'),
    ('Verify Plan Enrollment Before Every Visit', 'Members can switch plans every spring during open enrollment. American Indian and Alaska Native members can join a plan or stay in fee-for-service SoonerCare. From January 1, 2027, ' + x('https://oklahoma.gov/ohca/workrequirements', 'work requirements') + ' for expansion adults add another way coverage can lapse, so we check eligibility before every appointment.'),
    ('Send the Claim to the Right Payer', 'SoonerSelect claims go to the member’s plan, not to OHCA. Fee-for-service SoonerCare claims go to OHCA, and that includes American Indian and Alaska Native members who stayed out of SoonerSelect. If the patient also has Medicare, Novitas pays first and the balance crosses over to SoonerCare.'),
    ('Resubmit and Appeal Inside Each Window', 'Fee-for-service claims have six months from the date of service to be filed and 12 months to be resubmitted. For SoonerSelect, you appeal a denial to the plan first, within six months of the denial date. We log each deadline when the denial posts, so nothing ages out.'),
]

RURAL = [
    ('Critical Access Hospital Billing in Oklahoma', 'Oklahoma has about 40 critical access hospitals among its ' + x('https://www.okoha.com/OHA/OHA/Health_Care_Issues/Rural_Health/Rural_Health.aspx', '90 rural hospitals') + '. Medicare pays each CAH at 101% of reasonable cost, which puts the weight of critical access hospital billing on charge capture. Every UB-04 needs to be complete, and its charges need to hold up in the cost report. Our ' + a(M + 'services/hospital-billing-services/', 'hospital billing') + ' team works those claims, denials and payer follow-ups.'),
    ('Rural Health Clinic and FQHC Billing', x('https://ruralhealthinfo.org/states/oklahoma', 'RHIhub') + ' counts 143 rural health clinics in Oklahoma. Medicare pays RHC visits at an all-inclusive rate, capped at $165 in 2026 unless a provider-based clinic has its own limit. ' + a(M + 'specialties/fqhc-billing-services/', 'FQHCs') + ' bill Medicare under a prospective payment system instead. SoonerCare pays both by encounter, so rural health clinic billing comes down to counting qualifying visits right. Our ' + a(M + 'specialties/medical-clinics-billing-services/', 'clinic billing') + ' team does that on every claim.'),
    ('Indian Health Service, Tribal and Urban Indian Clinic Billing', 'I/T/U facilities bill SoonerCare at the IHS encounter rate, which the ' + x('https://public-inspection.federalregister.gov/2026-01178.pdf', 'Federal Register') + ' publishes each year. For 2026 it is $826 per outpatient visit, outside Medicare. In most cases one encounter counts per patient per day, whether it happens in person, by telehealth or audio-only. American Indian and Alaska Native members who join SoonerSelect keep that rate, because plans must pay it.'),
]

SPECIALTIES = [   # (icon media id, icon url, title, link, text)
    (4612, '2024/04/Primary-Care.svg', 'Primary Care and Family Practice', M + 'specialties/family-practice-billing-services/', 'E/M visits, preventive care and chronic care management make up most of the volume. We confirm each patient’s SoonerSelect plan before the visit.'),
    (172, '2024/03/Psychiatric.svg', 'Behavioral Health', M + 'specialties/mental-health-billing-service/', 'Therapy, psychiatry and substance use services often need SoonerSelect prior authorization. We handle those requests and code telehealth and audio-only sessions to each payer’s rules.'),
    (381769, '2024/05/Hospice.svg', 'Home Health and Hospice', None, 'In Oklahoma, home health and hospice claims go to Palmetto GBA, not Novitas. We keep NOA and NOE filings on time and code each case mix correctly.'),
    (4614, '2024/04/Nursing-Home.svg', 'Nursing Homes', M + 'specialties/nursing-home-billing-services/', 'Medicare Part A skilled stays and SoonerCare long-term care claims often overlap. We sort out consolidated billing exceptions before they turn into denials.'),
    (412072, '2026/11/rural-health-clinic.svg', 'Urgent Care', M + 'specialties/urgent-care-billing-services/', 'We check eligibility at check-in, bill POS 20 claims and apply modifier 25 to same-day procedures. Commercial S-code contracts get billed as written.'),
    (4636, '2024/04/Home-Health.svg', 'Small Practices', M + 'services/medical-billing-for-small-practices/', 'Solo providers and small Oklahoma practices get the same certified coders and reporting as large groups. Pricing scales with what you collect.'),
]
HH_TITLE = a(M + 'specialties/home-health-billing-services/', 'Home Health') + ' and ' + a(M + 'specialties/hospice-medical-billing-services/', 'Hospice')

PROCESS = [
    ('Free Billing Audit', 'We look at your recent claims and show you which ones are still unpaid and why.'),
    ('Onboarding in Two to Four Weeks', 'We connect to your EHR and load your payers and fee schedules. Any enrollments you need to start here too.'),
    ('Eligibility', 'Coverage and the SoonerSelect plan are checked before every visit.'),
    ('Coding and Submission', 'Certified coders code each visit. Claims are scrubbed, then sent to the right payer.'),
    ('Posting and Denials', 'We post every payment and flag anything underpaid. Denials are appealed before the deadline.'),
    ('Monthly Reporting', 'Each month you get a report on collections, denials and days in A/R. Live dashboards show the same numbers in between.'),
]

EHR_P = 'We work in the EHR you already have. Your staff doesn’t have to learn a new system, and your data doesn’t move.'

WHY_H = 'Reasons to Move Your Oklahoma Billing to MedCare MSO'
WHY = ['AAPC- and AHIMA-certified coders for CPT, ICD-10 and HCPCS', 'A dedicated US account manager you can reach by phone',
       'Real-time dashboards for collections, denials and days in A/R', 'HIPAA-compliant processes and SOC 2 certification',
       '50+ specialties handled by one team', 'Go-live in two to four weeks, with pricing that typically runs 3% to 7% of collections']

FAQ = [
    ('What do you include in medical billing services in Oklahoma at MedCare MSO?', 'Medical billing services in Oklahoma cover the whole revenue cycle. Before the visit, that means eligibility checks, SoonerSelect plan checks and prior authorization. After it, we handle coding, claim scrubbing, payment posting, denials, A/R follow-up, and credentialing across SoonerCare, Medicare and BCBSOK.'),
    ('How long do insurers have to pay a claim in Oklahoma?', 'Commercial insurers in Oklahoma have 30 days to pay a clean electronic claim and 45 days for a paper one under 36 O.S. § 1219. Late payments earn 10% simple interest a year. SoonerSelect plans must pay 90% of clean claims within 14 days.'),
    ('What is the timely filing limit for SoonerCare?', 'SoonerCare gives you six months from the date of service to file a claim. If a claim is denied, you can resubmit it, but the resubmission has to be finished within 12 months of the date of service. SoonerSelect plans allow the same six months.'),
    ('Which SoonerSelect plans do you bill?', 'All three. We bill Aetna Better Health of Oklahoma, Humana Healthy Horizons in Oklahoma and Oklahoma Complete Health, including its Children’s Specialty Plan. Each plan has its own portal and claim rules. For members who aren’t in a plan, we bill fee-for-service SoonerCare to OHCA.'),
    ('How much do outsourced medical billing services in Oklahoma cost?', 'With MedCare MSO, outsourced medical billing services in Oklahoma typically cost 3% to 7% of collections. The rate depends on your specialty, claim volume and payer mix. You pay only after payers pay, with no setup fee. Your quote starts with a free billing audit.'),
    ('How long does it take to switch medical billing companies in Oklahoma?', 'Most practices go live in two to four weeks. When you’re switching between medical billing companies in Oklahoma, we set up EHR access, payer data and fee schedules first. Open A/R from your previous biller can be worked alongside your new claims.'),
    ('Do you work with practices in Oklahoma City, Tulsa and rural Oklahoma?', 'Yes. We work remotely with all practices all over the state, including groups in Oklahoma City and Tulsa as well as rural health clinics and critical access hospitals. Billing runs in your current EHR and you have a dedicated account manager you can call.'),
]

UP = 'https://medcaredemo.online/medcare/wp-content/uploads/'
LINKS_CSS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; }'



LAW_ICONS = [
    "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",                                                        # prompt pay clock
    "<rect x='3' y='4' width='18' height='17' rx='2'/><path d='M3 9h18M8 2v4M16 2v4'/><path d='M8 14h4'/>",           # filing limit
    "<path d='M20 11a8 8 0 1 0-2.3 5.7'/><path d='M20 4v7h-7'/>",                                                    # refund requests
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>",                           # surprise billing / telehealth
]


def law_cards():
    """Same card layout as Massachusetts "Payers We Bill" (icon + number, title, text, green bottom edge), 4 per row."""
    cards = []
    for k, ((title, body), icon) in enumerate(zip(LAWS, LAW_ICONS), 1):
        cards.append(div([
            div([div([], 'flex: 0 0 48px; width: 48px; height: 48px; border-radius: 12px; background: var(--DeepSkyBlue); position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon)} center / 24px 24px no-repeat; }}'),
                 p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between;'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'),
            p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 165%; ' + LINKS_CSS, gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], 'position: relative; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px 28px; border-radius: 16px; '
           'background: var(--PureWhite); border: 1px solid var(--Lightgray); border-bottom: 3px solid var(--HealthGreen); '
           'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER))
    return div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile='grid-template-columns: minmax(0, 1fr); gap: 16px;')


# ---------------------------------------------------------------- build
def build(ca, tx, al, ks):
    random.seed(4123)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    AL = {e['id']: copy.deepcopy(e) for e in al}
    KS = {e['id']: copy.deepcopy(e) for e in ks}

    # hero
    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {OK_HERO}}}')
                      .replace('Medical Billing California', 'Medical Billing Oklahoma'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    for bp in ('desktop', 'tablet', 'mobile_extra', 'mobile'):
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')
    CA['d8ac86e'] = hero

    for sec in list(CA.values()) + list(TX.values()) + list(AL.values()):
        for i, t in TEXTS.items():
            try:
                set_text(find(sec, i), t)
            except IndexError:
                pass

    # KPIs (Texas): 3 -> 4 numbers, callback box underneath
    kpi = TX['d2e03a9']
    kg = find(kpi, '485b894')
    kg['elements'].append(copy.deepcopy(kg['elements'][-1]))
    for item, (num, label) in zip(kg['elements'], KPIS):
        item['elements'][0]['settings']['paragraph']['value'] = num
        item['elements'][1]['settings']['paragraph']['value'] = label
    next(iter(kg['styles'].values()))['variants'][0]['props']['grid-template-columns']['value']['size'] = 4
    add_css(kg, 'width: 85%;')
    add_css_bp(kg, 'mobile_extra', 'grid-template-columns: repeat(2, 1fr); grid-template-rows: auto; row-gap: 24px;')
    add_css(find(kpi, 'd3ae281'), '& a { color: var(--DeepSkyBlue); font-weight: 500; }')
    add_css(kpi, 'background-color: var(--PureWhite);')

    # outsourced services (Texas icon boxes, 4 -> 8)
    srv = TX['0497ce3']
    sg = find(srv, '6308393')
    tpl = sg['elements'][0]
    cells = []
    for icon, title, body in SERVICES:
        c = copy.deepcopy(tpl)
        ib = c['elements'][0]['settings']
        ib['selected_icon'] = {'value': icon, 'library': 'fa-regular'}
        ib['title_text'] = title
        ib['description_text'] = body
        c['settings']['custom_css'] = ('selector { transition: transform .3s ease, box-shadow .3s ease; }\n'
                                      'selector:hover { transform: scale(1.02); box-shadow: 0 12px 30px rgba(3, 103, 161, 0.14) !important; }')
        cells.append(c)
    sg['elements'] = cells
    sg['settings'].update({'grid_rows_grid': {'unit': 'fr', 'size': 4, 'sizes': []},
                           'grid_rows_grid_mobile_extra': {'unit': 'fr', 'size': 8, 'sizes': []}})
    srv['elements'] = [e for e in srv['elements'] if e['id'] != '660d4a1']        # Texas closing paragraph
    add_css(srv, 'background-color: var(--BackGround);')

    # laws (Texas 4 cards + CTA box)
    laws = TX['1d90565']
    lgrid = find(laws, '80b07a8')
    laws['elements'][laws['elements'].index(lgrid)] = law_cards()
    add_css_bp(find(laws, '49834db'), 'tablet', 'width: 100%; background-image: none;')
    add_css_bp(find(laws, '49834db'), 'mobile', 'width: 100%; background-image: none;')
    add_css(laws, 'background-color: var(--PureWhite);')

    # five steps: blue step band (Alaska / Alabama layout)
    ak.MCD_H, ak.MCD_P, ak.MCD = STEPS_H, STEPS_P, STEPS
    steps = ak.medicaid_section()
    add_css(steps, '& a { color: var(--PureWhite); text-decoration: underline; }')

    # rural / tribal (Texas c8217cf)
    rur = TX['c8217cf']
    items = find(rur, 'dc4cccf')['elements']
    for item, (title, body) in zip(items, RURAL):
        ib, pp = item['elements']
        ib['settings']['title_text'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(pp, LINKS_CSS) if pp.get('styles') else None
    add_css(rur, 'background-color: var(--AzureMist); & a { color: var(--HealthGreen) !important; text-decoration: underline; }')

    # specialties carousel (Alabama heading section + V3 nested carousel, 5 -> 6 slides)
    sp_head, sp_car = AL['1d236f4'], AL['b7cc19d']
    car = find(sp_car, '9aa06a9')
    slides = car['elements'] + [copy.deepcopy(car['elements'][-1])]
    for slide, (mid, path, title, link, body) in zip(slides, SPECIALTIES):
        img, hd, pp = slide['elements'][0]['elements']
        img['settings']['image'] = {'id': mid, 'url': UP + path, 'alt': '', 'source': 'library', 'size': ''}
        hd['settings']['title'] = title if link else HH_TITLE
        if link:
            hd['settings']['link'] = {'url': link, 'is_external': '', 'nofollow': '', 'custom_attributes': ''}
        pp['settings']['paragraph']['value'] = body
    car['elements'] = slides
    car['settings']['carousel_items'] = [{'slide_title': f'Slide #{k}', '_id': nid()} for k in range(1, len(slides) + 1)]
    car['settings'].update({'slides_to_show': '5', 'slides_to_show_laptop': '4', 'slides_to_show_tablet_extra': '3',
                            'slides_to_show_tablet': '2', 'slides_to_show_mobile_extra': '2', 'slides_to_show_mobile': '1'})
    for slide in slides:
        card = slide['elements'][0]
        img, hd, pp = card['elements']
        card['settings'].update({'min_height': {'unit': 'px', 'size': 0, 'sizes': []},
                                 'padding': {'unit': 'px', 'top': '22', 'right': '20', 'bottom': '22', 'left': '20', 'isLinked': False},
                                 'flex_gap': {'column': '10', 'row': '10', 'isLinked': True, 'unit': 'px', 'size': 10}})
        img['settings'].update({'width': {'unit': 'px', 'size': 52, 'sizes': []}, 'width_laptop': {'unit': 'px', 'size': 52, 'sizes': []}})
        for bp in ('', '_laptop', '_tablet_extra'):
            hd['settings']['typography_font_size' + bp] = {'unit': 'em', 'size': 1.1, 'sizes': []}
        hd['settings']['_element_custom_width'] = {'unit': '%', 'size': 100, 'sizes': []}
        add_css(pp, 'font-size: 14px; line-height: 1.6;')
    add_css(sp_head, 'background-color: var(--PureWhite);')
    sp_car['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    sp_car['settings'].get('__globals__', {}).pop('background_color', None)

    # process (Alabama numbered cards), no button in the doc
    proc = AL['3779db1']
    for card, (title, body) in zip(find(proc, '0bd3e88')['elements'], PROCESS):
        head_row, pp = card['elements']
        head_row['elements'][1]['settings']['title']['value'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(card, HOVER)
    proc['elements'] = [e for e in proc['elements'] if e['id'] != 'd4470f7']
    add_css(proc, 'background-color: var(--AzureMist);')

    # EHR: brand blue + intro
    ehr = TX['57e694b']
    ehr['elements'].insert(1, intro(EHR_P, 'width: 75%; align-self: center; text-align: center; color: rgba(255, 255, 255, 0.85); margin-top: -36px;',
                                    tablet='width: 100%; color: rgba(255, 255, 255, 0.85); margin-top: -24px;',
                                    mobile='color: rgba(255, 255, 255, 0.85); margin-top: -20px;'))
    add_css(ehr, 'background-color: var(--DeepSkyBlue); & .elementor-swiper-button { color: var(--PureWhite) !important; } '
                 '& .elementor-swiper-button svg { fill: var(--PureWhite) !important; }')
    add_css(find(ehr, 'a9838b4'), 'color: var(--PureWhite);')

    # reasons (Kansas why-choose): heading + check list (the doc has no intro line)
    why = KS['e18fdb1']
    src = find(why, 'e2c0929')['settings']['image']['value']['src']['value']
    src['id']['value'] = WHY_IMG
    src['alt'] = {'$$type': 'string', 'value': 'MedCare MSO billing specialist, Oklahoma'}
    set_text(find(why, '18265c0'), WHY_H)
    col = find(why, '83bf197')
    col['elements'] = [e for e in col['elements'] if e['id'] != '2bb7ff9']
    add_css(col, 'justify-content: center; align-self: center; padding-block: 40px;')
    add_css_bp(col, 'mobile', 'padding-block: 0;')
    lst = find(why, 'b844adb')['settings']
    old = lst['icon_list']
    lst['icon_list'] = [{'text': w, '_id': old[k]['_id'] if k < len(old) else nid()} for k, w in enumerate(WHY)]

    # testimonials + FAQ (7) white
    CA['5f5a6aed']['settings'].update({'background_background': 'classic', 'background_color': '#FFFFFF'})
    acc = find(CA['d303d44'], '912f39b')
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(FAQ)]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
    acc['elements'] = conts[:len(FAQ)]
    add_css(CA['d303d44'], 'background-color: var(--PureWhite);')

    # bottom CTA + external-link script
    bottom = TX['b7c86b8']
    find(bottom, '249933c')['settings']['link']['value']['destination']['value'] = DEMO
    bottom['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                               'settings': {'html': LINK_JS.replace('ma-links', 'ok-links'), '_css_classes': 'ok-links'}})

    page = [CA['d8ac86e'], kpi, srv, laws, steps, rur, sp_head, sp_car, proc, ehr, why, CA['5f5a6aed'], CA['d303d44'], bottom]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'TMHP', 'Kansas', 'KanCare', 'Alabama', 'Gainwell', 'Anesthesia', 'Massachusetts']
    ids = []
    for e in out:
        walk(e, lambda x_: ids.append(x_['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    return [w for w in words if w in t], len(ids)


def load(pid):
    cache = f'/tmp/claude-0/src_{pid}.json'
    if os.path.exists(cache) and '--fresh' not in sys.argv:
        return json.load(open(cache))
    import mcp
    d = json.loads(mcp.rest('GET', f'wp/v2/states/{pid}?context=edit&_fields=meta')['meta']['_elementor_data'])
    json.dump(d, open(cache, 'w'))
    return d


if __name__ == '__main__':
    out = build(load(CA_ID), load(TX_ID), load(AL_ID), load(KS_ID))
    bad, n = check(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ok_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
