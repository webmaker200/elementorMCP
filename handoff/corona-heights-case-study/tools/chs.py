"""Case study "How Corona Heights Surgery Center transformed revenue cycle performance" (post type case-study), Elementor V4,
from "Corona Heights Surgery Center case study.html". Copy is the design's; its header / footer are not built (site templates).
Sections use parent-container, H1 heading-main, H2 specialties-heading; everything else is a local style.
Gradient text, the floating card's keyframes and the staggered hovers are in helper.html (an HTML widget at the end of the page),
which finds elements by their data-chs attribute."""
import base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'white-papers-archive', 'tools'))
import wpa  # noqa: E402
from wpa import at, COVER, whp  # noqa: E402
from whp import INK, SLATE, MUTE, BLUE, FOCUS, ARROW, icon, t  # noqa: E402

M = json.load(open(os.path.join(HERE, '..', 'media.json')))
DEMO_URL = 'https://medcaremso.com/request-demo/'
ARCHIVE = 'https://medcaredemo.online/medcare/case-studies/'
EASE = '0.3s cubic-bezier(0.2,0,0,1)'
LINE = '1px solid rgba(3,103,161,0.1)'
CHECK = 'M3 8.5l3 3 7-7'
PHONE, SMALL = ('mobile',), ('tablet', 'mobile_extra', 'mobile')
SH = 'inset 0px 0px 0px 1px rgba(255,255,255,0.75), 0px 0px 0px 1px rgba(3,103,161,0.1), '
GLASS = f'border-radius: 16px; background-color: rgba(255,255,255,0.6); backdrop-filter: blur(20px) saturate(180%); box-shadow: {SH}0px 24px 60px -32px rgba(2,40,66,0.25); '
LIFT = (f'transition: transform {EASE}, box-shadow {EASE}, background-color {EASE}; '
        '&:hover{transform: translateY(-6px); background-color: #FFFFFF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.22), 0px 36px 70px -30px rgba(2,40,66,0.38);} ')


def a(kind):  # helper.html hook
    return {'attrs': [('data-chs', kind)]}


def box(cid, kids='', css='', kind=None, **k):
    return wpa.box(cid, kids, css, **(a(kind) if kind else {}), **k)


def p(cid, text, css, kind=None, **k):
    return wpa.p(cid, text, css, **(a(kind) if kind else {}), **k)


def h(cid, tagname, text, css, **k):
    return wpa.h(cid, tagname, text, css, **k)


def heading(cid, text, size, lh, ls, color=INK, cls='specialties-heading', tagname='h2'):
    return h(cid, tagname, text, t(size, lh, color, 300, ls, 'text-wrap: balance; ') + at(wpa.BPS, f'font-size: {size}; line-height: {lh};'), cls=[cls], attrs=[('data-chs', 'h')])


def eye(cid, text, color=BLUE):
    return p(cid, text, t(12, 1.45, color, 500, '0.12em', 'text-transform: uppercase;'))


def num(cid, text, size, w=200):
    return p(cid, text, t(size, 1.05, BLUE, w, '-0.045em', 'width: max-content; max-width: 100%; '), kind='num')


def col(gap, x=''):
    return f'display: flex; flex-direction: column; align-items: stretch; gap: {gap}px; ' + x


def grid(cols, gap, x=''):
    return f'display: grid; grid-template-columns: {cols}; gap: {gap}px; width: 100%; ' + x


def head(cid, e, title, text):
    return box(cid, box(cid + 'l', eye(cid + 'e', e) + heading(cid + 't', title, 'clamp(32px,3.8vw,48px)', 1.12, '-0.04em'), col(14))
               + p(cid + 'p', text, t(16, 1.7, SLATE, 400, None, 'text-wrap: pretty;')),
               grid('1fr 1fr', 24, 'column-gap: 64px; align-items: end; ') + at(SMALL, 'grid-template-columns: 1fr;'))


def section(cid, kids, css, anchor=None):
    return wpa.section(cid, kids, css + (' scroll-margin-top: 110px;' if anchor else ''), anchor)


PAD = 'padding-top: 60px; padding-bottom: 60px; ' + at(PHONE, 'padding-top: 40px; padding-bottom: 40px;')


def circle_btn(cid, label, url, css, ring):
    return box(cid, p(cid + 't', label, t(15, 1, 'inherit', 500, None, 'white-space: nowrap;')), (
        'display: inline-flex; flex-direction: row; align-items: center; gap: 12px; height: 56px; padding: 0px 7px 0px 26px; box-sizing: border-box; border-radius: 999px; text-decoration: none; '
        f'transition: background-color {EASE}, box-shadow {EASE}, transform {EASE}; {FOCUS} ' + css
        + f'&::after{{content: ""; flex-shrink: 0; box-sizing: border-box; border-radius: 999px; background-position: center center; background-repeat: no-repeat; background-size: 16px 16px; transition: transform {EASE}; {ring}}} '
        + '&:hover::after{transform: translateX(3px);} '), link=url)


# ---------------------------------------------------------------- 1 hero
def hero():
    chip = p('c4', '12 months', 'display: inline-flex; align-items: center; gap: 8px; height: 28px; padding: 0px 12px; box-sizing: border-box; width: max-content; border-radius: 999px; background-color: rgba(255,255,255,0.6); '
             'box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.7), 0px 0px 0px 1px rgba(3,103,161,0.1); &::before{content: ""; width: 6px; height: 6px; border-radius: 50%; background-color: #7EB03E;} ' + t(13, 1.5, BLUE, 500))
    crumbs = box('bc', box('c1l', p('c1', 'Case studies', t(13, 1.5, 'inherit')), f'display: block; width: max-content; color: {MUTE}; text-decoration: none; transition: color {EASE}; {FOCUS} &:hover{{color: {BLUE};}}', link=ARCHIVE)
                 + p('c2', '/', t(13, 1.5, MUTE)) + p('c3', 'Revenue cycle build', t(13, 1.5, INK)) + chip,
                 'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 10px;', tagname='nav')
    h1 = heading('h1', 'How Corona Heights Surgery Center <span>transformed revenue cycle performance</span>', 'clamp(36px,4.4vw,60px)', 1.08, '-0.045em', cls='heading-main', tagname='h1')
    lead = p('lead', 'Starting from the ground up with just 11 claims and $9,000 in first-month collections, Corona Heights Surgery Center achieved a full revenue cycle transformation, reaching nearly $500,000 in monthly collections within one year.',
             t(18, 1.65, SLATE, 400, None, 'max-width: 560px; text-wrap: pretty; ') + at(PHONE, 'font-size: 16px;'))
    ctas = box('ctas', circle_btn('cta', 'Book a demo', '#contact', f'width: max-content; max-width: 100%; color: {BLUE}; border: 2px solid {BLUE}; background-color: rgba(255,255,255,0.35); box-shadow: inset 0px 1px 0px rgba(255,255,255,0.8), 0px 12px 28px -16px rgba(2,40,66,0.3); &:hover{{background-color: #FFFFFF; transform: translateY(-2px);}} ',
                                  f'width: 40px; height: 40px; border: 2px solid {BLUE}; background-image: {icon(ARROW, BLUE)};')
               + box('see', p('see-t', 'See the results ↓', t(15, 1.5, 'inherit', 500, None, 'white-space: nowrap;')), f'display: block; width: max-content; color: {BLUE}; text-decoration: none; transition: color {EASE}, transform {EASE}; {FOCUS} &:hover{{color: #025584; transform: translateY(3px);}}', link='#results'),
               'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 24px;')
    kpi = lambda i, v, l: box(f'hk{i}', num(f'hk{i}n', v, 'clamp(24px,2.8vw,40px)') + p(f'hk{i}l', l, t(13, 1.5, SLATE)), col(6, 'padding: 0px clamp(12px,1.8vw,24px); ' + (f'border-left: {LINE}; ' if i else '')))
    stats = box('hks', ''.join(kpi(i, *x) for i, x in enumerate((('19', 'Days in A/R'), ('99.47%', 'Clean claim ratio'), ('0.80%', 'Denial ratio')))),
                grid('repeat(3,minmax(0,1fr))', 0, 'padding: 24px 0px; box-sizing: border-box; ') + GLASS + LIFT)
    left = box('hl', crumbs + h1 + lead + ctas + stats, col(28, 'width: 50%; ') + at(SMALL, 'width: 100%;'))
    photo = box('ph', wpa.image('ph-i', {'id': M['hero']['id'], 'alt': 'Surgeon in blue scrubs, cap, mask and stethoscope reviewing a tablet in an operating room'},
                                COVER + 'object-position: 68% 40%; transition: transform 0.9s cubic-bezier(0.2,0,0,1);', size='full'),
                'position: relative; width: 100%; aspect-ratio: 5 / 6; max-height: 640px; border-radius: 24px; overflow: hidden; background-color: #A9C3CF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.1), 0px 40px 90px -40px rgba(2,40,66,0.35);', kind='photo')
    card = box('float', eye('fl-e', 'Monthly collections')
               + box('fl-r', p('fl-a', '$9K', t(18, 1.3, MUTE, 300, None, 'text-decoration: line-through; text-decoration-color: rgba(107,122,135,0.5);')) + num('fl-b', '~$500K', 46), 'display: flex; flex-direction: row; align-items: baseline; gap: 10px;')
               + box('fl-bar', '', 'width: 100%; height: 3px; min-height: 3px; border-radius: 999px; background-image: linear-gradient(135deg, #4C8A33 0%, #2F7D6B 55%, #1F6E8C 100%);')
               + p('fl-p', 'Month 1 to month 12', t(13, 1.5, SLATE)),
               col(10, 'position: absolute; left: 0px; bottom: 0px; z-index: 2; width: 82%; max-width: 320px; box-sizing: border-box; padding: 22px 24px; border-radius: 16px; background-color: rgba(255,255,255,0.86); backdrop-filter: blur(20px) saturate(180%); '
                       f'box-shadow: {SH}0px 40px 90px -40px rgba(2,40,66,0.35);'), kind='float')
    right = box('hr', photo + card, 'position: relative; width: 45.5%; box-sizing: border-box; padding: 0px 0px 48px 40px; ' + at(SMALL, 'width: 100%; max-width: 620px;') + at(PHONE, 'padding-left: 16px;'))
    row = box('hrow', left + right, 'display: flex; flex-direction: row; justify-content: space-between; align-items: center; width: 100%; ' + at(SMALL, 'flex-direction: column; align-items: flex-start; gap: 48px;'))
    return section('s-hero', row, 'padding-top: 72px; padding-bottom: 60px; ' + at(PHONE, 'padding-top: 40px; padding-bottom: 40px;'))


def glance():
    d = (('Practice', 'Corona Heights Surgery Center'), ('Type', 'Surgery center'), ('Starting point', '11 claims · $9K'), ('Service', 'End-to-end RCM'), ('Timeline', '12 months'))
    cell = lambda i, k, v: box(f'g{i}', p(f'g{i}k', k, t(11, 1.5, MUTE, 500, '0.12em', 'text-transform: uppercase;')) + p(f'g{i}v', v, t(15, 1.5, INK, 600)),
                               col(4, f'padding: 16px 20px; border-radius: 10px; transition: background-color {EASE}, transform {EASE}; &:hover{{background-color: #FFFFFF; transform: translateY(-3px);}} '), kind='cell')
    return section('s-gl', box('gl', ''.join(cell(i, *x) for i, x in enumerate(d)), grid('repeat(5,minmax(0,1fr))', 0, 'padding: 8px; box-sizing: border-box; ') + GLASS
                               + at(SMALL, 'grid-template-columns: repeat(3,minmax(0,1fr));') + at(PHONE, 'grid-template-columns: 1fr;')), PAD)


# ---------------------------------------------------------------- 2 challenge
def challenge():
    C = (('setup', 'Infrastructure setup', (('Payer enrollment', 'Facility setup, NPI/TIN validation, EDI and ERA configuration'), ('Clearinghouse integration', 'Payer mapping, electronic submission, rejection monitoring'), ('EHR integration', 'Connected data flow for patient, insurance and charge information'))),
         ('rcm', 'Revenue cycle management', (('Claims management', 'Electronic claim submission and tracking'), ('EDI &amp; ERA', 'Faster payment posting and reconciliation'), ('Contract rate management', 'Identifying and recovering underpayments'))),
         ('prevention', 'Prevention &amp; follow-up', (('Denial management', 'Proactive identification, resolution and prevention'), ('A/R follow-up', 'Systematic payer follow-up for pending claims'), ('Contract rate optimization', 'Ensuring reimbursement at contracted rates'))))
    out = ''
    for i, (ic, title, items) in enumerate(C):
        badge = box(f'ch{i}b', wpa.image(f'ch{i}i', {'id': M[ic]['id'], 'alt': ''}, 'display: block; width: 26px; height: 26px; max-width: none; object-fit: contain;'),
                    f'display: flex; flex-direction: row; align-items: center; justify-content: center; flex-shrink: 0; width: 48px; height: 48px; border-radius: 999px; background-color: #EAF5FF; box-shadow: inset 0px 0px 0px 1px rgba(3,103,161,0.1); transition: transform {EASE}, background-color {EASE};', kind='badge')
        rows = ''.join(box(f'ch{i}r{j}', p(f'ch{i}r{j}a', x, t(14, 1.5, BLUE, 600)) + p(f'ch{i}r{j}b', y, t(14, 1.55, SLATE)), col(4, f'padding: 14px 0px; border-top: {LINE};')) for j, (x, y) in enumerate(items))
        out += box(f'ch{i}', box(f'ch{i}h', badge + h(f'ch{i}t', 'h3', title, t(19, 1.3, INK, 600, '-0.015em') + at(wpa.BPS, 'font-size: 19px; line-height: 1.3;')), 'display: flex; flex-direction: row; align-items: center; gap: 14px;')
                   + box(f'ch{i}l', rows, col(0)), col(20, 'padding: 28px; box-sizing: border-box; ') + GLASS + LIFT, kind='card3')
    return section('s-ch', head('chh', 'The challenge', 'Building the revenue cycle <span>from the ground up</span>', 'Corona Heights Surgery Center’s billing operation was built from the ground up, starting with just 11 claims and approximately $9,000 in first-month collections. The organization needed to establish a complete revenue cycle infrastructure from scratch while ensuring rapid growth and operational excellence.')
                   + box('chg', out, CARDS), 'gap: 40px; ' + PAD, anchor='challenge')


CARDS = grid('repeat(3,minmax(0,1fr))', 20) + at(('tablet', 'mobile_extra'), 'grid-template-columns: repeat(2,minmax(0,1fr));') + at(PHONE, 'grid-template-columns: 1fr;')


# ---------------------------------------------------------------- 3 growth
def growth():
    def bar(cid, label, w, fill, val, chip, track, ring, ink):
        return box(cid, p(cid + 'a', label, t(13, 1.4, SLATE)) + box(cid + 'b', box(cid + 'f', '', f'height: 14px; width: {w}; border-radius: 999px; {fill}', kind='fill'), f'height: 14px; width: 100%; border-radius: 999px; overflow: hidden; background-color: {track};')
                   + p(cid + 'v', val, t(15, 1.4, INK, 600, None, 'text-align: right;'))
                   + p(cid + 'c', chip, f'display: inline-flex; align-items: center; justify-self: end; width: max-content; height: 24px; box-sizing: border-box; padding: 0px 10px; border-radius: 999px; background-color: #FFFFFF; box-shadow: inset 0px 0px 0px 1px {ring}; ' + t(12, 1.2, ink, 500)),
                   grid('72px minmax(0,1fr) 64px 76px', 14, 'align-items: center; ') + at(PHONE, 'grid-template-columns: 58px minmax(0,1fr) 46px 72px; gap: 8px;'))
    gc, bc = 'rgba(72,99,35,0.1)', 'rgba(3,103,161,0.1)'
    panel = lambda cid, title, kids, bg, ring: box(cid, h(cid + 't', 'h3', title, t(16, 1.4, INK, 600) + at(wpa.BPS, 'font-size: 16px; line-height: 1.4;')) + kids, col(
        20, f'padding: 28px; box-sizing: border-box; border-radius: 16px; background-color: {bg}; box-shadow: inset 0px 0px 0px 1px {ring}; transition: transform {EASE}, box-shadow {EASE}; '
            f'&:hover{{transform: translateY(-5px); box-shadow: inset 0px 0px 0px 1px {ring}, 0px 28px 50px -28px rgba(2,40,66,0.35);}} ') + at(PHONE, 'padding: 20px;'), kind='panel')
    g = panel('gp1', 'Monthly collections growth', bar('m1', 'Month 1', '4%', 'background-color: #95C59C;', '$9K', 'Start', gc, 'rgba(72,99,35,0.18)', '#486323')
              + bar('m6', 'Month 6', '10%', 'background-color: #7EB03E;', '$50K', '+456%', gc, 'rgba(72,99,35,0.18)', '#486323')
              + bar('m12', 'Month 12', '100%', 'background-image: linear-gradient(90deg, #7EB03E 0%, #486323 100%);', '$500K', '+5,456%', gc, 'rgba(72,99,35,0.18)', '#486323'), '#F1F8EC', 'rgba(72,99,35,0.12)')
    d = panel('gp2', 'Days in A/R reduction', bar('d1', 'Start', '100%', 'background-color: #9CD8F6;', '45+', 'Days', bc, 'rgba(3,103,161,0.14)', SLATE)
              + bar('d2', 'Current', '42%', 'background-color: #0367A1;', '19', '−58%', bc, 'rgba(72,99,35,0.18)', '#486323') + p('gp2p', 'Fewer days in A/R means claims turn into cash faster.', t(13, 1.6, SLATE)), '#EAF5FF', 'rgba(3,103,161,0.1)')
    K = (('$9K', 'First-month collections'), ('$50K', 'Month 6 collections'), ('$500K', 'Current monthly collections · +5,456%'), ('19', 'Days in A/R (DAR)'))
    ks = box('gk', ''.join(box(f'gk{i}', num(f'gk{i}n', v, 36) + p(f'gk{i}l', l, t(13, 1.5, SLATE)), col(6, f'transition: transform {EASE}; &:hover{{transform: translateY(-4px);}}')) for i, (v, l) in enumerate(K)),
             grid('repeat(4,minmax(0,1fr))', 20, f'border-top: {LINE}; padding-top: 28px; ') + at(SMALL, 'grid-template-columns: repeat(2,minmax(0,1fr));'))
    top = box('gt', box('gtl', eye('gte', 'Billing &amp; revenue growth') + heading('gth', 'From $9K to nearly $500K a month', 'clamp(28px,3.2vw,40px)', 1.12, '-0.04em'), col(12, 'width: auto; max-width: 100%;')) + p('gtn', 'MedCare MSO reported KPIs', t(13, 1.5, MUTE)),
              'display: flex; flex-direction: row; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 16px; width: 100%;')
    return section('s-gr', box('gr', top + box('gps', g + d, grid('repeat(2,minmax(0,1fr))', 20) + at(SMALL, 'grid-template-columns: 1fr;')) + ks,
                               col(36, 'padding: clamp(20px,4vw,48px); box-sizing: border-box; border-radius: 24px; background-color: #FFFFFF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.1), 0px 40px 90px -48px rgba(2,40,66,0.3);')), PAD, anchor='growth')


def bottom():
    return section('s-bl', box('bl', eye('ble', 'The bottom line') + p('blp', 'Corona Heights Surgery Center built a complete revenue cycle infrastructure from the ground up, achieving a 99.47% clean claim ratio, a 0.80% denial ratio and just 19 days in A/R, while scaling monthly collections from $9,000 to nearly $500,000 within one year.',
                                                                      t('clamp(20px,2.2vw,26px)', 1.45, INK, 400, '-0.02em', 'text-wrap: pretty;')),
                               grid('1fr 2fr', 20, 'column-gap: 48px; align-items: start; padding: clamp(28px,4vw,48px); box-sizing: border-box; border-radius: 24px; background-color: #EAF5FF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.1);')
                               + at(('mobile_extra', 'mobile'), 'grid-template-columns: 1fr;')), PAD)


# ---------------------------------------------------------------- 4 solution
def solution():
    S = (('01', 'Infrastructure setup', ('Payer enrollment and credentialing', 'Clearinghouse and EHR integration', 'EDI and ERA configuration')),
         ('02', 'Revenue cycle management', ('Claims management and submission', 'Denial prevention and management', 'A/R follow-up and reconciliation')),
         ('03', 'Performance optimization', ('Contract rate management', 'Underpayment recovery', 'Continuous KPI monitoring')))
    tick = f'display: flex; flex-direction: row; align-items: flex-start; gap: 12px; &::before{{content: ""; flex-shrink: 0; width: 18px; height: 18px; margin-top: 2px; background-image: {icon(CHECK, "#7EB03E")}; background-size: 18px 18px; background-repeat: no-repeat;}} '
    out = ''.join(box(f's{i}', box(f's{i}h', p(f's{i}n', n, t(40, 1, '#3A96CC', 200, '-0.04em')) + box(f's{i}d', '', f'width: 10px; height: 10px; min-height: 10px; border-radius: 50%; background-color: {BLUE}; transition: transform {EASE}, box-shadow {EASE};', kind='dot'),
                                   'display: flex; flex-direction: row; align-items: center; justify-content: space-between;')
                      + h(f's{i}t', 'h3', title, t(19, 1.3, INK, 600, '-0.015em') + at(wpa.BPS, 'font-size: 19px; line-height: 1.3;'))
                      + box(f's{i}l', ''.join(p(f's{i}i{j}', x, tick + t(14, 1.55, SLATE)) for j, x in enumerate(items)), col(12)),
                      col(18, 'position: relative; overflow: hidden; padding: 28px; box-sizing: border-box; border-radius: 16px; background-color: #FFFFFF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.1), 0px 24px 60px -36px rgba(2,40,66,0.25); '
                              f'&::before{{content: ""; position: absolute; left: 0px; top: 0px; width: 100%; height: 3px; background-image: linear-gradient(95deg, #2F7D6B 0%, #3E8F6A 40%, #0367A1 100%); transform: scaleX(0); transform-origin: left center; transition: transform 0.45s cubic-bezier(0.2,0,0,1);}} &:hover::before{{transform: scaleX(1);}} ') + LIFT, kind='card3')
                  for i, (n, title, items) in enumerate(S))
    return section('s-so', head('soh', 'The solution', 'A billing operation <span>built to scale</span>', 'MedCare MSO partnered with Corona Heights Surgery Center to build and optimize their revenue cycle from the ground up. Through infrastructure setup, system integration and proactive revenue cycle management, we established a high-performing billing operation that scaled with the practice’s growth.')
                   + box('sog', out, CARDS), 'gap: 40px; ' + PAD, anchor='solution')


# ---------------------------------------------------------------- 5 results
def results():
    K = (('99.47%', 'Clean claim ratio'), ('97.76%', 'First pass ratio'), ('0.80%', 'Denial ratio'), ('95.59%', 'Net collection rate'), ('19', 'Days in A/R'))
    ks = box('rk', ''.join(box(f'rk{i}', num(f'rk{i}n', v, 'clamp(30px,2.9vw,42px)') + p(f'rk{i}l', l, t(13, 1.5, SLATE)), col(8, 'padding: 24px; box-sizing: border-box; ') + GLASS + LIFT + at(PHONE, 'padding: 18px;'), kind='kpi') for i, (v, l) in enumerate(K)),
             grid('repeat(5,minmax(0,1fr))', 16) + at(('tablet', 'mobile_extra'), 'grid-template-columns: repeat(6,minmax(0,1fr));') + at(PHONE, 'grid-template-columns: repeat(2,minmax(0,1fr));'))
    R = (('Clean claim ratio', '99.47%', '95–98%'), ('First pass ratio', '97.76%', '90–95%'), ('Denial ratio', '0.80%', '5–10%'), ('Net collection rate (NCR)', '95.59%', '90–95%'), ('Days in A/R (DAR)', '19 days', '30–40 days'), ('Monthly collections', '$9K → $500K', 'N/A'))
    cols = 'display: grid; grid-template-columns: 38% 27.5% 34.5%; width: 100%; ' + at(PHONE, 'grid-template-columns: 37% 32% 31%;')
    cell = at(PHONE, 'padding: 13px 10px; font-size: 13px;')
    hd = box('tr', ''.join(wpa.p(f'th{i}', x, t(12, 1.5, '#9CD8F6', 500, '0.12em', 'text-transform: uppercase; padding: 16px 24px;') + at(PHONE, 'padding: 12px 10px; font-size: 10.5px; letter-spacing: 0.04em;'), attrs=[('role', 'columnheader')]) for i, x in enumerate(('Metric', 'Corona Heights', 'Industry benchmark*'))), cols + 'background-color: #023B5C;', attrs=[('role', 'row')])
    look = (t(15, 1.5, INK, 500, None, 'padding: 16px 24px;'), t(15, 1.5, '#486323', 600, None, 'padding: 16px 24px;'), t(15, 1.5, SLATE, 400, None, 'padding: 16px 24px;'))
    rows = ''.join(box(f'tr{i}', ''.join(wpa.p(f'td{i}{j}', x, look[j] + cell, attrs=[('role', 'cell')]) for j, x in enumerate(r)),
                       cols + f'border-top: 1px solid rgba(3,103,161,0.08); background-color: {"#F7FAFD" if i % 2 else "#FFFFFF"}; transition: background-color {EASE}, box-shadow {EASE}; &:hover{{background-color: #EAF5FF; box-shadow: inset 4px 0px 0px {BLUE};}}', attrs=[('role', 'row')]) for i, r in enumerate(R))
    table = box('tw', box('ts', box('tb', hd + rows, 'display: block; width: 100%; min-width: 620px; ' + at(PHONE, 'min-width: 0px;'), attrs=[('role', 'table'), ('aria-label', 'Corona Heights results compared with industry benchmarks')]), 'display: block; width: 100%; overflow-x: auto;'),
                'display: block; width: 100%; border-radius: 16px; overflow: hidden; background-color: #FFFFFF; box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.1), 0px 24px 60px -36px rgba(2,40,66,0.25);')
    # the design's note ended "*Industry benchmark ranges: [ADD SOURCE]." -- replace the last sentence once the source is known
    note = p('tn', 'Corona Heights figures are MedCare MSO’s own reported KPIs. *Industry benchmark ranges are shown for comparison.', t(12, 1.6, MUTE))
    return section('s-re', head('reh', 'The results', 'Performance across <span>every revenue cycle indicator</span>', 'The partnership delivered a full financial transformation. Corona Heights Surgery Center reached strong performance across all revenue cycle indicators while scaling collections from $9,000 to nearly $500,000 monthly.')
                   + ks + table + note, 'gap: 32px; ' + PAD, anchor='results')


def quote():
    s = "<svg xmlns='http://www.w3.org/2000/svg' width='48' height='40' viewBox='0 0 48 40' fill='#9CD8F6'><path d='M0 40V22C0 9 7 1.5 20 0l2 6c-7 2-10 6-10 12h9v22H0zm26 0V22C26 9 33 1.5 46 0l2 6c-7 2-10 6-10 12h9v22H26z'/></svg>"
    svg = "url('data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode() + "')"
    who = box('qw', p('qa', 'Practice Administrator', t(15, 1.5, INK, 600)) + p('qb', 'Corona Heights Surgery Center', t(15, 1.5, MUTE)),
              f'display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 6px 14px; &::before{{content: ""; position: relative; width: 40px; height: 2px; background-color: {BLUE};}}')
    return section('s-qu', box('qu', p('qt', 'MedCare MSO built our revenue cycle from the ground up with exceptional professionalism and expertise. Starting with just 11 claims, they established complete infrastructure: payer enrollment, clearinghouse integration, EHR connectivity and robust A/R management. Within one year, our collections grew from $9,000 to nearly $500,000 per month while maintaining a 99.47% clean claim ratio and just 19 days in A/R. Their proactive denial management and contract rate optimization have been instrumental to our success.',
                                       t('clamp(18px,2.2vw,28px)', 1.5, INK, 300, '-0.02em', 'text-wrap: pretty;')) + who,
                               col(28, 'padding: clamp(28px,5vw,64px); box-sizing: border-box; ') + GLASS + 'border-radius: 24px; ' + LIFT.replace('-6px', '-4px')
                               + f'&::before{{content: ""; position: relative; width: 48px; height: 40px; background-image: {svg}; background-repeat: no-repeat;}} '), PAD)


# ---------------------------------------------------------------- 6 contact
def contact():
    W = '#FFFFFF'
    chips = ''.join(p(f'pr{i}', x, f'display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0px 14px; box-sizing: border-box; width: max-content; border-radius: 999px; background-color: rgba(255,255,255,0.08); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.22); transition: background-color {EASE}; '
                      f'&:hover{{background-color: rgba(255,255,255,0.2);}} &::before{{content: ""; flex-shrink: 0; width: 14px; height: 14px; background-image: {icon(CHECK, "#C6E2BE")}; background-size: 14px 14px;}} ' + t(13, 1.2, W, 500))
                    for i, x in enumerate(('99%+ clean claim ratio', 'Under 20 days in A/R', 'Under 1% denial ratio', 'End-to-end RCM', 'Complete transparency')))
    left = box('col', eye('coe', 'Your growth, our promise', W) + heading('cot', 'Ready to transform your revenue cycle?', 'clamp(32px,4vw,52px)', 1.08, '-0.045em', W)
               + p('cop', 'Whether you’re building from the ground up or optimizing an existing operation, our team can help you reach strong performance metrics and revenue growth.', t(16, 1.7, 'rgba(255,255,255,0.92)', 400, None, 'max-width: 520px; text-wrap: pretty;'))
               + box('coc', chips, 'display: flex; flex-direction: row; flex-wrap: wrap; gap: 10px;'), col(20))
    row = lambda cid, k, v, url: box(cid, p(cid + 'a', k, t(15, 1.5, 'rgba(255,255,255,0.75)')) + p(cid + 'b', v, t(15, 1.5, W)),
                                     f'display: flex; flex-direction: row; justify-content: space-between; gap: 12px; width: 100%; box-sizing: border-box; padding: 14px 0px; border-top: 1px solid rgba(255,255,255,0.2); text-decoration: none; transition: padding {EASE}, background-color {EASE}; {FOCUS} &:hover{{padding-left: 10px; padding-right: 10px; background-color: rgba(255,255,255,0.1);}}', link=url)
    right = box('cor', eye('cok', 'Talk to a billing expert', W)
                + circle_btn('cob', 'Book a demo', DEMO_URL, f'width: 100%; justify-content: space-between; color: #023B5C; background-color: {W}; &:hover{{background-color: #EAF5FF; box-shadow: 0px 16px 34px -14px rgba(2,40,66,0.55);}} ', f'width: 42px; height: 42px; background-color: {BLUE}; background-image: {icon(ARROW, W)};')
                + box('cors', row('co1', 'Phone', '800-640-6409', 'tel:8006406409') + row('co2', 'Email', 'info@medcaremso.com', 'mailto:info@medcaremso.com'), col(0)),
                col(18, f'padding: 28px 28px 16px; box-sizing: border-box; border-radius: 16px; background-color: rgba(255,255,255,0.08); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.22); transition: transform {EASE}, background-color {EASE}, box-shadow {EASE}; '
                        '&:hover{transform: translateY(-5px); background-color: rgba(255,255,255,0.13); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.4), 0px 30px 60px -30px rgba(2,40,66,0.6);} ') + at(PHONE, 'padding: 20px 20px 8px;'))
    return section('s-co', box('co', left + right, grid('minmax(0,1fr) minmax(0,1fr)', 48, 'align-items: center; padding: clamp(28px,5vw,64px); box-sizing: border-box; border-radius: 24px; '
                                                        'background-image: radial-gradient(circle 260px at calc(100% - 120px) calc(100% - 60px), rgba(156,216,246,0.28) 0%, rgba(156,216,246,0) 100%), linear-gradient(120deg, #2F7D6B 0%, #2A8571 35%, #1C6F8E 72%, #0367A1 100%); box-shadow: 0px 40px 90px -40px rgba(2,40,66,0.5);')
                               + at(SMALL, 'grid-template-columns: 1fr; gap: 32px;')), 'padding-top: 60px; padding-bottom: 96px;', anchor='contact')


def blobs():
    B = (('240px', '180px', 500, 500, '156,216,246,0.28'), ('calc(55% + 450px)', '250px', 450, 450, '198,226,190,0.34'), ('calc(22% + 380px)', '570px', 380, 310, '247,236,170,0.22'), ('calc(72% + 310px)', 'calc(10% + 310px)', 310, 310, '126,176,62,0.168'),
         ('150px', 'calc(18% + 450px)', 450, 450, '126,176,62,0.168'), ('calc(60% + 500px)', 'calc(26% + 500px)', 500, 500, '156,216,246,0.28'), ('calc(10% + 450px)', 'calc(38% + 400px)', 450, 400, '198,226,190,0.34'), ('calc(68% + 400px)', 'calc(48% + 400px)', 400, 400, '58,150,204,0.152'),
         ('300px', 'calc(58% + 450px)', 500, 450, '156,216,246,0.28'), ('calc(55% + 450px)', 'calc(66% + 450px)', 450, 450, '247,236,170,0.22'), ('calc(5% + 500px)', 'calc(76% + 500px)', 500, 500, '126,176,62,0.168'), ('calc(60% + 450px)', 'calc(86% + 450px)', 450, 450, '156,216,246,0.28'))
    return ', '.join(f'radial-gradient({w}px {hh}px at {x} {y}, rgba({c}) 0%, rgba({",".join(c.split(",")[:3])},0) 100%)' for x, y, w, hh, c in B)


def page():
    return wpa.el('e-flexbox', 'page', hero() + glance() + challenge() + growth() + bottom() + solution() + results() + quote() + contact(), {},
                  f'display: flex; flex-direction: column; align-items: stretch; gap: 0px; width: 100%; padding: 0px; overflow: hidden; background-color: #F6FAF7; background-image: {blobs()};', attrs=[('data-chs', 'page')])


def payload(pid, dry=False):
    whp.b = whp.B()
    xml = page()
    b = whp.b
    return {'post_id': pid, 'xml_structure': xml, 'element_config': b.cfg, 'style': b.style, 'classes': b.classes, 'mode': 'replace_children', 'dry_run': dry}


HELPER = open(os.path.join(HERE, 'helper.html')).read()
