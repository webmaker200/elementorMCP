"""Local HTML preview of pricing.py (no WordPress). Usage: preview.py out.html base-desktop.css fontawesome-svgs-dir"""
import html, os, re, sys
import pricing as p
out, base, fa = sys.argv[1:4]
css, n_ = [], [0]
MQ = {'@media(--tablet)': '@media(max-width:1024px)', '@media(--mobile)': '@media(max-width:767px)'}
late = {'t': [], 'm': []}
def j(d): return ''.join(f'{k}:{v};' for k, v in d.items())
def at(cfg): return ''.join(f' {a["key"]}="{html.escape(a["value"])}"' for a in cfg.get('attributes', []))
def r(n):
    n_[0] += 1; c = f'n{n_[0]}'; g = n['cfg']; t = n['tag']
    for k, d in p.split_css(n['css']).items():
        if k == 'base': css.append(f'.elementor .{c}{{{j(d)}}}')
        elif k in MQ: late['t' if 'tablet' in k else 'm'].append(f'{MQ[k]}{{.elementor .{c}{{{j(d)}}}}}')
        else: css.append(f'.elementor .{c}{k[1:]}{{{j(d)}}}')
    kids = ''.join(r(x) for x in n['kids']); a = at(g); L = g.get('link') or {}
    cl = lambda b: f' class="{b}-base e-con {c}" data-n="{html.escape(n["name"])}"'
    if t in ('e-flexbox', 'e-grid', 'e-div-block'):
        tag = 'a' if L else g.get('tag', 'div'); href = f' href="{L["destination"]}"' if L else ''
        return f'<{tag}{cl(t)}{a}{href}>{kids}</{tag}>'
    if t == 'e-heading': return f'<{g["tag"]}{cl(t)}>{g["title"]}</{g["tag"]}>'
    if t == 'e-paragraph':
        x = g['paragraph']; x = f'<a href="{L["destination"]}" style="color:inherit">{x}</a>' if L else x
        return f'<{g["tag"]}{cl(t)}{a}>{x}</{g["tag"]}>'
    if t == 'e-button': return f'<a{cl(t)}{a} href="{L["destination"]}">{g["text"]}</a>'
    if t == 'e-svg':
        lib, ic = g['svg']['value'].split(); f = f'{fa}/{lib[3:]}/{ic[3:]}.svg'
        if not os.path.exists(f): print('MISSING ICON', g['svg'])
        return f'<div{cl(t)}{a}>{open(f).read().replace("<svg", "<svg width=100% height=100% fill=currentColor", 1) if os.path.exists(f) else ""}</div>'
    if t == 'e-accordion': return f'<div{cl(t)}>{kids.replace("<details", "<details open", 1) if g.get("default_state") == "first_expanded" else kids}</div>'
    m = {'e-accordion-item': 'details', 'e-accordion-item-header': 'summary', 'e-accordion-item-title': 'span', 'e-form': 'form', 'e-form-label': 'label'}
    if t == 'e-form-select': return f'<select{cl(t)}>' + ''.join(f'<option{" selected" if o["value"] == g.get("value") else ""}>{o["key"]}</option>' for o in g['options']) + '</select>'
    if t == 'e-form-input': return f'<input{cl(t)} placeholder="{g.get("placeholder", "")}">'
    if t == 'e-form-textarea': return f'<textarea{cl(t)} rows=5 placeholder="{g.get("placeholder", "")}"></textarea>'
    if t in ('e-form-honeypot', 'e-form-success-message', 'e-form-error-message'): return ''
    if t == 'e-form-submit-button': return f'<button{cl(t)}>{g["text"]}</button>'
    tag = m.get(t, 'div'); return f'<{tag}{cl(t)}{a}>{g.get("text", "")}{kids}</{tag}>'
b = ''.join(r(n) for n in p.page())
open(out, 'w').write('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono&family=Sora:wght@400;600;700&display=swap">'
  '<style>*{box-sizing:border-box}body{margin:0;line-height:1.5}a{text-decoration:none}summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between}details[open]>summary svg{transform:rotate(180deg)}button{border:0}</style><style>'
  + open(base).read() + '</style><style>' + ''.join(css + late['t'] + late['m']) + '</style><div class=elementor>' + b + '</div>')
