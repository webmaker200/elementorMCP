"""Create / update the New Hampshire state page (states post, slug medical-billing-new-hampshire) from build/nh_data.json.

usage: python3 deploy_ma.py [--password PW | --public]
  first run creates the post (id saved to ../POST_ID.txt); later runs back up and overwrite it.
  --password keeps it password-protected for review, --public removes the password.
Then touch.py (new-york/tools) re-saves it through Elementor so the CSS regenerates.
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402

ROOT = os.path.join(HERE, '..')
sys.path.insert(0, HERE)
from build_nh import NH_THUMB, DESC, SLUG, TITLE  # noqa: E402

ID_FILE = os.path.join(ROOT, 'POST_ID.txt')
data = json.load(open(os.path.join(ROOT, 'build', 'nh_data.json')))
body = {'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False), '_elementor_edit_mode': 'builder',
                 '_elementor_template_type': 'wp-post', '_yoast_wpseo_title': TITLE, '_yoast_wpseo_metadesc': DESC}}
if '--password' in sys.argv:
    body['password'] = sys.argv[sys.argv.index('--password') + 1]
if '--public' in sys.argv:
    body['password'] = ''

if os.path.exists(ID_FILE):
    post = int(open(ID_FILE).read().strip())
    cur = mcp.rest('GET', f'wp/v2/states/{post}?context=edit&_fields=meta,status,slug')
    os.makedirs(os.path.join(ROOT, 'backup'), exist_ok=True)
    json.dump(cur, open(os.path.join(ROOT, 'backup', f'nh_{post}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'), ensure_ascii=False)
    url = f'wp/v2/states/{post}?_fields=id,status,link'
else:
    body.update({'title': 'New Hampshire', **({'featured_media': NH_THUMB} if NH_THUMB else {}), 'slug': SLUG, 'status': 'publish'})
    url = 'wp/v2/states?_fields=id,status,link'

tmp = '/tmp/claude-0/_nh_body.json'
json.dump(body, open(tmp, 'w'), ensure_ascii=False)
res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                      '--data-binary', '@' + tmp, mcp.API + url], capture_output=True, text=True)
os.remove(tmp)
r = json.loads(res.stdout)
assert 'id' in r, json.dumps(r)[:500]
post = r['id']
open(ID_FILE, 'w').write(str(post))
meta = mcp.rest('GET', f'wp/v2/states/{post}?context=edit&_fields=meta')['meta']
assert json.loads(meta['_elementor_data']) == data, 'stored data differs from the build'
print('written', post, r['status'], r['link'])
subprocess.run([sys.executable, os.path.join(HERE, '..', '..', 'new-york', 'tools', 'touch.py'), str(post)], check=True)
