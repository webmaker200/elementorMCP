"""Creates the ACF editing boxes for the case_study_* fields from acf-case-study-fields.json (once)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
R = 'wp-abilities/v1/abilities/acf/'
G = json.load(open(os.path.join(HERE, '..', 'acf-case-study-fields.json')))[0]
if '--schema' in sys.argv:
    s = mcp.rest('GET', R + 'register-field-group')
    print(json.dumps({k: v for k, v in s['input_schema']['properties'].items() if k != 'fields'})[:3500], s['input_schema'].get('required'), s['meta'].get('annotations')); raise SystemExit
have = mcp.rest('GET', R + 'field-groups/run')['field_groups']
for g in have:
    if 'case-study' in json.dumps(g['location']):
        print('exists:', g['ID'], g['title'], [f['name'] for f in g['fields']])
if any(g['title'] == G['title'] for g in have):
    raise SystemExit('already registered')
KEEP = ('label', 'type', 'name', 'key', 'instructions', 'rows')
fields = [{**{k: f[k] for k in KEEP if k in f}, 'wrapper': {'width': f['wrapper']['width']}} for f in G['fields']]
print(json.dumps(mcp.rest('POST', R + 'register-field-group/run', {'input': {'title': G['title'], 'fields': fields, 'location': G['location'], 'description': G['description']}}))[:700])
