"""Create / rebuild the white paper. usage: python3 build.py [dry] [--publish]
First run creates the draft (id in ../POST_ID.txt). Steps: composition -> add the helper widget -> save -> publish."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools')); sys.path.insert(0, HERE)
import mcp, whp  # noqa: E402
TITLE, SLUG = 'Where Automation Stops and Accountability Starts', 'where-automation-stops-and-accountability-starts'
DESC = 'A practical framework for decision authority, exception review, and responsible automation in U.S. revenue cycle operations.'
IDF = os.path.join(ROOT, 'POST_ID.txt')


def call(name, args):
    """mcp.call with retries: the server refuses some requests (403) for a few seconds at a time."""
    for i in range(10):
        try:
            if not mcp._sid[0]:
                mcp.init()
            return mcp.call(name, args)
        except (KeyError, IndexError):
            mcp._sid[0] = None; time.sleep(3)
    raise SystemExit('server kept refusing ' + name)


def data(pid):
    return json.loads(mcp.rest('GET', f'wp/v2/whitepaper/{pid}?context=edit&_fields=meta')['meta']['_elementor_data'] or '[]')


if not os.path.exists(IDF):
    r = mcp.rest('POST', 'wp/v2/whitepaper?_fields=id,status,link,template', {
        'title': TITLE, 'slug': SLUG, 'status': 'draft', 'excerpt': DESC, 'template': 'elementor_header_footer',
        'featured_media': whp.M[whp.W + 'thumbnail-december-2026']['id'],
        'meta': {'_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-post',
                 '_yoast_wpseo_title': TITLE + ' | MedCare MSO', '_yoast_wpseo_metadesc': DESC}})
    print(r); open(IDF, 'w').write(str(r['id']))
pid = int(open(IDF).read())
if 'dry' not in sys.argv and data(pid):
    os.makedirs(os.path.join(ROOT, 'backup'), exist_ok=True)
    json.dump(data(pid), open(os.path.join(ROOT, 'backup', f'{pid}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'), ensure_ascii=False)
r = call('elementor-build-composition', whp.payload(pid, 'dry' in sys.argv))
if isinstance(r, dict):
    r.pop('resolved_xml', None)
print(json.dumps(r)[:3500])
if 'dry' in sys.argv:
    sys.exit()
if '--publish' in sys.argv:  # a published post takes the build as an autosave
    print(call('elementor-publish-document', {'post_id': pid}))
d = data(pid)
d[-1]['elements'].append({'id': 'a7c0de52', 'elType': 'widget', 'widgetType': 'html',
                          'settings': {'html': whp.HELPER, '_css_classes': 'whp-page-js'}, 'elements': []})
json.dump(d, open(os.path.join(ROOT, 'build', 'wp_data.json'), 'w'), ensure_ascii=False, indent=1)
tmp = '/tmp/claude-0/_wp_body.json'  # too big for a command-line argument
json.dump({'meta': {'_elementor_data': json.dumps(d, ensure_ascii=False)}}, open(tmp, 'w'), ensure_ascii=False)
for _ in range(5):
    subprocess.run(['curl', '-sS', '-m', '90', '-o', '/dev/null', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                    '--data-binary', '@' + tmp, mcp.API + f'wp/v2/whitepaper/{pid}?_fields=id'])
    if data(pid) == d:
        break
    time.sleep(3)
os.remove(tmp)
assert data(pid) == d, 'stored data differs from the build'


def find(els, title):
    for e in els:
        if e.get('widgetType') == 'e-heading' and e['settings']['title']['value'] == title:
            return e['id']
        x = find(e.get('elements', []), title)
        if x:
            return x


# re-save one heading with its own text through Elementor: regenerates the CSS with the helper widget in place
print(call('elementor-manage-elements', {'post_id': pid, 'operations': [
    {'action': 'update', 'element_id': find(d, 'Key Takeaways'), 'settings': {'title': 'Key Takeaways'}}]}).get('success'))
if '--publish' in sys.argv:
    print(call('elementor-publish-document', {'post_id': pid}))
print('stored ok:', data(pid) == d)
