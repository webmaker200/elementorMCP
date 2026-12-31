"""python3 build.py <tree.json> [dry|test|live]
  dry   validate only          test  draft page (id in ../TEST_ID.txt)          live  the specialties post 375429 (staged, then published)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
import mcp, convert  # noqa: E402
POST, MODE = 375429, sys.argv[2] if len(sys.argv) > 2 else 'dry'
ORDER = ['0e999c8a', 'adce0711', 'a11ccf73', 'a1c09d32', 'eaf232cc', '2f6765b8', 'dfa33b44', '9ededf27', 'b6aa0c70', '8de9b7c8', 'd34b0b4a', '3cea701a', '6a8b6326']
GLASS = '0px 0px 0px 1px rgba(3,103,161,0.1), inset 0px 1px 0px rgba(255,255,255,0.9), 0px 12px 32px rgba(2,40,66,0.06)'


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
xml = convert.build(tree, dict(zip(srcs(tree['main']), ORDER)))
O = convert.O; css = convert.page_css()
import faq; xml = faq.apply(ROOT, xml, O.cfg, O.style)   # only the questions the live site has
# phones: the long submit label needs more of the button's width
k = next(x for x in O.style if x.startswith('Audit - Button Request My Free')); O.style[k] += ' @media(--mobile){padding: 8px 56px 8px 14px; font-size: 14px; white-space: normal;}'
# stacked (tablet / phone): this photo goes below its text, or it meets the photo that ends the section before it
O.style['Busy staff - Image'] = O.style['Busy staff - Image'].replace('@media(--tablet){', '@media(--tablet){order: 1; margin-top: 12px; ', 1).replace('@media(--mobile){', '@media(--mobile){margin-top: 0px; ', 1)
# stacked: the services photo goes above its text (the user's request)
O.style['Services - Image'] = O.style['Services - Image'].replace('@media(--tablet){', '@media(--tablet){order: -1; margin-bottom: 12px; ', 1).replace('@media(--mobile){', '@media(--mobile){margin-bottom: 0px; ', 1)
# Full width like the site template: wrappers take the template's parent-container class (10% sides, 5% up to 1440px);
# the five panels keep to the same width (80% / 90% wide boxes).
CLASSES = {}
for k, v in O.style.items():
    if 'width: min(1240px, 100% - 48px);' in v:
        v = v.replace('width: min(1240px, 100% - 48px); margin-left: auto; margin-right: auto;', 'width: 100%;')
        assert ' padding: 0px;' in v and 'min(1240px' not in v, k
        O.style[k] = v.replace(' padding: 0px;', ' padding-top: 0px; padding-bottom: 0px;'); CLASSES[k] = ['parent-container']
    elif 'width: min(1344px, 100% - 48px);' in v:
        assert '@media(--laptop)' not in v, k
        v = v.replace('width: min(1344px, 100% - 48px);', 'width: 80%;').replace('width: calc(100% - 36px);', '')
        h, t, r = v.partition('@media('); O.style[k] = h + '@media(--laptop){width: 90%;} ' + t + r
css = css.replace(' width: calc(100% - 24px) !important;', '').replace('width: calc(100% - 24px) !important; ', '')   # phone width of the panels
keys = {a['value'] for k in CLASSES for a in O.cfg.get(k, {}).get('attributes', []) if a['key'] == 'data-oph'}
for key in keys:   # the design's phone width for these wrappers would fight the template's padding
    css = css.replace(f'[data-oph~={key}]{{width: calc(100% - 36px) !important;}}\n', '')
print('full width wrappers', len(CLASSES), 'phone rules dropped', keys)
import phone_spacing as PS; PHONE = PS.phone.apply(O.style, CLASSES, PS.SPACING, O.cfg, PS.TEXT, PS.CENTER, {}); css = PS.phone.css(css, PS.CSS)
print('widgets', len(O.used), 'payload', len(xml) + len(json.dumps(O.style)) + len(json.dumps(O.cfg)), 'page css', len(css))
json.dump({'xml': xml, 'cfg': O.cfg, 'style': O.style, 'css': css, 'classes': CLASSES, 'phone': PHONE}, open(os.path.join(ROOT, 'build', 'payload.json'), 'w'), ensure_ascii=False, indent=1)
if MODE == 'print':
    sys.exit()
pid = POST
if MODE != 'live':
    pid = int(open(os.path.join(ROOT, 'TEST_ID.txt')).read())
r = call('elementor-build-composition', {'post_id': pid, 'xml_structure': xml, 'element_config': O.cfg, 'style': O.style, 'classes': CLASSES, 'mode': 'replace_children', 'dry_run': MODE == 'dry'})
if not isinstance(r, dict) or MODE == 'dry':
    print(json.dumps(r)[:1500] if not isinstance(r, dict) else {k: str(v)[:300] for k, v in r.items() if k != 'resolved_xml'}); sys.exit()
json.dump({'resolved': r.pop('resolved_xml', ''), 'boxes': O.map}, open(os.path.join(ROOT, 'build', f'map_{MODE}.json'), 'w'), ensure_ascii=False)
print({k: str(v)[:260] for k, v in r.items()})
s = call('elementor-update-page-settings', {'post_id': pid, 'settings': {'custom_css': css}}); print('page css', s.get('success'), s.get('undo_revision_id'))
if 'publish' in sys.argv:
    print('publish', call('elementor-publish-document', {'post_id': pid}).get('status'))
    print('cache', call('elementor-clear-cache', {}).get('success'))
