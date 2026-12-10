"""Restyle the "New York Payers We Bill for You" boxes on the live New York page (post 386956)
to the New Hampshire / Idaho pastel card style: coloured top border, icon tile, H3, copy.

Works on the live page data (backed up first); only the card grid 3cb502f is replaced, the copy is taken
from the live cards so any edits made on the site are kept.
usage: python3 payer_cards.py [--dry]
"""
import copy, json, os, random, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
import mcp  # noqa: E402
from build_sc import find, regen_ids, walk  # noqa: E402
from build_ny import HOVER, div  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402

POST = 386956
SEC, GRID = '81697d2', '3cb502f'
ICONS = [
    "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M12 9v6M9 12h6'/>",                      # Medicare: shield + cross
    "<rect x='5' y='3' width='14' height='18' rx='1.5'/><path d='M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2'/>",  # commercial: building
    "<rect x='3' y='7' width='18' height='13' rx='2'/><path d='M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2'/><path d='M12 11v5M9.5 13.5h5'/>",  # workers' comp: case
]


def text_of(w):
    st = w['settings']
    v = st.get('title') or st.get('paragraph')
    return v['value'] if isinstance(v, dict) else v


def main():
    random.seed(9021)
    r = mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')
    data = json.loads(r['meta']['_elementor_data'])
    os.makedirs(os.path.join(HERE, '..', 'backup'), exist_ok=True)
    bk = os.path.join(HERE, '..', 'backup', f'ny_{POST}_{time.strftime("%Y%m%d-%H%M%S")}_before-payer-cards.json')
    json.dump(data, open(bk, 'w'), ensure_ascii=False)

    sec = next(e for e in data if e['id'] == SEC)
    grid = find(sec, GRID)
    old = [(text_of(c['elements'][0]), text_of(c['elements'][1])) for c in grid['elements']]
    assert len(old) == 3, old
    cards = []
    for k, ((t, b), icon) in enumerate(zip(old, ICONS)):
        bgc, accent = me.PASTEL[k % 3]
        cards.append(div([me.icon_tile(icon, accent, 48), nh.h3(t), nh.small(b)],
                         f'width: 100%; display: flex; flex-direction: column; gap: 14px; padding: 28px 24px; border-radius: 20px; background: {bgc}; '
                         f'border-top: 4px solid {accent}; ' + HOVER, mobile='padding: 24px 20px;'))
    new = div(cards, 'width: 100%; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px;',
              tablet='grid-template-columns: repeat(2, minmax(0, 1fr));', mobile_extra='grid-template-columns: minmax(0, 1fr);')
    seen = set()
    for e in data:
        walk(e, lambda x: seen.add(x['id']))
    regen_ids(new, seen)
    i = sec['elements'].index(grid)
    sec['elements'][i] = new
    print('cards:', [t for t, _ in old])
    if '--dry' in sys.argv:
        return
    tmp = '/tmp/claude-0/_ny_body.json'
    json.dump({'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False)}}, open(tmp, 'w'), ensure_ascii=False)
    res = subprocess.run(['curl', '-sS', '-m', '300', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                          '--data-binary', '@' + tmp, mcp.API + f'wp/v2/states/{POST}?_fields=id,status,link'], capture_output=True, text=True)
    os.remove(tmp)
    print(res.stdout[:300])
    subprocess.run([sys.executable, os.path.join(HERE, 'touch.py'), str(POST)], check=True)


if __name__ == '__main__':
    main()
