"""python3 faq.py <ophthalmology|neurosurgery|homehealth> live   puts the questions of <page>/faqs.json into the live page's FAQ, removes the other items and publishes
faqs.json holds the FAQs of the same page on https://medcaremso.com word for word, at the user's request (2026-12-31).
Each build.py calls apply(), so a rebuild keeps them."""
import json, os, re, sys, time
PAGES = {'ophthalmology': 375429, 'neurosurgery': 375445, 'homehealth': 375421}


def apply(root, xml, *maps):
    """texts into the element config (first map); items past the last question leave the xml and every map"""
    cfg = maps[0]; n = 1; QA = json.load(open(os.path.join(root, 'faqs.json')))
    for n, (q, a) in enumerate(QA, 1):
        cfg[f'FAQ - Question {n}']['paragraph'] = q; cfg[f'FAQ - Answer {n}']['paragraph'] = a
        if len(maps) > 1:   # answers fill the card up to the icon's edge (the design stops them at 980px)
            k = f'FAQ - Answer {n}'; maps[1][k] = maps[1][k].replace('max-width: 980px;', 'max-width: none;')
    while f'"FAQ - Item {n + 1}"' in xml:
        n += 1; xml = re.sub(rf'<e-accordion-item configuration-id="FAQ - Item {n}".*?</e-accordion-item>', '', xml)
        for m in maps:
            for k in [k for k in m if re.fullmatch(rf'FAQ - .* {n}', k)]:
                del m[k]
    return xml


def live(ROOT, post):
    sys.path.insert(0, os.path.join(ROOT, '..', 'healus', 'tools'))
    import mcp

    def call(n, a):
        for _ in range(6):
            try:
                return mcp.call(n, a)
            except (KeyError, IndexError):
                mcp._sid[0] = None; time.sleep(2); mcp.init()
        raise SystemExit('server kept refusing ' + n)
    mcp.init()
    QA = json.load(open(os.path.join(ROOT, 'faqs.json')))
    F = os.path.join(ROOT, 'build', 'map_live.json'); m = json.load(open(F)); ids = dict(re.findall(r'configuration-id="([^"]*)"[^>]*? id="([^"]+)"', m['resolved']))
    ops = [{'action': 'update', 'element_id': ids[f'FAQ - {w} {i}'], 'settings': {'paragraph': t}, **({'style': 'max-width: none;'} if w == 'Answer' else {})} for i, qa in enumerate(QA, 1) for w, t in zip(('Question', 'Answer'), qa)]
    n = len(QA) + 1
    while f'FAQ - Item {n}' in ids:
        ops.append({'action': 'delete', 'element_id': ids[f'FAQ - Item {n}']}); n += 1
    r = call('elementor-manage-elements', {'post_id': post, 'operations': ops})
    print(json.dumps(r)[:600] if 'results' not in r else (len(ops), {x['status'] for x in r['results']}, 'undo', r.get('undo_revision_id')))
    if 'results' not in r or any(x['status'] in ('error', 'failed') for x in r['results']):
        raise SystemExit(json.dumps(r)[:2000])
    print(call('elementor-publish-document', {'post_id': post}).get('status'), call('elementor-clear-cache', {}).get('success'))
    P = os.path.join(ROOT, 'build', 'payload.json'); d = json.load(open(P)); d['xml'] = apply(ROOT, d['xml'], d['cfg'], d['style'], d['classes'], d['phone'])
    json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
    m['resolved'] = apply(ROOT, m['resolved'], {k: {} for k in d['cfg']}); json.dump(m, open(F, 'w'), ensure_ascii=False)


if __name__ == '__main__' and 'live' in sys.argv:
    page = sys.argv[1]; live(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', page), PAGES[page])
