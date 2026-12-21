"""Replace the layout of the existing North Carolina state page (post 399918) with build/nc_data.json.
Backs up the current page first. Writes _elementor_data / edit mode plus the Yoast title and description from build_nc (META_TITLE / META_DESC, set by the changes doc);
title, slug, featured image and status stay as they are.
Then touch.py (new-york/tools) re-saves through Elementor so the CSS regenerates."""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402

ROOT = os.path.join(HERE, '..')
post = int(open(os.path.join(ROOT, 'POST_ID.txt')).read().strip())
data = json.load(open(os.path.join(ROOT, 'build', 'nc_data.json')))
sys.path.insert(0, HERE)
from build_nc import META_TITLE, META_DESC  # noqa: E402

cur = mcp.rest('GET', f'wp/v2/states/{post}?context=edit&_fields=meta,status,slug,title')
os.makedirs(os.path.join(ROOT, 'backup'), exist_ok=True)
json.dump(cur, open(os.path.join(ROOT, 'backup', f'nc_{post}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'), ensure_ascii=False)

body = {'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False), '_elementor_edit_mode': 'builder',
                 '_yoast_wpseo_title': META_TITLE, '_yoast_wpseo_metadesc': META_DESC}}
tmp = '/tmp/claude-0/_nc_body.json'
json.dump(body, open(tmp, 'w'), ensure_ascii=False)
res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                      '--data-binary', '@' + tmp, mcp.API + f'wp/v2/states/{post}?_fields=id,status,link'], capture_output=True, text=True)
os.remove(tmp)
r = json.loads(res.stdout)
assert 'id' in r, json.dumps(r)[:500]
meta = mcp.rest('GET', f'wp/v2/states/{post}?context=edit&_fields=meta')['meta']
assert json.loads(meta['_elementor_data']) == data, 'stored data differs from the build'
print('written', post, r['status'], r['link'])
subprocess.run([sys.executable, os.path.join(HERE, '..', '..', 'new-york', 'tools', 'touch.py'), str(post)], check=True)
