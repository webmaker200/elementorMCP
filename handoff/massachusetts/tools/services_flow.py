"""Re-layout "Massachusetts Medical Billing Services We Provide" on the live Massachusetts page (post 412189)
and move the "Are MassHealth deadlines costing your practice?" CTA box from above the section to under it.

  services: the three pastel icon-list cards (grid 578073f) become a numbered three-stage flow
            (stage header with number + title, connector line, white body with check items);
            the copy and the three links come from the live icon lists.
  CTA:      box f4ccf2c moves into the services section under the flow; its old section 1633cbf is removed.
Works on the live page data (backed up first).   usage: python3 services_flow.py [--dry] [--from BACKUP.json]
"""
import json, os, random, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
import mcp  # noqa: E402
from build_sc import find, regen_ids, walk  # noqa: E402
from build_ny import HOVER, LABEL, NAVY, add_css_bp, div, h, p  # noqa: E402
import build_nh as nh  # noqa: E402

POST = 412189
SEC, GRID, CTA_SEC, CTA_BOX = '3e947da', '578073f', '1633cbf', 'f4ccf2c'
COLORS = ['var(--HealthGreen)', 'var(--DeepSkyBlue)', NAVY]
# the live items link the whole line; here the link sits on the phrase it names
LINK_WORDS = {'ai-medical-coding': 'AI coding', 'denial-management-services': 'denial management', 'ar-recovery-services': 'A/R recovery'}


def item_html(it):
    t = it['text'].strip()
    url = (it.get('link') or {}).get('url')
    if url:
        key = next(k for k in LINK_WORDS if k in url)
        w = LINK_WORDS[key]
        assert w in t, (w, t)
        t = t.replace(w, f'<a href="{url}">{w}</a>', 1)
    return t


def stage(k, title, items):
    c = COLORS[k]
    head = div([p(f'{k + 1:02d}', f'color: {c}; font-size: 1.1rem; font-weight: 700; width: 46px; height: 46px; flex: 0 0 46px; border-radius: 50%; '
                                  'background: var(--PureWhite); display: flex; align-items: center; justify-content: center;'),
                div([nh.white(h(title, 'h3', 'font-size: 1.3rem; font-weight: 600; line-height: 1.25;'))],
                    'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 2px;')],
               f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 14px; padding: 20px 24px; background: {c};')
    rows = [div([nh.check_dot(c, 22), p(item_html(it), f'flex: 1 1 0; min-width: 0; color: var(--DarkGray); font-size: 15px; line-height: 1.65; '
                                                      f'& a {{ color: var(--DeepSkyBlue); text-decoration: underline; }}')],
                'width: 100%; display: flex; flex-direction: row; align-items: flex-start; gap: 12px;' + ('' if j == 0 else ' padding-top: 14px; border-top: 1px dashed var(--Lightgray);'))
            for j, it in enumerate(items)]
    body = div(rows, 'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 24px;')
    return div([head, body], 'width: 100%; display: flex; flex-direction: column; border-radius: 18px; overflow: hidden; background: var(--PureWhite); '
                             'border: 1px solid var(--LightSkyBlue); box-shadow: 0 14px 34px rgba(19, 49, 79, 0.08); position: relative; z-index: 1; ' + HOVER)


def main():
    random.seed(7341)
    if '--from' in sys.argv:   # re-run on a backup taken before the first change
        data = json.load(open(sys.argv[sys.argv.index('--from') + 1]))
    else:
        data = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
    os.makedirs(os.path.join(HERE, '..', 'backup'), exist_ok=True)
    json.dump(data, open(os.path.join(HERE, '..', 'backup', f'ma_{POST}_{time.strftime("%Y%m%d-%H%M%S")}_before-services-flow.json'), 'w'), ensure_ascii=False)

    sec = next(e for e in data if e['id'] == SEC)
    grid = find(sec, GRID)
    stages = []
    for k, card in enumerate(grid['elements']):
        title = card['elements'][0]['settings']['title']['value']
        items = card['elements'][1]['settings']['icon_list']
        stages.append(stage(k, title, items))
    flow = div(stages, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px; position: relative; '
                       '&::before { content: ""; position: absolute; left: 8%; width: 84%; top: 43px; height: 3px; '
                       'background: linear-gradient(90deg, var(--HealthGreen), var(--DeepSkyBlue), #13314F); z-index: 0; }',
               tablet='grid-template-columns: minmax(0, 1fr); gap: 22px; &::before { display: none; }')
    seen = set()
    for e in data:
        walk(e, lambda x: seen.add(x['id']))
    regen_ids(flow, seen)
    sec['elements'][sec['elements'].index(grid)] = flow

    cta_sec = next(e for e in data if e['id'] == CTA_SEC)
    box = find(cta_sec, CTA_BOX)
    sec['elements'].append(box)
    data.remove(cta_sec)
    print('stages:', [c['elements'][0]['settings']['title']['value'] for c in grid['elements']], '| CTA moved, sections now', len(data))
    if '--dry' in sys.argv:
        return
    tmp = '/tmp/claude-0/_ma_body.json'
    json.dump({'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False)}}, open(tmp, 'w'), ensure_ascii=False)
    res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                          '--data-binary', '@' + tmp, mcp.API + f'wp/v2/states/{POST}?_fields=id,status,link'], capture_output=True, text=True)
    os.remove(tmp)
    print(res.stdout[:300])
    subprocess.run([sys.executable, os.path.join(HERE, '..', '..', 'new-york', 'tools', 'touch.py'), str(POST)], check=True)


if __name__ == '__main__':
    main()
