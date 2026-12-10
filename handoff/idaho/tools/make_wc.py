"""Render the Idaho workers' comp infographic ("lowest of three numbers") to HTML.
usage: python3 make_wc.py out.html   then capture #c with a transparent background and save as WebP.
All labels come from the 'Workers' Comp Pays the Lowest of Three Numbers' copy."""
import sys
B, G, N = '#0367A1', '#7EB13E', '#13314F'


def ico(path, c, s=36):
    return (f"<svg viewBox='0 0 24 24' width='{s}' height='{s}' fill='none' stroke='{c}' stroke-width='1.8' "
            f"stroke-linecap='round' stroke-linejoin='round'>{path}</svg>")


LIST = "<rect x='5' y='3' width='14' height='18' rx='2'/><path d='M9 8h6M9 12h6M9 16h4'/>"
TAG = "<path d='M3 12V4h8l10 10-8 8z'/><circle cx='7.5' cy='8' r='1.5'/>"
PEN = "<path d='M4 20h4L19 9l-4-4L4 16z'/><path d='M13 7l4 4'/>"
GAVEL = "<path d='M14 4l6 6M11 7l6 6M12.5 5.5l-4 4M18.5 11.5l-4 4M10.5 10.5L3 18l3 3 7.5-7.5'/>"
DOWN = "<path d='M12 4v16M5 13l7 7 7-7'/>"

cards = [('Amount of fee schedule', LIST, B), ('Provider’s billed charge', TAG, B), ('Agreed rate in writing', PEN, B)]
cx = [150, 450, 750]
items = ''.join(
    f"<div class='cd' style='left:{x - 135}px'><div class='ic'>{ico(i, c)}</div><div class='t'>{t}</div></div>" for (t, i, c), x in zip(cards, cx))
html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>
html,body{{margin:0;background:transparent;font-family:Poppins,sans-serif;color:{N}}}
#c{{position:relative;width:900px;height:720px}} svg.l{{position:absolute;inset:0}}
.top{{position:absolute;left:150px;top:6px;width:600px;height:74px;border-radius:37px;background:{N};color:#fff;font-size:28px;font-weight:600;
 display:flex;align-items:center;justify-content:center;gap:12px}}
.cd{{position:absolute;top:140px;width:270px;height:210px;box-sizing:border-box;background:#fff;border:3px solid {B};border-radius:22px;
 display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:0 20px;box-shadow:0 16px 36px rgba(19,49,79,.10)}}
.ic{{width:64px;height:64px;border-radius:18px;background:#EAF5FF;display:flex;align-items:center;justify-content:center}}
.t{{font-size:27px;font-weight:600;line-height:1.3}}
.fn{{position:absolute;left:150px;top:400px;width:600px;height:96px;box-sizing:border-box;border-radius:20px;background:{G};color:#fff;
 display:flex;align-items:center;justify-content:center;gap:16px;font-size:31px;font-weight:600;box-shadow:0 16px 36px rgba(126,177,62,.30)}}
.fm{{position:absolute;left:60px;top:560px;width:780px;box-sizing:border-box;border-radius:20px;background:#fff;border:2px dashed {B};padding:22px 26px;
 display:flex;align-items:center;justify-content:center;gap:16px}}
.pill{{padding:16px 22px;border-radius:14px;background:#EAF5FF;color:{B};font-size:25px;font-weight:600;text-align:center;line-height:1.3}}
.x{{font-size:34px;font-weight:700;color:{G}}}
</style></head><body><div id='c'>
<svg class='l' width='900' height='720'>
 <path d='M450 76 V108 H150 V140 M450 108 H750 V140 M450 108 V140' fill='none' stroke='#A9C8DE' stroke-width='3'/>
 <path d='M150 340 V370 H750 V340 M450 340 V400' fill='none' stroke='{G}' stroke-width='3'/>
 <path d='M450 496 V560' fill='none' stroke='#A9C8DE' stroke-width='3' stroke-dasharray='6 6'/>
</svg>
<div class='top'>{ico(GAVEL, '#fff')}Idaho Industrial Commission</div>
{items}
<div class='fn'>{ico(DOWN, '#fff', 40)}The payer pays the lowest</div>
<div class='fm'><div class='pill'>Medicare relative<br>value units</div><div class='x'>×</div><div class='pill'>Idaho's own<br>conversion factors</div></div>
</div></body></html>"""
open(sys.argv[1], 'w').write(html)
