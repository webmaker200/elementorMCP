"""python3 tools/build.py [dry]   create / rebuild and publish the case study (id in ../POST_ID.txt)."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
import mcp, chs  # noqa: E402
TITLE, SLUG = 'How Corona Heights Surgery Center transformed revenue cycle performance', 'corona-heights-surgery-center-revenue-cycle-transformation'
DESC = 'See how Corona Heights Surgery Center grew from 11 claims and $9,000 a month to nearly $500,000 in monthly collections within one year with MedCare MSO.'
IDF = os.path.join(ROOT, 'POST_ID.txt')


def call(name, args):
    for _ in range(8):
        try:
            if not mcp._sid[0]:
                mcp.init()
            return mcp.call(name, args)
        except (KeyError, IndexError):
            mcp._sid[0] = None; time.sleep(2)
    raise SystemExit('server kept refusing ' + name)


def data(pid):
    return json.loads(mcp.rest('GET', f'wp/v2/case-study/{pid}?context=edit&_fields=meta')['meta']['_elementor_data'] or '[]')


if not os.path.exists(IDF):
    r = mcp.rest('POST', 'wp/v2/case-study?_fields=id,status,slug,template', {
        'title': TITLE, 'slug': SLUG, 'status': 'draft', 'template': 'elementor_header_footer', 'featured_media': chs.M['hero']['id'],
        'meta': {'_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-post', '_yoast_wpseo_metadesc': DESC}})
    print(r); open(IDF, 'w').write(str(r['id']))
pid = int(open(IDF).read())
r = call('elementor-build-composition', chs.payload(pid, 'dry' in sys.argv))
r.pop('resolved_xml', None); print(json.dumps(r)[:2500])
if 'dry' in sys.argv:
    sys.exit()
print('publish', call('elementor-publish-document', {'post_id': pid}).get('status'))
d = data(pid)
d[-1]['elements'].append({'id': 'c0a5e1d', 'elType': 'widget', 'widgetType': 'html', 'settings': {'html': chs.HELPER}, 'elements': []})
json.dump(d, open(os.path.join(ROOT, 'build', 'data.json'), 'w'), ensure_ascii=False, indent=1)
tmp = '/tmp/claude-0/_chs_body.json'
json.dump({'meta': {'_elementor_data': json.dumps(d, ensure_ascii=False)}}, open(tmp, 'w'), ensure_ascii=False)
for _ in range(5):
    subprocess.run(['curl', '-sS', '-m', '60', '-o', '/dev/null', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                    '--data-binary', '@' + tmp, mcp.API + f'wp/v2/case-study/{pid}?_fields=id'])
    if data(pid) == d:
        break
    time.sleep(2)
os.remove(tmp)
print('stored ok:', data(pid) == d, '| cache cleared:', call('elementor-clear-cache', {}).get('success'))
print(mcp.rest('GET', f'wp/v2/case-study/{pid}?_fields=id,status,link,template,featured_media'))
