"""Phone spacing and heading sizes (up to 767px). The design keeps its tablet / desktop distances on phones, which left 140-210px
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

# phone heading sizes: the design's size -> the size used up to 767px (the user asked for slightly smaller headings)
SIZES = {36: 30, 31: 26, 28: 24, 26: 22, 24: 20, 22: 19, 21: 19, 20: 18, 19: 17, 18: 17}
BODY = 'font-size: 15px;'       # all running text and list items that the design has at 16 or 17px (the user: 15px is enough)
ITEM = 16                       # titles that stand above a list item's text, 17px in the design
TITLES = {
    **{k: f'& b{{font-size: {ITEM}px; }}' for k in ('Gains - Complex cases', 'Gains - Fewer surprises', 'Gains - Less time', 'Gains - Clear results',
       'Why MedCare - We bill the whole', 'Why MedCare - Our coders', 'Why MedCare - We bill each', 'Why MedCare - We track', 'Why MedCare - We put every')},
    **{k: f'font-size: {ITEM}px;' for k in ('Denials - Laminectomy bundled', 'Denials - Post-op visit denied', 'Denials - Authorization does not', 'Denials - Co-surgeon claims',
       'Denials - Wrong number', 'Denials - Test not medically', 'Denials - Missing 26', 'Denials - Botox given', 'Denials - Infusion time')},
    **{k: '& b{font-size: 15px; }' for k in ('Practices - Solo', 'Practices - Multi', 'Practices - Hospital', 'Practices - Shared', 'Practices - Groups',
       'Changes - 63032', 'Changes - 62330 and', 'Changes - 27278', 'Changes - Efficiency')},   # labels inside the line
}
QUESTION = 'font-size: 16px;'   # FAQ questions, 18px in the design (the user asked for slightly smaller ones)
TEXT = {   # titles and large figures that are not heading elements
    **{k: '& b{font-size: 18px; }' for k in ('Hero - Neurosurgery Spine, cranial, neuro', 'Hero - Neurology Office visits, EEG, EMG,',
       'Process - 1 Schedule Coverage and authoriza', 'Process - 2 Report We collect the operative', 'Process - 3 Code Procedures, add-ons, and m',
       'Process - 4 Claim The claim is checked agai', 'Process - 5 Follow through Payment is check')},
    **{k: 'font-size: 34px;' for k in ('Why different - 100%', 'Why different - 50%', 'Why different - 100% 2')},
}

# centred on phones: headings with their intro, buttons, figures, icon cards and reviews. Checklists, code tables, numbered
# steps, cause / fix lists, questions and form fields stay on the left, where they are easier to read.
C, ROW = 'text-align: center;', 'justify-content: center;'
LINK = 'text-align: center; align-items: center;'                                  # AI card: icon, text and arrow
LOGO = 'object-position: center center;'
QUOTE = 'text-align: center; &::before{margin-left: auto; margin-right: auto; }'   # quote mark above a review
CENTER = {
    'Hero - Block 2': C, 'Hero - Block': ROW,
    'Results - Block 6': C,
    'Why different - Card 4': C,
    'Services - Block 15': C,
    'Gains - What Your Practice Gains': C, 'Gains - A single spine case': C, 'Gains - Block 2': C,
    'Process - From the Operating Room': C, 'Process - Our neurosurgery billing follows': C,
    'Codes - Neurosurgery and Spine CPT': C, 'Codes - Block': C,
    'Changes - What Changed for Spine': C, 'Changes - Three code changes': C,
    'Changes - Decompression With Fusion': C, 'Changes - This is the most common': C,
    'Modifiers - Block 2': C,
    'Global period - Block': C, 'Global period - Day before': C, 'Global period - Block 3': C, 'Global period - Block 2': C,
    'Prior auth - Prior Authorization for': C, 'Prior auth - Nearly every spine': C, 'Prior auth - Block 5': C,
    'Neurology - Block 2': C,
    'Neurology services - Block': C,
    'Denials - Block': C,
    'Practices - Medical Billing for Neurosurgery': C, 'Practices - Medical billing for neurosurgery l': C,
    'Why MedCare - Why Neurosurgeons': C, 'Why MedCare - Block': C,
    'AI - Neurosurgery Billing, Powered': C, 'AI - A neurosurgery claim starts': C,
    **{f'AI - Card link{n}': LINK for n in ('', ' 2', ' 3', ' 4')},
    **{f'AI - Image {n}': LOGO for n in range(2, 6)},
    'Clients - Block 4': C, 'Clients - Block': QUOTE, 'Clients - Block 2': QUOTE,
    'Audit - Start With a Free': C, 'Audit - Share a sample': C, 'Audit - A member of our team': C,
}

def own(css):
    """the element's own font size in a style, nested rules left out"""
    m = re.findall(r'(?<![\w-])font-size: ([\d.]+)px;', re.sub(r'&[^{]*\{[^}]*\}', '', css))
    return float(m[-1]) if m else None

def body(cfg, style):
    out = {}
    for k, c in cfg.items():
        if 'paragraph' not in c or k not in style or k.startswith('FAQ - Question'): continue
        m = mobile(style[k]); size = (own(style[k][m[0]:m[1]]) if m else None) or own(style[k].split('@media(')[0])
        if size in (16, 17): out[k] = BODY
    return out

def center(names, table, cfg):
    """full block names for the table's keys: the exact name, or the only one that starts with it"""
    out = {}
    for k, v in table.items():
        hit = [k] if k in names else [n for n in names if n.startswith(k)]
        assert len(hit) == 1, (k, hit)
        # `pretty` avoids a last line of one word; headings keep their own balanced lines
        out[hit[0]] = v if not v.startswith(C) or re.fullmatch('h[1-6]', str(cfg.get(hit[0], {}).get('tag', ''))) else 'text-wrap: pretty; ' + v
    return out

def mobile(v):
    """(start, end) of the phone block's content in a style, or None"""
    i = v.find('@media(--mobile){')
    if i < 0: return None
    i += len('@media(--mobile){'); j, depth = i, 1
    while depth: depth += {'{': 1, '}': -1}.get(v[j], 0); j += 1
    return i, j - 1

def headings(cfg, style):
    out = {}
    for k, c in cfg.items():
        if not re.fullmatch('h[1-6]', str(c.get('tag', ''))): continue
        m = mobile(style[k]); size = re.search(r'font-size: (?:clamp\()?([\d.]+)px', style[k][m[0]:m[1]]) if m else None
        size = size or re.search(r'font-size: (?:clamp\()?([\d.]+)px', style[k])
        out[k] = f'font-size: {SIZES[int(float(size[1]))]}px;'
    return out

def values(names, wrappers, spacing=SPACING):
    out = {k: SECTION for k in names if k.endswith(' - Section')}; out.update(spacing)
    for k in wrappers: out[k] = (WRAPPER + ' ' + out.get(k, '')).strip()
    assert not set(out) - set(names), set(out) - set(names)
    return out

def apply(style, wrappers, spacing=SPACING, cfg=None, text=TEXT, centred=CENTER, titles=TITLES):
    """adds the phone values to the styles; returns what was added, for live()"""
    adds = values(style, wrappers, spacing)
    questions = {k: QUESTION for k in style if re.fullmatch(r'FAQ - Question \d+', k)}
    titles = center(style, titles, cfg); running = {k: v for k, v in body(cfg, style).items() if k not in titles}
    for more in (headings(cfg, style), text, questions, center(style, centred, cfg), running, titles):
        for k, v in more.items(): adds[k] = (adds.get(k, '') + ' ' + v).strip()
    assert not set(adds) - set(style), set(adds) - set(style)
    for k, add in adds.items():
        m = mobile(style[k])
        style[k] = style[k] + ' @media(--mobile){' + add + '}' if not m else style[k][:m[1]] + ' ' + add + style[k][m[1]:]
        if '{' in style[k][slice(*mobile(style[k]))]: adds[k] = style[k][slice(*mobile(style[k]))]   # nested rules are replaced as a whole
    return adds

# the site footer's link row (template 592) is pulled 24px past its box on each side, but the footer has only 5% (about 20px)
# of side space on phones: the page became 3-6px wider than the screen
FOOTER = '@media (max-width:767px){.elementor-element-485d4b8{overflow-x:hidden;overflow-x:clip}}\n'

def css(s, changes=CSS):
    for a, b in changes: assert a in s, a; s = s.replace(a, b)
    return s.rstrip('\n') + '\n' + FOOTER

def live(post, root, only_css=False):
    """patch only the phone values of the page that is already live, then publish"""
    sys.path.insert(0, os.path.join(root, '..', 'healus', 'tools'))
    import mcp
    def call(n, a):
        for _ in range(6):
            try: return mcp.call(n, a)
            except (KeyError, IndexError): mcp._sid[0] = None; mcp.init()
    d = json.load(open(os.path.join(root, 'build', 'payload.json'))); m = json.load(open(os.path.join(root, 'build', 'map_live.json')))['resolved']
    ids = dict(re.findall(r'configuration-id="([^"]*)"[^>]*? id="([^"]+)"', m))
    ops = [{'action': 'update', 'element_id': ids[k], 'style': '@media(--mobile){' + v + '}'} for k, v in d['phone'].items() if not only_css]
    for i in range(0, len(ops), 25):
        r = call('elementor-manage-elements', {'post_id': post, 'operations': ops[i:i + 25]})
        print(len(ops[i:i + 25]), {x['status'] for x in r['results']}, 'undo', r.get('undo_revision_id'))
    print(call('elementor-update-page-settings', {'post_id': post, 'settings': {'custom_css': d['css']}}).get('success'))
    print(call('elementor-publish-document', {'post_id': post}).get('status'), call('elementor-clear-cache', {}).get('success'))

if __name__ == '__main__' and 'live' in sys.argv:
    live(375445, ROOT, 'css' in sys.argv)
