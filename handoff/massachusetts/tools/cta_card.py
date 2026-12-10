"""Restyle the "Are MassHealth deadlines costing your practice?" CTA (box f4ccf2c, now inside the services section 3e947da)
on the live Massachusetts page: blue-to-navy gradient card, icon tile + heading + copy on the left, button on the right.
Heading, copy and the button element (with its link) are taken from the live box.   usage: python3 cta_card.py [--dry]
"""
import json, os, random, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('healus', 'south-carolina', 'new-york', 'massachusetts', 'maine', 'new-hampshire'):
    sys.path.insert(0, os.path.join(HERE, '..', '..', d, 'tools'))
import mcp  # noqa: E402
from build_sc import add_css, find, regen_ids, walk  # noqa: E402
from build_ny import HOVER, NAVY, add_css_bp, div, h, p  # noqa: E402
import build_me as me  # noqa: E402
import build_nh as nh  # noqa: E402

POST, SEC, BOX = 412189, '3e947da', 'f4ccf2c'
CLOCK = "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>"


def main():
    random.seed(7342)
    data = json.loads(mcp.rest('GET', f'wp/v2/states/{POST}?context=edit&_fields=meta')['meta']['_elementor_data'])
    json.dump(data, open(os.path.join(HERE, '..', 'backup', f'ma_{POST}_{time.strftime("%Y%m%d-%H%M%S")}_before-cta-card.json'), 'w'), ensure_ascii=False)
    sec = next(e for e in data if e['id'] == SEC)
    box = find(sec, BOX)
    head = next(w for w in box['elements'] if w.get('widgetType') == 'e-heading')
    para = next(w for w in box['elements'] if w.get('widgetType') == 'e-paragraph')
    btn = next(w for w in box['elements'] if w.get('widgetType') == 'e-button')
    title, text = head['settings']['title']['value'], para['settings']['paragraph']['value']
    add_css(btn, 'align-self: center; white-space: nowrap;')
    add_css_bp(btn, 'mobile', 'white-space: normal;')

    left = div([me.icon_tile(CLOCK, 'var(--HealthGreen)', 56),
                div([nh.white(h(title, 'h3', 'font-size: 1.6rem; font-weight: 600; line-height: 1.3;', mobile='font-size: 1.3rem;')),
                     p(text, 'color: var(--PureWhite); opacity: .9; font-size: 15.5px; line-height: 1.7;')],
                    'flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 8px;')],
               'flex: 1 1 0; min-width: 0; display: flex; flex-direction: row; align-items: center; gap: 22px;',
               tablet='flex-direction: column; text-align: center;')
    card = div([left, btn],
               f'width: 100%; display: flex; flex-direction: row; align-items: center; gap: 36px; padding: 36px 44px; border-radius: 22px; '
               f'background: linear-gradient(135deg, var(--DeepSkyBlue), {NAVY}); box-shadow: 0 18px 40px rgba(19, 49, 79, 0.18); '
               f'position: relative; overflow: hidden; '
               f'&::after {{ content: ""; position: absolute; right: -60px; top: -60px; width: 220px; height: 220px; border-radius: 50%; '
               f'background: rgba(126, 177, 62, 0.18); pointer-events: none; }} ' + HOVER,
               tablet='flex-direction: column; gap: 22px; padding: 32px 28px;', mobile='padding: 28px 20px;')
    seen = set()
    for e in data:
        walk(e, lambda x: seen.add(x['id']))
    regen_ids(card, seen)
    sec['elements'][sec['elements'].index(box)] = card
    print('CTA:', title)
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
