"""Site footer (template 592): on phones the link row (485d4b8) is pulled 24px past its box on each side, which made every
page 3-6px wider than the screen. Its box (6a38a88) now hides that overflow up to 767px. `undo` takes the change back."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'healus', 'tools'))
import mcp
def call(n, a):
    for _ in range(6):
        try: return mcp.call(n, a)
        except (KeyError, IndexError): mcp._sid[0] = None; mcp.init()
css = '@media(--mobile){overflow: %s;}' % ('visible' if 'undo' in sys.argv else 'hidden')
r = call('elementor-manage-elements', {'post_id': 592, 'operations': [{'action': 'update', 'element_id': '6a38a88', 'style': css}]})
print(r['results'], 'undo revision', r.get('undo_revision_id'))
assert r['results'][0]['status'] == 'ok'
print(call('elementor-publish-document', {'post_id': 592}).get('status'), call('elementor-clear-cache', {}).get('success'))
print(call('elementor-get-page-structure', {'post_id': 592, 'element_id': '6a38a88', 'include_content': True}))
