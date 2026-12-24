"""Create (once) and build the Pricing draft. Usage: deploy.py [dry]. The page id is kept in ../POST_ID.txt. Never publishes."""
import json, os, sys
import mcpc, pricing
R = os.path.join(pricing.HERE, '..'); IDF = os.path.join(R, 'POST_ID.txt')
if not os.path.exists(IDF):
    hit = mcpc.call('core-content-query', {'where': {'type': 'page', 'slugs': ['pricing']}})
    print('slug check:', json.dumps(hit)[:300])
    if hit.get('items') or hit.get('posts'):
        sys.exit('a page with slug "pricing" already exists')
    r = mcpc.call('elementor-create-page', {'title': 'Pricing', 'post_type': 'page', 'template': 'elementor_canvas', 'hide_title': True})
    print('created', json.dumps(r)[:500])
    open(IDF, 'w').write(str(r.get('post_id') or r.get('id')))
pid = int(open(IDF).read())
dry = 'dry' in sys.argv
r = mcpc.call('elementor-build-composition', pricing.payload(pricing.page(), pid, mode='replace_children', dry_run=dry), 100)
xml = r.pop('resolved_xml', '') if isinstance(r, dict) else ''
if not dry and xml:
    open(os.path.join(R, 'build', 'resolved.xml'), 'w').write(xml)
print(json.dumps(r)[:4500] if not isinstance(r, str) else r[:4500])
