"""Create / update the "Mental Health New" page (wp/v2/pages, slug mental-health-new) from build/mhn_data.json.
usage: python3 deploy_mhn.py [--password PW | --public]
First run creates the page (id saved to ../POST_ID.txt); later runs back it up and overwrite it, then re-save it through
Elementor (touch a V4 heading + publish) so its CSS regenerates."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
sys.path.insert(0, HERE)
from build_mhn import SLUG, TITLE  # noqa: E402
ROOT = os.path.join(HERE, '..')
ID_FILE = os.path.join(ROOT, 'POST_ID.txt')
data = json.load(open(os.path.join(ROOT, 'build', 'mhn_data.json')))
body = {'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False), '_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-page',
                 '_yoast_wpseo_title': 'Mental Health Billing Services for Therapists | MedCare MSO'},
        'template': 'elementor_header_footer'}
if '--password' in sys.argv:
    body['password'] = sys.argv[sys.argv.index('--password') + 1]
if '--public' in sys.argv:
    body['password'] = ''
if os.path.exists(ID_FILE):
    post = int(open(ID_FILE).read().strip())
    cur = mcp.rest('GET', f'wp/v2/pages/{post}?context=edit&_fields=meta')
    os.makedirs(os.path.join(ROOT, 'backup'), exist_ok=True)
    json.dump(cur, open(os.path.join(ROOT, 'backup', f'mhn_{post}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'), ensure_ascii=False)
    url = f'wp/v2/pages/{post}?_fields=id,status,link'
else:
    body.update({'title': TITLE, 'slug': SLUG, 'status': 'publish'})
    url = 'wp/v2/pages?_fields=id,status,link'
tmp = '/tmp/claude-0/_mhn_body.json'
json.dump(body, open(tmp, 'w'), ensure_ascii=False)
res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                      '--data-binary', '@' + tmp, '-w', '', mcp.API + url], capture_output=True, text=True)
os.remove(tmp)
try:
    r = json.loads(res.stdout)
except ValueError:
    sys.exit('create/update failed: ' + (res.stdout[:300] or res.stderr[:300]))
assert 'id' in r, json.dumps(r)[:500]
post = r['id']
open(ID_FILE, 'w').write(str(post))
meta = mcp.rest('GET', f'wp/v2/pages/{post}?context=edit&_fields=meta')['meta']
assert json.loads(meta['_elementor_data']) == data, 'stored data differs from the build'
print('written', post, r['status'], r['link'])


def first_heading(els):
    for e in els:
        if e.get('widgetType') == 'e-heading':
            return e
        x = first_heading(e.get('elements', []))
        if x:
            return x


hd = first_heading(data)
for attempt in range(6):
    try:
        mcp.init()
        mcp.call('elementor-manage-elements', {'post_id': post, 'operations': [
            {'action': 'update', 'element_id': hd['id'], 'settings': {'title': hd['settings']['title']['value']}}]})
        print(mcp.call('elementor-publish-document', {'post_id': post}).get('status'))
        break
    except (KeyError, RuntimeError, IndexError) as e:
        print('retry', type(e).__name__, str(e)[:80])
        time.sleep(10 * (attempt + 1))
