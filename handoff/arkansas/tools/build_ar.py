"""Build the Arkansas state page from the content doc "Medical billing services in Arkansas" (copy is the doc's own text).

  hero (copy + audit form)                                              <- California d8ac86e
  Who Pays This Arkansas Claim? (routing table + closing line)          native               PureWhite
  Billing Traditional Arkansas Medicaid (copy + rule tiles)            native               AzureMist
  How Are ARHOME Claims Billed? (carriers, two routes, takeaway)       native               PureWhite
  PASSE Billing (4 PASSEs, 3 entry steps, rules table, takeaway)       native               LightGreenBackground
  Timely Filing 12-Month Rule + "Don't Let Arkansas Claims Age Out"    native               AzureMist
  Why Arkansas Blue Cross Shapes Commercial Billing (69% / 71%)        native               PureWhite
  specialties ("This section remains the same")                        <- California ce0a3b8 BackGround
  Arkansas Workers' Comp Fee Schedule Rules (lowest of three)          native               LightGreenBackground
  EHR carousel                                                          <- Texas 57e694b     DeepSkyBlue
  How MedCare Handles Arkansas Medical Billing (4 items)               native               AzureMist
  testimonials, FAQs (5)                                                <- California        PureWhite
  Talk to an Arkansas Billing Specialist (closing CTA)                 native               AzureMist
The doc has no hero button.
Writes ../build/ar_data.json; deploy with deploy_ar.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire', 'vermont', 'wyoming', 'iowa'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, intro, p, section  # noqa: E402
from build_ma import LINK_JS, image  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402
import build_wy as wy  # noqa: E402
import build_ia as ia  # noqa: E402

CA_ID, TX_ID = 386954, 386960
STATE = 'Arkansas'
SLUG = 'medical-billing-arkansas'
HERO_IMG = 376853          # shared placeholder until an Arkansas banner is uploaded
THUMB = None
KS_ID = 412021            # Kansas state page: "Why ... Practices Choose MedCare MSO" layout (e18fdb1)
TM_IMG, TF_IMG = 412743, 412742   # infographics (tools/make_infographics.py)

TITLE = 'Medical billing services in Arkansas | MedCare MSO'
DESC = ("Medical billing services in Arkansas for traditional Medicaid, ARHOME plans, PASSE claims, Arkansas Blue Cross and AWCC workers' comp fee "
        "schedule billing.")
LINKS, ALL_BP = wy.LINKS, wy.ALL_BP
small, white, check_dot = nh.small, nh.white, nh.check_dot
body, sub_h, table, cta_strip, head, pill, IC = wy.body, wy.sub_h, wy.table, wy.cta_strip, wy.head, wy.pill, wy.IC
endline = ia.endline

# ================================================================ copy (doc, verbatim)
HERO_H = 'Medical Billing Services in Arkansas'
HERO_P = ('A Medicaid card in Arkansas does not tell who is going to pay for the claim. Traditional Medicaid patients are billed to the state and patients in '
          'ARHOME with a QHP are billed to private plans, like Arkansas Blue Cross Blue Shield, Health Advantage or a Centene plan. A patient with intensive '
          'behavioral health or developmental disability needs may belong to PASSE, which is Provider-Led Arkansas Shared Savings Entity. It has its own claim '
          'routes like Arkansas Total Care, CareSource PASSE, or other plans. So, our medical billing services in Arkansas help medical practices send the claims '
          'to the right payer and avoid claim denials. The whole game in Arkansas medical billing is determining the right payer.')

WP_H = 'Who Pays This <span>Arkansas Claim?</span>'
WP_P = 'This table shows the route of the claims in Arkansas:'
WP_HEAD = ('If the patient is in…', 'The claim goes to…', 'Key rule')
WP_ROWS = [
    ('Traditional Arkansas Medicaid (fee-for-service)', 'Arkansas Medicaid, through the state\'s fiscal agent', '12 months from the date of service'),
    ('ARHOME with a Qualified Health Plan (QHP)', 'The patient\'s QHP carrier (for example, Arkansas Blue Cross, Health Advantage, Octave or a Centene plan)',
     'Follow the carrier\'s provider manual'),
    ('ARHOME, medically frail', 'Traditional Arkansas Medicaid', 'Medically frail members don\'t enroll in a QHP'),
    ('A PASSE', 'Arkansas Total Care, CareSource PASSE, Empower or Summit', 'Follow that PASSE\'s manual. Some allow 365 days from the date of service'),
    ('Commercial employer coverage', 'Usually Arkansas Blue Cross for fully insured plans', 'Check plan type: fully insured or self-funded'),
    ('Workers\' comp', 'The employer\'s carrier', 'AWCC fee schedule. Don\'t bill the injured worker'),
]
WP_END = ('The route must be carefully selected and the most common mistake is to bill each Medicaid patient the same way. Verifying the eligibility of the '
          'patient before every visit is a way to avoid errors and check the latest updates about the coverage. This step helps to determine the plan, the '
          'rules, and the accurate route on which the claim should be sent.')

TM_H = 'Billing Traditional <span>Arkansas Medicaid</span>'
TM_P = ('The Arkansas Department of Human Services runs the Traditional Arkansas Medicaid which is a fee-for-service program. The state is billed directly in '
        'this case. Arkansas Medicaid gives healthcare providers free tools to submit claims electronically. Some rules that govern the traditional Medicaid '
        'claims are worth discussing: a Medicaid claim may have only one billing provider’s charges for services to one beneficiary. National Correct Coding '
        'Initiative (NCCI) applies to all the claim submissions. If there is a conflict as per NCCI rules, the claim is denied. Arkansas Medicaid accepts claims '
        'with national modifiers. There is a short window for prior authorization denials. There are 35 days to request reconsideration of a denied prior '
        'authorization. Our medical billing company in Arkansas keeps an eye on the rules to help ensure clean Medicaid claim submission.')
TM_TILES = [('1', 'billing provider’s charges for services to one beneficiary', IC['id']),
            ('NCCI', 'applies to all the claim submissions', IC['code']),
            ('Modifiers', 'Arkansas Medicaid accepts claims with national modifiers', IC['badge']),
            ('35 days', 'to request reconsideration of a denied prior authorization', IC['clock'])]

AH_H = 'How Are ARHOME <span>Claims Billed?</span>'
AH_P = ('ARHOME (Arkansas Health and Opportunity for Me) is a Medicaid expansion program of the state of Arkansas. The state uses Medicaid funding to buy '
        'coverage for eligible adults  through private Qualified Health Plans (QHPs) instead of paying the medical claims through traditional Medicaid.')
AH_WHY_L = 'Why it matters:'
AH_WHY = ('The medical claims for ARHOME members are processed and paid by different payers. This depends on the member, whether it is in the QHP or '
          'traditional fee-for-service Medicaid. Arkansas DHS reports it.')
CAR_H = 'ARHOME Plans Have Come From Two Carriers'
CARRIERS = [('Arkansas Blue Cross and Blue Shield', ['Arkansas Blue Cross Blue Shield', 'Health Advantage', 'Octave'], 'var(--DeepSkyBlue)', 'var(--AzureMist)'),
            ('Centene', ['Ambetter', 'QCA Health Plan', 'QualChoice Life and Health'], 'var(--HealthGreen)', 'var(--LightGreenBackground)')]
RT_H = 'Two Billing Routes Inside One Program'
ROUTES = [('Route 1: ARHOME members with a QHP', 'the QHP carrier', 'Follow that carrier\'s provider manual, prior authorization list and filing limits.'),
          ('Route 2: Medically frail ARHOME members', 'Arkansas Medicaid', 'They don\'t enroll in a QHP. They receive services through traditional '
           'fee-for-service Medicaid.')]
AH_MEAN = ('An ARHOME patient\'s ID card and eligibility response tell you which carrier to bill. If you bill traditional Medicaid for a QHP member, or a '
           'QHP for a medically frail member, the claim will be denied. ARHOME carrier lineups can also change, so confirm the patient\'s current plan at '
           'every visit.')
AH_SRC = 'Arkansas DHS ARHOME Quarterly Reports.'
MEAN_L = 'What this means for your practice:'

PS_H = 'PASSE Billing for Behavioral Health <span>and IDD Patients</span>'
PS_P = ('The Provider-Led Arkansas Shared Savings Entity (PASSE) is Arkansas Medicaid\'s managed care model for people with intensive behavioral health needs, '
        'intellectual and developmental disabilities (IDD), or both. Each PASSE coordinates physical health, behavioral health and specialized home and '
        'community-based services (HCBS) for its members.')
PS4_H = 'Arkansas Has Four PASSEs'
PASSES = [('PASSE 1', 'Arkansas Total Care'), ('PASSE 2', 'CareSource PASSE'), ('PASSE 3', 'Empower Healthcare Solutions'), ('PASSE 4', 'Summit Community Care')]
IN_H = 'How a Patient Gets Into a PASSE'
ENTRY = [('Independent Assessment:', 'Not every Medicaid patient can join. A qualified person uses a DHS-approved tool to decide whether the patient needs this '
          'level of care.'),
         ('Assigned by rotation:', 'New members are assigned to a PASSE by rotation.'),
         ('Can change later:', 'Members can change plans later, so a patient\'s PASSE can change.')]
PR_H = 'PASSE Billing Rules to Know'
PR_HEAD = ('Rule', 'What it means')
PR_ROWS = [
    ('Who you bill', 'PASSE members are in managed care, not traditional Medicaid, so their claims go to the PASSE. Each PASSE has its own provider manual and rules.'),
    ('Filing limits', 'CareSource PASSE allows 365 calendar days from the date of service or discharge. Arkansas Total Care has listed 365 days from the date of '
     'service. Check Empower\'s and Summit\'s manuals for their limits.'),
    ('Reconsiderations', 'CareSource PASSE gives providers 65 calendar days to request a reconsideration.'),
    ('Balance billing', 'CareSource PASSE tells providers not to balance bill its members. Check your contract with each PASSE.'),
    ('Prior authorization', 'Each PASSE publishes its own list. Outpatient behavioral health and HCBS services often need approval.'),
]
PS_MEAN = ('If you treat behavioral health or IDD patients, confirm PASSE enrollment and which PASSE before you bill. A patient\'s PASSE can change after a '
           'plan switch.')
PS_SRC = ('Arkansas DHS PASSE pages; Ark. Code R. 016.06.18-012; CareSource PASSE quick reference guide and 2026 manual addendum; Arkansas Total Care '
          'provider materials.')

TF_H = 'Arkansas Medicaid Timely Filing: <span>The 12-Month Rule</span>'
TF_P = ('Arkansas Medicaid pays the claims that it receives within 12 months of the date of service. There is a federal regulation (42 CFR 447.45) that '
        'creates this rule and requires state Medicaid agencies to have providers submit claims within one year from the date of service. There are other '
        'rules too which also need to be discussed here: the patients who have both insurances, Medicare and Medicaid follow the same one year deadline. If '
        'there are corrections required to be made in the claims, the time window is the same, which is 12 months. Working with other insurers does not stop '
        'the 12-month clock, so medical practices need to file Medicaid even if they are not getting answers from other insurers. As a medical billing company '
        'in Arkansas, we follow the specific timelines of insurers and keep track of your payments.')
TF_TILES = [('12 months', 'from the date of service', 'var(--DeepSkyBlue)'), ('Medicare + Medicaid', 'the same one year deadline', 'var(--DeepSkyBlue)'),
            ('Corrections', 'the same window, which is 12 months', 'var(--DeepSkyBlue)'),
            ('Other insurers', 'working with them does not stop the 12-month clock', 'var(--HealthGreen)')]
CTA = ('Don\'t Let Arkansas Claims Age Out', 'Traditional Medicaid, PASSE and ARHOME plans don\'t share one deadline. Let us match each claim to the right one.',
       'Talk to a Billing Specialist')

BC_H = 'Why Arkansas Blue Cross Shapes <span>Commercial Billing</span>'
BC_P = ('The market is concentrated and Arkansas Blue Cross and Blue Shield holds a major share, about 69% of the large-group market and about 71% of the '
        'small-group market. Most practices in the state of Arkansas have to deal with this commercial insurer and follow its policies. If there is any change '
        'in the policy of Arkansas Blue Cross and Blue Shield, it impacts the commercial revenue. There is one thing that practices should be cautious of: the '
        'figures about the market share are only for fully insured plans. Many large employers have self-funded plans and these plans can follow different '
        'benefits even when Blue Cross manages them. Our medical billing services in Arkansas help manage the commercial claims for healthcare providers and '
        'send accurate claims to the right payers.')
BC_SHARES = [('Large-group market', 69), ('Small-group market', 71)]
BC_LBL = 'Arkansas Blue Cross and Blue Shield'

WC_H = 'Arkansas Workers\' Comp <span>Fee Schedule Rules</span>'
WC_P = ('There is a published fee schedule from the Arkansas Workers’ Compensation Commission (AWCC) on which the workers’ comp claims are processed. This fee '
        'schedule is based on the rules of Medicare, which is based on relative value units and the Arkansas-specific conversion factors. Providers get the '
        'lowest amount among the usual charge, this fee schedule and the MCO/PPO contract price. In case of hospitals, inpatient care has its own schedule and '
        'it is paid under the AWCC Inpatient Hospital Fee Schedule. The treatments follow the Official Disability Guidelines (ODG) under Arkansas workers\' comp.')
WC_THREE = ['usual charge', 'AWCC fee schedule', 'MCO/PPO contract price']
WC_LOW = 'Providers get the lowest amount'
WC_CHIPS = [('AWCC Inpatient Hospital Fee Schedule', IC['hospital']), ('Official Disability Guidelines (ODG)', IC['doc'])]

EHR_H = 'EHR Flexible Solutions in Arkansas'

HW_H = 'How MedCare Handles <span>Arkansas Medical Billing</span>'
HW = [('Before the visit, our medical billing experts check the eligibility of patients whether it is traditional Medicaid, ARHOME QHP or PASSE.', 'shield'),
      ('We follow the rules of the specific insurer depending on the route of the claim to avoid claim denials.', 'send'),
      ('Our medical billing company in Arkansas understands that Medicaid claims need to be submitted even if we do not hear anything from commercial payers. '
       'We follow the timely filing limits in the state.', 'clock'),
      ('The claims of Arkansas Blue Cross and Blue Shield are handled by our team based on their rules.', 'bc')]

FAQ = [
    ('How does a patient qualify for PASSE?', 'An independent Assessment determines the qualification for PASSE. There is a DHS-approved assessment tool which '
     'is used by a qualified professional. This professional checks whether the patient needs behavioral health or developmental disability services at the '
     'PASSE level. If the patients do not qualify for PASSE, they stay in the Medicaid coverage. When it comes to billing, it cannot be assumed that the '
     'behavioral health patient is in the PASSE. The only check is to verify the eligibility whether they are enrolled in the PASSE or not.'),
    ('What if Arkansas Medicaid eligibility is approved more than 12 months after the service?', 'The 12 months are counted from the Medicaid approval date, '
     'not the date of service. After that, the claims are denied for timely filing. Providers need to verify the approval date. If there is an earlier denial '
     'or rejection, keep it as proof of timely filing.'),
    ('Does Arkansas Medicaid apply NCCI edits?', 'Yes. National Correct Coding Initiative (NCCI) editing applies to all claim submissions in the Arkansas '
     'Medicaid. The national modifiers are accepted by Arkansas Medicaid and all the NCCI rules are applicable.'),
    ('How is an AWCC fee schedule amount calculated?', 'Take the national fully implemented non-facility total RVUs for the CPT code from the Medicare RBRVS and '
     'multiply by the Arkansas conversion factor for that code. Then compare the result with your usual charge and any MCO/PPO contract price. The carrier pays '
     'the lowest of the three.'),
    ('Does a self-funded employer plan follow Arkansas Blue Cross rules?', 'This does not always happen. A self-funded plan sets its own benefits and '
     'exclusions, even when a Blue Cross company administers it. Check the member ID and verify the benefits of the patients.'),
]
END_H = 'Talk to an Arkansas Billing Specialist'
END_P = ('Not sure which payer should get your Arkansas claims? Request a billing assessment and we\'ll review how your Medicaid, ARHOME, PASSE, commercial and '
         'workers\' comp claims are routed.')
END_BTN = 'Request Free Audit'


# ================================================================ helpers
def takeaway(label, text, src=None):
    kids = [div([me.icon_tile(IC['badge'], 'rgba(255, 255, 255, 0.16)', 44), white(h(label, 'h3', 'font-size: 1.15rem; font-weight: 600; line-height: 1.35;'))],
                'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
            p(text, 'color: rgba(255, 255, 255, 0.9); font-size: 15px; line-height: 1.7;')]
    if src:
        kids.append(p(f'<strong>Sources:</strong> {src}', 'color: rgba(255, 255, 255, 0.7); font-size: 12.5px; line-height: 1.6; padding-top: 12px; '
                                                          'border-top: 1px solid rgba(255, 255, 255, 0.16); & strong { color: var(--PureWhite); font-weight: 600; }'))
    return div(kids, f'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 28px 30px; border-radius: 20px; '
                     f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2); ' + HOVER,
               mobile='padding: 22px 18px;')


def chip(t, c=NAVY, bg='var(--PureWhite)', border='var(--LightSkyBlue)'):
    return p(t, f'width: auto; color: {c}; background: {bg}; font-size: 14px; font-weight: 600; padding: 8px 14px; border-radius: 10px; border: 1px solid {border};')


def rings(shares, label, width='40%'):
    items = []
    for lbl, pct in shares:
        items.append(div([div([p(f'{pct}%', 'color: var(--DeepSkyBlue); font-size: 2rem; font-weight: 700; line-height: 1;')],
                              f'width: 150px; height: 150px; border-radius: 50%; display: flex; align-items: center; justify-content: center; '
                              f'background: radial-gradient(closest-side, #FFFFFF 78%, transparent 79%), conic-gradient(#0367A1 0 {pct}%, #D9ECF8 {pct}% 100%);'),
                          p(lbl, f'color: {NAVY}; font-size: 15px; font-weight: 600; text-align: center;')],
                         'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 14px;'))
    return div([p(label, f'{LABEL} color: var(--DarkGray); text-align: center;'),
                div(items, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px;')],
               f'width: {width}; display: flex; flex-direction: column; gap: 24px; padding: 34px 28px; border-radius: 22px; background: var(--PureWhite); '
               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 34px rgba(15, 45, 78, 0.08); ' + HOVER, tablet='width: 100%;', mobile='padding: 24px 16px;')


def pic(att, alt, width='42%'):
    return div([image(att, alt, ())], f'width: {width}; display: flex; justify-content: center; & img {{ width: 100% !important; height: auto !important; }}',
               tablet='width: 70%;', mobile='width: 100%;')


def text_row(title, txt, side, text_w='56%'):
    text = div([wy.h2(title, 'text-align: start;', tablet='text-align: center;'), body(txt)], f'width: {text_w}; display: flex; flex-direction: column; gap: 16px;',
               tablet='width: 100%;')
    return div([text, side], 'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
               tablet='flex-direction: column; gap: 28px;')


# ================================================================ sections
def who_section():
    def cells(r):
        return [p(r[0], f'color: {NAVY}; font-size: 15px; font-weight: 600; line-height: 1.45;'),
                div([p('→', 'width: auto; color: var(--HealthGreen); font-size: 18px; font-weight: 700; line-height: 1.4;'),
                     p(r[1], 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 14.5px; line-height: 1.6;')],
                    'display: flex; flex-direction: row; align-items: flex-start; gap: 10px;'),
                p(r[2], f'width: auto; align-self: flex-start; color: var(--DeepSkyBlue); background: var(--AzureMist); font-size: 13.5px; font-weight: 600; '
                        'padding: 6px 12px; border-radius: 10px; line-height: 1.5;')]
    tbl = table(WP_HEAD, WP_ROWS, '1.1fr 1.5fr 1.2fr', cells_fn=cells)
    return section([head(WP_H, WP_P, wide=True), tbl, endline(WP_END)], 'background-color: var(--PureWhite);')


def trad_section():
    return section([text_row(TM_H, TM_P, pic(TM_IMG, 'Traditional Arkansas Medicaid claim rules'))], 'background-color: var(--AzureMist);')


def arhome_section():
    why = div([p(AH_WHY_L, f'{LABEL} color: var(--HealthGreen); font-size: 12px;'), p(AH_WHY, f'color: {NAVY}; font-size: 15.5px; font-weight: 500; line-height: 1.65;')],
              'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 20px 24px; border-radius: 16px; background: var(--LightGreenBackground); '
              'border-left: 4px solid var(--HealthGreen);')
    cars = [div([div([me.icon_tile(IC['bc'] if k == 0 else IC['bldg'], c, 46), sub_h(name)], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px;'),
                 div([chip(x, NAVY, 'var(--PureWhite)', c) for x in plans], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px;')],
                f'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 18px; background: {bg}; border-top: 4px solid {c}; ' + HOVER)
            for k, (name, plans, c, bg) in enumerate(CARRIERS)]
    routes = []
    for k, (t, bill, note) in enumerate(ROUTES):
        c = 'var(--DeepSkyBlue)' if k == 0 else 'var(--HealthGreen)'
        routes.append(div([p(t, f'color: {NAVY}; font-size: 1.1rem; font-weight: 600; line-height: 1.4;'),
                           div([p('Bill:', f'{LABEL} color: var(--DarkGray); font-size: 11.5px;'),
                                p(bill, f'width: auto; color: var(--PureWhite); background: {c}; font-size: 14px; font-weight: 600; padding: 6px 14px; border-radius: 999px;')],
                               'display: flex; flex-direction: row; align-items: center; gap: 10px;'),
                           small(note)],
                          f'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 26px; border-radius: 18px; background: var(--PureWhite); '
                          f'border: 1px solid var(--Lightgray); border-left: 5px solid {c}; box-shadow: 0 10px 26px rgba(15, 45, 78, 0.05); ' + HOVER))
    g2 = lambda kids: div(kids, 'width: 100%; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; align-items: stretch;',
                          tablet='grid-template-columns: minmax(0, 1fr);')
    block = lambda t, kids: div([sub_h(t)] + kids, 'width: 100%; display: flex; flex-direction: column; gap: 16px;')
    return section([head(AH_H, AH_P, wide=True), why, block(CAR_H, [g2(cars)]), block(RT_H, [g2(routes)]), takeaway(MEAN_L, AH_MEAN, AH_SRC)],
                   'background-color: var(--PureWhite);')


def passe_section():
    four = div([div([p(n, f'{LABEL} color: var(--PureWhite); background: var(--HealthGreen); padding: 4px 10px; border-radius: 6px; width: auto; align-self: center;'),
                     p(t, f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; text-align: center; line-height: 1.4;')],
                    'width: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; padding: 24px 18px; '
                    'border-radius: 18px; background: var(--PureWhite); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER)
                for n, t in PASSES],
               'width: 100%; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px;',
               tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    steps = []
    for k, (lead, t) in enumerate(ENTRY):
        steps.append(div([p(str(k + 1), 'flex: 0 0 44px; width: 44px; height: 44px; border-radius: 50%; background: var(--DeepSkyBlue); color: var(--PureWhite); '
                                        'font-size: 1.05rem; font-weight: 700; display: flex; align-items: center; justify-content: center;'),
                          p(f'<strong>{lead}</strong> {t}', f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.65; '
                                                            f'& strong {{ color: {NAVY}; font-weight: 600; }}')],
                         'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 16px; padding: 22px; border-radius: 18px; '
                         'background: var(--PureWhite); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER))
    entry = div(steps, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; align-items: stretch;',
                tablet='grid-template-columns: minmax(0, 1fr);')
    rules = table(PR_HEAD, PR_ROWS, '0.7fr 2fr')
    block = lambda t, kid: div([sub_h(t), kid], 'width: 100%; display: flex; flex-direction: column; gap: 16px;')
    return section([head(PS_H, PS_P, wide=True), block(PS4_H, four), block(IN_H, entry), block(PR_H, rules), takeaway(MEAN_L, PS_MEAN, PS_SRC)],
                   'background-color: var(--LightGreenBackground);')


def tf_section():
    t, txt, label = CTA
    b = wy.btn(label)
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'tablet', 'align-self: center;')
    cta = div([h(t, 'h2', 'color: var(--PureWhite); font-size: 1.4rem; font-weight: 600; line-height: 1.3;'),
               p(txt, 'color: rgba(255, 255, 255, 0.9); font-size: 15px; line-height: 1.65;'), b],
              f'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 26px 28px; border-radius: 20px; '
              f'background: linear-gradient(135deg, var(--DeepSkyBlue) 0%, {NAVY} 100%); box-shadow: 0 16px 36px rgba(3, 103, 161, 0.2); ' + HOVER,
              tablet='align-items: center; text-align: center;', mobile='padding: 22px 18px;')
    text = div([wy.h2(TF_H, 'text-align: start;', tablet='text-align: center;'), body(TF_P), cta],
               'width: 54%; display: flex; flex-direction: column; gap: 18px;', tablet='width: 100%;')
    row = div([pic(TF_IMG, 'Arkansas Medicaid 12-month timely filing rule'), text],
              'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 44px;',
              tablet='flex-direction: column-reverse; gap: 28px;')
    return section([row], 'background-color: var(--AzureMist);')


def bc_section():
    return section([text_row(BC_H, BC_P, rings(BC_SHARES, BC_LBL))], 'background-color: var(--PureWhite);')


WC_VALS = [('usual charge', IC['cash']), ('AWCC fee schedule', IC['doc']), ('MCO/PPO contract price', IC['bldg'])]
WC_INFO = [('Relative value units × Arkansas-specific conversion factors', 'This fee schedule is based on the rules of Medicare.', IC['code']),
           ('AWCC Inpatient Hospital Fee Schedule', 'In case of hospitals, inpatient care has its own schedule.', IC['hospital']),
           ('Official Disability Guidelines (ODG)', 'The treatments follow the ODG under Arkansas workers\' comp.', IC['shield'])]


def wc_section():
    vals = []
    for k, (t, icon) in enumerate(WC_VALS):
        vals.append(div([me.icon_tile(icon, 'var(--DeepSkyBlue)', 50), p(t, f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; text-align: center; line-height: 1.35;')],
                        'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 12px; padding: 24px 16px; border-radius: 18px; '
                        'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue); ' + HOVER))
    eq = div(vals, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px;', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    result = div([p('↓', 'color: var(--PureWhite); font-size: 26px; font-weight: 700; line-height: 1;', tablet='display: none;'),
                  p(WC_LOW, 'color: var(--PureWhite); font-size: 1.2rem; font-weight: 700; text-align: center; line-height: 1.35;')],
                 'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 22px; border-radius: 18px; background: var(--HealthGreen); '
                 'box-shadow: 0 14px 30px rgba(126, 177, 62, 0.3);')
    panel = div([eq, result], 'width: 100%; display: flex; flex-direction: column; gap: 18px; padding: 28px; border-radius: 24px; background: var(--AzureMist); '
                              'border: 1px dashed var(--SkyBlue);', mobile='padding: 18px;')
    info = div([div([me.icon_tile(icon, 'var(--HealthGreen)', 46), p(t, f'color: {NAVY}; font-size: 1.05rem; font-weight: 600; line-height: 1.4;'), small(s_, 'font-size: 14.5px;')],
                    'width: 100%; display: flex; flex-direction: column; gap: 12px; padding: 26px 24px; border-radius: 18px; background: var(--PureWhite); '
                    'border-top: 4px solid var(--HealthGreen); box-shadow: 0 10px 26px rgba(15, 45, 78, 0.06); ' + HOVER)
                for t, s_, icon in WC_INFO],
               'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; align-items: stretch;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head(WC_H, WC_P, wide=True), panel, info], 'background-color: var(--LightGreenBackground);')


def how_section(ks_sec):
    """Kansas "Why Kansas Practices Choose MedCare MSO" (e18fdb1), as on Alaska: heading + check list left, photo right."""
    sec = ks_sec
    set_text(find(sec, '18265c0'), re.sub(r'</?span>', '', HW_H))
    col = find(sec, '83bf197')
    col['elements'] = [e for e in col['elements'] if e['id'] != '2bb7ff9']      # the doc has no intro line here
    lst = find(sec, 'b844adb')['settings']
    old = lst['icon_list']
    lst['icon_list'] = [{'text': t, '_id': old[k]['_id'] if k < len(old) else nid()} for k, (t, _) in enumerate(HW)]
    return sec


def end_section(ca_sec):
    """The standard bottom CTA band used on the state and specialty pages (California df3702f): heading + line left, button right."""
    sec = ca_sec
    set_text(find(sec, '4391013'), END_H)
    set_text(find(sec, '4335f5a'), END_P)
    set_text(find(sec, '8a33c98'), END_BTN)
    return sec


# ================================================================ build
def build(ca, tx, ks):
    random.seed(4151)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    TX = {e['id']: copy.deepcopy(e) for e in tx}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))
    KS = {e['id']: copy.deepcopy(e) for e in ks}

    hero = json.loads(json.dumps(CA['d8ac86e']).replace('"image-attachment-id", "value": 376853}', f'"image-attachment-id", "value": {HERO_IMG}}}')
                      .replace('Medical Billing California', f'Medical Billing {STATE}'))
    add_css(find(hero, '8202ebb'), 'background-color: var(--PureWhite);')
    set_text(find(hero, '9e08573'), HERO_H)
    set_text(find(hero, '5813535'), HERO_P)
    for bp in ALL_BP:
        add_css_bp(find(hero, '5813535'), bp, 'color: var(--PureWhite) !important;')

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
                            'settings': {'html': LINK_JS.replace('ma-links', 'ar-links'), '_css_classes': 'ar-links'}})

    page = [hero, who_section(), trad_section(), arhome_section(), passe_section(), tf_section(), bc_section(), spec, wc_section(), ehr, how_section(KS['e18fdb1']),
            CA['5f5a6aed'], faq, end_section(CA['df3702f'])]
    out = json.loads(re.sub(r'utm_source=[a-z0-9-]+', 'utm_source=' + SLUG, json.dumps(page)))
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check(out):
    t = json.dumps(out, ensure_ascii=False)
    words = ['California', 'Medi-Cal', 'Texas', 'Kentucky', 'Alabama', 'Missouri', 'Maine', 'Hampshire', 'Vermont', 'Idaho', 'Wyoming', 'Utah', 'Iowa', 'Kansas', 'KanCare',
             'IPA ', 'CMIA', 'Ops:']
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
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'ar_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'leftover words:', bad, 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
