"""Backup of the old page (post 375429) before the redesign -> ../backup/. Reads only."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'backup')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
PID = 375429
S = mcp.call('elementor-get-page-structure', {'post_id': PID})
json.dump(S, open(os.path.join(OUT, 'structure.json'), 'w'), ensure_ascii=False, indent=1)
full = {}
for e in S['elements']:
    full[e['id']] = mcp.call('elementor-get-page-structure', {'post_id': PID, 'element_id': e['id'], 'include_content': True})
json.dump(full, open(os.path.join(OUT, 'content.json'), 'w'), ensure_ascii=False, indent=1)
print(len(full), 'sections', {k: len(json.dumps(v)) for k, v in full.items()})
