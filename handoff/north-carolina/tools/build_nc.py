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
OUTSOURCE_IMG, HELPS_IMG, EXPERTS_IMG = 399943, 399944, 387142        # images already on the page
FEATURE_ICONS = [399945, 399946, 399947, 399948]
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, head, IC = wy.body, wy.sub_h, wy.head, wy.IC
RED = '#C0392B'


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
    lst = bullets(HERO_LIST, color='var(--PureWhite)', css='gap: 14px; & p { font-size: 16.5px; font-weight: 500; }')
    left['elements'] = [e if e['id'] != '5813535' else lst for e in left['elements']]
    for item in lst['elements']:
        for bp in ALL_BP:
            add_css_bp(item, bp, 'color: var(--PureWhite) !important;')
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
    text = col([h2l(EXP_H), body(EXP_P)], '52%')
    return section([row([text, pic(EXPERTS_IMG, 'MedCare MSO certified medical billing experts for North Carolina practices', '44%')])],
                   'background-color: var(--AzureMist);')


def end_section(CA):
    sec = CA['df3702f']
    set_text(find(sec, '4391013'), END_H)
    txt = find(sec, '9dbe4ab')
    txt['elements'] = [e for e in txt['elements'] if e['id'] != '4335f5a']      # the live CTA has no paragraph
    btn = find(sec, '8a33c98')
    set_text(btn, END_BTN)
    btn['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': END_URL}, 'isTargetBlank': None}}
    return sec


# ================================================================ build
def build(ca, tx):
    random.seed(399918)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))

    spec = CA['ce0a3b8']
    add_css(spec, 'background-color: var(--BackGround);')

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
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': acc['settings']['items'][k]['_id'] if k < len(acc['settings']['items']) else nid()}
                                for k, (q, _) in enumerate(FAQ)]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], LINKS)
    acc['elements'] = conts[:len(FAQ)]
    add_css(faq, 'background-color: var(--PureWhite);')
    faq['elements'].append({'id': nid(), 'elType': 'widget', 'widgetType': 'html', 'isInner': False, 'elements': [],
                            'settings': {'html': LINK_JS.replace('ma-links', 'nc-links'), '_css_classes': 'nc-links'}})

    page = [hero_section(CA), top_section(), outsource_section(), helps_section(), spec, why_section(), ehr, experts_section(),
            CA['5f5a6aed'], faq, end_section(CA)]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', ' CA ', ' IPA', 'Dental', 'dental', 'Leaking', 'one business day']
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
