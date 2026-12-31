"""python3 tryrestore.py <post_id> <revision_id> : put a restore point back (staged) and report what the document then holds"""
import sys, json; sys.path.insert(0, '../../healus/tools')
import mcp
def c(n, a):
    for _ in range(5):
        try: return mcp.call(n, a)
        except (KeyError, IndexError): mcp._sid[0] = None; mcp.init()
pid, rev = int(sys.argv[1]), int(sys.argv[2])
r = c('elementor-manage-revisions', {'action': 'restore', 'post_id': pid, 'revision_id': rev}); print(json.dumps(r)[:700])
s = json.dumps(c('elementor-get-page-structure', {'post_id': pid})); print('structure size', len(s)); print(s[:500])
