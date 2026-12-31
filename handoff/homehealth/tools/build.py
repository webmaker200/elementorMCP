"""python3 build.py <tree.json> [print|dry|test|live] [publish] [narrow]
  print  only build/payload.json    dry  validate    test  page id in ../TEST_ID.txt    live  specialties post 375421 (draft copy unless `publish`)
The converter is ophthalmology/tools/convert.py; this file holds what differs for home health."""
import json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(ROOT, '..', 'ophthalmology', 'tools')); sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
import mcp, convert as C  # noqa: E402
POST, MODE = 375421, sys.argv[2] if len(sys.argv) > 2 else 'dry'
C.M = json.load(open(os.path.join(ROOT, 'media.json')))
C.SECTIONS = ['Hero', 'Overview', 'Challenges', 'Services', 'Skills', 'Process', 'PDGM', 'Codes', 'Payers', 'Denials', 'Audits', 'Benefits', 'Why MedCare', 'Case study', 'AI', 'FAQ', 'Audit']
GLASS = '0px 0px 0px 1px rgba(3,103,161,0.1), inset 0px 1px 0px rgba(255,255,255,0.9), 0px 12px 32px rgba(2,40,66,0.06)'
E, T, base_hover = C.EASE, C.T, C.hover


def hover(n, par):
    """hover effects for the blocks this design adds; everything shared with the other two pages keeps its own"""
    c, pc, t = n['cls'].split(), (par or {}).get('cls', '').split(), n['tag']
    lift = f'transition: transform {E}, box-shadow {E}; &:hover{{transform: translateY(-5px); box-shadow: 0px 34px 60px -28px rgba(3,59,92,0.5);}} '
    zoom = f'&::before{{transition: transform {E};}} &:hover::before{{transform: translateY(-4px) scale(1.1);}} '
    if 'wh' in pc or 'sm' in pc or 'lv' in pc:   # cells with an icon
        return f'transition: background-color {E}; &:hover{{background-color: ' + ('#EAF5FD' if 'sm' in pc else '#F1F8FD') + ';} ' + zoom
    if 'sv' in pc:   # service cell: the photo lifts
        return (f'transition: background-color {E}; &:hover{{background-color: #F8FCFE;}} & > img{{transition: transform {E}, box-shadow {E};}} '
                '&:hover > img{transform: translateY(-4px); box-shadow: 0px 26px 44px -26px rgba(3,59,92,0.55);} ')
    if set(c) & {'wh', 'sv', 'sm', 'lv', 'lvs', 'cs', 'mt', 'wn'} or 'card' in c and any(set(k.get('cls', '').split()) & {'sv', 'lv'} for k in n.get('kids', [])):
        return ''
    if 'lvs' in pc:
        return f'& > h3{{transition: transform {E};}} &:hover > h3{{transform: translateX(4px);}} '
    if 'gl' in c:
        return T + '&:hover{transform: translateY(-5px); background-color: #FFFFFF; box-shadow: inset 0px 0px 0px 1.5px #FFFFFF, 0px 0px 0px 1px rgba(3,103,161,0.12), 0px 30px 54px -22px rgba(2,40,66,0.34);} '
    if 'tl60' in pc or 'gs' in pc:   # step pill / number turns blue
        return f'& > :first-child{{transition: background-color {E}, color {E};}} &:hover > :first-child{{background-color: #0367A1; color: #FFFFFF;}} '
    if 'cset' in [x for k in C.GP[-3:-1] for x in k.get('cls', '').split()] and t == 'div' and pc == ['g'] or 'gn' in pc:
        return f'& > h3{{transition: color {E};}} &:hover > h3{{color: #0367A1;}} ' + zoom
    if 'cc' in c and 'card' not in c:
        return T + '&:hover{transform: translateY(-4px); box-shadow: 0px 34px 60px -26px rgba(2,40,66,0.55);} '
    if t == 'img' and set(c) & {'p2', 'p3', 'p4', 'p6', 'p7'}:
        return lift
    if t == 'p' and any('go' in k.get('cls', '').split() for k in n.get('kids', [])):
        return f'& a::after{{content: " \\2192"; display: inline-block; white-space: pre; transition: transform {E};}} & a:hover::after{{transform: translateX(4px);}} '
    return base_hover(n, par)


C.hover = hover


def call(name, args):
    for _ in range(6):
        try:
            if not mcp._sid[0]:
                mcp.init()
            return mcp.call(name, args)
        except (KeyError, IndexError):
            mcp._sid[0] = None; time.sleep(2)
    raise SystemExit('server kept refusing ' + name)


def srcs(n):
    if n.get('tag') == 'img':
        yield n['attrs']['src']
    for k in n.get('kids', []):
        yield from srcs(k)


tree = json.loads(open(sys.argv[1]).read().replace('var(--glass-shadow)', GLASS).replace('var(--text-strong)', '#14212B'))   # demo links keep the design's utm_source tag
tree['foot'] = 907


def tidy(n):
    """two things the shared converter does not know: a chip nested in a cell, and the site's own `p{margin-block-end:0 !important}`"""
    if 'text' in n or 'svg' in n or n['tag'] == 'form' or 'fqs' in n['cls'].split():
        return
    ks = n.get('kids', [])
    if len(ks) == 1 and n['tag'] == 'span' and ks[0].get('tag') == 'span' and 'html' in ks[0]:   # <span class=m><span>code</span></span>
        n['html'], n['inl'] = f'<span>{ks[0]["html"]}</span>', [ks[0]] + ks[0]['inl']; del n['kids']
    ks = n.get('kids', [])
    for a, k in enumerate(ks):
        tidy(k)
        if 'st' not in k or 'svg' in k or k['tag'] in ('h1', 'h2', 'h3', 'img') or 'btn' in k['cls'].split() or not ('html' in k or C.merged(k)):
            continue
        S = k['st']['self']; line = any(x.get('border-bottom-width', '0px') != '0px' or x.get('background-color', 'rgba(0, 0, 0, 0)') not in ('rgba(0, 0, 0, 0)', 'initial') for x in S)
        nx = next((x for x in ks[a + 1:] if 'st' in x), None); m = pad = '0px'; was = None
        for x in S:   # the bottom margin becomes padding, or the next element's top margin when a line or a fill ends the box
            m, pad = x.pop('margin-bottom', m), x.get('padding-bottom', pad)
            if line and nx:
                v = nx['st']['self'][S.index(x)] if m != '0px' else {}
                if m != '0px' and m != was:
                    v['margin-top'] = m
            else:
                t = f'{float(m[:-2]) + float(pad[:-2]):g}px'
                if t != (was or '0px'):
                    x['padding-bottom'] = t
                    if x is S[0]:
                        for side in ('top', 'right', 'left'):
                            x.setdefault('padding-' + side, '0px')
                was = t; continue
            was = m


tidy(tree['main'])
ALT = iter(['Maximus PMS logo', 'HealUs EHR logo', 'Salus AI Scribe logo', 'Sophus AI Coder logo'])


def alts(n):   # the design leaves the four product logos without alt text
    if n.get('tag') == 'img' and not n['attrs'].get('alt'):
        n['attrs']['alt'] = next(ALT)
    for k in n.get('kids', []):
        alts(k)


alts(tree['main'])
NAME = lambda s: s.replace('request_ophthalmology_', 'request_home_health_').replace('Ophthalmology', 'Home Health').replace('ophthalmology', 'home health').replace('medical practice', 'agency or practice')  # noqa: E731
IMGS = ['cd596658', '30c73503', '4f0e7f8a', 'f7d8a9d6', '1ecaf520', 'f8823dcd', '0eb20c9e', 'c3416ed9', '7df8d300', '04f653a9', 'd3beaa98', 'c0a19f21', '2c505001', 'c4fb2d4c', '84fe27a5']   # in page order
assert len(IMGS) == len(list(srcs(tree['main'])))
xml = C.build(tree, dict(zip(srcs(tree['main']), IMGS)))
O = C.O; css = NAME(C.page_css())
import faq; xml = faq.apply(ROOT, xml, O.cfg, O.style)   # only the questions the live site has
xml = xml.replace('"Ophthalmology page"', '"Home health page"'); O.style['Home health page'] = O.style.pop('Ophthalmology page'); O.cfg['Home health page'] = O.cfg.pop('Ophthalmology page')
O.cfg['Audit form'] = json.loads(NAME(json.dumps(O.cfg['Audit form'])))
# stacked (tablet / phone): these photos go above their text, and never meet the photo of the next section
for k in ('Payers - Image', 'Audits - Image', 'Benefits - Image'):
    O.style[k] = O.style[k].replace('@media(--tablet){', '@media(--tablet){order: -1; ', 1)
O.style['Payers - Block 10'] += ' @media(--tablet){gap: 32px;}'   # the two payer lists become one, so the second one starts with a line too
O.style['Payers - Block 6'] += ' @media(--tablet){padding-top: 28px; border-top: 1px solid rgba(3,103,161,0.2);}'
# fifth product card: its icon is a widget background, so it needs a fixed box (left like the four logos, centred with the card on phones)
k = 'AI - Card link 5'; O.style[k] += ' &::before{width: 34px; align-self: flex-start; background-position: left center;} @media(--mobile){&::before{align-self: center; background-position: center center;}}'
# audits: the photo keeps the design's height on wide screens, so the card beside it has no empty half; skills: the heading keeps its two lines in the narrower panel
assert O.style['Audits - Image'].count('height: 100%;') == 1 and 'gap: 20px 72px;' in O.style['Skills - Block']
O.style['Audits - Image'] = O.style['Audits - Image'].replace('height: 100%;', 'height: 286px;')
if 'narrow' not in sys.argv:
    O.style['Skills - Block'] = O.style['Skills - Block'].replace('gap: 20px 72px;', 'gap: 20px 32px;')
# Full width like the site template: wrappers take the parent-container class (10% sides, 5% up to 1440px); so do the five tinted panels (as 80% / 90% wide boxes).
CLASSES = {}
for k, v in ([] if 'narrow' in sys.argv else O.style.items()):   # narrow: the design's own width, for compare.js
    if 'width: min(1240px, 100% - 48px);' in v:
        v = v.replace('width: min(1240px, 100% - 48px); margin-left: auto; margin-right: auto;', 'width: 100%;')
        assert ' padding: 0px;' in v and 'min(1240px' not in v, k
        O.style[k] = v.replace(' padding: 0px;', ' padding-top: 0px; padding-bottom: 0px;'); CLASSES[k] = ['parent-container']
        if ' gap: ' in v.split('@media(')[0]:   # the class sets a 20px gap up to 880px, which left photo and text almost touching on tablets
            O.style[k] = O.style[k].replace('@media(--tablet){', '@media(--tablet){gap: 40px; ', 1)
    elif 'width: min(1344px, 100% - 48px);' in v:
        O.style[k] = v.replace('width: min(1344px, 100% - 48px);', 'width: 80%;').replace('width: calc(100% - 36px);', '')
        assert '@media(--laptop)' not in v, k
        h, t, r = O.style[k].partition('@media('); O.style[k] = h + '@media(--laptop){width: 90%;} ' + t + r
css = css.replace(' width: calc(100% - 24px) !important;', '').replace('width: calc(100% - 24px) !important; ', '')   # phone width of the panels
keys = {a['value'] for k in CLASSES for a in O.cfg.get(k, {}).get('attributes', []) if a['key'] == 'data-oph'}
for key in keys:   # the design's phone width for these wrappers would fight the template's padding
    css = css.replace(f'[data-oph~={key}]{{width: calc(100% - 36px) !important;}}\n', '')
print('full width wrappers', len(CLASSES), 'phone rules dropped', keys)
PHONE = {}
if 'narrow' not in sys.argv:
    sys.path.insert(0, HERE); import phone_spacing as PS
    PHONE = PS.phone.apply(O.style, CLASSES, PS.SPACING, O.cfg, PS.TEXT, PS.CENTER, PS.TITLES); css = PS.phone.css(css, PS.CSS)
css += '@media (min-width:768px) and (max-width:880px){.elementor [data-oph=page] .parent-container{gap:40px}}\n'   # stronger than the class's own 20px
print('widgets', len(O.used), 'payload', len(xml) + len(json.dumps(O.style)) + len(json.dumps(O.cfg)), 'page css', len(css))
os.makedirs(os.path.join(ROOT, 'build'), exist_ok=True)
json.dump({'xml': xml, 'cfg': O.cfg, 'style': O.style, 'css': css, 'classes': CLASSES, 'phone': PHONE}, open(os.path.join(ROOT, 'build', 'payload.json'), 'w'), ensure_ascii=False, indent=1)
if MODE == 'print':
    sys.exit()
pid = POST if MODE in ('live', 'dry') else int(open(os.path.join(ROOT, 'TEST_ID.txt')).read())
r = call('elementor-build-composition', {'post_id': pid, 'xml_structure': xml, 'element_config': O.cfg, 'style': O.style, 'classes': CLASSES, 'mode': 'replace_children', 'dry_run': MODE == 'dry'})
if not isinstance(r, dict) or MODE == 'dry':
    print(json.dumps(r)[:1500] if not isinstance(r, dict) else {k: str(v)[:900] for k, v in r.items() if k != 'resolved_xml'}); sys.exit()
json.dump({'resolved': r.pop('resolved_xml', ''), 'boxes': O.map}, open(os.path.join(ROOT, 'build', f'map_{MODE}.json'), 'w'), ensure_ascii=False)
print({k: str(v)[:400] for k, v in r.items()})
s = call('elementor-update-page-settings', {'post_id': pid, 'settings': {'custom_css': css}}); print('page css', s.get('success'), s.get('undo_revision_id'))
if 'publish' in sys.argv:
    print('publish', call('elementor-publish-document', {'post_id': pid}).get('status'))
    print('cache', call('elementor-clear-cache', {}).get('success'))
