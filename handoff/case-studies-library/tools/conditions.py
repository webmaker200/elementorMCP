"""python3 tools/conditions.py new|old   which template shows at /case-studies/."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
NEW, OLD, C = json.load(open(os.path.join(HERE, '..', 'ids.json')))['archive'], 390340, ['include/archive/case-study_archive']
on, off = (NEW, OLD) if sys.argv[1] == 'new' else (OLD, NEW)


def call(n, a):
    for _ in range(6):
        try:
            if not mcp._sid[0]:
                mcp.init()
            return mcp.call(n, a)
        except (IndexError, KeyError):
            mcp._sid[0] = None


# `conditions: []` in elementor-manage-site-parts means "all archives" (include/general), NOT "none". So: exclude/general through the
# tool (refreshes Elementor's conditions cache), then empty the stored list over REST.
def update(pid, conditions):
    print(json.dumps(call('elementor-manage-site-parts', {'operations': [{'action': 'update', 'post_id': pid, 'conditions': conditions}]}))[:300])


update(on, C)
update(off, ['exclude/general'])
mcp.rest('POST', f'wp/v2/elementor_library/{off}?_fields=id', {'meta': {'_elementor_conditions': []}})
call('elementor-clear-cache', {})
print([(x['id'], x['post_status'], x['conditions']) for x in call('elementor-list-site-parts', {})['result'] if x['id'] in (NEW, OLD)])
