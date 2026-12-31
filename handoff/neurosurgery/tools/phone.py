"""Phone spacing (up to 767px). The design keeps its tablet / desktop distances on phones, which left 140-210px
between sections; the user asked for less. Used by build.py; `python3 phone.py live` patches only these on the live page."""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SECTION = 'padding-top: 56px;'
WRAPPER = 'padding-top: 0px; padding-bottom: 0px;'   # the template's parent-container class adds 7% above and below on phones
CSS = [('[data-oph~=s2]{padding: 44px 16px 20px 16px !important;}', '[data-oph~=s2]{padding: 32px 16px 20px 16px !important;}')]
SPACING = {
    'Hero - Section': 'padding-top: 56px;',
    'Hero - Block 3': 'gap: 32px;',
    'Hero - Block 4': 'margin-top: 28px;',
    'Results - Card': 'margin: 28px 0px 0px 0px;',
    'Why different - Card 4': 'padding: 40px 28px 28px 28px;',
    'Why different - Block 2': 'gap: 28px;',
    'Why different - How Medicare pays for several proc': 'margin: 32px 0px 18px 0px;',
    'Services - Card': 'margin-top: 28px;',
    **{f'Services - Block {n}': 'padding: 22px 22px 22px 22px;' for n in range(2, 11)},
    'Services - Hospital-Based vs. Facility and A': 'margin: 44px 0px 12px 0px;',
    'Services - Block 11': 'padding: 20px 0px 20px 0px;',
    'Services - Block 12': 'padding: 20px 0px 20px 0px;',
    'Services - Block 13': 'padding: 20px 0px 12px 0px;',
    'Services - Our neurosurgery medical billing i': 'margin: 16px 0px 0px 0px;',
    'Process - Card': 'padding: 40px 28px 28px 28px;',
    'Process - Steps': 'margin: 28px 0px 0px 0px;',
    'Codes - Card': 'margin-top: 28px;',
    'Changes - Block 2': 'gap: 28px;',
    'Modifiers - Block 16': 'gap: 32px;',
    'Global period - Day before Surgery day 90 days': 'margin: 28px 0px 0px 0px;',
    'Global period - Block 3': 'margin-top: 28px;',
    **{f'Prior auth - {b}': 'padding: 24px 0px 24px 0px;' for b in ('Block', 'Block 2', 'Block 3')},
    'Prior auth - Block 4': 'margin-top: 24px;',
    'Neurology - Block 3': 'gap: 28px;',
    'Neurology services - Card': 'margin-top: 28px;',
    **{f'Neurology services - Block {n}': 'padding: 22px 22px 22px 22px;' for n in range(2, 10)},
    'Denials - Card 3': 'padding: 40px 28px 28px 28px;',
    'Denials - Block 22': 'margin-top: 28px;',
    'Practices - Block 2': 'gap: 28px;',
    'Why MedCare - Card': 'padding: 24px 24px 32px 24px; gap: 28px;',
    'AI - Image': 'margin-top: 28px;',
    'AI - All of these are available as a fu': 'margin: 28px auto 0px auto;',
    'Clients - Block 3': 'gap: 36px; margin-top: 28px;',
    'Clients - Read more client reviews': 'margin: 28px 0px 0px 0px;',
    'FAQ - Accordion': 'margin-top: 28px;',
    'Audit - Section': 'padding: 56px 0px 56px 0px;',
    'Audit - Card': 'padding: 40px 28px 28px 28px; gap: 32px;',
}

def values(names, wrappers, spacing=SPACING):
    out = {k: SECTION for k in names if k.endswith(' - Section')}; out.update(spacing)
    for k in wrappers: out[k] = (WRAPPER + ' ' + out.get(k, '')).strip()
    assert not set(out) - set(names), set(out) - set(names)
    return out

def apply(style, wrappers, spacing=SPACING):
    for k, add in values(style, wrappers, spacing).items():
        v = style[k]; i = v.find('@media(--mobile){')
        if i < 0: style[k] = v + ' @media(--mobile){' + add + '}'; continue
        j = i + len('@media(--mobile){'); depth = 1
        while depth: depth += {'{': 1, '}': -1}.get(v[j], 0); j += 1
        style[k] = v[:j - 1] + ' ' + add + v[j - 1:]

def css(s, changes=CSS):
    for a, b in changes: assert a in s, a; s = s.replace(a, b)
    return s

def live(post, root, spacing=SPACING):
    """patch only the phone spacing of the page that is already live, then publish"""
    sys.path.insert(0, os.path.join(root, '..', 'healus', 'tools'))
    import mcp
    def call(n, a):
        for _ in range(6):
            try: return mcp.call(n, a)
            except (KeyError, IndexError): mcp._sid[0] = None; mcp.init()
    d = json.load(open(os.path.join(root, 'build', 'payload.json'))); m = json.load(open(os.path.join(root, 'build', 'map_live.json')))['resolved']
    ids = dict(re.findall(r'configuration-id="([^"]*)"[^>]*? id="([^"]+)"', m))
    ops = [{'action': 'update', 'element_id': ids[k], 'style': '@media(--mobile){' + v + '}'} for k, v in values(d['style'], d['classes'], spacing).items()]
    for i in range(0, len(ops), 25):
        r = call('elementor-manage-elements', {'post_id': post, 'operations': ops[i:i + 25]})
        print(len(ops[i:i + 25]), {x['status'] for x in r['results']}, 'undo', r.get('undo_revision_id'))
    print(call('elementor-update-page-settings', {'post_id': post, 'settings': {'custom_css': d['css']}}).get('success'))
    print(call('elementor-publish-document', {'post_id': post}).get('status'), call('elementor-clear-cache', {}).get('success'))

if __name__ == '__main__' and 'live' in sys.argv:
    live(375445, ROOT)
