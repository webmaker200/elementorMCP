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


tree = json.loads(open(sys.argv[1]).read().replace('var(--glass-shadow)', GLASS).replace('var(--text-strong)', '#14212B')); tree['foot'] = 907
xml = convert.build(tree, dict(zip(srcs(tree['main']), ORDER)))
O = convert.O; css = convert.page_css()
print('widgets', len(O.used), 'payload', len(xml) + len(json.dumps(O.style)) + len(json.dumps(O.cfg)), 'page css', len(css))
json.dump({'xml': xml, 'cfg': O.cfg, 'style': O.style, 'css': css}, open(os.path.join(ROOT, 'build', 'payload.json'), 'w'), ensure_ascii=False, indent=1)
if MODE == 'print':
    sys.exit()
pid = POST
if MODE != 'live':
    pid = int(open(os.path.join(ROOT, 'TEST_ID.txt')).read())
r = call('elementor-build-composition', {'post_id': pid, 'xml_structure': xml, 'element_config': O.cfg, 'style': O.style, 'mode': 'replace_children', 'dry_run': MODE == 'dry'})
if not isinstance(r, dict) or MODE == 'dry':
    print(json.dumps(r)[:1500] if not isinstance(r, dict) else {k: str(v)[:300] for k, v in r.items() if k != 'resolved_xml'}); sys.exit()
json.dump({'resolved': r.pop('resolved_xml', ''), 'boxes': O.map}, open(os.path.join(ROOT, 'build', f'map_{MODE}.json'), 'w'), ensure_ascii=False)
print({k: str(v)[:260] for k, v in r.items()})
s = call('elementor-update-page-settings', {'post_id': pid, 'settings': {'custom_css': css}}); print('page css', s.get('success'), s.get('undo_revision_id'))
if 'publish' in sys.argv:
    print('publish', call('elementor-publish-document', {'post_id': pid}).get('status'))
    print('cache', call('elementor-clear-cache', {}).get('success'))
