"""Pricing page for the Usman Jamil portfolio (practice site). Elementor V4 only.

Header, process steps, FAQ, form and footer are cloned from the reference page (1782, see build/reference_1782.json);
the pricing sections are new and use the same type scale, colours, radii and motion.
Copy comes from WordPress-Website-Pricing-and-Package-Strategy.docx. Internal parts of that document (competitor prices,
cost and margin maths, revenue examples, WaaS, launch plan, discounts) are deliberately NOT on the page.
"""
import copy, json, os
from xml.sax.saxutils import quoteattr
HERE = os.path.dirname(os.path.abspath(__file__))
REF = json.load(open(os.path.join(HERE, '..', 'build', 'reference_1782.json')))
QUOTE = '#project-inquiry'
DROP = ['background-repeat: repeat; ', 'background-attachment: scroll; ', 'background-size: auto auto; ', 'background-position: 0% 0%; ']


# ---------- node helpers ----------
def N(tag, name, cfg=None, css='', kids=(), inter=None):
    return dict(tag=tag, name=name, cfg=dict(cfg or {}), css=' '.join(css.split()), kids=[k for k in kids if k], inter=inter)


def from_ref(n):
    css = n.get('styles') or {}
    css = css.get('css', '') if isinstance(css, dict) else css
    css = ' '.join((css or '').split()) + ' '
    for d in DROP:
        css = css.replace(d, '')
    inter = [{k: v for k, v in i.items() if k != 'interaction_id'} for i in (n.get('interactions') or [])] or None
    cfg = {k: v for k, v in (n.get('settings') or {}).items() if k != 'classes' and v is not None}
    return N(n.get('widgetType') or n['elType'], n.get('title') or n['id'], prune(cfg), css, [from_ref(c) for c in n.get('elements') or []], inter)


def prune(v):
    if isinstance(v, dict):
        return {k: prune(x) for k, x in v.items() if x is not None}
    return [prune(x) for x in v] if isinstance(v, list) else v


def ref(key):
    e = REF[key]
    e = e.get('elements', e) if isinstance(e, dict) else e
    return from_ref(e[0] if isinstance(e, list) else e)


def find(n, name):
    if n['name'] == name:
        return n
    for k in n['kids']:
        r = find(k, name)
        if r:
            return r


def rename(n, old, new):
    n['name'] = n['name'].replace(old, new)
    for k in n['kids']:
        rename(k, old, new)
    return n


def attrs(**kw):
    return [{'key': k.replace('_', '-'), 'value': v} for k, v in kw.items()]


def rise(delay=0):
    base = copy.deepcopy(find(ref('about_q'), 'About Question 1')['inter'])
    base[0]['animation']['timing_config']['delay']['size'] = delay
    return base


# ---------- shared styles (copied from the reference page) ----------
SEC = ('position: relative; padding: 7rem 1.5rem; display: flex; flex-direction: column; align-items: center; %s '
       '@media(--tablet) { padding: 5rem 1.5rem; } @media(--mobile) { padding: 4rem 1rem; }')
DARK = ('overflow: hidden; background-image: radial-gradient(circle at 85% 0%, rgba(14,165,233,0.25) 0%,rgba(7,17,31,0) 50%),'
        'radial-gradient(circle at 5% 100%, rgba(34,211,238,0.14) 0%,rgba(7,17,31,0) 45%); background-color: #07111F;')
INNER = ('width: 100%; max-width: 1200px; position: relative; z-index: 1; padding: 0px; display: flex; flex-direction: column; gap: 3rem; '
         '@media(--mobile) { gap: 2.25rem; }')
CARD_DARK = ('background-image: radial-gradient(circle at 90% 0%, rgba(14,165,233,0.4) 0%,rgba(7,17,31,0) 55%); '
             'background-color: #07111F; border: 1px solid #13243B;')
CARD_BLUE = 'background-image: linear-gradient(145deg, #0366A0 0%,#0B3B66 100%); border: 1px solid #0366A0;'
CARD_WHITE = 'background-color: #FFFFFF; border: 1px solid #DFE8F2;'
CARD_GLASS = 'background-color: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);'
BTN = ('font-family: Inter; font-weight: 600; font-size: 1rem; text-align: center; padding: 1rem 2rem; border-radius: 50px; transition: all 0.3s;')
B_BLUE = (BTN + 'color: #FFFFFF; background-image: linear-gradient(135deg, #0366A0 0%,#0284C7 100%); box-shadow: 0px 12px 30px 0px rgba(14,165,233,0.35); '
          '&:hover { box-shadow: 0px 18px 40px 0px rgba(14,165,233,0.5); transform: translate3d(0px, -3px, 0px); }')
B_GHOST = (BTN + 'color: #FFFFFF; border: 1px solid rgba(255,255,255,0.25); background-color: rgba(255,255,255,0.04); '
           '&:hover { color: #07111F; background-color: #FFFFFF; transform: translate3d(0px, -3px, 0px); }')
B_WHITE = (BTN + 'color: #0366A0; background-color: #FFFFFF; &:hover { color: #07111F; background-color: #22D3EE; transform: translate3d(0px, -3px, 0px); }')
B_LINE = (BTN + 'color: #0366A0; border: 1px solid #0366A0; background-color: transparent; '
          '&:hover { color: #FFFFFF; background-color: #0366A0; transform: translate3d(0px, -3px, 0px); }')
# theme -> title, body, muted, accent(icon), line, chip text, chip bg
T = {
    'light': ('#0F172A', '#51617A', '#51617A', '#0366A0', '#DFE8F2', '#0366A0', 'rgba(3,102,160,0.08)'),
    'dark': ('#FFFFFF', '#C3D3E6', '#A9B6CA', '#22D3EE', 'rgba(255,255,255,0.12)', '#A5F3FC', 'rgba(34,211,238,0.12)'),
    'blue': ('#FFFFFF', '#D6E6F5', '#D6E6F5', '#67E8F9', 'rgba(255,255,255,0.18)', '#FFFFFF', 'rgba(255,255,255,0.14)'),
}


def col(name, kids, css='', **k):
    return N('e-flexbox', name, k.get('cfg'), 'padding: 0px; display: flex; flex-direction: column; ' + css, kids, k.get('inter'))


def row(name, kids, css='', **k):
    return N('e-flexbox', name, k.get('cfg'), 'padding: 0px; display: flex; flex-direction: row; ' + css, kids, k.get('inter'))


def P(name, text, css, tag='p', at=None):
    c = {'paragraph': text, 'tag': tag}
    if at:
        c['attributes'] = at
    return N('e-paragraph', name, c, 'margin: 0px; ' + css)


def H(name, text, tag, css):
    return N('e-heading', name, {'tag': tag, 'title': text}, 'font-family: Sora; font-weight: 700; margin: 0px; ' + css)


def body(name, text, color, size='1.02rem', extra=''):
    return P(name, text, f'font-family: Inter; font-size: {size}; color: {color}; line-height: 1.7; {extra}')


def icon(name, fa, color, size=16, lib='fa-solid'):
    return N('e-svg', name, {'svg': {'value': f'{lib} {fa}', 'library': lib}, 'attributes': attrs(aria_hidden='true')},
             f'width: {size}px; height: {size}px; font-size: 0px; line-height: 0px; color: {color}; fill: {color}; display: block; flex: 0 0 auto;')


def btn(name, text, css, to=QUOTE, extra='', label=None):
    c = {'text': text, 'link': {'destination': to, 'isTargetBlank': False, 'tag': 'a'}}
    if label:
        c['attributes'] = attrs(aria_label=label)
    return N('e-button', name, c, css + extra)


def eyebrow(name, text, dark):
    return P(name, text, 'font-family: Inter; font-weight: 600; font-size: 0.8rem; letter-spacing: 0.14em; text-transform: uppercase; '
             'padding: 0.4rem 1rem; border-radius: 50px; ' + ('color: #22D3EE; background-color: rgba(34,211,238,0.1);' if dark
             else 'color: #0366A0; background-color: rgba(3,102,160,0.08);'), 'span')


def header(pre, eye, title, intro, dark):
    return row(pre + ' Header', [
        col(pre + ' Heading Group', [
            eyebrow(pre + ' Eyebrow', eye, dark),
            H(pre + ' Title', title, 'h2', f"font-size: 3.1rem; color: {'#FFFFFF' if dark else '#0F172A'}; letter-spacing: -0.03em; line-height: 1.1; "
              '@media(--tablet) { font-size: 2.4rem; } @media(--mobile) { font-size: 1.95rem; }')],
            'width: 100%; gap: 1.1rem; flex: 1 1 55%; align-items: flex-start;'),
        P(pre + ' Intro', intro, f"max-width: 34rem; font-family: Inter; font-size: 1.08rem; color: {'#A9B6CA' if dark else '#51617A'}; line-height: 1.7; "
          'flex: 1 1 45%; @media(--mobile) { font-size: 1rem; }')],
        'width: 100%; gap: 3rem; justify-content: space-between; align-items: flex-end; '
        '@media(--tablet) { flex-direction: column; gap: 1.25rem; align-items: flex-start; }')


def section(name, anchor, css, kids):
    return N('e-flexbox', name + ' Section', {'tag': 'section', 'attributes': attrs(id=anchor)}, SEC % css, [N('e-flexbox', name + ' Inner', {}, INNER, kids)])


def grid(name, cols, kids, css='', tablet=1, mobile=1, gap='1.25rem'):
    return N('e-grid', name, {}, f'width: 100%; padding: 0px; gap: {gap}; grid-template-columns: {cols}; grid-template-rows: auto; {css} '
             f'@media(--tablet) {{ grid-template-columns: repeat({tablet},1fr); }} @media(--mobile) {{ grid-template-columns: repeat({mobile},1fr); }}', kids)


def tick(pre, i, text, th, off=False):
    title, bod, muted, acc, *_ = T[th]
    return row(f'{pre} Item {i}', [
        N('e-flexbox', f'{pre} Item {i} Mark', {}, 'width: 18px; padding: 0px; display: flex; justify-content: center; flex: 0 0 auto; margin-block-start: 0.32rem;',
          [icon(f'{pre} Item {i} Icon', 'fa-minus' if off else 'fa-check', '#7C8BA1' if off else acc, 14)]),
        body(f'{pre} Item {i} Text', text, '#8FA0B8' if off else bod, '0.98rem', 'line-height: 1.55;')],
        'width: 100%; gap: 0.7rem; align-items: flex-start;')


def note(name, text, dark=False):
    return body(name, text, '#A9B6CA' if dark else '#51617A', '0.98rem', 'max-width: 52rem;')


# ---------- 1. header ----------
def site_header():
    h = ref('header')
    on = attrs(aria_current='page')
    for src, new, parent in (('Menu Work', 'Menu Pricing', 'Header Menu'), ('Mobile Work', 'Mobile Pricing', 'Mobile Menu Panel Content')):
        box = find(h, parent)
        i = [k['name'] for k in box['kids']].index(src)
        c = copy.deepcopy(box['kids'][i])
        c['name'] = new
        c['cfg'].update(text='Pricing', link={'destination': '/pricing/', 'isTargetBlank': False, 'tag': 'a'}, attributes=on)
        c['css'] = c['css'].replace('color: #CBD5E1;', 'color: #22D3EE;')
        box['kids'].insert(i, c)
    return h


# ---------- 2. hero ----------
HERO_ROWS = [('Landing page', '$499'), ('Starter website', '$899'), ('Business website', '$1,699'), ('Growth website', '$2,999'),
             ('WooCommerce store', '$3,499'), ('Custom development', '$5,000+'), ('Speed optimization', '$249'), ('Monthly maintenance', '$79/month')]


def hero():
    h = ref('hero')
    find(h, 'Hero Name')['cfg']['paragraph'] = 'WordPress Website Pricing'
    find(h, 'Hero Title')['cfg']['title'] = 'Professional Websites. Transparent Pricing.'
    find(h, 'Hero Description')['cfg']['paragraph'] = (
        'I build fast, SEO-ready WordPress websites that help businesses establish credibility and turn website visitors into potential customers. '
        'Choose a package that fits your business goals, then add only the extras you need.')
    find(h, 'Hero Promise')['cfg']['paragraph'] = 'You get a firm quote once we agree on the scope.'
    find(h, 'Hero Primary Button')['cfg'].update(text='Request a Quote', link={'destination': QUOTE, 'isTargetBlank': False, 'tag': 'a'})
    find(h, 'Hero Secondary Button')['cfg'].update(text='See Packages', link={'destination': '#packages', 'isTargetBlank': False, 'tag': 'a'})
    v = find(h, 'Hero Visual')
    ring = find(v, 'Hero Ring')
    v['css'] = v['css'].replace('max-width: 30rem;', 'max-width: 32rem;') + ' @media(--tablet) { max-width: 100%; }'
    rows = []
    for i, (a, b) in enumerate(HERO_ROWS, 1):
        rows.append(row(f'Price Row {i}', [
            P(f'Price Row {i} Name', a, 'font-family: JetBrains Mono; font-size: 0.92rem; color: #CBD5E1; line-height: 1.5;', 'span'),
            P(f'Price Row {i} Price', b, 'font-family: Sora; font-weight: 700; font-size: 1rem; color: #FFFFFF; line-height: 1.5; white-space: nowrap;', 'span')],
            'gap: 1rem; justify-content: space-between; align-items: center; padding: 0.68rem 0.9rem; border-radius: 10px;'
            + ('background-color: rgba(34,211,238,0.12);' if i == 3 else '')))
    panel = N('e-flexbox', 'Price Panel', {}, 'width: 100%; position: relative; z-index: 1; overflow: hidden; padding: 0px; border-radius: 22px; '
              'border: 1px solid rgba(255,255,255,0.1); background-color: #0D1B2E; box-shadow: 0px 40px 80px 0px rgba(3,102,160,0.35); display: flex; flex-direction: column;', [
        row('Price Panel Bar', [icon('Price Panel Icon', 'fa-tag', '#22D3EE', 18),
            P('Price Panel Title', 'Starting prices in USD', 'font-family: Inter; font-weight: 600; font-size: 0.95rem; color: #FFFFFF;')],
            'gap: 0.7rem; align-items: center; padding: 1.1rem 1.4rem; background-color: #13243B;'),
        col('Price Panel Body', rows, 'padding: 0.9rem; gap: 0.15rem;')])
    v['kids'] = [ring, panel]
    return h


# ---------- 3. packages ----------
PLANS = [
    ('Starter', 'light', CARD_WHITE, 'New businesses', '$899', 'Establish an online presence.', '1–2 weeks', 'Get Started', B_LINE,
     ['Up to 5 standard pages', 'Brand-customized, responsive design', '1 standard form', 'Basic on-page SEO setup', 'Basic speed and security setup',
      '1 revision round', '14 days of bug-fix support']),
    ('Business', 'blue', CARD_BLUE + ' box-shadow: 0px 30px 60px 0px rgba(3,102,160,0.28);', 'Established businesses', '$1,699', 'Build credibility and attract leads.', '2–3 weeks',
     'Start Your Project', B_WHITE,
     ['Up to 10 pages', 'Tailored, responsive layouts', 'Up to 2 standard forms', 'Blog setup', 'On-page SEO and technical foundations', 'Performance optimization',
      '2 revision rounds', '30 days of bug-fix support']),
    ('Growth', 'dark', CARD_DARK, 'Growing businesses', '$2,999', 'Support your growing business.', '3–5 weeks', 'Discuss Project', B_GHOST,
     ['Up to 15 pages', 'Custom UI/UX direction', '1 standard dynamic content type', '1 standard integration', 'Enhanced technical SEO setup', 'Conversion tracking setup',
      'Website management training', '3 revision rounds', '45 days of bug-fix support']),
]
COMPARE = [
    ('Page limit', '5 standard pages', '10 pages', '15 pages'),
    ('Design', 'Brand-customized', 'Tailored layouts', 'Custom UI/UX direction'),
    ('Mobile and tablet', 'Included', 'Included', 'Included'),
    ('Forms', '1 standard form', 'Up to 2 standard forms', 'Agreed scope, plus 1 standard integration'),
    ('Blog', 'Optional add-on', 'Setup included', 'Included'),
    ('SEO', 'Basic on-page setup', 'On-page and technical foundations', 'Enhanced technical setup'),
    ('Analytics', 'Optional', 'Analytics and Search Console, where appropriate', 'Conversion tracking setup'),
    ('Performance', 'Basic speed and security', 'Performance optimization', 'Performance and accessibility checks'),
    ('Dynamic content', 'Optional', 'Optional', '1 standard dynamic content type'),
    ('Training', 'Optional', 'Optional', 'Website management training'),
    ('Revisions', '1 round', '2 rounds', '3 rounds'),
    ('Bug-fix support', '14 days', '30 days', '45 days'),
    ('Estimated time', '1–2 weeks', '2–3 weeks', '3–5 weeks'),
]


def price_line(pre, price, th, unit='', lead='Starting at'):
    t = T[th]
    kids = [P(pre + ' Amount', price, f'font-family: Sora; font-weight: 700; font-size: 3rem; color: {t[0]}; letter-spacing: -0.03em; line-height: 1.05; '
              '@media(--mobile) { font-size: 2.6rem; }', 'span')]
    if unit:
        kids.append(P(pre + ' Unit', unit, f'font-family: Inter; font-weight: 500; font-size: 1rem; color: {t[2]}; line-height: 1.4;', 'span'))
    return col(pre + ' Price', [
        P(pre + ' Price Lead', lead, f'font-family: Inter; font-weight: 500; font-size: 0.92rem; color: {t[2]}; line-height: 1.4;', 'span') if lead else None,
        row(pre + ' Price Row', kids, 'gap: 0.4rem; align-items: baseline;')], 'gap: 0.3rem; align-items: flex-start;')


def plan(i, p):
    name, th, skin, who, price, line, time, cta, b, feats = p
    t = T[th]
    return N('e-flexbox', f'{name} Card', {'tag': 'article'}, f'width: 100%; height: 100%; padding: 2.25rem 2rem; border-radius: 28px; {skin} display: flex; flex-direction: column; gap: 1.5rem; '
             '@media(--mobile) { padding: 1.75rem 1.35rem; border-radius: 22px; }', [
        col(f'{name} Top', [
            H(f'{name} Name', name, 'h3', f'font-size: 1.6rem; color: {t[0]}; letter-spacing: -0.02em; line-height: 1.25;'),
            body(f'{name} Line', line, t[1])], 'gap: 0.5rem; align-items: flex-start;'),
        price_line(name, price, th),
        row(f'{name} Tags', [P(f'{name} Tag {j}', x, f'font-family: Inter; font-weight: 600; font-size: 0.82rem; color: {t[5]}; padding: 0.38rem 0.8rem; border-radius: 50px; background-color: {t[6]};', 'span')
                             for j, x in enumerate((who, time), 1)], 'gap: 0.5rem; flex-wrap: wrap;'),
        col(f'{name} Features', [tick(name, j, x, th) for j, x in enumerate(feats, 1)],
            f'gap: 0.75rem; flex: 1 1 auto; padding-block-start: 1.5rem; border-block-start-width: 1px; border-top-style: solid; border-top-color: {t[4]};'),
        btn(f'{name} Button', cta, b, extra=' width: 100%; display: block;', label=f'{cta}: {name} package')], rise(i * 110))


def compare():
    G = ('width: 100%; padding: 1rem 1.75rem; gap: 1.5rem; grid-template-columns: 1.1fr 1fr 1fr 1fr; grid-template-rows: auto; align-items: center; '
         '@media(--mobile) { padding: 0.9rem 1rem; gap: 0.55rem; grid-template-columns: 1fr 1fr 1fr; align-items: start; } ')
    first = '@media(--mobile) { grid-column: 1 / -1; } '
    cell = 'font-family: Inter; line-height: 1.5; overflow-wrap: break-word; font-size: 0.98rem; @media(--mobile) { font-size: 0.86rem; } '
    rows = [N('e-grid', 'Compare Head', {'attributes': attrs(role='row')}, G + 'position: sticky; inset-block-start: 79px; z-index: 5; border-radius: 27px 27px 0px 0px; background-color: #07111F; '
              '@media(--mobile) { border-radius: 21px 21px 0px 0px; }', [
        P('Compare Head Feature', 'Feature', cell + 'font-weight: 600; color: #A9B6CA; @media(--mobile) { display: none; }', 'span', attrs(role='columnheader'))] + [
        P(f'Compare Head {n}', f'{n}', 'font-family: Sora; font-weight: 700; font-size: 1.1rem; color: #FFFFFF; line-height: 1.4; @media(--mobile) { font-size: 0.95rem; }', 'span', attrs(role='columnheader'))
        for n in ('Starter', 'Business', 'Growth')])]
    for i, (f, *v) in enumerate(COMPARE, 1):
        rows.append(N('e-grid', f'Compare Row {i}', {'attributes': attrs(role='row')}, G + ('border-block-start-width: 1px; border-top-style: solid; border-top-color: #E6EDF5;' if i > 1 else ''), [
            P(f'Compare {i} Feature', f, cell + 'font-family: Sora; font-weight: 600; color: #0F172A; ' + first, 'span', attrs(role='rowheader'))] + [
            P(f'Compare {i} {n}', x, cell + ('color: #0F172A; font-weight: 500;' if x not in ('Optional', 'Optional add-on') else 'color: #5F6E85;'), 'span', attrs(role='cell'))
            for n, x in zip(('Starter', 'Business', 'Growth'), v)]))
    return col('Compare Block', [
        H('Compare Title', 'Compare the three packages', 'h3', 'font-size: 1.6rem; color: #0F172A; letter-spacing: -0.02em; line-height: 1.3; @media(--mobile) { font-size: 1.3rem; }'),
        N('e-flexbox', 'Compare Table', {'attributes': attrs(role='table', aria_label='Feature comparison of the Starter, Business and Growth packages')},
          f'width: 100%; padding: 0px; border-radius: 28px; {CARD_WHITE} display: flex; flex-direction: column; @media(--mobile) {{ border-radius: 22px; }}', rows)],
        'width: 100%; gap: 1.5rem; margin-block-start: 1rem;')


def packages():
    return section('Packages', 'packages', 'background-color: #F8FBFF;', [
        header('Packages', 'Website packages', 'Choose Your Website Package',
               'Each package has a clear scope, a starting price and a timeline. If you need something extra, it is priced separately, so you only pay for what your project needs.', False),
        grid('Packages Grid', 'repeat(3,1fr)', [plan(i, p) for i, p in enumerate(PLANS)]),
        note('Packages Note', 'Prices are in USD. I confirm the final price after reviewing your requirements. Timelines begin once I have your content, assets, access and deposit, and late feedback can extend delivery.'),
        compare()])


# ---------- 4. store, custom, landing ----------
def facts(pre, items, th):
    t = T[th]
    return col(pre + ' Facts', [row(f'{pre} Fact {i}', [
        P(f'{pre} Fact {i} Label', a, f'font-family: Inter; font-size: 0.95rem; color: {t[2]}; line-height: 1.55; flex: 0 0 34%;', 'span'),
        P(f'{pre} Fact {i} Value', b, f'font-family: Inter; font-weight: 500; font-size: 0.98rem; color: {t[0]}; line-height: 1.55; flex: 1 1 0%;', 'span')],
        f'width: 100%; gap: 1rem; padding-block-start: 0.85rem; padding-block-end: 0.85rem; border-block-start-width: 1px; border-top-style: solid; border-top-color: {t[4]};')
        for i, (a, b) in enumerate(items, 1)], 'width: 100%; flex: 1 1 auto;')


def big(i, pre, title, text, price, fx, cta, b, skin, ic):
    return N('e-flexbox', pre + ' Card', {'tag': 'article'}, f'width: 100%; height: 100%; padding: 2.25rem; border-radius: 28px; {skin} display: flex; flex-direction: column; gap: 1.5rem; align-items: flex-start; '
             '@media(--mobile) { padding: 1.75rem 1.35rem; border-radius: 22px; }', [
        N('e-flexbox', pre + ' Icon Box', {}, 'width: 52px; height: 52px; padding: 0px; border-radius: 50%; background-image: linear-gradient(135deg, #0EA5E9 0%,#22D3EE 100%); '
          'box-shadow: 0px 0px 0px 7px rgba(34,211,238,0.14); display: flex; justify-content: center; align-items: center; flex: 0 0 auto;', [icon(pre + ' Icon', ic, '#07111F', 20)]),
        col(pre + ' Copy', [H(pre + ' Name', title, 'h3', 'font-size: 1.75rem; color: #FFFFFF; letter-spacing: -0.02em; line-height: 1.25; @media(--mobile) { font-size: 1.45rem; }'),
                            body(pre + ' Text', text, '#C3D3E6')], 'gap: 0.7rem;'),
        price_line(pre, price, 'dark'), facts(pre, fx, 'dark'), btn(pre + ' Button', cta, b)], rise(i * 110))


def more():
    chips = ['Up to six predefined sections', 'Responsive design', 'Lead form', 'Basic SEO', '1 revision round', 'About 3–7 business days']
    landing = N('e-flexbox', 'Landing Card', {'tag': 'article'}, f'width: 100%; padding: 2.5rem; border-radius: 28px; {CARD_BLUE} display: flex; flex-direction: row; gap: 3rem; align-items: center; justify-content: space-between; '
                '@media(--tablet) { flex-direction: column; align-items: flex-start; gap: 2rem; } @media(--mobile) { padding: 1.75rem 1.35rem; border-radius: 22px; }', [
        col('Landing Copy', [H('Landing Name', 'Standalone Landing Page', 'h3', 'font-size: 1.75rem; color: #FFFFFF; letter-spacing: -0.02em; line-height: 1.25; @media(--mobile) { font-size: 1.45rem; }'),
                             body('Landing Text', 'One focused page for a campaign, an offer or a single service.', '#D6E6F5'),
                             price_line('Landing', '$499', 'blue'), btn('Landing Button', 'Request a Landing Page', B_WHITE)],
            'gap: 1.2rem; flex: 1 1 45%; align-items: flex-start;'),
        grid('Landing Features', 'repeat(2,1fr)', [
            row(f'Landing Feature {i}', [icon(f'Landing Feature {i} Icon', 'fa-check', '#67E8F9', 14), P(f'Landing Feature {i} Text', c, 'font-family: Inter; font-weight: 600; font-size: 0.95rem; color: #FFFFFF; line-height: 1.45;')],
                'gap: 0.7rem; align-items: center; padding: 1rem 1.1rem; border-radius: 16px; border: 1px solid rgba(255,255,255,0.16); background-color: rgba(255,255,255,0.09);')
            for i, c in enumerate(chips, 1)], css='flex: 1 1 55%;', tablet=2, gap='0.8rem')], rise(0))
    return section('More Options', 'stores-and-custom', DARK, [
        header('More Options', 'More options', 'Online Stores, Custom Builds and Landing Pages',
               'Some projects do not fit a standard package. Here is where pricing starts for a store, a custom build or one focused page.', True),
        grid('More Options Grid', 'repeat(2,1fr)', [
            big(0, 'Store', 'WooCommerce Store', 'An online store with the pages and checkout your customers need to buy from you.', '$3,499',
                [('Platform', 'WordPress and WooCommerce'), ('Includes', 'Products, cart, checkout, payment and standard shipping'), ('Initial scope', 'Up to 20 simple products'),
                 ('Revisions', '2–3 rounds'), ('Estimated time', '3–5 weeks')], 'Discuss Your Store', B_BLUE, CARD_GLASS, 'fa-cart-shopping'),
            big(1, 'Custom', 'Custom Development', 'For complex projects that need functionality a standard package does not cover.', '$5,000+',
                [('Platform', 'WordPress'), ('Includes', 'Dynamic features, plugins, APIs and portals'), ('Initial scope', 'Based on your requirements'),
                 ('Revisions', 'As agreed'), ('Estimated time', 'Based on the project')], 'Discuss Custom Work', B_GHOST, CARD_GLASS, 'fa-code')]),
        landing])


# ---------- 5. add-ons ----------
ADDONS = [
    ('Pages and Content', 'fa-file-lines', [('Additional standard page, existing layout', '$100–$150'), ('Uniquely designed page', '$200–$400'), ('Copywriting', '$100–$250 per page'),
     ('Blog upload and formatting', '$25–$50 per post'), ('Standard WooCommerce product upload', '$5–$15 per product'), ('Additional language setup', '$300–$700')]),
    ('Features and Integrations', 'fa-plug', [('Advanced contact or quote form', '$150–$400'), ('Booking integration', '$200–$500'), ('CRM integration', '$250–$700'),
     ('Custom post type and dynamic template', '$300–$800'), ('Custom API integration', '$500–$2,000+'), ('Custom plugin development', 'From $500')]),
    ('Fixes, Speed and Delivery', 'fa-gauge-high', [('WordPress speed optimization', 'From $249'), ('WordPress troubleshooting', '$60/hour'), ('Technical audit', '$150–$350'),
     ('Website migration', '$150–$400'), ('Additional revision round', '$100–$250'), ('Expedited delivery', '20–35% surcharge')]),
]


def addons():
    groups = []
    for g, (title, ic, items) in enumerate(ADDONS, 1):
        pre = f'Add-on Group {g}'
        groups.append(N('e-flexbox', pre, {}, f'width: 100%; padding: 1.9rem 2rem 1.1rem; border-radius: 24px; {CARD_WHITE} display: flex; flex-direction: column; gap: 1.1rem; '
                        '@media(--mobile) { padding: 1.4rem 1.2rem 0.7rem; border-radius: 20px; }', [
            row(pre + ' Head', [N('e-flexbox', pre + ' Icon Box', {}, 'width: 44px; height: 44px; padding: 0px; border-radius: 14px; background-color: #0366A0; display: flex; justify-content: center; align-items: center; flex: 0 0 auto;',
                                  [icon(pre + ' Icon', ic, '#FFFFFF', 18)]),
                                H(pre + ' Title', title, 'h3', 'font-size: 1.25rem; color: #0F172A; line-height: 1.35;')], 'gap: 0.9rem; align-items: center;'),
            col(pre + ' List', [row(f'{pre} Row {i}', [
                P(f'{pre} Row {i} Name', a, 'font-family: Inter; font-size: 1rem; color: #51617A; line-height: 1.5; flex: 1 1 0%;', 'span'),
                P(f'{pre} Row {i} Price', b, 'font-family: Sora; font-weight: 600; font-size: 1rem; color: #0F172A; line-height: 1.5; text-align: end; flex: 0 0 auto; @media(--mobile) { font-size: 0.92rem; }', 'span')],
                'width: 100%; gap: 1rem; align-items: baseline; justify-content: space-between; padding-block-start: 0.8rem; padding-block-end: 0.8rem; border-block-start-width: 1px; border-top-style: solid; border-top-color: #E6EDF5;')
                for i, (a, b) in enumerate(items, 1)], 'width: 100%;')], rise(0)))
    ex = [('Business website', '$1,699'), ('Three additional standard pages', '$450'), ('Booking integration', '$300'), ('Copywriting for five pages', '$750')]
    quote = N('e-flexbox', 'Example Quote', {}, f'width: 100%; position: sticky; inset-block-start: 110px; padding: 2rem; border-radius: 28px; {CARD_DARK} display: flex; flex-direction: column; gap: 1.3rem; flex: 1 1 40%; '
              '@media(--tablet) { position: static; } @media(--mobile) { padding: 1.6rem 1.25rem; border-radius: 22px; }', [
        dict(eyebrow('Example Quote Eyebrow', 'Example quote', True), css=eyebrow('x', '', True)['css'] + ' align-self: flex-start;'),
        H('Example Quote Title', 'Business Website Plus Extras', 'h3', 'font-size: 1.5rem; color: #FFFFFF; letter-spacing: -0.02em; line-height: 1.3; @media(--mobile) { font-size: 1.3rem; }'),
        col('Example Quote Lines', [row(f'Example Line {i}', [
            P(f'Example Line {i} Name', a, 'font-family: Inter; font-size: 1rem; color: #C3D3E6; line-height: 1.5; flex: 1 1 0%;', 'span'),
            P(f'Example Line {i} Price', b, 'font-family: Sora; font-weight: 600; font-size: 1rem; color: #FFFFFF; line-height: 1.5;', 'span')],
            'width: 100%; gap: 1rem; justify-content: space-between; align-items: baseline; padding-block-start: 0.85rem; padding-block-end: 0.85rem; border-block-start-width: 1px; border-top-style: solid; border-top-color: rgba(255,255,255,0.12);')
            for i, (a, b) in enumerate(ex, 1)], 'width: 100%;'),
        row('Example Total', [P('Example Total Label', 'Project total', 'font-family: Inter; font-weight: 600; font-size: 1rem; color: #07111F; line-height: 1.4;', 'span'),
                              P('Example Total Price', '$3,199', 'font-family: Sora; font-weight: 700; font-size: 1.7rem; color: #07111F; letter-spacing: -0.02em; line-height: 1.2;', 'span')],
            'width: 100%; gap: 1rem; justify-content: space-between; align-items: center; padding: 1rem 1.25rem; border-radius: 16px; background-color: #22D3EE;'),
        body('Example Quote Text', 'Your own quote lists every item like this, so you can see what each part costs.', '#C3D3E6', '0.98rem'),
        btn('Example Quote Button', 'Get Your Quote', B_GHOST, extra=' display: block;')], None)
    return section('Add-ons', 'add-ons', 'background-color: #F4F8FC;', [
        header('Add-ons', 'Optional add-ons', 'Add Only What Your Project Needs',
               'The core packages stay affordable because extra work is priced on its own. These are typical ranges, and I confirm the exact figure in your quote.', False),
        row('Add-ons Layout', [col('Add-ons Groups', groups, 'width: 100%; gap: 1.25rem; flex: 1 1 60%;'), quote],
            'width: 100%; gap: 2rem; align-items: flex-start; @media(--tablet) { flex-direction: column; }')])


# ---------- 6. maintenance ----------
CARE_F = ['Core, plugin and theme updates', 'Backups and uptime monitoring', 'Monthly report', 'Security and performance monitoring', None, 'Priority email support',
          'Staging-based updates', 'WooCommerce checks', 'Priority troubleshooting']
CARE = [('Essential Care', '$79', 'dark', CARD_GLASS, [1, 1, 1, 0, 0, 0, 0, 0, 0], 'Content edits', B_GHOST),
        ('Business Care', '$149', 'blue', CARD_BLUE, [1, 1, 1, 1, 1, 1, 0, 0, 0], '1 hour of content edits a month', B_WHITE),
        ('Advanced Care', '$249', 'dark', CARD_GLASS, [1] * 9, '3 hours of content edits a month', B_GHOST)]


def care():
    cards = []
    for i, (name, price, th, skin, on, edits, b) in enumerate(CARE):
        items = []
        for j, (f, ok) in enumerate(zip(CARE_F, on), 1):
            t = tick(name, j, f or edits, th, not ok)
            if not ok:
                if th == 'blue':
                    t['kids'][1]['css'] = t['kids'][1]['css'].replace('#8FA0B8', '#B5CCE3')
                    t['kids'][0]['kids'][0]['css'] = t['kids'][0]['kids'][0]['css'].replace('#7C8BA1', '#B5CCE3')
                t['kids'][1]['cfg']['paragraph'] = f'{f or edits} (not included)'
            items.append(t)
        cards.append(N('e-flexbox', f'{name} Card', {'tag': 'article'}, f'width: 100%; height: 100%; padding: 2.25rem 2rem; border-radius: 28px; {skin} display: flex; flex-direction: column; gap: 1.5rem; '
                       '@media(--mobile) { padding: 1.75rem 1.35rem; border-radius: 22px; }', [
            H(f'{name} Name', name, 'h3', 'font-size: 1.5rem; color: #FFFFFF; letter-spacing: -0.02em; line-height: 1.25;'),
            price_line(name, price, th, 'per month', None),
            col(f'{name} Features', items, f'gap: 0.75rem; flex: 1 1 auto; padding-block-start: 1.5rem; border-block-start-width: 1px; border-top-style: solid; border-top-color: {T[th][4]};'),
            btn(f'{name} Button', 'Ask About This Plan', b, extra=' display: block;', label=f'Ask about the {name} plan')], rise(i * 110)))
    return section('Maintenance', 'maintenance', DARK, [
        header('Maintenance', 'Maintenance plans', 'Monthly WordPress Maintenance',
               'A WordPress site needs updates, backups and monitoring after launch. These plans are optional, and you can start one when your site goes live.', True),
        grid('Maintenance Grid', 'repeat(3,1fr)', cards),
        note('Maintenance Note', 'Hosting and paid plugin subscriptions are billed separately. If your site already exists, I do a technical review before it joins a plan. Edit limits, working hours and response times are agreed in writing.', True)])


# ---------- 7. included / separate ----------
SEO_IN = ['SEO-friendly URLs', 'XML sitemap', 'Basic metadata', 'Heading structure', 'Image alt text', 'Indexability checks', 'Basic structured data where appropriate']
SEO_OUT = ['Ongoing keyword research', 'Competitor research', 'Monthly blog content', 'Link acquisition', 'Monthly local SEO', 'Ongoing ranking and traffic improvement', 'Comprehensive SEO strategy']
THIRD = [('Common domain renewal', '$10–$30/year'), ('Standard hosting', '$10–$40/month'), ('Premium managed hosting', '$35–$100+/month'), ('Premium plugins', '$50–$300+/year'),
         ('Booking software, stock images, email hosting and payment processing', 'Set by the provider')]


def scope():
    def lst(pre, title, text, items, off, skin):
        ks = []
        for i, x in enumerate(items, 1):
            t = tick(pre, i, x, 'light')
            if off:
                t['kids'][0]['kids'] = [icon(f'{pre} Item {i} Icon', 'fa-plus', '#51617A', 14)]
            ks.append(t)
        return N('e-flexbox', pre + ' Card', {}, f'width: 100%; height: 100%; padding: 2.25rem; border-radius: 28px; {skin} display: flex; flex-direction: column; gap: 1.25rem; @media(--mobile) {{ padding: 1.6rem 1.25rem; border-radius: 22px; }}', [
            H(pre + ' Title', title, 'h3', 'font-size: 1.45rem; color: #0F172A; letter-spacing: -0.02em; line-height: 1.3; @media(--mobile) { font-size: 1.3rem; }'),
            body(pre + ' Text', text, '#51617A'), col(pre + ' List', ks, 'gap: 0.75rem;')])
    third = N('e-flexbox', 'Third Party Panel', {}, f'width: 100%; padding: 2.5rem; border-radius: 28px; {CARD_WHITE} display: flex; flex-direction: row; gap: 3.5rem; align-items: flex-start; '
              '@media(--tablet) { flex-direction: column; gap: 1.75rem; } @media(--mobile) { padding: 1.6rem 1.25rem; border-radius: 22px; }', [
        col('Third Party Copy', [
            H('Third Party Title', 'Costs you pay to other providers', 'h3', 'font-size: 1.45rem; color: #0F172A; letter-spacing: -0.02em; line-height: 1.3; @media(--mobile) { font-size: 1.3rem; }'),
            body('Third Party Text', 'Hosting, domains and software subscriptions are not part of the package price. These are approximate budgets to help you plan, and each provider sets its own prices.', '#51617A')],
            'gap: 1rem; flex: 1 1 40%;'),
        col('Third Party List', [row(f'Third Party Row {i}', [
            P(f'Third Party Row {i} Name', a, 'font-family: Inter; font-size: 1rem; color: #51617A; line-height: 1.5; flex: 1 1 0%;', 'span'),
            P(f'Third Party Row {i} Price', b, 'font-family: Sora; font-weight: 600; font-size: 1rem; color: #0F172A; line-height: 1.5; text-align: end; flex: 0 0 auto; @media(--mobile) { font-size: 0.92rem; }', 'span')],
            'width: 100%; gap: 1.25rem; justify-content: space-between; align-items: baseline; padding-block-start: 0.85rem; padding-block-end: 0.85rem;'
            + ('border-block-start-width: 1px; border-top-style: solid; border-top-color: #E6EDF5;' if i > 1 else ''))
            for i, (a, b) in enumerate(THIRD, 1)], 'width: 100%; flex: 1 1 60%;')])
    return section('Scope', 'whats-included', 'background-color: #F8FBFF;', [
        header('Scope', 'Inclusions', 'What Is Included and What Is Separate',
               'Copywriting, hosting and subscriptions are separate unless your quote says otherwise. Here is how the SEO setup in your package differs from ongoing SEO work.', False),
        grid('Scope Grid', 'repeat(2,1fr)', [
            lst('SEO Included', 'Included in your website setup', 'The foundations search engines need to find and read your site.', SEO_IN, False, 'background-color: #E6F1F9; border: 1px solid #D2E3F0;'),
            lst('SEO Separate', 'Separate ongoing SEO services', 'Monthly work after launch, quoted on its own. I do not guarantee first-page rankings.', SEO_OUT, True, CARD_WHITE)]),
        third])


# ---------- 8. process + payments ----------
def process():
    s = ref('process')
    s['cfg']['attributes'] = attrs(id='process')
    find(s, 'Process Title')['cfg']['title'] = 'From Quote to Launch'
    find(s, 'Process Button')['cfg'].update(text='Request a Quote', link={'destination': QUOTE, 'isTargetBlank': False, 'tag': 'a'})
    find(s, 'Process Step 2 Text')['cfg']['paragraph'] = 'We define the deliverables, price, timeline and revision rounds. You get a firm quote and a written agreement before work begins.'
    find(s, 'Process Step 2 Tag 1')['cfg']['paragraph'] = 'Firm quote'
    find(s, 'Process Step 2 Tag 2')['cfg']['paragraph'] = 'Agreement'
    bars = []
    for i, (title, text, parts) in enumerate((
            ('Standard projects', 'Half before work begins and half after final approval, before launch and handover.', (('50%', 'Project start'), ('50%', 'Final approval'))),
            ('Larger projects', 'Three payments that follow the project milestones.', (('40%', 'Project start'), ('30%', 'Design approval'), ('30%', 'Final delivery')))), 1):
        pre = f'Payment {i}'
        shades = ['background-image: linear-gradient(135deg, #0366A0 0%,#0284C7 100%);', 'background-color: rgba(34,211,238,0.16);', 'background-color: rgba(255,255,255,0.08);']
        bars.append(N('e-flexbox', pre + ' Card', {}, f'width: 100%; height: 100%; padding: 2rem; border-radius: 24px; {CARD_GLASS} display: flex; flex-direction: column; gap: 1.3rem; justify-content: space-between; @media(--mobile) {{ padding: 1.4rem 1.15rem; border-radius: 20px; }}', [
            col(pre + ' Copy', [H(pre + ' Title', title, 'h4', 'font-size: 1.2rem; color: #FFFFFF; line-height: 1.35;'), body(pre + ' Text', text, '#B6C4D8', '0.97rem')], 'gap: 0.5rem;'),
            row(pre + ' Split', [col(f'{pre} Part {j}', [
                P(f'{pre} Part {j} Share', a, 'font-family: Sora; font-weight: 700; font-size: 1.6rem; color: #FFFFFF; line-height: 1.2; @media(--mobile) { font-size: 1.3rem; }', 'span'),
                P(f'{pre} Part {j} Label', b, 'font-family: Inter; font-weight: 500; font-size: 0.92rem; color: #E2E8F0; line-height: 1.4; @media(--mobile) { font-size: 0.82rem; }', 'span')],
                f'gap: 0.2rem; padding: 1rem 1.1rem; border-radius: 14px; {shades[j-1]} flex: {a[:-1]} 1 0%; @media(--mobile) {{ padding: 0.8rem 0.7rem; }}') for j, (a, b) in enumerate(parts, 1)], 'width: 100%; gap: 0.6rem;')]))
    inner = find(s, 'Process Inner')
    inner['kids'].append(col('Payments Block', [
        H('Payments Title', 'How payments work', 'h3', 'font-size: 1.6rem; color: #FFFFFF; letter-spacing: -0.02em; line-height: 1.3; @media(--mobile) { font-size: 1.3rem; }'),
        grid('Payments Grid', 'repeat(2,1fr)', bars)], 'width: 100%; gap: 1.5rem; margin-block-start: 1rem;'))
    return s


# ---------- 9. FAQ ----------
FAQ = [
    ('How much does a WordPress website cost?', 'A Starter website starts at $899, a Business website at $1,699 and a Growth website at $2,999. WooCommerce stores start at $3,499 and custom development at $5,000+. The final price depends on pages, design, features and integrations.'),
    ('Is the starting price the final price?', 'It is the final price if your project fits the package scope. I review your requirements first, then send a firm quote. Anything outside the scope is listed separately with its own price.'),
    ('How long will my website take?', 'Most Starter websites take 1–2 weeks, Business websites 2–3 weeks, and Growth websites and stores 3–5 weeks. The timeline begins once I have your content, assets, access and deposit.'),
    ('What counts as a revision round?', 'One consolidated set of feedback. Send all your changes together and that is one round. A completely new design after you have approved one is a change of scope, so I quote it separately.'),
    ('Do you charge more for certain industries?', 'No. The base price is the same when the scope is the same. You pay for the features you need, such as booking, additional pages or property listings, not for the industry you are in.'),
    ('Can you build a website for a medical practice?', 'Yes. Provider profiles, specialty pages and appointment platforms can all be planned in. Patient information should not go through a standard contact form, so we review forms, appointment tools and tracking before I quote.'),
    ('Is a maintenance plan required?', 'No. Starter, Business and Growth websites include 14, 30 or 45 days of bug-fix support after launch. A monthly plan is optional and covers updates, backups and monitoring.'),
    ('Do you guarantee Google rankings?', 'No, and Google cautions businesses against anyone who promises a #1 ranking. Your package includes an SEO-ready setup. Ongoing SEO work is a separate service.'),
]


def faq():
    s = ref('faq')
    find(s, 'FAQ Heading')['cfg']['title'] = 'Pricing Questions, Answered'
    find(s, 'FAQ Contact Text')['cfg']['paragraph'] = 'Send me a message and tell me what you are planning.'
    acc = find(s, 'FAQ Accordion')
    acc['kids'] = acc['kids'][:len(FAQ)]
    for i, (q, a) in enumerate(FAQ, 1):
        find(acc, f'FAQ {i} Question')['cfg']['title'] = q
        find(acc, f'FAQ {i} Answer')['cfg']['paragraph'] = a
    return s


# ---------- 10. contact, 11. footer ----------
def contact():
    s = ref('contact')
    find(s, 'Contact Eyebrow')['cfg']['paragraph'] = 'Get a quote'
    find(s, 'Contact Title')['cfg']['title'] = 'Request a Quote or Book a Consultation'
    find(s, 'Contact Intro')['cfg']['paragraph'] = ('Tell me which package you are considering and what your website needs to do. If you are not sure which one fits, choose “Not sure” and I will '
                                                    'review your brief and suggest a starting point.')
    f = find(s, 'Project Inquiry Form')
    f['cfg']['form-name'] = 'Pricing Quote Request'
    f['cfg']['email']['subject'] = 'New quote request from the Pricing page'
    find(s, 'Service Label')['cfg']['text'] = 'Package or service *'
    opts = lambda xs: [{'key': x, 'value': x} for x in xs]
    sel = find(s, 'Service Select')['cfg']
    sel['options'] = opts(['Not sure', 'Starter website', 'Business website', 'Growth website', 'WooCommerce store', 'Custom development', 'Landing page', 'Add-on or website fix', 'Maintenance plan'])
    sel['value'] = 'Not sure'
    sel['webmcp-param-description'] = 'The package or service of interest; choose one of the listed options.'
    bud = find(s, 'Budget Select')['cfg']
    bud['options'] = [{'key': 'Select a range (optional)', 'value': ' '}] + opts(['Under $900', '$900–$1,700', '$1,700–$3,000', '$3,000–$5,000', '$5,000+', 'Not sure / Discuss'])
    return s


def footer():
    s = ref('footer')
    box = find(s, 'Footer Explore')
    i = [k['name'] for k in box['kids']].index('Footer Explore Work')
    c = copy.deepcopy(box['kids'][i])
    c['name'] = 'Footer Explore Pricing'
    c['cfg'].update(text='Pricing', link={'destination': '/pricing/', 'isTargetBlank': False, 'tag': 'a'})
    box['kids'].insert(i, c)
    return s


def page():
    return [site_header(), hero(), packages(), more(), addons(), care(), scope(), process(), faq(), contact(), footer()]


# ---------- payload ----------
def split_css(css):
    """-> {'base': {prop: val}, '&:hover': {...}, '@media(--tablet)': {...}}; later declarations win."""
    out, base, i = {}, '', 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            base += css[i:]
            break
        cut = max(css.rfind(';', i, j), css.rfind('}', i, j)) + 1
        cut = max(cut, i)
        base += css[i:cut]
        k = css.index('}', j)
        out.setdefault(css[cut:j].strip(), []).append(css[j + 1:k])
        i = k + 1

    def decl(t):
        d = {}
        for x in t.split(';'):
            if ':' in x:
                p, v = x.split(':', 1)
                d.pop(p.strip(), None)
                d[p.strip()] = v.strip()
        return d
    r = {'base': decl(base)}
    r.update({k: decl(';'.join(v)) for k, v in out.items()})
    return r


def norm(css):
    b = split_css(css)
    j = lambda d: ' '.join(f'{p}: {v};' for p, v in d.items())
    order = ['&:hover', '@media(--tablet)', '@media(--mobile)']
    return ' '.join([j(b['base'])] + [f'{k} {{ {j(b[k])} }}' for k in sorted((k for k in b if k != 'base'), key=lambda k: order.index(k) if k in order else -1)]).strip()


def payload(nodes, post_id, **kw):
    cfg, style, inter, seen = {}, {}, {}, set()

    def w(n):
        k = n['name']
        assert k not in seen, 'duplicate layer name: ' + k
        seen.add(k)
        if n['cfg']:
            cfg[k] = n['cfg']
        if n['css'].strip():
            style[k] = norm(n['css'])
        if n['inter']:
            inter[k] = n['inter']
        return f"<{n['tag']} configuration-id={quoteattr(k)}>" + ''.join(w(c) for c in n['kids']) + f"</{n['tag']}>"
    xml = ''.join(w(n) for n in nodes)
    return dict(post_id=post_id, xml_structure=xml, element_config=cfg, style=style, interactions=inter, **kw)


if __name__ == '__main__':
    d = payload(page(), 0)
    print(len(d['element_config']), 'configured elements,', len(json.dumps(d)), 'bytes')
