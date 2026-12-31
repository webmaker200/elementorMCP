"""python3 build.py <tree.json> [print|dry|test|live] [publish] [narrow]
  print  only build/payload.json    dry  validate    test  page id in ../TEST_ID.txt    live  specialties post 375445 (draft copy unless `publish`)
The converter is ophthalmology/tools/convert.py; this file holds what differs for neurosurgery."""
import json, os, re, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path[:0] = [HERE, os.path.join(ROOT, '..', 'ophthalmology', 'tools')]; sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
import mcp, convert as C  # noqa: E402
POST, MODE = 375445, sys.argv[2] if len(sys.argv) > 2 else 'dry'
C.M = json.load(open(os.path.join(ROOT, 'media.json')))
C.SECTIONS = ['Hero', 'Results', 'Why different', 'Services', 'Gains', 'Process', 'Codes', 'Changes', 'Modifiers', 'Global period', 'Prior auth', 'Neurology', 'Neurology services',
              'Denials', 'Practices', 'Why MedCare', 'AI', 'Clients', 'FAQ', 'Audit']
GLASS = '0px 0px 0px 1px rgba(3,103,161,0.1), inset 0px 1px 0px rgba(255,255,255,0.9), 0px 12px 32px rgba(2,40,66,0.06)'
E, T, base_hover = C.EASE, C.T, C.hover


def hover(n, par):
    """hover effects for the blocks this design adds; everything shared with ophthalmology keeps its own"""
    c, pc, t = n['cls'].split(), (par or {}).get('cls', '').split(), n['tag']
    gc = C.GP[-3].get('cls', '').split() if len(C.GP) > 2 else []
    if 'en2' in pc:
        return f'transition: background-color {E}; &:hover{{background-color: #F1F8FD;}} &::before{{transition: transform {E};}} &:hover::before{{transform: scale(1.12);}} &::after{{transition: transform {E};}} &:hover::after{{transform: translateX(6px);}} '
    if 'cr' in c:   # the fill reaches 16px past the text on both sides
        return f'transition: background-color {E}, box-shadow {E}; &:hover{{background-color: #F3F9FD; box-shadow: -16px 0px 0px 0px #F3F9FD, 16px 0px 0px 0px #F3F9FD;}} '
    if 'rz' in pc or 'gm5' in pc:
        return f'transition: background-color {E}; &:hover{{background-color: #F3F9FD;}} '
    if 'fm' in c or 'dn2' in c:
        return T + '&:hover{transform: translateY(-5px); background-color: #FFFFFF; box-shadow: inset 0px 0px 0px 1.5px #FFFFFF, 0px 0px 0px 1px rgba(3,103,161,0.12), 0px 30px 54px -22px rgba(2,40,66,0.34);} '
    if 'sv9' in pc or 'nc8' in pc:
        return f'transition: background-color {E}; &:hover{{background-color: #F1F8FD;}} &::before{{transition: transform {E};}} &:hover::before{{transform: translateY(-4px) scale(1.08);}} '
    if 'gn' in pc:
        return f'& > h3{{transition: color {E};}} &:hover > h3{{color: #0367A1;}} &::before{{transition: transform {E};}} &:hover::before{{transform: translateY(-4px) scale(1.12);}} '
    if 'gs' in pc:
        return f'& > :first-child{{transition: background-color {E}, color {E};}} &:hover > :first-child{{background-color: #0367A1; color: #FFFFFF;}} '
    if 'pr' in c:
        return f'& h3{{transition: color {E};}} &:hover h3{{color: #0367A1;}} '
    if 'm22' in pc or set(c) & {'cp', 'rz', 'en2', 'sv9', 'nc8', 'gm5', 'band'}:
        return ''
    if 'card' in c and any('m22' in k.get('cls', '').split() for k in n.get('kids', [])):
        return ''
    if set(c) & {'p2', 'p3', 'p4', 'p6'}:
        return f'transition: transform {E}, box-shadow {E}; &:hover{{transform: translateY(-5px); box-shadow: 0px 34px 60px -28px rgba(3,59,92,0.5);}} '
    if 'p5' in c and t == 'div':
        return 'overflow: hidden; & > img{transition: transform 0.7s cubic-bezier(0.2,0,0,1);} &:hover > img{transform: scale(1.04);} '
    if 'dx' in c or 'ul4' in pc or t == 'li' and 'st6' not in pc:
        return C.LINKROW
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
NAME = lambda s: s.replace('Ophthalmology', 'Neurosurgery').replace('ophthalmology', 'neurosurgery')  # noqa: E731
xml = C.build(tree, dict(zip(srcs(tree['main']), ['00', '01', '02', '03', '04', '05', '06', '07', '08', '09', '10'])))
O = C.O; css = NAME(C.page_css())
xml = xml.replace('"Ophthalmology page"', '"Neurosurgery page"'); O.style['Neurosurgery page'] = O.style.pop('Ophthalmology page'); O.cfg['Neurosurgery page'] = O.cfg.pop('Ophthalmology page')
O.cfg['Audit form'] = json.loads(NAME(json.dumps(O.cfg['Audit form'])))
O.cfg['Neurology services - What We Bill for Neurologists']['title'] = 'Neurology Billing and Coding Services We Provide'   # the user's wording
import faq; xml = faq.apply(ROOT, xml, O.cfg, O.style)   # the live site's own FAQs instead of the design file's
# Practices, Changes: the text stays under the header and travels down beside the taller photo / card
for k in ('Practices - Block', 'Changes - Block'):
    O.style[k] = O.style[k].replace('position: static;', 'position: sticky; top: 110px; align-self: start;') + ' @media(--tablet){position: static; top: auto; align-self: stretch;}'
# stacked (tablet / phone): these photos go above their text; the practices one met the photo that opens the next section
for k in ('Practices - Image', 'Why different - Image'):
    O.style[k] = O.style[k].replace('@media(--tablet){', '@media(--tablet){order: -1; margin-bottom: 12px; ', 1).replace('@media(--mobile){', '@media(--mobile){margin-bottom: 0px; ', 1)
# Full width like the site template: wrappers take the parent-container class (10% sides, 5% up to 1440px); so do the five tinted panels (as 80% / 90% wide boxes).
CLASSES = {}
for k, v in ([] if 'narrow' in sys.argv else O.style.items()):   # narrow: the design's own width, for compare.js
    if 'width: min(1240px, 100% - 48px);' in v:
        v = v.replace('width: min(1240px, 100% - 48px); margin-left: auto; margin-right: auto;', 'width: 100%;')
        assert ' padding: 0px;' in v and 'min(1240px' not in v, k
        O.style[k] = v.replace(' padding: 0px;', ' padding-top: 0px; padding-bottom: 0px;'); CLASSES[k] = ['parent-container']
    elif 'width: min(1344px, 100% - 48px);' in v:
        O.style[k] = v.replace('width: min(1344px, 100% - 48px);', 'width: 80%;').replace('width: calc(100% - 36px);', '')
        assert '@media(--laptop)' not in v, k
        h, t, r = O.style[k].partition('@media('); O.style[k] = h + '@media(--laptop){width: 90%;} ' + t + r
css = css.replace(' width: calc(100% - 24px) !important;', '').replace('width: calc(100% - 24px) !important; ', '')   # phone width of the panels
keys = {a['value'] for k in CLASSES for a in O.cfg.get(k, {}).get('attributes', []) if a['key'] == 'data-oph'}
for key in keys:   # the design's phone width for these wrappers would fight the template's padding
    css = css.replace(f'[data-oph~={key}]{{width: calc(100% - 36px) !important;}}\n', '')
print('full width wrappers', len(CLASSES), 'phone rules dropped', keys)
import phone; PHONE = phone.apply(O.style, CLASSES, cfg=O.cfg); css = phone.css(css)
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
