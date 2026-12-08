"""Re-save a states post through Elementor (regenerates its CSS): touch the KPI heading and publish."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
POST = int(sys.argv[1])
data = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
kpi = data[1]['elements'][0]
assert kpi.get('widgetType') == 'e-heading', kpi.get('widgetType')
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
