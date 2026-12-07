"""Build the New York state page (states post 386956) from the content doc
"Medical Billing Services in New York (NY)".

Copied sections (by the doc's screenshots):
  hero, KPIs, payer cards + CTA box, specialties, EHR carousel, testimonials, FAQ, bottom CTA  <- California (386954)
  "Our Medical Billing Services in NY" accordion                                               <- small practices (389513)
  "New York Payers We Bill for You" pastel cards                                               <- Texas (386960)
New V4 sections (designs in the doc): region table, cities timeline, "Practices Can Measure", in-house vs outsourcing.

No new global classes: sections use parent-container, H2s specialties-heading, body copy global-text; everything
else is per-widget local style.  Writes ../build/ny_data.json; deploy with deploy_ny.py.
"""
import base64, copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'south-carolina', 'tools'))
import mcp  # noqa: E402
from build_sc import add_css, el, find, nid, raw, regen_ids, s, set_grid_rows, set_text, walk  # noqa: E402

CA_ID, SP_ID, TX_ID = 386954, 389513, 386960
SLUG = 'medical-billing-new-york'
NY_HERO = 387370            # 2025/01/New-York-banner.webp (the page's existing hero photo)
DEMO = f'https://medcaremso.com/request-demo/?utm_source={SLUG}'
M = 'https://medcaremso.com/'

PARENT, H2, TEXT = 'g-a19eb3a', 'g-0a6ebf3', 'g-6181ecc'   # parent-container, specialties-heading, global-text
HOVER = ('transition: transform .3s ease, box-shadow .3s ease; '
         '&:hover { transform: scale(1.02); box-shadow: 0 12px 30px rgba(3, 103, 161, 0.14); }')
NAVY = '#13314F'


def a(href, text):
    """Same-site link: same window."""
    return f'<a href="{href}">{text}</a>'


def svg64(svg):
    return 'url("data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode() + '")'


def stroke_icon(paths, color='#FFFFFF'):
    return svg64(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{color}' stroke-width='2' "
                 f"stroke-linecap='round' stroke-linejoin='round'>{paths}</svg>")


ICON = {
    'chart': stroke_icon("<path d='M4 20V10'/><path d='M10 20V4'/><path d='M16 20v-7'/><path d='M22 20H2'/>"),
    'alert': stroke_icon("<circle cx='12' cy='12' r='9'/><path d='M12 8v5'/><path d='M12 16.5h.01'/>"),
    'clock': stroke_icon("<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>"),
    'user': stroke_icon("<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5'/>"),
    'home': stroke_icon("<path d='M3 11l9-7 9 7'/><path d='M5 10v10h14V10'/><path d='M10 20v-6h4v6'/>", '#5B6B7F'),
    'users': stroke_icon("<circle cx='9' cy='8' r='3.5'/><path d='M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6'/>"
                         "<path d='M16 4.6a3.5 3.5 0 0 1 0 6.8'/><path d='M18 14.4c2.1.7 3.5 2.7 3.5 5.6'/>"),
    'check': svg64("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'><circle cx='10' cy='10' r='10' fill='#7EB13E'/>"
                   "<path d='M6 10.3l2.6 2.6L14.2 7.4' fill='none' stroke='#fff' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/></svg>"),
}


# ---------------------------------------------------------------- css-only element helpers
def st(desktop='', laptop=None, tablet_extra=None, tablet=None, mobile_extra=None, mobile=None):
    out = {'desktop': ({}, desktop)}
    for bp, css in (('laptop', laptop), ('tablet_extra', tablet_extra), ('tablet', tablet),
                    ('mobile_extra', mobile_extra), ('mobile', mobile)):
        if css:
            out[bp] = ({}, css)
    return out


def div(children, css='', kind='e-div-block', gclasses=(), **bp):
    return el(kind, children=children, styles=st('padding: 0; min-width: 0; ' + css, **bp), gclasses=gclasses, widget=False)


def p(text, css='', gclasses=(), **bp):
    base = '' if gclasses else 'font-family: var(--Poppins); '
    return el('e-paragraph', {'paragraph': {'$$type': 'escaped-html', 'value': text}},
              styles=st(base + 'margin: 0; ' + css, **bp), gclasses=gclasses)


def h(text, tag='h3', css='', gclasses=(), **bp):
    base = '' if gclasses else 'font-family: var(--Poppins); margin: 0; '
    return el('e-heading', {'tag': s(tag), 'title': {'$$type': 'escaped-html', 'value': text}},
              styles=st(base + css, **bp), gclasses=gclasses)


def h2(text, css='text-align: center;', **bp):
    return h(text, 'h2', 'color: var(--PureBlack); line-height: 120%; ' + css + ' & span { color: var(--DeepSkyBlue); }',
             gclasses=(H2,), tablet_extra='font-size: 2rem;', mobile='font-size: 1.6rem;', **bp)


def intro(text, css='width: 75%; text-align: center;', **bp):
    bp.setdefault('tablet', 'width: 100%;')
    return p(text, 'color: var(--DarkGray); line-height: 170%; ' + css, gclasses=(TEXT,), **bp)


BUTTON = {}   # filled by build(): deep copy of California's "Get a Free Claims Review" button (4f02ff5)


def button(text):
    b = copy.deepcopy(BUTTON['src'])
    set_text(b, text)
    add_css(b, 'margin-block-start: 0; flex: 0 0 auto; white-space: nowrap;')
    return b


def section(children, css='', **bp):
    # no padding override: parent-container supplies the site's section padding
    return el('e-flexbox', children=children, widget=False, gclasses=(PARENT,),
              styles=st('display: flex; flex-direction: column; align-items: center; gap: 30px; ' + css, **bp))


def add_css_bp(e, bp, css):
    """Append raw CSS to the element's local style for one breakpoint (adds the variant if missing)."""
    sty = next(iter(e['styles'].values()))
    for v in sty['variants']:
        if v['meta']['breakpoint'] == bp and v['meta']['state'] is None:
            old = base64.b64decode(v['custom_css']['raw']).decode() if v.get('custom_css') else ''
            v['custom_css'] = raw((old + ' ' + css).strip())
            return
    sty['variants'].append({'meta': {'breakpoint': bp, 'state': None}, 'props': {}, 'custom_css': raw(css)})


# ---------------------------------------------------------------- copy (content doc, verbatim)
HERO = ('MedCare MSO provides medical billing services in New York to medical practices of all sizes and to all regions from '
        'Manhattan to Buffalo. We understand that New York is not a single billing market. The insurances of the patients change '
        'as their locality changes. Medicaid has a 90-day filing window and the state of New York has four different Blue Cross '
        'plans. Our team manages all the plans for you. So, the claims of your medical practice go to the relevant payer on time '
        'in the first submission.')

TEXTS = {   # California element id -> text
    '9e08573': 'Medical Billing Services in New York (NY)',
    '5813535': HERO,
    '2cc357f': 'What Our Medical Billing Team Delivers',
    '0b058ef': '98.5%', '06b9de1': 'First-pass clean claims',
    '5d577c7': '96%', '47959d4': 'Collection ratio',
    '71cff83': '50+', '5551548': 'Specialties',
    'c86391c': 'Where New York Practices Lose Revenue',
    '29080ac': 'Here is where medical practices in New York lose revenue and our experts help reduce claim denials.',
    '3c78265': 'Which of these is costing your practice?',
    '65d5700': 'Send us 90 days of claims and we\'ll show you where your practice lacks, what you are missing and not getting paid completely in New York.',
    '4f02ff5': 'Get My Free Billing Audit',
    '9f42ec6': 'EHR-Compatible Billing Tailored for New York Providers',
    '8c643c4': 'FAQs',
    '4391013': 'Ready to Talk to a Medical Billing Company in New York?',
    '4335f5a': 'Send us 90 days of claims. We\'ll show you where your revenue is slipping and what it takes to fix it.',
    '8a33c98': 'Get My Free Billing Audit',
}

LOSE = [
    ('Medicaid’s 90-day clock', 'There is a state Medicaid system called eMedNY. The fee-for-service claims are meant to go there for payments. These claims must be submitted within 90 days of the visit. If a claim is sent after the time limit, it is not paid.'),
    ('The wrong Medicaid plan', 'Many Medicaid managed care plans work in the state of New York. There is always a chance patients change their plans. If a claim sent to last month’s plan is denied, our experts check the plan before the visit.'),
    ('The incorrect Blue Cross plan', 'Anthem, Excellus and two Highmark plans, each of them cover different areas of the state. We confirm the patient’s plan before we create the claim.'),
    ('No-fault’s 45 days', 'The claims related to injuries in a car accident should be submitted to the auto insurer within 45 days of service. If the deadline is missed, the insurer can deny the claim.'),
    ('Prior authorization by plan', 'Each Medicaid and commercial plan keeps its own list of services that need approval before the treatment. Our experts take approval from the plan the patient actually has and we do this before the visit.'),
    ('Late payments nobody chases', 'New York gives insurers 30 days to pay a clean electronic claim and 45 days to pay an accurate paper claim. Our experts keep an eye on the deadlines and follow-up.'),
]

SERVICES_H = 'Our Medical Billing Services in NY'
SERVICES_P = 'Our medical billing services in NY cover the end-to-end revenue cycle process. From the beginning where you need to verify the plan to the end where the process finishes, we are with you.'
SERVICES = [
    ('Eligibility and plan verification', 'Our experts handle the verification process and check whether the plan covers the services or not.'),
    ('Prior authorization', 'We manage the process of getting approvals from the payers before the services are rendered to avoid delayed payments.'),
    ('Medical coding', 'Our certified coders know accurate diagnosis and procedure codes required to create a proper claim from the note, supported by our ' + a(M + 'ai-eco-system/ai-medical-coding/', 'AI coding') + '.'),
    ('Claim submission', 'Fee-for-service claims are submitted to eMedNY. The claims for managed care plans are sent to respective plans patients have. Medicare claims are submitted to National Government Services and commercial claims are sent to their respective portals.'),
    ('Payment Posting', 'We verify every payment you receive against the contract and keep a vigilant eye on the underpayments.'),
    ('Denial management and appeals', 'Finding the root cause is what we do for providers to fix the denials. After this, we resubmit the claims and appeal for practices. Our ' + a(M + 'services/denial-management-services/', 'denial management') + ' experts do this for providers in New York.'),
    ('A/R follow-up', 'Based on the deadlines, we work on the older claims to help recover maximum revenue for practices in NY. Our ' + a(M + 'services/ar-recovery-services/', 'A/R recovery') + ' specialists do that for you.'),
    ('Credentialing Services', 'For new providers based in NY, we help them get enrolled with Federal and commercial payers. Our ' + a(M + 'services/medical-credentialing-services/', 'credentialing experts') + ' help you get enrolled and manage your profiles.'),
]

PAYERS_H = 'New York Payers We Bill for You'
PAYERS = [
    ('Medicare and Medicare Advantage', 'Durable medical equipment claims are the exception in this case. These claims are sent to a separate Medicare contractor. This contractor is not the one who manages office and hospital claims. The patients who are enrolled in the Medicare Advantage plan are billed to the plan, these claims do not go to Medicare. Each plan has its own rules for approval and has its own portal. We check the plans of the patients before every visit to avoid mistakes.'),
    ('Commercial Health Plans', 'Blue cross plans are there in NY but there are other plans too. Our experts bill Aetna, Cigna, UnitedHealthcare, EmblemHealth and other commercial payers in New York. There is one thing that practices in New York miss. An employer’s plan which is self-funded follows federal rules, not the insurance rules of NY. We check which kind of insurance plan the patient has, so it avoids mistakes and the claim is built on the right rules.'),
    ('Workers’ Comp and No-Fault', 'Injuries that happen during work are treated and the claims are sent to the employer\'s workers’ comp insurer and are paid under the New York State Workers’ Compensation Board’s fee schedule. There is an authorization required from the Board to enable providers to treat the injured workers. The treatment outside the Board’s guidelines needs the prior approval from the insurer. For the claims related to car injuries, the auto-insurer is the one that pays first under the same fee schedule. Our billing teams are well-versed in managing these claims for providers.'),
]

REGION_H = 'A Medical Billing Company in New York, <span>Region by Region</span>'
REGION_P = 'If a practice is situated in Queens and the other in Rochester, they bill different payers. As a medical billing company in New York, our experts determine which claim needs to go to which payer.'
REGION_COLS = ['Region', 'Main Blue plan', 'Other plans you\'ll see', 'What changes for billing']
REGIONS = [
    ('NYC, Long Island, Hudson Valley', 'Anthem Blue Cross and Blue Shield (formerly Empire)',
     ['Healthfirst', 'MetroPlus', 'EmblemHealth', 'Fidelis Care'], 'Many Medicaid managed care patients, so plan checks matter at every visit'),
    ('Capital Region (Albany)', 'Highmark Blue Shield of Northeastern NY', ['CDPHP', 'MVP'],
     'A different Highmark plan from Buffalo\'s; match the right one'),
    ('Central NY and Finger Lakes (Syracuse, Rochester)', 'Excellus BlueCross BlueShield', ['MVP', 'Fidelis Care'],
     'Excellus rules and portals differ from Anthem\'s'),
    ('Western NY (Buffalo)', 'Highmark Blue Cross Blue Shield of Western NY', ['Independent Health', 'Univera'],
     'Regional plans with their own authorization lists'),
]
REGION_NOTE = ('There are <strong>four Blue Cross plans in New York</strong>. If a patient lives in Buffalo, the Blue card is not an '
               'Anthem card. A claim sent to the incorrect payer leads to denial, even for the covered services.')

CITIES_H = 'Our Medical Billing Support Across <span>New York Cities</span>'
CITIES_P = 'From Buffalo to Montauk, we bill for practices that work alongside the state’s largest health systems. Here is who we support, city by city.'
CITIES = [
    ('Western NY', 'Buffalo', 'Primary care, behavioral health and orthopedic groups near Kaleida Health, Catholic Health and ECMC.'),
    ('Finger Lakes', 'Rochester', 'Independent specialty and primary care groups working alongside UR Medicine and Rochester Regional Health.'),
    ('Central NY', 'Syracuse', 'Specialty groups near Upstate University Hospital, Crouse Health and St. Joseph’s Health, plus practices in the rural counties around them.'),
    ('Capital Region', 'Albany', 'Primary care, specialty groups and rural clinics near Albany Med and St. Peter’s Health Partners.'),
    ('Hudson Valley', 'Westchester &amp; Yonkers', 'Independent primary care and specialty practices near Westchester Medical Center, Montefiore and St. John’s Riverside.'),
    ('five boroughs', 'New York City', 'Multi-location specialty groups, primary care and behavioral health near NYC Health + Hospitals, NewYork-Presbyterian, Mount Sinai, NYU Langone and Montefiore.'),
    ('Nassau &amp; Suffolk', 'Long Island', 'Orthopedic, physical therapy, chiropractic and pain management practices near Northwell Health, Stony Brook Medicine and Catholic Health.'),
]
CITIES_END = 'Wherever your practice is, you get the same team, the same reports and the same follow-up.'

MEASURE_H = 'A Medical Billing Company in New York <span>Practices Can Measure</span>'
MEASURE_P = 'Transparency is the key, you do not guess what is happening at your revenue while working with us. Our medical billing company in NY shares the reports every month and keeps you updated.'
MEASURE = [
    ('chart', 'Monthly report by payer and region', 'Every month, your practice in NY sees where the revenue is, why it slowed down and what are we doing to improve it.'),
    ('alert', 'Denial reasons in plain words', 'We translate what payers say in terms of codes so you understand where your practice stands. Whether the issues are fixed or not. What denial trends are leading to revenue losses and what change is required.'),
    ('clock', 'A/R by age', 'Unpaid claims are sorted by how long they have been open: 0-30, 31-60, 61-90, and 90+ days. Getting paid for older claims in A/R is difficult, so we fix what is urgent.'),
    ('user', 'Dedicated account manager', 'We give you one person that knows the ins and outs of your medical practice in New York. so, you can ask whatever you want to a person who knows the context.'),
]

VS_H = 'In-House Billing vs. <span>Outsourcing in New York</span>'
VS_P = 'Some medical practices in New York have an in-house team that manages all types of claims. As the claims to different payers, expertise is required to make sure that the claim goes to the right payer.'
VS = [
    ('When a biller leaves', 'Claims wait until you hire and train someone', 'The work moves to another team member'),
    ('Payers across regions', 'Your staff learn the plans your patients carry', 'The team already bills plans in every New York region'),
    ('Coding', 'Depends on one or two people', 'Certified coders who know your specialty'),
    ('Denial follow-up', 'Often slips when the front desk is busy', 'Worked every day as a dedicated task'),
    ('Control', 'Billing staff in your office', 'Your EHR and your data stay with you'),
    ('Cost', 'Salaries, benefits, software, training', 'A fee based on what is collected'),
]
VS_END = ('<strong>In-house can be the better fit</strong> for large group practices that have a large team of experienced billers and coders.',
          '<strong>Outsourcing billing in New York</strong> helps practices with fewer staff members who want to expand and grow.')

FAQ = [
    ('How much do medical billing services in New York cost?', 'Different medical billing companies have different rates but there is no fixed rate for the services. The rates depend on the specialty and the volume of the claims. There is another aspect attached to it which is the services you need. We quote a price after reviewing your claims data and you pay for what you get paid.'),
    ('What does a medical billing company in New York handle?', 'A medical billing company in New York handles the full cycle from the beginning where the eligibility is checked to the payment posting. Between these, billing companies handle claim submission to eMedNY, Medicare and commercial plans. Denial management and A/R follow ups are also offered. Except these, billing companies offer credentialing services in New York for new providers.'),
    ('How long do insurers have to pay a claim in New York?', 'The prompt pay law in New York applies to programs that are regulated by the state. It is 30 days for a clean electronic claim and 45 days for a paper claim. The plans that are funded by employers follow the federal rules.'),
    ('What is the filing limit for New York Medicaid?', 'Fee-for-service claims must be submitted to eMedNY within 90 days of the date of service. The delays can come due to the reasons that are not in the control of the providers. Every Medicaid managed care plan sets the limits itself.'),
    ('Do I need authorization to treat workers’ comp patients in New York?', 'As per current laws in the state of New York, most providers must be authorized by the New York State Workers’ Compensation Board. There is a new state law that finishes this requirement from January 01, 2028, for eligible licensed providers.'),
    ('How are no-fault claims different from health insurance claims?', 'The case of car accident claims is a bit different. The auto insurer pays first for car injuries and the fee schedule followed is the workers’ comp. Claims must be sent within 45 days of the service to avoid payment delays.'),
]


# ---------------------------------------------------------------- new sections
LABEL = ('font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; line-height: 1.4;')
TBL_COLS = 'display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1.1fr) minmax(0, 1.15fr) minmax(0, 1.2fr); column-gap: 28px;'


def region_section():
    head = div([p(c, f'color: var(--PureWhite); font-size: 14px; font-weight: 600;') for c in REGION_COLS],
               TBL_COLS + f' padding: 18px 28px; background: var(--DeepSkyBlue);',
               tablet='padding: 16px 20px; column-gap: 18px;', mobile_extra='display: none;')
    rows = []
    for k, (region, blue, others, change) in enumerate(REGIONS, 1):
        cell_lbl = lambda t: (f'&::before {{ content: "{t}"; display: block; position: static; margin-bottom: 6px; font-family: var(--Poppins); '
                              f'{LABEL} color: #8A97A6; }}')
        rows.append(div([
            div([p(str(k), 'flex: 0 0 28px; width: 28px; height: 28px; border-radius: 50%; background: var(--HealthGreen); '
                           'color: var(--PureWhite); font-size: 13px; font-weight: 600; line-height: 28px; text-align: center;'),
                 p(region, f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;', tablet='font-size: 14px;')],
                'display: flex; flex-direction: row; align-items: flex-start; gap: 14px;'),
            p(blue, 'color: var(--DeepSkyBlue); font-size: 15px; line-height: 1.55;', tablet='font-size: 14px;',
              mobile_extra=cell_lbl('Main Blue plan')),
            div([div([p(o, 'font-size: 12.5px; font-weight: 500; line-height: 1.3; color: #3F6E1E; background: var(--LightGreenBackground); '
                           'border: 1px solid var(--PastelGreen); border-radius: 999px; padding: 5px 12px;') for o in others],
                     'display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px; align-content: flex-start;')],
                'display: block;', mobile_extra=cell_lbl('Other plans you\'ll see')),
            p(change, 'color: var(--DarkGray); font-size: 15px; line-height: 1.55;', tablet='font-size: 14px;',
              mobile_extra=cell_lbl('What changes for billing')),
        ], TBL_COLS + ' align-items: start; padding: 24px 28px; border-top: 1px solid #E6EDF3; '
           f'background: {"var(--PureWhite)" if k % 2 else "var(--BackGround)"}; transition: background-color .3s ease; '
           '&:hover { background: var(--AzureMist); }',
           tablet='padding: 20px; column-gap: 18px;',
           mobile_extra='grid-template-columns: minmax(0, 1fr); row-gap: 14px;' + (' border-top: 0;' if k == 1 else '')))
    table = div([head] + rows, 'width: 100%; border-radius: 16px; overflow: hidden; border: 1px solid #E1E9F0; '
                               'background: var(--PureWhite); box-shadow: 0 14px 36px rgba(15, 45, 78, 0.07);')
    note = div([
        p('!', 'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 10px; background: var(--DeepSkyBlue); color: var(--PureWhite); '
               'font-size: 20px; font-weight: 700; line-height: 40px; text-align: center;'),
        p(REGION_NOTE, 'color: var(--DarkGray); line-height: 170%; & strong { color: var(--DeepSkyBlue); font-weight: 600; }',
          gclasses=(TEXT,)),
    ], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 18px; padding: 20px 26px; border-radius: 14px; '
       'background: var(--PureWhite); border-left: 4px solid var(--HealthGreen);',
        mobile='align-items: flex-start; padding: 18px;')
    return section([h2(REGION_H), intro(REGION_P), table, note], 'background-color: var(--AzureMist);')


def cities_section():
    items = []
    n = len(CITIES)
    for k, (eyebrow, city, body) in enumerate(CITIES, 1):
        up = k % 2 == 1
        tone = 'var(--DeepSkyBlue)' if up else 'var(--HealthGreen)'
        card = div([
            p(eyebrow, f'{LABEL} color: var(--DeepSkyBlue);'),
            h(city, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.3;'),
            p(body, 'color: var(--DarkGray); font-size: 13px; line-height: 1.6;'),
        ], f'grid-column: {k}; grid-row: {1 if up else 3}; align-self: {"end" if up else "start"}; position: relative; '
           f'display: flex; flex-direction: column; gap: 6px; text-align: center; padding: {"0 10px 24px" if up else "24px 10px 0"}; '
           f'&::after {{ content: ""; position: absolute; left: 50%; {"bottom" if up else "top"}: 4px; width: 1px; height: 14px; '
           f'background: var(--SkyBlue); }}',
           tablet=f'grid-column: 2; grid-row: {k}; align-self: center; text-align: left; padding: 16px 0 16px 14px; '
                  '&::after { display: none; }')
        dot = div([], f'grid-column: {k}; grid-row: 2; position: relative; height: 44px; '
                      '&::before { content: ""; position: absolute; left: 0; right: 0; top: calc(50% - 1px); border-top: 2px dashed #2F6FA5; } '
                      f'&::after {{ content: ""; position: absolute; left: calc(50% - 9px); top: calc(50% - 9px); width: 18px; height: 18px; '
                      f'box-sizing: border-box; border-radius: 50%; border: 3px solid {tone}; background: var(--PureWhite); }}',
                  tablet=f'grid-column: 1; grid-row: {k}; height: auto; '
                         '&::before { left: calc(50% - 1px); right: auto; top: ' + ('50%' if k == 1 else '0') + '; bottom: '
                         + ('50%' if k == n else '0') + '; border-top: 0; border-left: 2px dashed #2F6FA5; } '
                         '&::after { top: calc(50% - 9px); }')
        items += [card, dot]
    line = div(items, 'width: 100%; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); grid-template-rows: auto 44px auto; '
                      'column-gap: 0; margin-top: 10px;',
               tablet='grid-template-columns: 44px minmax(0, 1fr); grid-template-rows: none; max-width: 640px; margin-top: 0;')
    end = p(CITIES_END, 'color: var(--DeepSkyBlue); font-weight: 600; text-align: center; margin-top: 10px;', gclasses=(TEXT,))
    return section([h2(CITIES_H), intro(CITIES_P), line, end],
                   'background-color: var(--PureWhite);')


def measure_section():
    items = []
    for k, (icon, title, body) in enumerate(MEASURE):
        items.append(div([
            div([], 'flex: 0 0 44px; width: 44px; height: 44px; border-radius: 10px; background: var(--DeepSkyBlue); position: relative; '
                    f'&::before {{ content: ""; position: absolute; inset: 0; background: {ICON[icon]} center / 22px 22px no-repeat; }}'),
            div([h(title, 'h3', f'color: {NAVY}; font-size: 1.15rem; font-weight: 600; line-height: 1.35;',
                   mobile='font-size: 1.05rem;'),
                 p(body, 'color: var(--DarkGray); line-height: 165%;', gclasses=(TEXT,), mobile='font-size: 15px;')],
                'display: flex; flex-direction: column; gap: 6px; flex: 1 1 auto;'),
        ], 'display: flex; flex-direction: row; align-items: flex-start; gap: 18px; padding: 20px 0;'
           + (' border-top: 1px solid #DDE6EE;' if k else '')))
    left = div([h2(MEASURE_H, 'text-align: start;', tablet='text-align: center;'),
                intro(MEASURE_P, 'text-align: start;', tablet='text-align: center; width: 100%;'),
                div(items, 'display: flex; flex-direction: column; margin-top: 6px;')],
               'width: 52%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')

    lbl = lambda t: p(t, f'{LABEL} color: #1F3B57;')
    bars = []
    for name, w, c in (('Medicare (NGS)', 82, '#1F5F95'), ('Anthem BCBS', 64, '#1F5F95'), ('Healthfirst', 48, '#1F5F95'),
                       ('Excellus BCBS', 36, '#7EB13E')):
        bars.append(div([p(name, 'color: var(--DarkGray); font-size: 12.5px; line-height: 1.3;'),
                         div([], f'height: 8px; border-radius: 99px; background: var(--LightSkyBlue); position: relative; overflow: hidden; '
                                 f'&::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: {w}%; '
                                 f'background: {c}; border-radius: 99px; }}')],
                        'display: grid; grid-template-columns: 108px minmax(0, 1fr); align-items: center; column-gap: 14px;'))
    denials = []
    for txt, badge, fixed in (('Patient’s plan changed before the visit', 'Fixed', True),
                              ('Approval missing for the service', 'In progress', False),
                              ('Claim sent to the wrong Blue plan', 'Fixed', True)):
        denials.append(div([
            p(txt, f'color: {NAVY}; font-size: 12.5px; line-height: 1.35;'),
            p(badge, 'flex: 0 0 auto; font-size: 10.5px; font-weight: 600; border-radius: 6px; padding: 3px 8px; '
                     + ('color: #4E8A1F; background: var(--LightGreenBackground);' if fixed else 'color: var(--DeepSkyBlue); background: var(--AzureMist);')),
        ], 'display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 10px; '
           'padding: 10px 14px; border-radius: 8px; background: var(--BackGround);'))
    cols = []
    for lab, hgt, c in (('0–30', 86, '#1F5F95'), ('31–60', 56, '#4F8CC2'), ('61–90', 34, '#7EB13E'), ('90+', 18, '#F0A947')):
        cols.append(div([div([], f'width: 100%; height: {hgt}px; border-radius: 4px 4px 0 0; background: {c};'),
                         p(lab, 'color: var(--DarkGray); font-size: 11px; text-align: center;')],
                        'flex: 1 1 0; display: flex; flex-direction: column; justify-content: flex-end; gap: 6px;'))
    card = div([
        div([p('Monthly Billing Report', 'color: var(--PureWhite); font-size: 15px; font-weight: 600;'),
             p('Sample', 'color: var(--PureWhite); font-size: 11px; border-radius: 999px; padding: 3px 10px; '
                         'background: rgba(255, 255, 255, 0.18);')],
            'display: flex; flex-direction: row; align-items: center; justify-content: space-between; padding: 18px 22px; '
            'background: var(--DeepSkyBlue);'),
        div([lbl('Payments by payer'), div(bars, 'display: flex; flex-direction: column; gap: 10px;'),
             lbl('Top denial reasons'), div(denials, 'display: flex; flex-direction: column; gap: 8px;'),
             lbl('A/R by age (days)'),
             div(cols, 'display: flex; flex-direction: row; align-items: flex-end; gap: 10px; height: 112px; '
                       'border-bottom: 1px solid #E3EAF1;'),
             div([p('AM', 'flex: 0 0 40px; width: 40px; height: 40px; border-radius: 50%; background: var(--HealthGreen); '
                          'color: var(--PureWhite); font-size: 13px; font-weight: 600; line-height: 40px; text-align: center;'),
                  div([p('Your account manager', f'color: {NAVY}; font-size: 13px; font-weight: 600;'),
                       p('Monthly review call · direct line', 'color: var(--DarkGray); font-size: 12px;')],
                      'display: flex; flex-direction: column; gap: 2px;')],
                 'display: flex; flex-direction: row; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 10px; '
                 'background: var(--BackGround); margin-top: 4px;'),
             p('Illustrative sample, not real client data', 'color: #8A97A6; font-size: 11px; text-align: center;')],
            'display: flex; flex-direction: column; gap: 14px; padding: 22px;', mobile='padding: 18px;'),
    ], 'width: 42%; border-radius: 18px; overflow: hidden; background: var(--PureWhite); '
       'box-shadow: 0 22px 50px rgba(15, 45, 78, 0.12); ' + HOVER,
        tablet='width: 100%; max-width: 560px;')
    row = div([left, card], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 6%;',
              tablet='flex-direction: column; gap: 40px;')
    return section([row], 'background-color: var(--LightGreenBackground);')


def vs_section():
    n = len(VS)
    rows_mx = 1 + 2 * n
    kids = [
        div([], f'grid-column: 1; grid-row: 1 / -1; border-radius: 18px; background: var(--Lightgray);'),
        div([], f'grid-column: 3; grid-row: 1 / -1; border-radius: 18px; '
                'background-color: var(--DeepSkyBlue); box-shadow: 0 18px 40px rgba(3, 103, 161, 0.28);',
            mobile_extra='grid-column: 2;'),
        div([h('In-house billing team', 'h3', 'color: #1D2B3A; font-size: 1.15rem; font-weight: 600;', mobile='font-size: .95rem;'),
             div([], 'flex: 0 0 34px; width: 34px; height: 34px; border-radius: 8px; background: var(--PureWhite); position: relative; '
                     f'&::before {{ content: ""; position: absolute; inset: 0; background: {ICON["home"]} center / 18px 18px no-repeat; }}')],
            'grid-column: 1; grid-row: 1; position: relative; z-index: 1; display: flex; flex-direction: row; align-items: center; '
            'justify-content: flex-end; gap: 12px; padding: 28px 28px 14px;',
            mobile_extra='flex-direction: row-reverse; justify-content: flex-end; padding: 20px 14px 10px; gap: 10px;'),
        p('VS', 'grid-column: 2; grid-row: 1; justify-self: center; align-self: center; position: relative; z-index: 1; '
                'width: 52px; height: 52px; border-radius: 50%; background: var(--HealthGreen); color: var(--PureWhite); '
                'font-size: 15px; font-weight: 700; line-height: 46px; text-align: center; border: 3px solid var(--PureWhite); '
                'box-shadow: 0 6px 16px rgba(126, 177, 62, 0.35); margin-top: 14px;',
          mobile_extra='display: none;'),
        div([div([], 'flex: 0 0 34px; width: 34px; height: 34px; border-radius: 8px; background: rgba(255, 255, 255, 0.16); position: relative; '
                     f'&::before {{ content: ""; position: absolute; inset: 0; background: {ICON["users"]} center / 18px 18px no-repeat; }}'),
             h('Outsourced billing company', 'h3', 'color: var(--PureWhite); font-size: 1.15rem; font-weight: 600;', mobile='font-size: .95rem;')],
            'grid-column: 3; grid-row: 1; position: relative; z-index: 1; display: flex; flex-direction: row; align-items: center; '
            'gap: 12px; padding: 28px 28px 14px;',
            mobile_extra='grid-column: 2; padding: 20px 14px 10px; gap: 10px;'),
    ]
    for k, (topic, inhouse, out) in enumerate(VS, 1):
        last = k == n
        pad = '14px 28px 26px' if last else '14px 28px'
        kids += [
            p(inhouse, f'grid-column: 1; grid-row: {k + 1}; position: relative; z-index: 1; align-self: center; text-align: end; '
                       f'color: var(--DarkGray); font-size: 14.5px; line-height: 1.5; padding: {pad};',
              mobile_extra=f'grid-row: {2 * k + 1}; text-align: start; align-self: start; padding: 8px 14px {"18px" if last else "8px"};',
              mobile='font-size: 13px;'),
            p(topic, f'grid-column: 2; grid-row: {k + 1}; position: relative; z-index: 2; justify-self: center; align-self: center; '
                     f'color: {NAVY}; font-size: 13px; font-weight: 600; line-height: 1.3; text-align: center; white-space: nowrap; '
                     'background: var(--PureWhite); border: 1px solid #E3E9EF; border-radius: 999px; padding: 9px 16px; '
                     'box-shadow: 0 4px 12px rgba(15, 45, 78, 0.08);',
              mobile_extra=f'grid-column: 1 / -1; grid-row: {2 * k}; margin-top: 14px;'),
            p(out, f'grid-column: 3; grid-row: {k + 1}; position: relative; z-index: 1; align-self: center; display: flex; '
                   f'align-items: center; gap: 12px; color: var(--PureWhite); font-size: 14.5px; line-height: 1.5; padding: {pad}; '
                   f'&::before {{ content: ""; flex: 0 0 20px; width: 20px; height: 20px; background: {ICON["check"]} center / contain no-repeat; }}',
              mobile_extra=f'grid-column: 2; grid-row: {2 * k + 1}; align-self: start; align-items: flex-start; gap: 8px; '
                           f'padding: 8px 14px {"18px" if last else "8px"}; &::before {{ flex-basis: 16px; width: 16px; height: 16px; margin-top: 2px; }}',
              mobile='font-size: 13px;'),
        ]
    grid = div(kids, f'width: 100%; display: grid; grid-template-columns: minmax(0, 1fr) 200px minmax(0, 1fr); '
                     f'grid-template-rows: repeat({n + 1}, auto); column-gap: 0;',
               tablet='grid-template-columns: minmax(0, 1fr) 180px minmax(0, 1fr);',
               mobile_extra=f'grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); grid-template-rows: repeat({rows_mx}, auto); column-gap: 10px;')
    foot = div([
        p(VS_END[0], 'flex: 1 1 0; color: var(--DarkGray); line-height: 165%; & strong { color: ' + NAVY + '; font-weight: 600; }',
          gclasses=(TEXT,)),
        p(VS_END[1], 'flex: 1 1 0; color: var(--DarkGray); line-height: 165%; & strong { color: var(--DeepSkyBlue); font-weight: 600; }',
          gclasses=(TEXT,)),
        button('Talk to a Billing Specialist'),
    ], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 32px; padding: 26px 30px; border-radius: 16px; '
       'background: var(--PureWhite); border: 1px solid #E3E9EF; box-shadow: 0 8px 24px rgba(15, 45, 78, 0.05);',
        tablet='flex-direction: column; align-items: center; text-align: center; gap: 16px;',
        mobile='padding: 22px 18px;')
    return section([h2(VS_H), intro(VS_P), grid, foot], 'background-color: var(--PureWhite);')


SERVICE_ICONS = [
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>",                       # eligibility
    "<rect x='5' y='4' width='14' height='17' rx='2'/><path d='M9 4V3h6v1'/><path d='M9 13l2 2 4-4'/>",        # prior auth
    "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M14 5l-4 14'/>",                               # coding
    "<path d='M21 3L10 14'/><path d='M21 3l-7 18-4-7-7-4z'/>",                                                  # claim submission
    "<rect x='3' y='6' width='18' height='13' rx='2'/><path d='M3 10h18'/><path d='M7 15h4'/>",               # payment posting
    "<path d='M20 11a8 8 0 1 0-2.3 5.7'/><path d='M20 4v7h-7'/>",                                               # denials / appeals
    "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",                                                   # A/R follow-up
    "<rect x='3' y='5' width='18' height='14' rx='2'/><circle cx='9' cy='11' r='2.5'/><path d='M5.5 16.5c.7-1.6 2-2.5 3.5-2.5s2.8.9 3.5 2.5'/><path d='M15 10h3M15 13h3'/>",  # credentialing
]


def services_section():
    cards = []
    for k, ((title, body), icon) in enumerate(zip(SERVICES, SERVICE_ICONS), 1):
        cards.append(div([
            div([div([], 'flex: 0 0 48px; width: 48px; height: 48px; border-radius: 12px; background: var(--DeepSkyBlue); position: relative; '
                         f'&::before {{ content: ""; position: absolute; inset: 0; background: {stroke_icon(icon)} center / 24px 24px no-repeat; }}'),
                 p(f'{k:02d}', 'color: var(--LightSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                'display: flex; flex-direction: row; align-items: flex-start; justify-content: space-between;'),
            h(title, 'h3', f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.35;'),
            p(body, 'color: var(--DarkGray); font-size: 15px; line-height: 165%; '
                    '& a { color: var(--DeepSkyBlue); text-decoration: underline; }', gclasses=(TEXT,), mobile='font-size: 15px;'),
        ], 'position: relative; display: flex; flex-direction: column; gap: 14px; padding: 26px 22px 28px; border-radius: 16px; '
           'background: var(--PureWhite); border: 1px solid var(--Lightgray); border-bottom: 3px solid var(--HealthGreen); '
           'box-shadow: 0 8px 22px rgba(15, 45, 78, 0.05); ' + HOVER))
    grid = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 22px;',
               tablet_extra='grid-template-columns: repeat(2, minmax(0, 1fr));',
               mobile='grid-template-columns: minmax(0, 1fr); gap: 16px;')
    return section([h2(SERVICES_H), intro(SERVICES_P, 'width: 80%; text-align: center;'), grid], 'background-color: var(--BackGround);')


# ---------------------------------------------------------------- build
def build(ca, sp, tx):
    random.seed(386956)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    SP = {e['id']: copy.deepcopy(e) for e in sp}
    TX = {e['id']: copy.deepcopy(e) for e in tx}

    hero = json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {NY_HERO}}}')
    assert str(NY_HERO) in hero
    CA['d8ac86e'] = json.loads(hero.replace('Medical Billing California', 'Medical Billing New York'))

    for sid in ('d8ac86e', 'ad92569', 'd4a5b2b', '75d5ffd', 'd303d44', 'df3702f'):
        for i, t in TEXTS.items():
            try:
                set_text(find(CA[sid], i), t)
            except IndexError:
                pass

    # KPIs: heading + three numbers only (the doc has no "Claim More, Faster" box)
    kpi = CA['ad92569']
    kpi['elements'] = [e for e in kpi['elements'] if e['id'] != '476839a']

    # payer cards -> "Where New York Practices Lose Revenue": 4 -> 6 cards, CTA box stays below them
    pay = CA['d4a5b2b']
    BUTTON['src'] = find(pay, '4f02ff5')
    grid = find(pay, '3cc985f')
    cards = grid['elements'] + [copy.deepcopy(grid['elements'][0]), copy.deepcopy(grid['elements'][1])]
    for card, (title, body) in zip(cards, LOSE):
        hd, pp = card['elements']
        hd['settings']['title']['value'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(card, HOVER)
    grid['elements'] = cards
    set_grid_rows(grid, 3, 6)

    # services: own layout (white icon cards, 4 per row) so it doesn't repeat the Lose Revenue cards
    srv = services_section()

    # payers we bill (Texas pastel cards); the doc has no intro paragraph
    bill = TX['f73fb14']
    set_text(find(bill, '278105a'), PAYERS_H)
    bill['elements'] = [e for e in bill['elements'] if e['id'] != '5009b5e']
    tgrid = find(bill, '0efbe0d')
    for card, (title, body) in zip(tgrid['elements'], PAYERS):
        hd, pp = card['elements']
        hd['settings']['title']['value'] = title
        pp['settings']['paragraph']['value'] = body
        add_css(card, HOVER)
    add_css_bp(tgrid, 'mobile_extra', 'grid-template-columns: minmax(0, 1fr); grid-template-rows: none;')

    # FAQ: 6 doc questions
    fq = find(CA['d303d44'], '912f39b')
    for item, cont, (q, ans) in zip(fq['settings']['items'], fq['elements'], FAQ):
        item['item_title'] = q
        cont['elements'][0]['settings']['paragraph']['value'] = ans

    # section backgrounds: neighbours always differ, brand variables only
    for sec, var in ((kpi, 'PureWhite'), (pay, 'PureWhite'), (bill, 'PureWhite'), (CA['ce0a3b8'], 'BackGround'),
                     (CA['75d5ffd'], 'AzureMist'), (CA['d303d44'], 'PureWhite'), (CA['df3702f'], 'BackGround')):
        add_css(sec, f'background-color: var(--{var});')
    tst = CA['5f5a6aed']['settings']
    tst.update({'background_background': 'classic', 'background_color': '#F8F8F8'})   # V3 container; = BackGround

    page = [CA['d8ac86e'], kpi, region_section(), pay, srv, bill, CA['ce0a3b8'], CA['75d5ffd'],
            cities_section(), measure_section(), vs_section(), CA['5f5a6aed'], CA['d303d44'], CA['df3702f']]
    out = json.loads(re.sub(r'utm_source=medical-billing-[a-z-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', 'DMHC', 'IPA', 'CalAIM', 'Kaiser', 'Small Practice', 'small practice', 'Step ']
    ids = []
    for e in out:
        walk(e, lambda x: ids.append(x['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    return [w for w in words if w in t], len(ids)


def load(pid, cache):
    if os.path.exists(cache):
        return json.load(open(cache))
    d = json.loads(mcp.rest('GET', f'wp/v2/states/{pid}?context=edit&_fields=meta')['meta']['_elementor_data']) if pid != SP_ID else \
        json.loads(mcp.rest('GET', f'wp/v2/pages/{pid}?context=edit&_fields=meta')['meta']['_elementor_data'])
    return d


if __name__ == '__main__':
    fresh = '--fresh' in sys.argv
    src = {}
    for pid in (CA_ID, SP_ID, TX_ID):
        cache = f'/tmp/claude-0/src_{pid}.json'
        src[pid] = load(pid, '' if fresh else cache)
    out = build(src[CA_ID], src[SP_ID], src[TX_ID])
    bad, n = check(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ny_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
