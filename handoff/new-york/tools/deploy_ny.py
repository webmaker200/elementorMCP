"""Write build/ny_data.json to the New York state page (states post 386956) and re-save it through Elementor.

1. back up the page's current post record (meta incl. _elementor_data + Yoast) to ../backup/
2. write the new data and the doc's Yoast title/description via WP REST
3. touch one element through the Elementor MCP and publish, so Elementor regenerates the page CSS
Rollback: the 2026-12-07 backup JSON in ../backup/, or the draft copy in BACKUP_POST_ID.txt.
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402

POST = 386956
ROOT = os.path.join(HERE, '..')
TITLE = 'Medical Billing Services in New York (NY) | MedCare MSO'
DESC = ('A medical billing company in New York for Medicaid, Medicare and every regional Blue plan. '
        'Cleaner claims, eMedNY timelines met, faster payment. Free audit.')

cur = mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta,status,slug')
bk = os.path.join(ROOT, 'backup', f'ny_{POST}_{time.strftime("%Y%m%d-%H%M%S")}.json')
json.dump(cur, open(bk, 'w'), ensure_ascii=False)
print('backup', bk, len(cur['meta'].get('_elementor_data') or ''), 'chars', cur['status'], cur['slug'])

data = json.load(open(os.path.join(ROOT, 'build', 'ny_data.json')))
body = '/tmp/claude-0/_ny_body.json'
json.dump({'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False), '_elementor_edit_mode': 'builder',
                    '_elementor_template_type': 'wp-post', '_yoast_wpseo_title': TITLE, '_yoast_wpseo_metadesc': DESC}},
          open(body, 'w'), ensure_ascii=False)
res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                      '--data-binary', '@' + body, mcp.API + f'wp/v2/states/{POST}?_fields=id,status'], capture_output=True, text=True)
os.remove(body)
r = json.loads(res.stdout)
assert 'id' in r, json.dumps(r)[:500]
meta = mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']
assert json.loads(meta['_elementor_data']) == data, 'stored data differs from the build'
assert meta['_yoast_wpseo_title'] == TITLE and meta['_yoast_wpseo_metadesc'] == DESC
print('written', len(data), 'sections + Yoast meta')

subprocess.run([sys.executable, os.path.join(HERE, 'touch.py'), str(POST)], check=True)
