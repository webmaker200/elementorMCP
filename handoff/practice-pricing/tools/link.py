"""Add a Pricing link to the portfolio page's (1782) desktop and mobile menus.
Edits are staged and can be resumed if the firewall interrupts. `link.py publish` puts them live after checking the menus."""
import json, sys, mcpc
P = 1782; URL = 'https://medcaredemo.online/practice/pricing/'
MENUS = (('Menu Work', 'Menu Pricing', 'Header Menu', 1), ('Mobile Work', 'Mobile Pricing', 'Mobile Menu Panel Content', 7))
def walk(x):
    if isinstance(x, list):
        for v in x: yield from walk(v)
    elif isinstance(x, dict):
        if x.get('id'): yield x
        for v in x.values():
            if isinstance(v, (list, dict)): yield from walk(v)
def tree():
    t = mcpc.call('elementor-get-page-structure', {'post_id': P}); return t, {n.get('title'): n for n in walk(t)}
def kids(n): return [(c.get('title'), c['id']) for c in n['elements']]
t, by = tree()
ops = []
for work, name, parent, i in MENUS:
    k = kids(by[parent]); names = [a for a, _ in k]
    if name in names: continue
    orig = names.index(work)                       # duplicates are inserted right after their source
    if orig + 1 >= len(k) or work not in k[orig + 1][0]:
        r = mcpc.call('elementor-manage-elements', {'post_id': P, 'operations': [{'action': 'duplicate', 'element_id': k[orig][1]}]}, 90)
        e = r['results'][0]['new_element_id']
    else: e = k[orig + 1][1]
    ops += [{'action': 'update', 'element_id': e, 'settings': {'text': 'Pricing', 'link': {'destination': URL, 'isTargetBlank': False, 'tag': 'a'}}, 'editor_settings': {'name': name}},
            {'action': 'move', 'element_id': e, 'new_parent_id': by[parent]['id'], 'index': i}]
if ops:
    r = mcpc.call('elementor-manage-elements', {'post_id': P, 'operations': ops}, 90)
    print([(x['action'], x['status'], x.get('warnings')) for x in r['results']]); t, by = tree()
print('staged', t['staged'], 'layers', sum(1 for _ in walk(t)))
ok = True
for work, name, parent, i in MENUS:
    names = [a for a, _ in kids(by[parent])]; print(parent, names)
    ok &= names.count(name) == 1 and names.index(name) == i and names.count(work) == 1
print('menus ok:', ok)
if ok and 'publish' in sys.argv: print(json.dumps(mcpc.call('elementor-publish-document', {'post_id': P}, 90))[:300])
