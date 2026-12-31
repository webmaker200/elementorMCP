"""Design tree (extract.js) -> Elementor V4 composition. Widths: design <=1000 -> tablet (1024), <=680 -> mobile (767), <=480 -> page CSS.
Every element keeps the design's own declarations; icons become ::before / ::after backgrounds (the Media Library refuses SVG)."""
import base64, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
M = json.load(open(os.path.join(ROOT, 'media.json')))
INH = ('font-family', 'font-size', 'font-weight', 'font-style', 'line-height', 'letter-spacing', 'color', 'text-align', 'text-wrap-mode', 'text-wrap-style')
INLINE = {'a', 'b', 'span', 'small', 'strong', 'em', 'sup'}
DROP = re.compile(r'^(box-sizing|-webkit-|border-image|font-(feature|kerning|language|optical|size-adjust|stretch|variant|variation)|list-style|background-(attachment|origin|clip)|transition-(behavior|delay)|white-space-collapse|text-decoration-(color|style)|accent-color|fill|stroke|--|cursor|align-self$)')
EASE = '0.25s cubic-bezier(0.2,0,0,1)'
SECTIONS = ['Hero', 'Results', 'Solutions', 'Services', 'Gains', 'Subspecialties', 'Busy staff', 'Reasons', 'Codes', 'Retina', 'Cataract', 'Denials', 'Call to action', 'Process', 'AI', 'Testimonial', 'FAQ', 'Audit']


class Out:
    def __init__(self):
        self.cfg, self.style, self.used, self.small, self.map = {}, {}, set(), {}, {}

    def el(self, kind, name, kids='', cfg=None, css='', node=None):
        name = re.sub(r'\s+', ' ', re.sub(r'[^A-Za-z0-9 .,%$/()+-]', '', name)).strip()[:58] or 'Block'
        cid, i = name, 1
        while cid in self.used:
            i += 1; cid = f'{name} {i}'
        self.used.add(cid)
        if cfg:
            self.cfg[cid] = cfg
        if css:
            self.style[cid] = ' '.join(css.split())
        if node is not None:
            self.map[cid] = node.get('i')
        return f'<{kind} configuration-id="{cid}">{kids}</{kind}>'


O = Out(); SEC = ['']


def rgba(v):
    return re.sub(r'rgb\((\d+), (\d+), (\d+)\)', lambda m: '#%02X%02X%02X' % tuple(map(int, m.groups())), v)


def lay(v):  # split a layered value on top-level commas
    o, d, c = [], 0, ''
    for ch in v:
        d += (ch == '(') - (ch == ')')
        if ch == ',' and not d:
            o.append(c.strip()); c = ''
        else:
            c += ch
    return o + [c.strip()]


def decl(d, first=True):
    """longhands -> compact declarations the composer understands"""
    d = {k: v for k, v in d.items() if not DROP.match(k)}
    o = []
    fam = d.pop('font-family', None)
    if fam:
        o.append('font-family: ' + ('var(--Poppins)' if fam.startswith('Poppins') else fam))
    dflt = {'background-position-x': ('0%', '0px', 'initial'), 'background-position-y': ('0%', '0px', 'initial'), 'background-size': ('auto', 'initial'), 'background-repeat': ('repeat', 'initial')}
    bg = {k: d.pop(k) for k in list(d) if k.startswith('background')}
    if 'background-color' in bg and not (first and bg['background-color'] in ('initial', 'rgba(0, 0, 0, 0)')):
        o.append('background-color: ' + {'initial': 'transparent'}.get(bg['background-color'], bg['background-color']))
    im = bg.get('background-image')
    if im and not (first and im in ('none', 'initial')):
        o.append('background-image: ' + {'initial': 'none'}.get(im, im))
    for k, dv in dflt.items():
        if k in bg and k != 'background-position-y' and not (first and all(x in dv for x in lay(bg[k]))):
            if k == 'background-position-x':
                o.append('background-position: ' + ', '.join(f'{x} {y}' for x, y in zip(lay(bg[k]), lay(bg.get('background-position-y', '0%')) * 9)))
            else:
                o.append(f'{k}: {bg[k]}')
    for p in ('margin', 'padding'):
        for a, b in (('inline-start', 'left'), ('inline-end', 'right'), ('block-start', 'top'), ('block-end', 'bottom')):
            if f'{p}-{a}' in d:
                d[f'{p}-{b}'] = d.pop(f'{p}-{a}')
        ks = [f'{p}-{s}' for s in ('top', 'right', 'bottom', 'left')]
        if all(k in d for k in ks):
            o.append(f'{p}: ' + ' '.join(d.pop(k) for k in ks))
    ks = [f'border-{a}-radius' for a in ('top-left', 'top-right', 'bottom-right', 'bottom-left')]
    if all(k in d for k in ks):
        v = [d.pop(k) for k in ks]; o.append('border-radius: ' + (v[0] if len(set(v)) == 1 else ' '.join(v)))
    for s in ('top', 'right', 'bottom', 'left'):
        w, st, c = (d.pop(f'border-{s}-{x}', None) for x in ('width', 'style', 'color'))
        if w or st:
            if st in ('none', None, 'initial') or w in ('0px',):
                if not first:
                    o.append(f'border-{s}: 0px none')
            else:
                o.append(f'border-{s}: {w} {st} {c}')
    if 'row-gap' in d and 'column-gap' in d:
        r, c = d.pop('row-gap'), d.pop('column-gap'); o.append('gap: ' + (r if r == c else f'{r} {c}'))
    if 'flex-grow' in d or 'flex-basis' in d:
        o.append(f"flex: {d.pop('flex-grow', '0')} {d.pop('flex-shrink', '1')} {d.pop('flex-basis', 'auto')}")
    if 'overflow-x' in d:
        x, y = d.pop('overflow-x'), d.pop('overflow-y', None); o.append(f'overflow: {x}' if x == y else f'overflow-x: {x}')
    if 'grid-column-start' in d:
        o.append(f"grid-column: {d.pop('grid-column-start')} / {d.pop('grid-column-end', 'auto')}")
    if 'text-decoration-line' in d:
        o.append(f"text-decoration: {d.pop('text-decoration-line')}")
    if 'transition-property' in d:
        a, b, c = (lay(d.pop('transition-' + k, 'ease')) for k in ('property', 'duration', 'timing-function'))
        o.append('transition: ' + ', '.join(f'{x} {b[i % len(b)]} {c[i % len(c)]}' for i, x in enumerate(a)))
    wm, ws = d.pop('text-wrap-mode', None), d.pop('text-wrap-style', None)
    if wm == 'nowrap':
        o.append('white-space: nowrap')
    if wm != 'nowrap' and ws and ws not in ('initial', 'auto'):
        o.append(f'text-wrap: {ws}')
    o += [f'{k}: {v}' for k, v in d.items() if v != '' and not (first and v == 'initial')]
    return rgba('; '.join(o)) + ('; ' if o else '')


def media(parts, reset=''):
    """[base, <=1000, <=680] declaration strings -> css"""
    return reset + parts[0] + ''.join(f'@media(--{b}){{{x}}} ' for b, x in (('tablet', parts[1]), ('mobile', parts[2])) if x)


def small(d, tag=''):
    """<=480 only: page css, hooked with a data-oph attribute"""
    css = decl(d, False)
    if not css.strip():
        return []
    css = ' '.join(x.strip() + ' !important;' for x in split_decl(css))
    k = O.small.setdefault(tag + css, f's{len(O.small) + 1}')
    return [('data-oph', k)]


def split_decl(css):
    o, d, c = [], 0, ''
    for ch in css:
        d += (ch == '(') - (ch == ')')
        if ch == ';' and not d:
            if c.strip():
                o.append(c)
            c = ''
        else:
            c += ch
    return o + ([c] if c.strip() else [])


# ---------------------------------------------------------------- icons
def data_uri(v):
    a = {'fill': v['fill'], 'stroke': v['stroke'], 'stroke-width': v['sw'].replace('px', ''), 'stroke-linecap': v['cap'], 'stroke-linejoin': v['join']}
    body = re.sub(r' (?:data-[\w-]+|class)="[^"]*"', '', v['inner']).replace('currentColor', v['color'])
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v["vb"]}" ' + ' '.join(f'{k}="{x}"' for k, x in a.items()) + f'>{body}</svg>'
    return "url('data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode() + "')"


def icon_leaf(n):
    return 'svg' in n or (len(n.get('kids', [])) == 1 and 'svg' in n['kids'][0])


CON = 'position: static; top: auto; left: auto; width: auto; height: auto; opacity: 1; border-radius: 0px; mix-blend-mode: normal; '


def pseudo(n, where, con):
    """an icon (or an icon in a badge) as ::before / ::after; returns (rules per bucket)"""
    svg = n if 'svg' in n else n['kids'][0]
    w, h = svg['c']['width'], svg['c']['height']
    out = []
    for i in range(3):
        d = {k: v for k, v in n['st']['self'][i].items() if k not in INH and k != 'overflow-x' and k != 'overflow-y'}
        s = decl(d, i == 0)
        if i == 0:
            if n is svg:
                s = (CON if con else '') + 'content: ""; ' + ('' if 'display' in d else 'display: inline-block; ') + s
                if 'height' not in d:
                    s += f'aspect-ratio: {n["svg"]["vb"].split()[2]} / {n["svg"]["vb"].split()[3]}; '
                s += f'background-image: {data_uri(svg["svg"])}; background-position: center center; background-size: 100% 100%; background-repeat: no-repeat; '
            else:
                s = (CON if con else '') + 'content: ""; box-sizing: border-box; ' + s
                if n['cls'] == 'gx':
                    s += f'box-sizing: content-box; width: {w}; height: {h}; background-origin: content-box; transition: transform 200ms ease; '
                    s += f'background-image: {data_uri(svg["svg"])}; background-position: left bottom; background-size: {w} {h}; background-repeat: no-repeat; '
                else:
                    s += f'background-image: {data_uri(svg["svg"])}; background-position: center center; background-size: {w} {h}; background-repeat: no-repeat; transition: transform {EASE}; '
        out.append(s)
    return [f'&::{where}{{{x}}} ' if x.strip() else '' for x in out]


# ---------------------------------------------------------------- text
def clean(h):
    def tag(m):
        t = m.group(2).replace('small', 'span')   # the site strips <small>
        if m.group(1):
            return f'</{t}>'
        a = re.search(r' href="([^"]*)"', m.group(3) or '')
        return f'<{t}' + (f' href="{a.group(1)}"' if a and t == 'a' else '') + '>'
    return re.sub(r'\s+', ' ', re.sub(r'<(/?)([a-z]+)((?: [^>]*)?)>', tag, h)).strip()


def merged(n):
    """all kids are inline text (chips, badge in a cell, term + text): one widget"""
    ks = n.get('kids')
    if not ks:
        return None
    core = [k for k in ks if not ('svg' in k)]
    if not core or not all('text' in k or ('html' in k and k['tag'] in INLINE) for k in core):
        return None
    if n['tag'] not in ('p', 'td', 'th', 'li', 'div', 'b', 'h3', 'dd') or len(ks) - len(core) > 1:
        return None
    if len(ks) != len(core) and 'svg' not in ks[0] and 'svg' not in ks[-1]:
        return None
    return core


def inline_css(inl_top, wrapped=False):
    """styles for inline tags: [(tag, node, path)] -> nested rules per bucket"""
    seen = {}
    for tag, node, path in inl_top:
        r = []
        for i in range(3):
            d = dict(node['st']['self'][i])
            s = decl(d, i == 0)
            if i == 0 and tag in ('b', 'strong') and 'font-weight' not in d:
                s += f'font-weight: {node["c"]["font-weight"]}; '
            r.append(s)
        seen.setdefault(tag, []).append((r, path))
    out = ['', '', '']
    for tag, rs in seen.items():
        same = all(r == rs[0][0] for r, _ in rs) and not (wrapped and tag == 'span')
        for r, path in (rs[:1] if same else rs):
            sel = f'& {tag}' if same else f'& > {path}'
            for i in range(3):
                if r[i].strip():
                    out[i] += f'{sel}{{{r[i]}}} '
        if tag == 'a':
            out[0] += f'& a{{transition: color {EASE};}} & a:hover{{color: ' + ('#FFFFFF' if any('156, 216' in r[0] or '9CD8F6' in r[0] for r, _ in rs) else '#023B5C') + ';} '
    return out


def paths(nodes, prefix=''):
    """flat inline list of a leaf (document order, nested allowed) -> css paths by re-parsing its html"""
    return nodes


def inline_list(h, inl, prefix=''):
    """pair the inline nodes with their css path in html h"""
    out, stack, cnt, it = [], [], [{}], iter(inl)
    for m in re.finditer(r'<(/?)([a-z]+)[^>]*>', h):
        t = m.group(2)
        if t == 'br':
            continue
        if m.group(1):
            stack.pop(); cnt.pop(); continue
        c = cnt[-1]; c[t] = c.get(t, 0) + 1
        stack.append(f'{t}:nth-of-type({c[t]})'); cnt.append({})
        out.append((t, next(it), prefix + ' > '.join(stack)))
    return out


def inherit(ctx, n):
    """declared inherited properties, per bucket, as cumulative dicts"""
    new = []
    for i in range(4):
        d = dict(ctx[i])
        for j in range(i + 1):
            for k, v in n['st']['self'][j].items():
                if k in INH and v == 'initial' and k.startswith('text-wrap'):
                    d[k] = 'wrap' if k.endswith('mode') else 'auto'
                elif k in INH and v != 'initial':
                    d[k] = v
        if i and n['st']['self'][i] == {}:
            pass
        new.append(d)
    return new


def text_css(ctx, n, extra_drop=()):
    c = inherit(ctx, n); out = []
    for i in range(3):
        own = {k: v for k, v in n['st']['self'][i].items() if k not in INH and k not in extra_drop}
        t = c[0] if i == 0 else {k: v for k, v in c[i].items() if c[i - 1].get(k) != v}
        if i == 0:
            t = {k: v for k, v in t.items() if not (k == 'text-wrap-mode' and v != 'nowrap') and not (k == 'text-wrap-style' and v == 'auto')}
            t['font-weight'] = n['c']['font-weight']; t['font-style'] = n['c']['font-style']
            t.setdefault('letter-spacing', 'normal')
            if n['c']['text-align'] not in ('start', 'left') or n['tag'] in ('th', 'td'):
                t['text-align'] = n['c']['text-align'].replace('start', 'left')
            if t['font-style'] == 'normal':
                t.pop('font-style')
            own.setdefault('margin-top', '0px'); own.setdefault('margin-right', '0px'); own.setdefault('margin-bottom', '0px'); own.setdefault('margin-left', '0px')
        out.append(decl({**t, **own}, i == 0))
    return out


ROLE = {'ul': 'list', 'ol': 'list', 'li': 'listitem', 'table': 'table', 'thead': 'rowgroup', 'tbody': 'rowgroup', 'tr': 'row', 'td': 'cell'}
DISP = {'table': 'table', 'thead': 'table-header-group', 'tbody': 'table-row-group', 'tr': 'table-row', 'td': 'table-cell', 'th': 'table-cell'}


def attrs(n, extra=(), head=False):
    a = list(extra)
    if n['tag'] in ROLE:
        a.append(('role', ROLE[n['tag']]))
    if n['tag'] == 'th':
        a.append(('role', 'columnheader' if head else 'rowheader'))
    if 'data-l' in n['attrs']:
        a.append(('data-l', n['attrs']['data-l']))
    return a


def cfg_attrs(cfg, a):
    if a:
        cfg['attributes'] = [{'key': k, 'value': v} for k, v in a]
    return cfg


def states(n, con=False):
    """the design's own :hover, ::before, ::after"""
    out = ['', '', '']
    for st, sel in (('hover', '&:hover'), ('before', '&::before'), ('after', '&::after')):
        for i in range(3):
            d = {k: v for k, v in n['st'][st][i].items() if k != 'box-sizing' and not (st == 'hover' and k.startswith('text-decoration'))}
            if not d or (st != 'hover' and 'content' not in n['st'][st][0] and not any('content' in x for x in n['st'][st])):
                continue
            s = decl(d, i == 0 and st != 'hover')
            if i == 0 and st != 'hover' and con:
                base = CON.replace('position: static; ', '') if 'position' in d else CON
                s = ''.join(x + '; ' for x in base.strip('; ').split('; ') if x.split(':')[0] not in d) + s
            if s.strip():
                out[i] += f'{sel}{{{s}}} '
    return out


def add(a, b):
    return [x + y for x, y in zip(a, b)]


# ---------------------------------------------------------------- hover effects added to the design
SH = 'box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.12), 0px 34px 60px -30px rgba(3,59,92,0.42);'
T = f'transition: transform {EASE}, box-shadow {EASE}, background-color {EASE}; '
LINKROW = T + '&:hover{transform: translateX(4px);} '


def hover(n, par):
    c, pc, t = n['cls'].split(), (par or {}).get('cls', '').split(), n['tag']
    if t == 'tr' and par['tag'] == 'tbody':
        return f'transition: background-color {EASE}; &:hover{{background-color: #F3F9FD;}} '
    if 'btn' in c:
        return ('&:hover{transform: translateY(-2px);} &:hover::after{transform: translateX(3px);} ', 'transform')
    if 'ss' in c:
        return T + '&:hover{transform: translateY(-5px); background-color: #FFFFFF; box-shadow: inset 0px 0px 0px 1.5px #FFFFFF, 0px 0px 0px 1px rgba(3,103,161,0.12), 0px 30px 54px -22px rgba(2,40,66,0.34);} '
    if 'pc' in c:
        return T + '&:hover{transform: translateY(-6px); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.16), 0px 38px 64px -22px rgba(3,59,92,0.46);} &:hover::after{transform: translateX(5px);} '
    if 'sv8' in pc:
        return f'transition: background-color {EASE}; &:hover{{background-color: #F1F8FD;}} &::before{{transition: transform {EASE};}} &:hover::before{{transform: translateY(-4px) scale(1.08);}} '
    if 'g4d' in pc:
        return f'&::before{{transition: transform {EASE};}} &:hover::before{{transform: translateY(-4px) scale(1.15);}} '
    if 'eyz' in pc or 'card' in c and 'rs' not in c and 're3' not in pc and 'sv8' not in c and 'cod' not in c and not any(k.get('tag') == 'table' for k in n.get('kids', [])):
        return T + '&:hover{transform: translateY(-4px); ' + SH + '} '
    if 'fx' in c:
        return f'transition: transform {EASE}, box-shadow {EASE}; '
    if 'dr' in c:
        return '&:hover > :last-child{transform: translateY(-3px); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.14), 0px 24px 44px -22px rgba(3,59,92,0.42);} '
    if 'nb' in c:
        return f'transition: background-color {EASE}, color {EASE}; '
    if 'st6' in pc or 're3' in pc:
        k = '& > :first-child' if 'st6' in pc else '& > :first-child > :first-child > :first-child'
        return '&:hover > ' + k[4:] + '{background-color: #0367A1; color: #FFFFFF;} '
    if ('cod' in [x for x in GP[-3].get('cls', '').split()] if len(GP) > 2 else False) and t == 'li' or 'chp' in c:
        return f'& > span{{transition: background-color {EASE}, color {EASE};}} ' + ('& > span:hover' if 'chp' in c else '&:hover > span') + '{background-color: #0367A1; color: #FFFFFF;} '
    if t == 'li':
        return LINKROW
    if 'rs' in pc and t == 'p':
        return f'transition: background-color {EASE}; &:hover{{background-color: #F6FBFE;}} '
    if 'gn' in pc:
        return f'& > h3{{transition: color {EASE};}} &:hover > h3{{color: #0367A1;}} '
    if 'spl' in c or (par or {}).get('cls') == 'g rtg' and 'pad' in c:
        return T + '&:hover{transform: translateY(-4px); box-shadow: 0px 34px 60px -26px rgba(2,40,66,0.55);} '
    if set(c) & {'hh', 'p3w', 'p6'}:
        return f'overflow: hidden; border-radius: {n["kids"][0]["st"]["self"][0].get("border-top-left-radius", "0px")}; & > img{{transition: transform 0.7s cubic-bezier(0.2,0,0,1);}} &:hover > img{{transform: scale(1.04);}} '
    if set(c) & {'p2', 'p4', 'p5', 'p8'}:
        return f'transition: transform {EASE}, box-shadow {EASE}; &:hover{{transform: translateY(-5px); box-shadow: 0px 34px 60px -28px rgba(3,59,92,0.5);}} '
    return ''


GP = []


def label(n):
    t = re.sub('<[^>]+>', ' ', n.get('html', '')) or ''.join(k.get('text', '') for k in n.get('kids', []))
    return html.unescape(t).strip()[:34]


# ---------------------------------------------------------------- nodes
def conv(n, ctx, par=None, head=False, kind=None, extra_css='', extra_attrs=(), extra_cfg=None):
    GP.append(n)
    try:
        return _conv(n, ctx, par, head, kind, extra_css, extra_attrs, extra_cfg)
    finally:
        GP.pop()


def _conv(n, ctx, par, head, kind, extra_css, extra_attrs, extra_cfg):
    S, tag, c = SEC[0], n['tag'], n['cls'].split()
    if 'text' in n:
        raise SystemExit('bare text ' + n['text'])
    if tag in SPECIAL:
        return SPECIAL[tag](n, ctx, par)
    if 'fqs' in c:
        return fqs(n, ctx)
    hv = hover(n, par)
    if 'btn' in c and tag == 'a':
        return button(n, ctx, hv)
    if tag == 'img':
        key = n['attrs'].get('src', '')
        k = next((x for x in M if x in IMG.get(key, key)), None)
        p = [decl(n['st']['self'][i], i == 0) for i in range(3)]
        return O.el('e-image', f'{S} - Image', cfg=cfg_attrs({'image': {'src': {'id': M[k]['id'], 'alt': n['attrs'].get('alt', '')}, 'size': 'full'}}, small(n['st']['self'][3])),
                    css=media(p, 'max-width: none; ') + (hv or '') + extra_css, node=n)
    core = merged(n)
    icons = [k for k in n.get('kids', []) if 'st' in k and icon_leaf(k)]
    if 'html' in n or core:
        ic = icons[0] if icons else None
        if 'html' in n:
            h, inl = clean(n['html']), n['inl']
        else:
            h, inl = '', []
            sep = ' '
            for k in core:
                if 'text' in k:
                    h += html.escape(k['text'], False) + sep
                else:
                    h += f'<{k["tag"].replace("small", "span")}' + (f' href="{k["attrs"]["href"]}"' if 'href' in k['attrs'] else '') + f'>{clean(k["html"])}</{k["tag"].replace("small", "span")}>' + sep
                    inl += [k] + k['inl']
            h = h.strip()
        p = text_css(ctx, n)
        disp = n['c']['display']
        only = core and len(core) == 1 and 'html' in core[0] and ic     # icon + one text: the text's own style goes on the widget
        if only:
            k = core[0]
            p = text_css(inherit(ctx, n), k); own = [decl({a: b for a, b in n['st']['self'][i].items() if a not in INH}, i == 0) for i in range(3)]
            p = add(p, own)
            h = clean(k['html']); inl = k['inl']
            if '<' in h:
                h = f'<span>{h}</span>'
                rules = inline_list(h, [dict(k, st={'self': [{}, {}, {}, {}]})] + inl)
                rules = [(t, x, q) for t, x, q in rules[1:]]
                # chips / terms inside the wrapper: address them through it
                q = inline_css(rules, True); q = [x.replace('& > span:nth-of-type(1) > ', '& > span > ') for x in q]
            else:
                q = ['', '', '']
        else:
            q = inline_css(inline_list(h, inl))
        dsp = '' if 'display' in n['st']['self'][0] else (f'display: {DISP[tag]}; ' if tag in DISP else '')
        if tag in ('td', 'th') and 'vertical-align' not in n['st']['self'][0]:
            dsp += 'vertical-align: middle; '
        st = states(n)
        ps = pseudo(ic, 'before' if n['kids'][0] is ic else 'after', False) if ic else ['', '', '']
        css = media([dsp + p[0] + q[0] + st[0] + ps[0] + (hv if isinstance(hv, str) else ''), p[1] + q[1] + st[1] + ps[1], p[2] + q[2] + st[2] + ps[2]]) + extra_css
        at = small({k: v for k, v in n['st']['self'][3].items()}) + attrs(n, extra_attrs, head)
        if tag in ('h1', 'h2', 'h3'):
            return O.el('e-heading', f'{S} - {label(n) or label(core[0]) if core else label(n)}', cfg=cfg_attrs({'tag': tag, 'title': h}, at), css=css, node=n)
        if tag == 'a' and 'href' in n['attrs']:
            css = css.replace('margin: 0px', 'width: max-content; max-width: 100%; margin: 0px', 1)
            h = f'<a href="{n["attrs"]["href"]}">{h}</a>'
            css += f' & a{{color: inherit; text-decoration: none; transition: color {EASE};}} & a:hover{{color: #023B5C;}}'
        return O.el('e-paragraph', f'{S} - {label(n) or re.sub("<[^>]+>", " ", h).strip()[:34]}', cfg=cfg_attrs({'paragraph': h}, at), css=css, node=n)
    # container
    ctx2 = inherit(ctx, n)
    kids = n.get('kids', [])
    before = kids and 'st' in kids[0] and icon_leaf(kids[0]) and len(kids) > 1 and 'content' not in str(n['st']['before'][0].keys())
    after = kids and 'st' in kids[-1] and icon_leaf(kids[-1]) and len(kids) > 1
    ps = ['', '', '']
    if before:
        ps = add(ps, pseudo(kids[0], 'before', True)); kids = kids[1:]
    if after:
        ps = add(ps, pseudo(kids[-1], 'after', True)); kids = kids[:-1]
    inner = ''
    for k in kids:
        if 'text' in k:   # loose text beside a block
            fake = {'tag': 'p', 'cls': '', 'attrs': {}, 'html': html.escape(k['text'], False), 'inl': [], 'c': dict(n['c'], box=None), 'st': {s: [{}, {}, {}, {}] for s in ('self', 'hover', 'before', 'after')}}
            inner += conv(fake, ctx2, n)
        else:
            inner += conv(k, ctx2, n, head=head or tag == 'thead')
    d = [{k: v for k, v in n['st']['self'][i].items() if k not in INH} for i in range(3)]
    reset = 'min-width: auto; ' if 'min-width' not in d[0] else ''
    if 'width' not in d[0]:
        reset += 'width: auto; '
    if not any(k.startswith('padding') for k in d[0]):
        reset += 'padding: 0px; '
    else:
        for s, l in (('top', 'block-start'), ('right', 'inline-end'), ('bottom', 'block-end'), ('left', 'inline-start')):
            if f'padding-{s}' not in d[0] and f'padding-{l}' not in d[0]:
                d[0][f'padding-{s}'] = '0px'
    if 'position' not in d[0]:
        reset += 'position: static; '
    if 'display' not in d[0]:
        reset += f'display: {DISP.get(tag, "block")}; '
    if tag == 'a':
        reset += 'text-decoration: none; '
    if 'text-align' in n['st']['self'][0]:
        reset += f'text-align: {n["st"]["self"][0]["text-align"]}; '
    if 're3' in (par or {}).get('cls', ''):   # stacking cards: each stops under the site header and the next slides over it (the design does this with a script)
        k = [x for x in par['kids']].index(n) * 14
        d = [{a: b for a, b in x.items() if a not in ('position', 'top', 'min-height')} for x in d]
        reset += f'position: sticky; top: min({104 + k}px, 100vh - 602px); min-height: min(586px, 100vh - 148px); @media(--tablet){{position: relative; top: auto; min-height: 0px;}} '
    p = [decl(d[i], i == 0) for i in range(3)]
    p = [x + (f'text-align: {n["st"]["self"][i]["text-align"]}; ' if i and 'text-align' in n['st']['self'][i] else '') for i, x in enumerate(p)]
    st = states(n, True)
    css = media([reset + p[0] + st[0] + ps[0] + (hv or ''), p[1] + st[1] + ps[1], p[2] + st[2] + ps[2]]) + extra_css
    cfg = dict(extra_cfg or {})
    if tag == 'section':
        cfg['tag'] = 'section'
    if tag == 'a':
        cfg['link'] = {'destination': n['attrs']['href']}
    if n.get('id'):
        cfg['_cssid'] = n['id']
    name = {'section': 'Section', 'ul': 'List', 'ol': 'Steps', 'li': 'Item', 'table': 'Table', 'tr': 'Row', 'thead': 'Head', 'tbody': 'Rows', 'a': 'Card link'}.get(tag, 'Card' if set(c) & {'card', 'gl', 'pc', 'gp'} else 'Photo' if set(c) & {'hh', 'p3w', 'p6'} else 'Block')
    return O.el(kind or 'e-div-block', f'{S} - {name}', inner, cfg_attrs(cfg, small(n['st']['self'][3]) + attrs(n, extra_attrs)) or None, css, node=n)


def button(n, ctx, hv, kind='e-button'):
    txt = html.unescape(re.sub('<[^>]+>', '', n.get('html', ''))) or next(k['text'] if 'text' in k else label(k) for k in n['kids'] if 'text' in k or 'html' in k)
    p = text_css(ctx, n); st = states(n)
    ar = next((k for k in n.get('kids', []) if 'st' in k and icon_leaf(k)), None)
    ps = pseudo(ar, 'after', False) if ar else ['', '', '']
    base = p[0].replace('background 200ms cubic-bezier(0.2, 0, 0, 1)', f'background-color {EASE}, transform {EASE}').replace('box-shadow 200ms cubic-bezier(0.2, 0, 0, 1)', f'box-shadow {EASE}')
    base = re.sub(r'text-align: \w+; ?', '', base) + f'text-align: {n["c"]["text-align"].replace("start", "left")}; width: ' + ('100%; ' if kind != 'e-button' else 'max-content; max-width: 100%; ')
    if kind != 'e-button':   # label centred, arrow at the right end (the design does it with a stretched span)
        base = base.replace('justify-content: space-between', 'justify-content: center').replace('padding: 8px 10px 8px 52px', 'padding: 8px 62px 8px 52px') + 'position: relative; '
        ps[0] = ps[0].replace('&::after{', '&::after{position: absolute; right: 10px; top: calc(50% - 19px); ')
    css = media([base + st[0] + ps[0] + hv[0], p[1] + st[1] + ps[1], p[2] + st[2] + ps[2]])
    cfg = {'text': txt}
    if kind == 'e-button':
        cfg['link'] = {'destination': n['attrs']['href']}
    return O.el(kind, f'{SEC[0]} - Button {txt[:24]}', cfg=cfg_attrs(cfg, small(n['st']['self'][3])), css=css, node=n)


# ---------------------------------------------------------------- FAQ and form
def fqs(n, ctx):
    """<div class=fqs><details>... -> native accordion"""
    items = ''
    ctx2 = inherit(ctx, n)
    for i, d in enumerate(n['kids']):
        c3 = inherit(ctx2, d); s, a = d['kids']
        p = text_css(c3, s); st = states(s)
        q, ans = s['html'], a
        own = [decl({k: v for k, v in s['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
        t = [text_css(c3, dict(s, st={**s['st'], 'self': [{k: v for k, v in s['st']['self'][j].items() if k in INH} for j in range(4)]}))[j] for j in range(3)]
        title = O.el('e-accordion-item-title', f'FAQ - Question slot {i + 1}', O.el('e-paragraph', f'FAQ - Question {i + 1}', cfg={'paragraph': clean(q)}, css=media([t[0] + f'transition: color {EASE}; ', t[1], t[2]])), css='width: auto; min-width: 0px; flex: 1 1 auto; padding: 0px;')
        header = O.el('e-accordion-item-header', f'FAQ - Header {i + 1}', title, cfg=cfg_attrs({}, small(s['st']['self'][3])) or None, css=media([own[0] + st[0] + '&:hover p{color: #0367A1;} ', own[1], own[2]]))
        pa = text_css(c3, ans)
        body = O.el('e-accordion-item-content', f'FAQ - Answer slot {i + 1}', O.el('e-paragraph', f'FAQ - Answer {i + 1}', cfg=cfg_attrs({'paragraph': clean(ans['html'])}, small(ans['st']['self'][3])), css=media(pa)), css='padding: 0px; min-width: 0px;')
        dd = [decl({k: v for k, v in d['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
        items += O.el('e-accordion-item', f'FAQ - Item {i + 1}', header + body, css=media(['padding: 0px; ' + dd[0] + f'transition: box-shadow {EASE}; &:hover{{box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.12), 0px 20px 40px -26px rgba(3,59,92,0.4);}} &[open] > summary::after{{transform: rotate(45deg);}} ', dd[1], dd[2]]), node=d)
    dd = [decl({k: v for k, v in n['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
    return O.el('e-accordion', 'FAQ - Accordion', items, cfg=cfg_attrs({'default_state': 'first_expanded', 'max_expanded': 'multiple', 'show_icon': False, 'faq_schema': True}, small(n['st']['self'][3])),
                css=media(['box-sizing: border-box; ' + dd[0], dd[1], dd[2]]), node=n)


FIELD = f'transition: box-shadow {EASE}, background-color {EASE}; &:hover{{box-shadow: inset 0px 0px 0px 1px rgba(3,103,161,0.6);}} &:focus{{background-color: #FFFFFF; box-shadow: inset 0px 0px 0px 2px #0367A1; outline: none;}} '
DESC = {'name': 'Full name of the person asking for the audit.', 'practice': 'Name of the medical practice.', 'email': 'Work email address.', 'phone': 'Phone number with area code.', 'collection': 'Monthly collection range of the practice.',
        'ar': 'Total accounts receivable of the practice, in dollars.', 'message': 'Anything the billing team should know. No patient information.'}


def form(n, ctx, par):
    ctx = inherit(ctx, n); S = 'Audit form'

    def field(l, cx):
        lab, f = l['kids'][0]['text'], l['kids'][1]; nm = f['attrs']['name']; cid = 'audit-' + nm
        cx2 = inherit(cx, l); t = text_css(cx, l)
        fake = {'tag': 'span', 'cls': '', 'attrs': {}, 'c': l['c'], 'st': {'self': [{}] * 4}}
        lb = O.el('e-form-label', f'{S} - {lab} label', cfg={'text': lab, 'input-id': cid}, css='display: block; ' + text_css(cx2, fake)[0])
        s = text_css(cx2, f)[0] + 'border: 0px none; ' + FIELD
        ds = {'webmcp-param-description': DESC[nm]}
        if f['tag'] == 'input':
            w = O.el('e-form-input', f'{S} - {lab}', cfg={'type': {'email': 'email', 'tel': 'tel'}.get(f['attrs'].get('type'), 'text'), 'placeholder': '', 'required': 'required' in f['attrs'], 'autocomplete': True, '_cssid': cid, **ds}, css='height: 48px; ' + s, node=f)
        elif f['tag'] == 'select':
            w = O.el('e-form-select', f'{S} - {lab}', cfg={'name': cid, '_cssid': cid, 'options': [{'key': x, 'value': y} if x else {'key': y, 'value': ''} for x, y in ((a, b) if a else ('', b) for a, b in f['options'])], 'required': False, **ds}, css='height: 48px; ' + s, node=f)
        else:
            w = O.el('e-form-textarea', f'{S} - {lab}', cfg={'placeholder': '', 'rows': 3, 'required': False, 'resizable': True, '_cssid': cid, **ds}, css=s, node=f)
        dd = [decl({k: v for k, v in l['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
        return O.el('e-div-block', f'{S} - {lab} field', lb + w, css=media(['padding: 0px; min-width: 0px; width: auto; ' + dd[0], dd[1], dd[2]]))
    g, msg, sms, sub, _ = n['kids']
    dd = [decl({k: v for k, v in g['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
    kids = O.el('e-div-block', f'{S} - Fields', ''.join(field(l, inherit(ctx, g)) for l in g['kids']), css=media(['padding: 0px; min-width: 0px; width: 100%; ' + dd[0], dd[1], dd[2]]), node=g)
    kids += field(msg, ctx)
    box, span = sms['kids']; cx = inherit(ctx, sms)
    q = inline_css(inline_list(clean(span['html']), span['inl']))
    dd = [decl({k: v for k, v in sms['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
    kids += O.el('e-div-block', f'{S} - SMS consent', O.el('e-form-checkbox', f'{S} - SMS checkbox', cfg=cfg_attrs({'name': 'sms-consent', 'value': 'Yes, SMS messages are fine', 'required': False, 'checked': False, '_cssid': 'audit-sms', 'webmcp-param-description': 'Tick only if the person agrees to receive SMS messages from MedCare MSO.'},
                                                                                                                         [('aria-label', 'I agree to receive SMS messages from MedCare MSO')]),
                                                                css='width: 20px; height: 20px; flex: none; margin: 1px 0px 0px 0px; accent-color: #0367A1; cursor: pointer; border: 1px solid #767676; border-radius: 3px; background-color: #FFFFFF; transition: border-color 0.2s cubic-bezier(0.2,0,0,1), background-color 0.2s cubic-bezier(0.2,0,0,1); &:hover{border-color: #0367A1;} &:checked{background-color: #0367A1; border-color: #0367A1;}')
                 + O.el('e-form-label', f'{S} - SMS text', cfg={'text': clean(span['html']), 'input-id': 'audit-sms'}, css='display: block; cursor: pointer; ' + text_css(cx, span)[0] + 'flex: 1 1 0%; ' + q[0]),
                 css=media(['padding: 0px; min-width: 0px; width: 100%; ' + dd[0], dd[1], dd[2]]), node=sms)
    kids += button(sub, ctx, hover(sub, n), 'e-form-submit-button')
    F = 'font-family: var(--Poppins); font-size: 15px; line-height: 1.6; margin: 0px; '
    kids += O.el('e-form-success-message', f'{S} - Success', O.el('e-paragraph', f'{S} - Success text', cfg={'paragraph': 'Thank you. We have your request, and a member of our team will get in touch with you in 12 hours.'}, css=F + 'font-weight: 500; color: #3A5518;'),
                 css='margin-top: 18px; padding: 16px 18px; border-radius: 12px; background-color: #EEF6E3; text-align: left;')
    kids += O.el('e-form-error-message', f'{S} - Error', O.el('e-paragraph', f'{S} - Error text', cfg={'paragraph': 'Something went wrong. Please check the fields and try again, or call 800-640-6409.'}, css=F + 'color: #B3261E;'),
                 css='margin-top: 18px; padding: 16px 18px; border-radius: 12px; background-color: #FDECEA; text-align: left;')
    dd = [decl({k: v for k, v in n['st']['self'][j].items() if k not in INH}, j == 0) for j in range(3)]
    sender = {'from': 'email@medcaremso.com', 'from-name': 'MedCare MSO', 'send-as': 'html', 'message': '[all-fields]'}
    return O.el('e-form', f'{S}', kids, cfg={'form-name': 'Ophthalmology Free Billing Audit', 'actions-after-submit': ['collect-submissions', 'email'],
                                            'email': {'to': ['mkamran@medcaremso.com', 'fashraf@medcaremso.com', 'ujamil@medcaremso.com'], 'subject': 'Ophthalmology Billing Services - Free Billing Audit Request', **sender},
                                            'webmcp-expose': True, 'webmcp-tool-name': 'request_ophthalmology_billing_audit', 'webmcp-tool-description': 'Requests a free ophthalmology billing audit from MedCare MSO. Do not include patient information.'},
                css=media(['display: block; min-width: 0px; ' + dd[0], dd[1], dd[2]]), node=n)


def quote(n, ctx, par):
    return _box(dict(n, tag='div'), ctx, par)


def _box(n, ctx, par):
    return conv(n, ctx, par)


SPECIAL = {'form': form, 'blockquote': quote}
IMG = {}


def build(tree, imgs):
    global O
    O = Out(); IMG.update(imgs)
    pg, main = tree['pg'], tree['main']
    ctx = inherit([{}] * 4, pg); ctx = inherit(ctx, main)
    body = ''
    for name, s in zip(SECTIONS, main['kids']):
        SEC[0] = name; body += conv(s, ctx, main)
    st = pg['st']['self'][0]
    H = tree['foot']
    css = (f'position: relative; isolation: isolate; box-sizing: border-box; width: 100%; min-width: 0px; padding: 0px; display: block; overflow-x: clip; background-color: #FFFFFF; background-image: {rgba(st["background-image"])}; '
           f'background-size: 100% calc(100% + {H}px); background-position: 0px -80px; background-repeat: no-repeat; ')
    return O.el('e-div-block', 'Ophthalmology page', body, cfg_attrs({}, [('data-oph', 'page')]), css)


def page_css():
    return ('/* Ophthalmology billing services: what the widgets cannot hold themselves */\n'
            'html{scroll-behavior:smooth}\n@media (max-width:480px){\n' + '\n'.join(f'[data-oph~={k}]{{{re.sub("^[a-z]*#", "", c)}}}' for c, k in O.small.items()) + '\n}\n'
            '@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}[data-oph=page] *{transition:none!important}}\n')
