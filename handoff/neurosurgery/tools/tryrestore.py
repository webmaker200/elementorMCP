"""python3 tryrestore.py <revision_id> : put a restore point back (staged only) and compare it with ../backup, element by element"""
import json, sys
sys.path.insert(0, '../../healus/tools')
import mcp
from concurrent.futures import ThreadPoolExecutor
PID, rev = 375445, int(sys.argv[1])


def c(n, a):
    for _ in range(6):
        try:
            return mcp.call(n, a)
        except (KeyError, IndexError):
            mcp._sid[0] = None; mcp.init()


print(json.dumps(c('elementor-manage-revisions', {'action': 'restore', 'post_id': PID, 'revision_id': rev}))[:300])
old = json.load(open('../backup/content.json')); s0 = json.load(open('../backup/structure.json'))
s = c('elementor-get-page-structure', {'post_id': PID})
print('structure identical', s['elements'] == s0['elements'], [e['id'] for e in s['elements']] == list(old))
for k in old:
    n = c('elementor-get-page-structure', {'post_id': PID, 'element_id': k, 'include_content': True})
    print(k, n == old[k] or n.get('elements') == old[k].get('elements'), end=' | ')
print()
