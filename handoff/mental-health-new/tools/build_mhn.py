"""Build the "Mental Health New" page from the design export "Mental Health Billing Page" (header/footer and the orange
"Schedule a free Demo" band, which the live footer already has, are left out).

Native Elementor V4 elements for every section; two V3 widgets reused from the California page so they behave like the
rest of the site: the nested-accordion (FAQ) and the Elementor Pro lead form (final CTA).
No new global classes: sections use parent-container, H2s specialties-heading, body copy global-text; the rest is local style.
Images and icons come from the Media Library (../media.json, uploaded by upload_assets.py). All links are "#" for now.
Writes ../build/mhn_data.json; deploy with deploy_mhn.py.
"""
import copy, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
from build_sc import add_css, find, nid, regen_ids, set_text, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, TEXT, add_css_bp, div, h, p, section  # noqa: E402
from build_ma import h2, image  # noqa: E402
import build_me as me  # noqa: E402

CA_ID = 386954
MEDIA = json.load(open(os.path.join(HERE, '..', 'media.json')))
TITLE = 'Mental Health New'
SLUG = 'mental-health-new'
LINK = '#'
INK = '#14212B'
CARD = ('background: rgba(255, 255, 255, 0.62); backdrop-filter: blur(20px) saturate(180%); -webkit-backdrop-filter: blur(20px) saturate(180%); '
        'border: 1px solid rgba(255, 255, 255, 0.85); border-radius: 16px; '
        'box-shadow: 0 0 0 1px rgba(3, 103, 161, 0.06), inset 0 1px 0 rgba(255, 255, 255, 0.9), 0 20px 48px -30px rgba(3, 59, 92, 0.22); ')
# page background from the design: base gradient + alternating blue / yellow / green glows down the page
GLOWS = [('L', 0, 'rgba(156, 216, 246, .55)'), ('R', 2, 'rgba(253, 240, 196, .6)'), ('R', 11, 'rgba(198, 226, 190, .55)'), ('L', 19, 'rgba(156, 216, 246, .5)'),
         ('R', 28, 'rgba(253, 240, 196, .55)'), ('L', 37, 'rgba(198, 226, 190, .55)'), ('R', 46, 'rgba(156, 216, 246, .5)'), ('L', 55, 'rgba(253, 240, 196, .55)'),
         ('R', 64, 'rgba(198, 226, 190, .55)'), ('L', 73, 'rgba(156, 216, 246, .5)'), ('R', 82, 'rgba(198, 226, 190, .5)')]
PAGE_BG = ', '.join(f'radial-gradient(700px 560px at {"280px" if side == "L" else "calc(100% - 270px)"} {top + 3}%, {c}, transparent)'
                    for side, top, c in GLOWS) + ', linear-gradient(100deg, #EEF6FC 0%, #FCFCF6 45%, #F7FAEF 75%, #EEF6FC 100%)'
SEC = 'background: transparent;'
HERO_BG = ('background: radial-gradient(55% 60% at 18% 38%, rgba(241, 248, 236, .95), rgba(241, 248, 236, 0) 75%), '
           'radial-gradient(40% 45% at 4% 62%, rgba(198, 226, 190, .4), rgba(198, 226, 190, 0) 75%), '
           'linear-gradient(180deg, rgba(247, 250, 239, .85) 0%, rgba(247, 250, 239, .45) 55%, rgba(247, 250, 239, 0) 100%); position: relative; '
           '&::before { content: ""; position: absolute; inset: 0; pointer-events: none; z-index: 0; '
           'background-image: radial-gradient(rgba(3, 103, 161, .10) 1px, transparent 1px); background-size: 22px 22px; '
           '-webkit-mask-image: linear-gradient(180deg, #000, transparent 60%); mask-image: linear-gradient(180deg, #000, transparent 60%); } '
           '& > * { position: relative; z-index: 1; }')
PANEL = 'border-radius: 32px; border: 1px solid rgba(255, 255, 255, 0.85); box-shadow: 0 30px 80px -50px rgba(3, 59, 92, 0.3); '
PANEL_GRAD = 'background: linear-gradient(100deg, rgba(230, 243, 252, .95) 0%, rgba(253, 252, 244, .95) 50%, rgba(240, 247, 228, .95) 100%); '
LINKS = '& a { color: var(--DeepSkyBlue); text-decoration: underline; text-underline-offset: 3px; }'
BODY = f'color: var(--DarkGray); font-size: 15px; line-height: 1.7; {LINKS}'
GRAD_BLUE = f'linear-gradient(135deg, var(--DeepSkyBlue), {NAVY})'


def mid(name):
    return MEDIA[name]['id']


def murl(name):
    return MEDIA[name]['url']


# ---------------------------------------------------------------- small parts
IMGFIT = '& img { width: 100% !important; height: 100% !important; max-width: none; display: block; object-fit: contain; }'


def icon(name, color='blue', size=22):
    img = image(mid(f'mh-icon-{name}-{color}.webp'), '', ())
    return div([img], f'width: {size}px; height: {size}px; flex: 0 0 {size}px; {IMGFIT}')


def tile(name, color, bg, size=44, isize=22, radius='12px'):
    return div([icon(name, color, isize)], f'width: {size}px; height: {size}px; flex: 0 0 {size}px; border-radius: {radius}; background: {bg}; '
                                         'display: flex; align-items: center; justify-content: center;')


def pill(text, dot=False, center=True):
    t = (f'<span></span>{text}' if dot else text)
    return p(t, f'width: auto; align-self: {"center" if center else "flex-start"}; padding: 6px 16px; border-radius: 999px; '
                f'border: 1px solid rgba(126, 177, 62, 0.55); background: var(--PureWhite); color: {INK}; font-size: 13px; font-weight: 500; '
                '& span { display: inline-block; width: 7px; height: 7px; border-radius: 50%; background: var(--HealthGreen); margin-right: 8px; vertical-align: middle; }',
             tablet='align-self: center;')


def head(eyebrow, title, intro=None, center=True):
    kids = [pill(eyebrow, center=center),
            h2(title, 'text-align: center;' if center else 'text-align: start;', tablet='text-align: center;')]
    if intro:
        kids.append(p(intro, BODY + f' font-size: 16px; text-align: {"center" if center else "start"}; {"max-width: 760px;" if center else ""}',
                      gclasses=(TEXT,), tablet='text-align: center;'))
    return div(kids, f'width: 100%; display: flex; flex-direction: column; align-items: {"center" if center else "flex-start"}; gap: 16px;',
               tablet='align-items: center;')


def check(text, css='', color='green', size=18, tcss=''):
    return div([icon('check', color, size), p(text, f'flex: 1 1 0; min-width: 0; color: {INK}; font-size: 15px; font-weight: 500; line-height: 1.55; {tcss}')],
               f'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 10px; & img {{ margin-top: 3px; }} {css}')


BTN_SHAPE = ('border-radius: 12px !important; height: 46px; overflow: hidden; padding: 0 8px 0 24px !important; font-size: 14px; font-weight: 500; '
             'box-shadow: 0 10px 24px rgba(126, 176, 62, 0.28); & .btn-text { line-height: 46px; } ')


def btn(text, kind='green', arrow=True):
    b = me.btn(text, LINK)
    add_css(b, BTN_SHAPE + ('' if kind == 'white' else '&:hover { background: #6E9C33 !important; }'))
    a_icon = murl('mh-icon-arrow-green.webp') if kind == 'green' else murl('mh-icon-arrow-blue.webp')
    if kind == 'white':
        add_css(b, f'background: var(--PureWhite) !important; color: {INK} !important; border: 1px solid var(--LightSkyBlue) !important;')
    if kind == 'full':
        add_css(b, 'width: 100%; justify-content: center; padding: 0 8px !important;')
    if arrow:
        add_css(b, 'display: inline-flex; align-items: center; gap: 12px; transition: transform .3s ease, box-shadow .3s ease; '
                   f'&::after {{ content: ""; width: 30px; height: 30px; border-radius: 8px; background: #fff url("{a_icon}") center / 15px 15px no-repeat; '
                   'transition: transform .3s ease; } '
                   '&:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(126, 177, 62, 0.35); } &:hover::after { transform: translateX(3px); }')
    else:
        add_css(b, 'transition: transform .3s ease, box-shadow .3s ease; &:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(3, 103, 161, 0.18); }')
    return b


def phone_btn():
    b = me.btn('800-640-6409', LINK)
    add_css(b, f'display: inline-flex; align-items: center; gap: 10px; background: var(--PureWhite) !important; color: {INK} !important; '
               'border-radius: 12px !important; height: 46px; overflow: hidden; padding: 0 22px !important; font-size: 14px; font-weight: 500; '
               '& .btn-text { line-height: 46px; } '
               'border: 1px solid rgba(3, 103, 161, 0.08) !important; box-shadow: 0 6px 18px rgba(3, 59, 92, 0.10); transition: transform .3s ease, box-shadow .3s ease; '
               f'&::before {{ content: ""; width: 18px; height: 18px; background: url("{murl("mh-icon-phone-blue.webp")}") center / contain no-repeat; }} '
               '&:hover { transform: translateY(-2px); box-shadow: 0 10px 24px rgba(3, 103, 161, 0.18); }')
    return b


def grid(kids, cols, gap=20, tablet=2, mobile=1, css=''):
    return div(kids, f'width: 100%; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: {gap}px; {css}',
               tablet=f'grid-template-columns: repeat({tablet}, minmax(0, 1fr));', mobile_extra=f'grid-template-columns: repeat({mobile}, minmax(0, 1fr));')


def row(kids, gap=56, align='center', css='', **bp):
    bp.setdefault('tablet', 'flex-direction: column; gap: 36px;')
    return div(kids, f'width: 100%; display: flex; flex-direction: row; align-items: {align}; gap: {gap}px; {css}', **bp)


def col(kids, width, gap=18, css='', **bp):
    bp.setdefault('tablet', 'width: 100%;')
    return div(kids, f'width: {width}; display: flex; flex-direction: column; gap: {gap}px; {css}', **bp)


def chip(text, color='var(--DeepSkyBlue)', bg='var(--AzureMist)', mono=False):
    return p(text, f'width: auto; display: inline-block; padding: 3px 10px; border-radius: 7px; background: {bg}; color: {color}; font-size: 12.5px; '
                   f'font-weight: 600; {"font-family: ui-monospace, Menlo, monospace;" if mono else ""}')


def chips(items, **kw):
    return div([chip(t, **kw) for t in items], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 6px;')


def small(text, css=''):
    return p(text, f'color: var(--DarkGray); font-size: 13.5px; line-height: 1.6; {css}')


def bold(text, css=''):
    return p(text, f'color: {INK}; font-size: 15px; font-weight: 600; line-height: 1.4; {css}')


def h3(text, css='', **bp):
    return h(text, 'h3', f'color: {INK}; font-size: 1.15rem; font-weight: 500; line-height: 1.35; {css}', **bp)


# ---------------------------------------------------------------- 1. hero + trust bar
def hero(CA):
    left = col([
        pill('Mental Health Billing Services', dot=True, center=False),
        h('Mental Health Billing Services for <span>Therapists, Psychologists &amp; Group Practices</span>', 'h1',
          f'color: {INK}; font-size: 3.1rem; font-weight: 400; line-height: 1.12; letter-spacing: -0.02em; & span {{ color: var(--DeepSkyBlue); }}',
          laptop='font-size: 2.7rem;', tablet='font-size: 2.4rem; text-align: center;', mobile='font-size: 2rem;'),
        p('Stop spending your evenings on insurance portals. MedCare MSO\'s mental health billing services handle your therapy claims, credentialing '
          'and denials from start to finish, so you get paid on time and spend your time with clients, not paperwork.',
          BODY + ' font-size: 16.5px;', gclasses=(TEXT,), tablet='text-align: center;'),
        div([check('Certified coders who work only on mental health claims'),
             check('You pay a percentage of collections. No setup fee and no long-term contract'),
             check('Works with the EHR you already use, including SimplePractice and TherapyNotes')],
            'width: 100%; display: flex; flex-direction: column; gap: 12px;'),
        div([btn('Get a Free Billing Audit'), phone_btn()], 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; gap: 12px; margin-top: 6px;',
            tablet='justify-content: center;'),
        small('Free review of your last 90 days of claims · No commitment', 'font-size: 13px;', ),
    ], '50%', gap=20, tablet='width: 100%; align-items: center;')

    form = audit_form(CA, 'hero_', 'Mental Health Hero Audit', 'Mental Health New - Hero Free Audit Request')
    right = form_card(form, 'Get your free billing audit',
                      'width: 44%; background: rgba(255, 255, 255, .9); backdrop-filter: blur(20px) saturate(180%); -webkit-backdrop-filter: blur(20px) saturate(180%); '
                      'border: 1px solid rgba(255, 255, 255, .85); box-shadow: 0 0 0 1px rgba(3, 103, 161, .07), 0 30px 60px -24px rgba(3, 59, 92, .28);',
                      tablet='width: 80%;', mobile_extra='width: 100%;')

    stats = []
    for k, (n, t) in enumerate([('98.5%', 'First-pass clean claims'), ('96%', 'Collection ratio'), ('35%', 'Average A/R reduction'),
                                ('250+', 'Mental health practices served')]):
        stats.append(div([p(n, 'color: var(--DeepSkyBlue); font-size: 2.6rem; font-weight: 400; line-height: 1;', mobile='font-size: 2rem;'),
                          small(t, 'font-size: 14px;')],
                         'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 14px 24px; border-radius: 14px; '
                         'transition: transform .3s ease, box-shadow .3s ease, background .3s ease; '
                         '&:hover { transform: scale(1.04); background: #fff; box-shadow: 0 16px 36px -14px rgba(3, 103, 161, .3); } '
                         '&:hover p:first-child { color: var(--HealthGreen); } & p:first-child { transition: color .3s ease; }' +
                         ('' if k == 0 else ' border-left: 1px solid rgba(3, 103, 161, .1);'),
                         tablet='border-left: 0; padding: 4px 8px;'))
    badges = div([div([icon(i, 'blue', 15), p(t, f'color: {INK}; font-size: 13px; font-weight: 500;')],
                      'width: auto; display: flex; flex-direction: row; align-items: center; gap: 8px; padding: 7px 14px; border-radius: 999px; '
                      'border: 1px solid var(--LightSkyBlue); background: var(--PureWhite);')
                  for i, t in (('shield', 'AAPC &amp; AHIMA Certified Coders'), ('lock', 'HIPAA Compliant'), ('doc', 'BAA Signed With Every Client'))],
                 'width: auto; display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px;', tablet='justify-content: center;')
    trust = div([grid(stats, 4, 0, 2, 2, 'row-gap: 22px;'),
                 div([small('Based on MedCare MSO client data, 2024–2025.', 'font-size: 13px;'), badges],
                     'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 16px; padding-top: 22px; '
                     'border-top: 1px solid var(--LightSkyBlue);', tablet='flex-direction: column; text-align: center;')],
                'width: 100%; display: flex; flex-direction: column; gap: 24px; padding: 30px 34px 22px; border-radius: 24px; background: rgba(255, 255, 255, .62); '
                'backdrop-filter: blur(20px) saturate(180%); -webkit-backdrop-filter: blur(20px) saturate(180%); border: 1px solid rgba(255, 255, 255, .85); '
                'box-shadow: 0 0 0 1px rgba(3, 103, 161, .07), inset 0 1px 0 rgba(255, 255, 255, .9), 0 30px 60px -30px rgba(3, 59, 92, .25); margin-top: 40px;',
                mobile='padding: 22px 14px;')
    return section([row([left, right], 64), trust],
                   HERO_BG + ' gap: 30px;')


# ---------------------------------------------------------------- 2. pain points
PAIN = [('ban', '90837 Claims Denied or Downcoded', 'Payers review 60-minute sessions more closely than any other therapy code.',
         'We make sure session time and notes support the code'),
        ('calendar', 'Credentialing That Drags On for Months', 'Every month off-panel is a month of clients you can\'t see in-network.',
         'We file, track and follow up until you\'re approved'),
        ('refresh', 'Rejections From Carve-Out Payers', 'Many plans send mental health claims to Optum, Carelon or Magellan. Billing the wrong one gets rejected.',
         'We confirm the right payer before the first claim'),
        ('hourglass', 'Session Limits and Expired Authorizations', 'Sessions delivered after a limit or an expired authorization often never get paid.',
         'We track visit limits and authorization dates'),
        ('wallet', 'Unpaid Copays and No-Show Fees', 'Small patient balances add up quietly and turn into write-offs.', 'Clear statements and steady follow-up'),
        ('clock', 'No Time Left for Billing', 'After back-to-back sessions, billing turns into evening work.', 'We take it off your plate completely')]


def pain():
    cards = [div([tile(ic, 'blue', 'var(--AzureMist)'), h3(t), p(b, BODY + ' flex: 1 1 auto;'),
                  div([check(fix, tcss='color: #4E7A1F; font-size: 13.5px; font-weight: 500;', size=16)],
                      'width: 100%; padding-top: 16px; border-top: 1px dashed var(--LightSkyBlue);')],
                 'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px; ' + CARD + HOVER)
             for ic, t, b, fix in PAIN]
    bar = div([p('Not sure which of these is costing you the most?', f'color: {INK}; font-size: 1.1rem; font-weight: 500;'), btn('Find Out With a Free Audit')],
              'width: 100%; display: flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 20px; padding: 18px 18px 18px 28px; '
              + CARD, tablet='flex-direction: column; text-align: center; padding: 22px;')
    return section([head('Sound familiar?', 'Billing Problems That Cost<br>Therapy Practices Every Month',
                         'Billing for therapists is time-based and payer-sensitive. Most practices don\'t lose revenue because they see too few clients. '
                         'They lose it in the gap between the session and the payment.'),
                    grid(cards, 3, 20), bar], SEC + ' gap: 36px;')


# ---------------------------------------------------------------- 3. who we serve
WHO = [('PhD · PsyD', None, 'Psychologists', 'Diagnostic evaluations, psychotherapy and psychological testing (96130–96137), billed with the documentation payers expect.'),
       ('LPC · LMHC', 'Medicare 2024', 'Licensed Professional Counselors',
        'Commercial, Medicaid and Medicare billing. Counselors can bill Medicare directly since January 2024, and we handle that enrollment.'),
       ('LCSW', None, 'Clinical Social Workers', 'Individual, family and crisis psychotherapy billed under the right payer rules for your license.'),
       ('LMFT', 'Medicare 2024', 'Marriage &amp; Family Therapists', 'Family psychotherapy (90846, 90847), plus Medicare enrollment for LMFTs.'),
       ('2–50+ clinicians', None, 'Group Therapy Practices', 'Multiple clinicians, licenses and payer contracts in one billing workflow, with reports for each provider.'),
       ('Solo · Telehealth', None, 'Solo &amp; Telehealth Therapists', 'Simple, affordable billing support with the right telehealth modifiers and place-of-service codes.')]


def who():
    cards = []
    for tag, med, t, b in WHO:
        top = div([chip(tag)] + ([chip(med, color='#4E7A1F', bg='var(--LightGreenBackground)')] if med else []),
                  'width: 100%; display: flex; flex-direction: row; justify-content: space-between; align-items: center; gap: 8px;')
        cards.append(div([top, h3(t), p(b, BODY)], 'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 12px; padding: 24px; ' + CARD + HOVER))

    def other(sub, name):
        return div([div([small(sub, 'font-size: 12.5px;'), bold(name, 'color: var(--DeepSkyBlue);')], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 2px;'),
                    tile('arrow', 'white', 'var(--DeepSkyBlue)', 36, 16, '50%')],
                   'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 12px; padding: 16px 18px; border-radius: 16px; '
                   'border: 1px dashed rgba(3, 103, 161, 0.35); background: var(--PureWhite); ' + HOVER)
    more = div([p('Looking for a different kind of practice?', f'color: {INK}; font-size: 1rem; font-weight: 500;'),
                other('Psychiatry or medication management', 'Psychiatric Billing Services'),
                other('IOP, PHP, residential or SUD programs', 'Behavioral Health Billing Services')],
               'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; align-items: center;',
               tablet='grid-template-columns: minmax(0, 1fr);')
    return section([head('Who we serve', 'Mental Health Billing Services for<br>Every Type of Therapy Practice',
                         'A solo telehealth counselor and a 20-clinician group practice need very different therapy billing services. '
                         'We assign a team that already knows yours.'), grid(cards, 3, 20), more],
                   SEC + ' gap: 36px;')


# ---------------------------------------------------------------- 4. services
SERVICES = [('search', 'Benefits &amp; Eligibility Verification', 'Copay, deductible, visit limits, <a href="#">prior authorization</a> and carve-out checks before the first session.'),
            ('id', 'Mental Health Credentialing &amp; Enrollment', 'CAQH, commercial panels, Medicaid and Medicare (incl. LMFT/MHC), plus re-credentialing. <a href="#">Read our guide</a>.'),
            ('code', 'Therapy Coding &amp; Documentation Review', 'Correct CPT and <a href="#">ICD-10 codes</a>, add-on and crisis codes, and notes that hold up in review.'),
            ('send', 'Claim Submission &amp; Scrubbing', 'Clean CMS-1500 claims sent the same business day after code, modifier and POS checks.'),
            ('scale', 'Denial Management &amp; Appeals', 'Every denial worked and appealed, including parity appeals.'),
            ('dollar', 'Payment Posting &amp; Underpayment Review', 'Each payment checked against your contracted rate.'),
            ('receipt', 'Patient Billing &amp; Superbills', 'Statements, copay and no-show fee follow-up, and superbills for out-of-network clients.'),
            ('chart', 'Monthly Financial Reports', 'Collections, denials and A/R by payer and by clinician.')]


def services():
    stat = div([p('98.5%', 'color: var(--DeepSkyBlue); font-size: 2.2rem; font-weight: 400; line-height: 1; flex: 0 0 auto; width: auto;'),
                small('of claims paid on first submission, so less of your money waits in A/R.', f'color: {INK};')],
               'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 16px; padding: 18px 20px; border-radius: 16px; '
               'background: linear-gradient(120deg, rgba(255, 255, 255, .7), rgba(234, 245, 255, .9)); border: 1px solid rgba(255, 255, 255, .85); '
               'box-shadow: 0 0 0 1px rgba(3, 103, 161, .08); ' + HOVER)
    b = btn('Get a Free Billing Audit')
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'tablet', 'align-self: center;')
    left = col([head('What we handle', 'Complete Mental Health Billing, From Intake to Payment',
                     'As a dedicated mental health billing company, our mental health billing services cover every step of your revenue cycle, '
                     'with rules built for therapy practices.', center=False), b, stat],
               '38%', 22, 'position: sticky; top: 110px;', tablet='width: 100%; position: static; align-items: center;')
    cards = [div([tile(ic, 'white', GRAD_BLUE, 40, 20, '10px'), h3(t, 'font-size: 1.05rem;'), p(b_, BODY + ' font-size: 14.5px;')],
                 'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 12px; padding: 22px; ' + CARD + HOVER)
             for ic, t, b_ in SERVICES]
    return section([row([left, div([grid(cards, 2, 16, 2, 1)], 'width: 58%;', tablet='width: 100%;')], 56, 'flex-start')],
                   SEC)


# ---------------------------------------------------------------- 5. how it works
STEPS = [('01', 'Verify Eligibility', 'Coverage, copay, visit limits and authorization before the first session.'),
         ('02', 'Document the Session', None),
         ('03', 'Assign the Codes', 'CPT code plus an ICD-10 diagnosis that shows medical necessity.'),
         ('04', 'Submit the Claim', 'Sent electronically with telehealth modifiers and POS codes.'),
         ('05', 'Post the Payment', 'Posted and checked against your contracted rate.'),
         ('06', 'Follow Up on Denials', 'Corrected and appealed so nothing is written off.')]


LINE = ('&::before { content: ""; position: absolute; left: 26px; top: %dpx; bottom: -33px; width: 2px; background: rgba(255, 255, 255, 0.25); z-index: 0; } ')


def how():
    def cell(lbl, val):
        return div([small(lbl, 'font-size: 12px;'), bold(val, 'font-size: 15px;')], 'width: 100%; display: flex; flex-direction: column; gap: 2px; padding: 12px 14px;')
    note = div([div([bold('Session note', 'font-size: 14px;'), p('<span></span>Signed', 'width: auto; color: #4E7A1F; font-size: 12px; font-weight: 600; padding: 3px 10px; '
                                                                  'border-radius: 999px; background: var(--LightGreenBackground); '
                                                                  '& span { display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: var(--HealthGreen); margin-right: 6px; vertical-align: middle; }')],
                    'width: 100%; display: flex; flex-direction: row; justify-content: space-between; align-items: center; padding: 14px 14px 10px;'),
                grid([cell('Start', '2:00 PM'), cell('Stop', '2:53 PM'), cell('Duration', '53 min')], 3, 0, 3, 3,
                     'border-top: 1px solid var(--LightSkyBlue); border-bottom: 1px solid var(--LightSkyBlue);'),
                div([small('Supports', 'width: auto;'), chip('90837', mono=True)], 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 8px; '
                                                                                  'padding: 10px 14px; background: var(--AzureMist);')],
               'width: 100%; display: flex; flex-direction: column; border-radius: 14px; overflow: hidden; background: var(--PureWhite); '
               'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 30px rgba(3, 59, 92, 0.08); margin-top: auto;')
    left = div([div([p('<span></span>Your part', 'width: auto; color: var(--PureWhite); font-size: 12px; font-weight: 600; letter-spacing: .08em; '
                                                             'text-transform: uppercase; padding: 5px 12px; border-radius: 999px; background: var(--HealthGreen); '
                                                             '& span { display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: #fff; margin-right: 6px; vertical-align: middle; }'),
                     p('02', 'width: auto; color: #4E7A1F; font-size: 3.6rem; font-weight: 300; line-height: 1;')],
                    'width: 100%; display: flex; flex-direction: row; justify-content: space-between; align-items: flex-start;'),
                h('Document the Session', 'h3', f'color: {INK}; font-size: 1.6rem; font-weight: 400;'),
                p('You record the service, with start and stop times.', BODY), note],
               'width: 50%; display: flex; flex-direction: column; gap: 14px; padding: 30px; border-radius: 22px; min-height: 420px; '
               'background: radial-gradient(80% 60% at 100% 0%, rgba(198, 226, 190, .75), rgba(198, 226, 190, 0) 70%), rgba(241, 248, 236, .82); '
               'backdrop-filter: blur(20px) saturate(180%); border: 1px solid rgba(255, 255, 255, .85); '
               'box-shadow: 0 0 0 1px rgba(126, 176, 62, .2), 0 30px 60px -40px rgba(3, 59, 92, .3); ' + HOVER,
               tablet='width: 100%; min-height: 0;')
    items = []
    for n, t, s in STEPS:
        if s is None:
            items.append(div([p(n, 'width: 30px; height: 30px; flex: 0 0 30px; border-radius: 50%; background: var(--HealthGreen); color: #fff; font-size: 12px; '
                                   'font-weight: 700; display: flex; align-items: center; justify-content: center; position: relative; z-index: 1;'),
                              p(t, 'flex: 1 1 0; min-width: 0; color: rgba(255, 255, 255, 0.9); font-size: 15px;'),
                              p('← Your part', 'width: auto; color: #4E7A1F; font-size: 12px; font-weight: 600; padding: 4px 10px; border-radius: 999px; background: #fff;')],
                             'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 12px; border-radius: 12px; '
                             'border: 1px dashed rgba(255, 255, 255, 0.45); background: rgba(255, 255, 255, 0.08); position: relative; ' + (LINE % 28 if n != STEPS[-1][0] else '')))
        else:
            items.append(div([p(n, 'width: 30px; height: 30px; flex: 0 0 30px; border-radius: 50%; background: #fff; color: var(--DeepSkyBlue); font-size: 12px; '
                                   'font-weight: 700; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.2); position: relative; z-index: 1;'),
                              div([h(t, 'h3', 'color: #fff; font-size: 1.05rem; font-weight: 500;'),
                                   p(s, 'color: rgba(255, 255, 255, 0.82); font-size: 13.5px; line-height: 1.55;')],
                                  'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 3px;')],
                             'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 4px 12px; position: relative; '
                             + (LINE % 19 if n != STEPS[-1][0] else '')))
    right = div([div([p('<span></span>We handle', 'width: auto; color: #fff; font-size: 12px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; '
                                                              'padding: 5px 12px; border-radius: 999px; border: 1px solid rgba(255, 255, 255, 0.4); '
                                                              '& span { display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: #fff; margin-right: 6px; vertical-align: middle; }'),
                      p('MedCare MSO', f'width: auto; color: rgba(255, 255, 255, 0.75); {LABEL}')],
                     'width: 100%; display: flex; flex-direction: row; justify-content: space-between; align-items: center;'),
                 div(items, 'width: 100%; display: flex; flex-direction: column; gap: 14px; position: relative;')],
                'width: 50%; display: flex; flex-direction: column; gap: 20px; padding: 28px; border-radius: 22px; '
                f'background: {GRAD_BLUE}; box-shadow: 0 30px 60px rgba(3, 59, 92, 0.2); ' + HOVER, tablet='width: 100%;')
    foot = p('With MedCare MSO, <b>you only handle step two.</b> We handle the rest.',
             f'width: auto; align-self: center; color: {INK}; font-size: 15px; font-weight: 500; padding: 12px 22px; border-radius: 999px; '
             'background: var(--PureWhite); box-shadow: 0 10px 24px rgba(3, 59, 92, 0.08); text-align: center; & b { color: #4E7A1F; font-weight: 600; }')
    return section([head('The process', 'How Billing for Mental Health Services Works',
                         'Billing for mental health services follows the same six steps for every therapy session.'),
                    row([left, right], 16, 'stretch'), foot], SEC + ' gap: 32px;')


# ---------------------------------------------------------------- 6. CPT codes
CODES = [(['90791'], 'Diagnostic evaluation', 'Payer frequency rules; not billed with psychotherapy the same day'),
         (['90832', '90834', '90837'], 'Psychotherapy, 30 / 45 / 60 min', 'Documented time matches the code (16–37, 38–52, 53+ min)'),
         (['90785'], 'Interactive complexity (add-on)', 'Qualifying factor documented; eligible primary code only'),
         (['90839', '90840'], 'Psychotherapy for crisis', 'Crisis documented; not combined with routine psychotherapy the same day'),
         (['90846', '90847'], 'Family psychotherapy', 'Correct code for who attended; coverage verified'),
         (['90853'], 'Group psychotherapy', 'Billed per client with individual notes'),
         (['96130–96137'], 'Psychological testing', 'Testing and evaluation time split across base and add-on codes'),
         (['96127'], 'Brief emotional / behavioral assessment', 'Units per instrument; payer frequency limits')]


def codes():
    cols = 'width: 100%; display: grid; grid-template-columns: 1.1fr 1.3fr 1.8fr; gap: 16px; padding: 16px 20px; align-items: start;'
    mob = 'grid-template-columns: minmax(0, 1fr); gap: 6px;'
    hdr = div([p(t, f'{LABEL} color: var(--DarkGray);') for t in ('Code', 'Service', 'What we check')],
              cols + ' background: var(--AzureMist);', mobile_extra='display: none;')
    rows = [div([chips(c, mono=True), bold(s, 'font-size: 14.5px;'), small(w, 'font-size: 14px;')],
                cols + ' border-top: 1px solid var(--LightSkyBlue); transition: background .3s ease; &:hover { background: var(--BackGround); }', mobile_extra=mob)
            for c, s, w in CODES]
    table = div([hdr] + rows, 'width: 63%; display: flex; flex-direction: column; border-radius: 18px; overflow: hidden; ' + CARD, tablet='width: 100%;')
    link = lambda t: p(f'<a href="#">{t}</a>', 'font-size: 14px; font-weight: 500; & a { color: var(--DeepSkyBlue); text-decoration: none; } & a:hover { text-decoration: underline; }')
    tele = div([div([icon('spark', 'blue', 18), bold('Telehealth sessions')], 'display: flex; flex-direction: row; align-items: center; gap: 8px; width: 100%;'),
                small('We apply the right modifier and place of service for each payer.'),
                chips(['95 · video', '93 · audio', 'POS 02', 'POS 10'], color=INK, bg='var(--PureWhite)', mono=True), link('Telehealth Billing Services →')],
               'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 20px; border-radius: 18px; background: var(--LightGreenBackground); '
               'border: 1px solid rgba(126, 177, 62, 0.35); ' + HOVER)
    em = div([bold('Billing E/M with add-on codes?'),
              div([chips(['90833', '90836', '90838'], mono=True), small('belong to psychiatry practices.', 'width: auto;')],
                  'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 8px; & > div { width: auto; }'),
              link('See Psychiatric Billing Services →')],
             'width: 100%; display: flex; flex-direction: column; gap: 10px; padding: 20px; border-radius: 18px; border: 1px dashed rgba(3, 103, 161, 0.35); '
             'background: var(--PureWhite); ' + HOVER)
    full = div([div([icon('doc', 'blue', 18), bold('Full code list')], 'display: flex; flex-direction: row; align-items: center; gap: 8px; width: 100%;'),
                p('Read our <a href="#">complete guide to CPT codes for mental health</a>.', BODY + ' font-size: 14px;')],
               'width: 100%; display: flex; flex-direction: column; gap: 8px; padding: 20px; ' + CARD + HOVER)
    side = col([tele, em, full], '35%', 14, 'position: sticky; top: 110px;', tablet='width: 100%; position: static;')
    return section([head('Coding expertise', 'Mental Health CPT Codes We Bill Every Day',
                         'Therapy codes are time-based and payer-sensitive. These are the codes we bill most often, and what we check on each one.', center=False),
                    row([table, side], 20, 'flex-start')], SEC + ' align-items: flex-start; gap: 34px;',
                   tablet='align-items: center;')


# ---------------------------------------------------------------- 7. payers
PAYERS = [('mh-payer-medicare.webp', 'Medicare'), ('mh-payer-medicaid.webp', 'Medicaid'), ('mh-payer-optum.webp', 'Optum'),
          ('mh-payer-carelon.webp', 'Carelon Behavioral Health'), ('mh-payer-magellan.webp', 'Magellan Health'), ('mh-payer-aetna.webp', 'Aetna'),
          ('mh-payer-evernorth.webp', 'Cigna Evernorth'), ('mh-payer-bcbs.webp', 'Blue Cross Blue Shield'), ('mh-payer-tricare.webp', 'TRICARE')]


def logo_tile(f, alt, h_=84):
    img = image(mid(f), alt, ())
    return div([img], f'width: 100%; height: {h_}px; padding: 16px 20px; display: flex; align-items: center; justify-content: center; ' + CARD +
               '& img { width: 100% !important; height: 100% !important; object-fit: contain; filter: grayscale(1); opacity: .65; transition: filter .3s ease, opacity .3s ease; } ' +
               'transition: transform .3s ease, box-shadow .3s ease; &:hover { transform: scale(1.02); box-shadow: 0 12px 30px rgba(3, 103, 161, 0.14); } '
               '&:hover img { filter: grayscale(0); opacity: 1; }')


def payers():
    tiles = [logo_tile(f, a) for f, a in PAYERS] + [div([p('+ more', 'color: var(--DeepSkyBlue); font-size: 15px; font-weight: 500; text-align: center;')],
                                                       'width: 100%; height: 84px; display: flex; align-items: center; justify-content: center; '
                                                       'border-radius: 18px; background: var(--AzureMist); border: 1px solid var(--LightSkyBlue);')]

    def flow(tag, tag_c, tag_bg, title, steps, end, end_c, end_bg, body):
        node = lambda t, css='': p(t, f'width: auto; padding: 8px 12px; border-radius: 8px; border: 1px solid var(--LightSkyBlue); background: var(--PureWhite); '
                                      f'color: {INK}; font-size: 13.5px; {css}')
        arr = lambda: p('→', 'width: auto; color: var(--DarkGray); font-size: 14px;')
        chain = [node(steps[0]), arr(), node(steps[1], 'background: var(--AzureMist);' if 'verified' in steps[1] else ''), arr(),
                 node(end, f'color: {end_c}; background: {end_bg}; border-color: transparent; font-weight: 600;')]
        return div([div([p(tag, f'width: auto; {LABEL} font-size: 10.5px; color: {tag_c}; background: {tag_bg}; padding: 3px 9px; border-radius: 6px;'), bold(title)],
                        'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 10px;'),
                    div(chain, 'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 8px;'),
                    p(body, BODY + ' font-size: 14px;')],
                   'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 24px; ' + CARD + HOVER)
    flows = grid([flow('Rejected', '#C0392B', '#FDECEA', 'Sent to the medical plan', ['Therapy claim', 'Medical health plan'], '✗ Rejected', '#C0392B', '#FDECEA',
                       'Many plans hand mental health benefits to a separate company. A claim sent to the medical plan is rejected, often without a clear reason.'),
                  flow('Paid', '#4E7A1F', 'var(--LightGreenBackground)', 'Routed by MedCare MSO', ['Therapy claim', 'Carve-out payer verified'], '✓ Paid',
                       '#4E7A1F', 'var(--LightGreenBackground)',
                       'We confirm who manages each client\'s mental health benefits before the first claim. Billing Medicare? Read about '
                       '<a href="#">Medicare reimbursement for mental health</a>.')], 2, 16, 1, 1)
    return section([head('Insurance payers', 'Insurance Payers We Bill<br>for Mental Health Practices',
                         'Commercial, government and behavioral health carve-out payers in all 50 states.'),
                    grid(tiles, 6, 12, 3, 2), flows], SEC + ' gap: 32px;')


# ---------------------------------------------------------------- 8. compliance
COMP = [('lock', 'HIPAA &amp; Data Security', 'We sign a BAA with every practice and use HIPAA-compliant systems.'),
        ('scale', 'Mental Health Parity (MHPAEA)', 'When a payer limits mental health care more than medical care, we appeal.'),
        ('doc', 'No Surprises Act', 'Good Faith Estimates for self-pay and uninsured clients, prepared and tracked.'),
        ('shield', 'Documentation Audits', 'Internal reviews catch problems before a payer audit does.')]


def compliance():
    cards = [div([tile(ic, 'white', GRAD_BLUE, 46, 20, '50%'), h3(t), p(b, BODY + ' font-size: 14.5px;')],
                 'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 12px; padding: 24px; ' + CARD + HOVER) for ic, t, b in COMP]
    note = div([tile('doc', 'blue', 'var(--PureWhite)', 34, 16, '9px'),
                p('Treating substance use disorders? 42 CFR Part 2 rules apply. See our <a href="#">Behavioral Health Billing Services</a>.',
                  f'flex: 1 1 0; min-width: 0; color: {INK}; font-size: 14.5px; {LINKS}')],
               'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 14px 18px; border-radius: 16px; '
               'background: var(--AzureMist); border: 1px solid var(--LightSkyBlue);')
    return section([head('Compliance', 'Mental Health Billing Compliance'), grid(cards, 4, 16, 2, 1), note], SEC + ' gap: 32px;')


# ---------------------------------------------------------------- 9. switching
WEEKS = [('Week 1', 'Audit &amp; access', 'Free billing audit, signed BAA, and access to your EHR and clearinghouse.', 25),
         ('Week 2', 'Payer setup', 'Payer setup, fee schedule review and credentialing check.', 50),
         ('Week 3', 'First claims out', 'First claims submitted by MedCare MSO.', 80),
         ('Ongoing', 'Old claims recovered', 'We also work your old unpaid claims (legacy A/R), so past revenue isn\'t lost.', 100)]


def switch():
    cards = []
    for k, (wk, t, b, pct) in enumerate(WEEKS):
        last = k == 3
        fill = 'linear-gradient(90deg, var(--DeepSkyBlue), var(--HealthGreen))' if last else 'var(--DeepSkyBlue)'
        cards.append(div([p(wk, f'{LABEL} color: {"#4E7A1F" if last else "var(--DeepSkyBlue)"};'), h3(t), p(b, BODY + ' font-size: 14px; flex: 1 1 auto;'),
                          div([], 'width: 100%; height: 5px; border-radius: 3px; background: var(--AzureMist); overflow: hidden; margin-top: 8px; position: relative; '
                                  f'&::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: {pct}%; border-radius: 3px; background: {fill}; '
                                  'transition: width .6s ease; }')],
                         'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 10px; padding: 22px; ' + CARD + HOVER))
    pills = div([div([tile('check', 'white', 'var(--HealthGreen)', 22, 12, '50%'), p(t, f'width: auto; color: {INK}; font-size: 14px; font-weight: 500;')],
                     'width: auto; display: flex; flex-direction: row; align-items: center; gap: 8px; padding: 8px 16px 8px 8px; border-radius: 999px; '
                     'background: var(--PureWhite); border: 1px solid var(--LightSkyBlue);')
                 for t in ('No long-term contract', 'Cancel with 30 days\' notice', 'No change to your EHR')],
                'width: 100%; display: flex; flex-direction: row; flex-wrap: wrap; justify-content: center; gap: 10px;')
    panel = div([head('Onboarding', 'Switching Your Billing Is Easier Than You Think',
                      'Most practices worry that moving to a new mental health billing company will interrupt their cash flow. '
                      'Our onboarding is built to prevent that.'), grid(cards, 4, 14, 2, 1), pills],
                'width: 100%; display: flex; flex-direction: column; align-items: center; gap: 32px; padding: 72px 56px; overflow: hidden; ' + PANEL +
                'background: radial-gradient(60% 80% at 0% 0%, rgba(156, 216, 246, .55), rgba(156, 216, 246, 0) 70%), '
                'radial-gradient(55% 80% at 100% 100%, rgba(198, 226, 190, .6), rgba(198, 226, 190, 0) 70%), rgba(255, 255, 255, .55); '
                'backdrop-filter: blur(20px) saturate(180%);', tablet='padding: 48px 28px;', mobile='padding: 36px 16px;')
    return section([panel], SEC)


# ---------------------------------------------------------------- 10. EHR
EHRS = [('mh-ehr-simplepractice.webp', 'SimplePractice'), ('mh-ehr-therapynotes.webp', 'TherapyNotes'), ('mh-ehr-valant.webp', 'Valant'),
        ('mh-ehr-theranest.webp', 'TheraNest'), ('mh-ehr-advancedmd.webp', 'AdvancedMD'), ('mh-ehr-healus.webp', 'HealUs Electronic Health Record')]


def ehr():
    note = div([tile('spark', 'white', GRAD_BLUE, 34, 16, '9px'),
                p('Want more automation? <a href="https://medcaremso.com/ai-eco-system/ehr/">HealUs EHR</a>, '
                  '<a href="https://medcaremso.com/ai-eco-system/ai-medical-scribe/">Salus AI Scribe</a>, '
                  '<a href="https://medcaremso.com/ai-eco-system/ai-medical-coding/">Sophus AI Coder</a> and '
                  '<a href="https://medcaremso.com/product/medical-billing-software/">Maximus PMS</a> support documentation and coding accuracy. '
                  '<a href="https://medcaremso.com/ai-eco-system/">Explore our AI Ecosystem</a> or read how an <a href="#">AI scribe helps mental health providers</a>.',
                  f'flex: 1 1 0; min-width: 0; color: {INK}; font-size: 14px; line-height: 1.65; {LINKS}')],
               'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 14px; padding: 20px; ' + CARD)
    left = col([head('Integrations', 'Works With the EHR You Already Use',
                     'There is no need to change systems. Our team works directly in your EHR and practice management software.', center=False), note],
               '48%', 22, tablet='width: 100%;')
    right = div([grid([logo_tile(f, a, 80) for f, a in EHRS], 3, 12, 3, 2)], 'width: 48%;', tablet='width: 100%;')
    return section([row([left, right], 48)], SEC)


# ---------------------------------------------------------------- 11. pricing
INCLUDED = ['Eligibility &amp; benefits', 'Coding &amp; documentation review', 'Claim submission &amp; scrubbing', 'Denials &amp; appeals',
            'Payment posting', 'Patient statements &amp; superbills', 'Monthly reports', 'Credentialing included']


def pricing():
    card = div([div([p('Simple pricing', f'{LABEL} color: rgba(255, 255, 255, 0.8);'),
                     p('4–7% <span>of collections</span>', 'color: #fff; font-size: 3rem; font-weight: 400; line-height: 1.1; '
                                                         '& span { font-size: 1rem; color: rgba(255, 255, 255, 0.85); margin-left: 6px; }')],
                    f'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 24px 26px; background: {GRAD_BLUE};'),
                div([bold('What\'s Included', 'font-size: 1rem;'),
                     grid([check(t, tcss='font-size: 14px;', size=16) for t in INCLUDED], 2, 12, 2, 1),
                     btn('Get Your Custom Quote', 'full')],
                    'width: 100%; display: flex; flex-direction: column; gap: 16px; padding: 24px 26px 26px;')],
               'width: 46%; display: flex; flex-direction: column; border-radius: 22px; overflow: hidden; background: var(--PureWhite); '
               'box-shadow: 0 30px 60px rgba(3, 59, 92, 0.12); ' + HOVER, tablet='width: 100%;')
    feats = [div([tile('ban', 'green', 'var(--LightGreenBackground)', 38, 18, '50%'), div([bold(t), small(s)], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 2px;')],
                 'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 14px 18px; ' + CARD + HOVER)
             for t, s in (('No setup fees', 'Start without any upfront cost.'), ('No monthly minimums', 'Small or solo practice? You still pay only on collections.'),
                          ('No long-term contract', 'Stay because it works, not because you\'re locked in.'))]
    right = col([head('Pricing', 'Simple Pricing: You Pay Only When You Get Paid',
                      'When you outsource mental health billing to MedCare MSO, our mental health billing services cost 4–7% of what we collect for you. '
                      'One fee covers the full billing cycle.', center=False)] + feats, '50%', 12, tablet='width: 100%;')
    return section([row([card, right], 48)], SEC)


# ---------------------------------------------------------------- 12. comparison
COMPARE = [('Cost structure', 'Salaries, benefits, training and software are fixed costs', 'A percentage of collections; you pay when you get paid'),
           ('Coding expertise', 'Depends on who you can hire; often a generalist', 'Mental health-only coders, averaging 8+ years'),
           ('Claim submission', 'When staff have time', 'Same-day submission with accuracy checks'),
           ('Denial handling', 'Often written off when staff are stretched', 'A dedicated A/R team appeals every denial'),
           ('Coverage gaps', 'Vacations, sick days and turnover stall cash flow', 'Uninterrupted, year-round processing'),
           ('Compliance updates', 'Tracked on top of daily work', 'Proactive monitoring of payer, telehealth and parity changes'),
           ('Scaling', 'New clinicians mean new billing hires', 'Add clinicians and locations without adding staff')]


def compare():
    cols = 'width: 100%; display: grid; grid-template-columns: 1fr 1.6fr 1.6fr; align-items: stretch;'
    cell = 'padding: 16px 20px;'
    mark = lambda ic, col_, bg, t: div([tile(ic, col_, bg, 20, 11, '50%'), p(t, f'flex: 1 1 0; min-width: 0; color: {INK}; font-size: 14px; line-height: 1.5;')],
                                       f'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 10px; {cell}')
    hdr = div([p('Decision factor', f'{LABEL} color: var(--DarkGray); {cell}'), p('In-house billing', f'{LABEL} color: var(--DarkGray); {cell}'),
               p('<span></span>MedCare MSO', f'{LABEL} color: #fff; background: var(--HealthGreen); {cell} '
                                                         '& span { display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: #fff; margin-right: 8px; vertical-align: middle; }')],
              cols + ' background: var(--AzureMist);', mobile_extra='grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); & > p:first-child { display: none; }')
    rows = []
    for f, a, b in COMPARE:
        x = tile('x', 'red', '#FDECEA', 20, 11, '50%')
        rows.append(div([bold(f, f'font-size: 14.5px; {cell}'),
                         div([x, p(a, 'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 14px; line-height: 1.5;')],
                             f'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 10px; {cell}'),
                         div([tile('check', 'white', 'var(--HealthGreen)', 20, 11, '50%'),
                              p(b, f'flex: 1 1 0; min-width: 0; color: {INK}; font-size: 14px; line-height: 1.5;')],
                             f'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 10px; {cell} background: rgba(214, 234, 217, 0.45);')],
                        cols + ' border-top: 1px solid var(--LightSkyBlue); transition: background .3s ease; &:hover { background: var(--BackGround); }',
                        mobile_extra='grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); & > p:first-child { grid-column: 1 / -1; padding-bottom: 0; }'))
    table = div([hdr] + rows, 'width: 100%; display: flex; flex-direction: column; border-radius: 20px; overflow: hidden; ' + CARD)
    return section([head('Compare', 'In-House Billing vs. MedCare MSO',
                         'Here\'s how an in-house billing team compares with a dedicated mental health billing company.'), table],
                   SEC + ' gap: 32px;')


# ---------------------------------------------------------------- 13. case study
METRICS = [('Collection ratio', '+21 pts', 'Before 75%', 'After 96%', 75, 96),
           ('First-pass clean claims', '+18 pts', 'Before &lt;80%', 'After 98.5%', 80, 98.5),
           ('Denial rate', '−7 pts', 'Before 14%', 'After 7%', 60, 30),
           ('Days in A/R', '−21 days', 'Before 48', 'After 27', 70, 40)]


def case():
    info = [div([p(lbl, f'{LABEL} color: var(--DeepSkyBlue);'), p(t, BODY + f' color: {INK}; font-size: 14.5px;')],
                'width: 100%; display: flex; flex-direction: column; gap: 6px; padding: 16px 18px; ' + CARD + HOVER)
            for lbl, t in (('The practice', '12 therapists (LPCs, LCSWs, psychologists) in Texas. Billing was handled in-house by front desk staff.'),
                           ('The problem', 'Collection ratio stuck at 75%, rising 90837 denials, 3 clinicians waiting on credentialing.'),
                           ('What we did', 'We took over billing and credentialing, reviewed every open claim individually instead of working from batch reports, '
                                           'and trained the staff on current mental health coding rules.'))]
    b = btn('View All Case Studies')
    add_css(b, 'align-self: flex-start;')
    add_css_bp(b, 'tablet', 'align-self: center;')
    left = col([pill('Case study', center=False),
                h2('Results: How a Group Therapy Practice in Texas Increased Collections', 'text-align: start;', tablet='text-align: center;')] + info + [b],
               '50%', 14, tablet='width: 100%; align-items: center;')
    bars = []
    for lbl, d, bf, af, w1, w2 in METRICS:
        bar = lambda w, c: div([], 'width: 100%; height: 7px; border-radius: 4px; background: var(--AzureMist); overflow: hidden; position: relative; '
                                   f'&::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: {w}%; border-radius: 4px; background: {c}; }}')
        bars.append(div([div([bold(lbl, 'font-size: 14px; width: auto;'), p(d, 'width: auto; color: #4E7A1F; font-size: 13.5px; font-weight: 600;')],
                             'width: 100%; display: flex; flex-direction: row; justify-content: space-between;'),
                         bar(w1, '#C9D2DA'), bar(w2, 'linear-gradient(90deg, #9CCB6B, var(--HealthGreen))'),
                         div([small(bf, 'font-size: 12px; width: auto;'), small(af, 'font-size: 12px; width: auto;')],
                             'width: 100%; display: flex; flex-direction: row; justify-content: space-between;')],
                        'width: 100%; display: flex; flex-direction: column; gap: 6px;'))
    legend = div([small('<span></span>Before', 'width: auto; & span { display: inline-block; width: 9px; height: 9px; border-radius: 2px; background: #C9D2DA; margin-right: 6px; }'),
                  small('<span></span>After', 'width: auto; & span { display: inline-block; width: 9px; height: 9px; border-radius: 2px; background: var(--HealthGreen); margin-right: 6px; }')],
                 'width: 100%; display: flex; flex-direction: row; gap: 16px;')
    quote = div([p('“', 'color: var(--DeepSkyBlue); font-size: 3rem; line-height: .6; font-weight: 700;'),
                 p('I am impressed with their promptness to respond to any inquiries, with the time they dedicate to reviewing each one of the cases, and with '
                   'their willingness to educate me and my staff about the ever-changing rules of medical billing and the best use of coding. This is a company '
                   'I trust with my billing needs.', f'color: {INK}; font-size: 14.5px; line-height: 1.75;'),
                 bold('— Dr. Neufeld, Practice Owner, FBH', 'font-size: 13.5px;')],
                'width: 100%; display: flex; flex-direction: column; gap: 10px; padding-top: 18px; border-top: 1px solid var(--LightSkyBlue);')
    right = div([h3('Before vs. after 6 months')] + bars + [legend, quote],
                'width: 46%; display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 22px; background: var(--PureWhite); '
                'box-shadow: 0 30px 60px rgba(3, 59, 92, 0.12); ' + HOVER, tablet='width: 100%;')
    return section([row([left, right], 48, css='padding: 64px 56px; ' + PANEL +
                        'background: linear-gradient(100deg, rgba(230, 243, 252, .92) 0%, rgba(253, 252, 244, .9) 50%, rgba(240, 247, 228, .92) 100%);',
                        tablet='flex-direction: column; gap: 36px; padding: 40px 24px;', mobile='padding: 28px 16px;')], SEC)


# ---------------------------------------------------------------- 14. testimonials
TESTI = [('PsyD', 'Clinical psychologist, PsyD', 'Private practice, Texas',
          'Our 90837 denials dropped within the first two months. They found documentation gaps we had missed for years, and I no longer spend Sunday nights on payer portals.'),
         ('LCSW', 'Licensed clinical social worker', 'Telehealth practice, Florida',
          'Credentialing with two new panels took weeks instead of months. My telehealth claims go out with the right modifiers every time, so payments arrive on schedule.'),
         ('GP', 'Practice owner', 'Group practice, 8 clinicians, Georgia',
          'With eight clinicians and five payer contracts, billing used to need a full-time hire. Now one monthly report shows collections by clinician, and our A/R is the lowest it has been.')]


def testimonials():
    cards = [div([p('★★★★★', 'color: #F2A61F; font-size: 16px; letter-spacing: 3px;'),
                  p(q, f'color: {INK}; font-size: 15px; line-height: 1.75; font-style: italic; flex: 1 1 auto;'),
                  div([p(ini, 'width: 40px; height: 40px; flex: 0 0 40px; border-radius: 50%; background: var(--AzureMist); color: var(--DeepSkyBlue); '
                              'font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center;'),
                       div([bold(n, 'font-size: 14px;'), small(s, 'font-size: 12.5px;')], 'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 1px;')],
                      'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 12px; padding-top: 16px; border-top: 1px solid var(--LightSkyBlue);')],
                 'width: 100%; height: 100%; display: flex; flex-direction: column; gap: 14px; padding: 26px; ' + CARD + HOVER)
             for ini, n, s, q in TESTI]
    return section([head('Client stories', 'What Mental Health Providers Say About Us'), grid(cards, 3, 18, 1, 1)], SEC + ' gap: 32px;')


# ---------------------------------------------------------------- 15. FAQ
FAQ = [('How much do mental health billing services cost?', 'You pay 4–7% of what we collect. One fee covers claim submission, eligibility checks, coding, denial appeals, patient statements, payment posting and monthly reports. There are no setup fees, and you only pay when you get paid.'),
       ('Do you bill for LPCs, LCSWs and LMFTs, including Medicare?', 'Yes. We bill for psychologists, LCSWs, LPCs, LMHCs and LMFTs with commercial payers, Medicaid and Medicare. Since January 1, 2024, marriage and family therapists and mental health counselors can enroll in Medicare and bill it directly, and we handle that enrollment for you.'),
       ('How long does mental health credentialing take?', 'Credentialing usually takes 90–120 days, depending on the payer and state. You can\'t bill in-network until it\'s done, so we start right away, follow up with payers on a set schedule and keep your CAQH profile current to avoid delays.'),
       ('Can you bill carve-out payers like Optum, Carelon and Magellan?', 'Yes. We check which company manages each client\'s mental health benefits before the first claim, then bill that payer directly under its own rules.'),
       ('Do you create superbills for out-of-network clients?', 'Yes. We prepare superbills with the correct CPT and ICD-10 codes, so out-of-network clients can submit them to their insurance for reimbursement.'),
       ('How do you handle no-shows and late cancellations?', 'Insurance does not pay for missed sessions, so these fees are billed to the client under your practice policy. We add them to patient statements and follow up on unpaid balances.'),
       ('Which EHRs do you work with?', 'We work in SimplePractice, TherapyNotes, Valant, TheraNest, AdvancedMD and most other common mental health EHRs. You don\'t need to switch systems.'),
       ('How long does it take to switch my billing to MedCare MSO?', 'Most practices are fully set up within 3 weeks. We start with a free audit, set up your payers and submit your first claims without interrupting your cash flow.'),
       ('Will you work our old unpaid claims?', 'Yes. We review your existing A/R, identify claims that can still be recovered and work them alongside your new claims.'),
       ('How does billing for mental health services work?', 'Billing for mental health services starts with checking that the client\'s insurance is active and what it covers. After each session, the session is documented and coded with the right CPT code (such as 90834 for a 45-minute therapy session) and an ICD-10 diagnosis that shows why treatment is necessary. The claim is then submitted to the payer electronically. After that, it\'s about tracking the claim, posting payments when they arrive and appealing denials when they don\'t.')]


def faq(CA):
    acc = copy.deepcopy(find(CA['d303d44'], '912f39b'))
    conts = acc['elements'] + [copy.deepcopy(acc['elements'][-1]) for _ in range(len(FAQ) - len(acc['elements']))]
    acc['settings']['items'] = [{'item_title': q, '_id': nid()} for q, _ in FAQ]
    for cont, (_, ans) in zip(conts, FAQ):
        cont['elements'][0]['settings']['paragraph']['value'] = ans
        add_css(cont['elements'][0], 'color: var(--DarkGray); font-size: 15px; line-height: 1.9;')
    acc['elements'] = conts[:len(FAQ)]
    acc['settings'].update({
        'accordion_item_title_icon': {'value': 'fas fa-plus', 'library': 'fa-solid'},
        'accordion_item_title_icon_active': {'value': 'fas fa-minus', 'library': 'fa-solid'},
        'default_state': 'expanded',
        'custom_css': ('selector .e-n-accordion-item { background: #fff; border-radius: 18px; margin-bottom: 12px; border: 1px solid #E8EFF4; '
                       'box-shadow: 0 1px 2px rgba(3,59,92,.03); transition: box-shadow .3s ease, transform .3s ease; overflow: hidden; } '
                       'selector .e-n-accordion-item:hover { box-shadow: 0 12px 30px rgba(3,103,161,.12); } '
                       'selector .e-n-accordion-item-title { padding: 22px 28px; border: 0 !important; } '
                       'selector .e-n-accordion-item-title-text { color: #14212B; font-weight: 400; font-size: 18px; } '
                       'selector .e-n-accordion-item > [role="region"] { padding: 0 28px 22px; border: 0; } '
                       'selector .e-n-accordion-item-title-icon svg, selector .e-n-accordion-item-title-icon i { fill: #14212B; color: #14212B; } '
                       '@media (max-width: 767px) { selector .e-n-accordion-item-title { padding: 18px; } selector .e-n-accordion-item-title-text { font-size: 15px; } '
                       'selector .e-n-accordion-item > [role="region"] { padding: 0 18px 18px; } }'),
    })
    acc['settings'].pop('accordion_border_normal_border', None)
    acc['settings'].pop('accordion_border_normal_width', None)
    call = div([bold('Still have a question?'), small('Talk to a mental health billing specialist.'),
                div([tile('phone', 'blue', 'var(--AzureMist)', 34, 16, '50%'),
                     p('<a href="#">800-640-6409</a>', 'width: auto; font-size: 1.3rem; font-weight: 600; & a { color: var(--DeepSkyBlue); text-decoration: none; }')],
                    'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 10px; margin-top: 6px;')],
               'width: 100%; display: flex; flex-direction: column; gap: 4px; padding: 22px; ' + CARD + HOVER)
    left = col([head('FAQ', 'Mental Health Billing FAQs', 'Answers to the questions therapists ask us most.', center=False), call], '34%', 22,
               'position: sticky; top: 110px;', tablet='width: 100%; position: static;')
    right = div([acc], 'width: 62%;', tablet='width: 100%;')
    return section([row([left, right], 48, 'flex-start')], SEC)


# ---------------------------------------------------------------- 16. final CTA + form
def audit_form(CA, prefix='', form_name='Mental Health Free Audit', subject='Mental Health New - Free Audit Request'):
    form = copy.deepcopy(find(CA['d8ac86e'], '91506d6'))
    s = form['settings']
    tpl = s['form_fields'][0]

    def fld(fid, label, ftype='text', width='50', req=True, ph='', **extra):
        f = copy.deepcopy(tpl)
        f.update({'_id': nid(), 'custom_id': prefix + fid, 'field_type': ftype, 'field_label': label, 'width': width, 'required': 'true' if req else '',
                  'placeholder': ph, 'dynamic': {'active': False}})
        f.update(extra)
        return f
    s['form_fields'] = [fld('name', 'Full name', ph='Dr. Jane Smith'), fld('practice_name', 'Practice name', ph='Calm Minds Counseling'),
                        fld('practice_type', 'Practice type', 'select', '100',
                            field_options='Select your practice type|\nPsychologist\nLPC / LMHC\nLCSW\nLMFT\nGroup practice\nOther'),
                        fld('phone', 'Phone', 'tel', ph='(555) 000-0000'), fld('email', 'Email', 'email', ph='you@practice.com'),
                        fld('message', 'Message (optional)', 'textarea', '100', False, 'Tell us about your biggest billing challenge', rows='3')]
    s.update({'button_text': 'Request My Free Audit', 'button_width': '100', 'form_name': form_name,
              'field_background_color': '#F4F8FB', 'field_border_color': '#E8EFF4',
              'field_border_width': {'unit': 'px', 'top': '1', 'right': '1', 'bottom': '1', 'left': '1', 'isLinked': True},
              'field_border_radius': {'unit': 'px', 'top': '10', 'right': '10', 'bottom': '10', 'left': '10', 'isLinked': True},
              'button_background_color': '#7EB13E', 'label_color': '#14212B',
              'button_border_radius': {'unit': 'px', 'top': '12', 'right': '12', 'bottom': '12', 'left': '12', 'isLinked': True},
              'column_gap': {'unit': 'px', 'size': 14, 'sizes': []}, 'row_gap': {'unit': 'px', 'size': 16, 'sizes': []},
              'label_typography_font_weight': '500', 'label_spacing': {'unit': 'px', 'size': 8, 'sizes': []},
              '_padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True}})
    s.get('__globals__', {}).pop('button_background_color', None)
    s.get('__globals__', {}).pop('field_border_color', None)
    s['email_subject'] = subject
    return form


def form_card(form, title='Request your free audit', css='', **bp):
    return div([h(title, 'h3', f'color: {INK}; font-size: 1.4rem; font-weight: 500;'),
                small('A billing specialist will contact you within 1 business day.', 'margin-bottom: 8px;'), form,
                div([icon('lock', 'blue', 13), small('HIPAA-secure. We never share your information.', 'width: auto; font-size: 12.5px;')],
                    'width: 100%; display: flex; flex-direction: row; justify-content: center; align-items: center; gap: 6px;')],
               'display: flex; flex-direction: column; gap: 6px; padding: 30px; border-radius: 22px; background: var(--PureWhite); '
               'box-shadow: 0 30px 60px rgba(3, 59, 92, 0.12); ' + css, mobile='padding: 22px 18px;', **bp)


def audit(CA):
    form = audit_form(CA)
    left = col([pill('Free billing audit', center=False),
                h2('Get a Free Mental Health Billing Audit', 'text-align: start;', tablet='text-align: center;'),
                p('We\'ll review your last 90 days of claims, denials and collections and show you exactly where revenue is being lost, and how our mental health '
                  'billing services can recover it. No cost and no commitment.', BODY + ' font-size: 16px;', gclasses=(TEXT,), tablet='text-align: center;'),
                div([check('Denial patterns by payer and CPT code'), check('Unpaid claims you can still recover'),
                     check('Underpayments against your contracted rates')],
                    'width: 100%; display: flex; flex-direction: column; gap: 12px; padding-top: 20px; border-top: 1px solid var(--LightSkyBlue);'),
                div([tile('phone', 'white', 'var(--HealthGreen)', 48, 20, '50%'),
                     div([small('Prefer to talk now?', 'font-size: 12.5px;'),
                          p('<a href="#">800-640-6409</a>', 'font-size: 1.4rem; font-weight: 600; & a { color: var(--DeepSkyBlue); text-decoration: none; }')],
                         'width: auto; display: flex; flex-direction: column; gap: 0;')],
                    'width: auto; display: flex; flex-direction: row; align-items: center; gap: 12px; & > div:first-child { box-shadow: 0 0 0 6px rgba(126, 177, 62, 0.18); }')],
               '48%', 20, tablet='width: 100%; align-items: center;')
    card = form_card(form, css='width: 46%;', tablet='width: 100%;')
    panel = row([left, card], 48, css='padding: 64px; ' + PANEL + PANEL_GRAD,
                mobile='padding: 26px 16px;')
    return section([panel], SEC)



def unnest_links(e):
    """A paragraph that is one link (the phone numbers, "... Billing Services ->") gets the link on its own Link setting, so
    Elementor never reports "Nested links" for it. Paragraphs with a linked phrase keep inline <a> tags (links are added on the
    words in the editor) and get a rule that styles every inline link blue + underlined."""
    if e.get('widgetType') == 'e-paragraph':
        val = e['settings'].get('paragraph', {}).get('value', '')
        m = re.findall(r'<a href="([^"]*)">(.*?)</a>', val)
        whole = bool(m) and re.fullmatch(r'\s*<a href="[^"]*">.*?</a>\s*', val) is not None
        if whole and m[0][0] == '#':
            e['settings']['paragraph']['value'] = re.sub(r'<a href="[^"]*">(.*?)</a>', r'\1', val)
            e['settings']['link'] = {'$$type': 'link', 'value': {'destination': {'$$type': 'url', 'value': '#'}, 'isTargetBlank': None}}
            add_css(e, 'color: var(--DeepSkyBlue); & > a { color: inherit !important; text-decoration: none !important; transition: opacity .3s ease; } '
                       '& > a:hover { opacity: .8; }')
        elif m:
            add_css(e, '& a { color: var(--DeepSkyBlue) !important; text-decoration: underline !important; text-underline-offset: 3px; } '
                       '& a:hover { text-decoration: none !important; }')
    for c in e.get('elements', []):
        unnest_links(c)


# ---------------------------------------------------------------- build
def build(ca):
    random.seed(5150)
    CA = {e['id']: copy.deepcopy(e) for e in ca}
    me.BTN['src'] = copy.deepcopy(find(CA['d4a5b2b'], '4f02ff5'))
    sections = [hero(CA), pain(), who(), services(), how(), codes(), payers(), compliance(), switch(), ehr(), pricing(), compare(), case(),
                testimonials(), faq(CA), audit(CA)]
    page = [div(sections, f'width: 100%; display: flex; flex-direction: column; gap: 0; padding: 0; position: relative; overflow: clip; background: {PAGE_BG};',
                kind='e-flexbox')]
    out = json.loads(json.dumps(page))
    for e in out:
        unnest_links(e)
    seen = set()
    for e in out:
        regen_ids(e, seen)
    return out


def check_out(out):
    t = json.dumps(out, ensure_ascii=False)
    ids = []
    for e in out:
        walk(e, lambda x_: ids.append(x_['id']))
    assert len(ids) == len(set(ids)), 'duplicate ids'
    bad = [u for u in re.findall(r'https?://[^"\\ )]+', t) if 'wp-content/uploads' not in u and 'gmpg' not in u]
    return bad, len(ids)


if __name__ == '__main__':
    ca = json.load(open(f'/tmp/claude-0/src_{CA_ID}.json'))
    out = build(ca)
    bad, n = check_out(out)
    os.makedirs(os.path.join(HERE, '..', 'build'), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, '..', 'build', 'mhn_data.json'), 'w'), ensure_ascii=False)
    print('sections', len(out), 'elements', n, 'non-media urls:', sorted(set(bad))[:10], 'bytes', len(json.dumps(out, ensure_ascii=False).encode()))
