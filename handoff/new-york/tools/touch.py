"""Re-save a states post through Elementor (regenerates its CSS): touch the KPI heading and publish."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
POST = int(sys.argv[1])
data = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
def first_heading(els):
    for e in els:
        if e.get('widgetType') == 'e-heading':
            return e
        r = first_heading(e.get('elements', []))
        if r:
            return r


kpi = first_heading(data[1:]) or first_heading(data)   # any V4 heading works; it is re-saved with its own text
assert kpi, 'no e-heading on the page'
import time
for attempt in range(6):
    try:
        mcp.init()
        mcp.call('elementor-manage-elements', {'post_id': POST, 'operations': [
            {'action': 'update', 'element_id': kpi['id'], 'settings': {'title': kpi['settings']['title']['value']}}]})
        print(mcp.call('elementor-publish-document', {'post_id': POST}))
        break
    except (KeyError, RuntimeError, IndexError) as e:   # IndexError: the server refused initialize (no session id) - temporary
        print('retry', type(e).__name__, str(e)[:80])
        time.sleep(10 * (attempt + 1))
after = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
print('elements', len(after), 'same as before:', after == data)
