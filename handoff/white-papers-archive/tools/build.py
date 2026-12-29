"""python3 tools/build.py [dry] [card banner archive]   build (and publish) the templates. Display conditions: conditions.py"""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
import mcp, wpa  # noqa: E402
IDS = {'card': 412886, 'banner': 412887, 'archive': 412888}
DRY = 'dry' in sys.argv
SIM = 'simulate' in sys.argv  # shift both grids by one post, as if a newer paper had been published; rebuild without it afterwards


def call(name, args):
    for _ in range(6):
        try:
            if not mcp._sid[0]:
                mcp.init()
            return mcp.call(name, args)
        except (KeyError, IndexError):
            mcp._sid[0] = None; time.sleep(2)
    raise SystemExit('server kept refusing ' + name)


def data(pid):
    return json.loads(mcp.rest('GET', f'wp/v2/elementor_library/{pid}?context=edit&_fields=meta')['meta']['_elementor_data'] or '[]')


def store(pid, d):
    tmp = '/tmp/claude-0/_wpa_body.json'
    json.dump({'meta': {'_elementor_data': json.dumps(d, ensure_ascii=False)}}, open(tmp, 'w'), ensure_ascii=False)
    for _ in range(5):
        subprocess.run(['curl', '-sS', '-m', '60', '-o', '/dev/null', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                        '--data-binary', '@' + tmp, mcp.API + f'wp/v2/elementor_library/{pid}?_fields=id'])
        if data(pid) == d:
            return True
        time.sleep(2)
    return False


def compose(name):
    """The composition tool answers "Could not save document" on theme templates, so compose on a throwaway draft page."""
    pg = mcp.rest('POST', 'wp/v2/pages?_fields=id', {'title': f'TEMP white papers build ({name})', 'status': 'draft',
                                                     'meta': {'_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-page'}})['id']
    try:
        r = call('elementor-build-composition', wpa.payload(name, pg))
        r.pop('resolved_xml', None)
        if r.get('warnings') or not r.get('success'):
            print(json.dumps(r)[:2500])
        return json.loads(mcp.rest('GET', f'wp/v2/pages/{pg}?context=edit&_fields=meta')['meta']['_elementor_data'])
    finally:
        print('temp page removed:', mcp.rest('DELETE', f'wp/v2/pages/{pg}?force=true').get('deleted'))


for name in [n for n in IDS if n in sys.argv] or list(IDS):
    pid = IDS[name]
    if DRY:
        r = call('elementor-build-composition', wpa.payload(name, pid, True)); r.pop('resolved_xml', None); print(name, json.dumps(r)[:2500]); continue
    d = compose(name)
    if name == 'archive':  # the two Loop Grids and the helper go into the empty slots
        slots = []

        def walk(e):
            for x in e:
                if x.get('elType') == 'e-div-block' and not x.get('elements'):
                    slots.append(x)
                walk(x.get('elements', []))
        walk(d)
        assert len(slots) == 2, slots
        slots[0]['elements'] = [wpa.loop_grid('5b1f0a1', IDS['banner'], 1, 1, offset=1 if SIM else 0)]
        slots[1]['elements'] = [wpa.loop_grid('5b1f0a2', IDS['card'], 100, 3, offset=0 if SIM else 1),
                                {'id': '5b1f0a3', 'elType': 'widget', 'widgetType': 'html', 'settings': {'html': wpa.HELPER}, 'elements': []}]
    json.dump(d, open(os.path.join(ROOT, 'build', name + '_data.json'), 'w'), ensure_ascii=False, indent=1)
    print(name, 'stored:', store(pid, d), '| status:', call('elementor-publish-document', {'post_id': pid}).get('status'), '| still intact:', data(pid) == d)
if not DRY:  # Elementor caches each template's rendered elements; storing over REST does not refresh that copy
    print('cache cleared:', call('elementor-clear-cache', {}).get('success'))
