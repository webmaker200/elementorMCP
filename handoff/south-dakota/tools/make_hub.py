"""Render the South Dakota six-step billing hub diagram (same style as the Kansas KanCare steps image) to HTML.
usage: python3 make_hub.py out.html   then capture #c with a transparent background and save as WebP."""
import math, sys
B, G, N = '#0367A1', '#7EB13E', '#13314F'
ICONS = {
    'audit': "<path d='M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z'/><path d='M14 3v6h6'/><circle cx='11' cy='14' r='2.6' stroke='GR'/><path d='M13 16l2 2' stroke='GR'/>",
    'onboard': "<rect x='3' y='4' width='18' height='17' rx='2'/><path d='M3 9h18M8 2v4M16 2v4'/><path d='M8.5 14.5l2.5 2.5 4.5-4.5' stroke='GR'/>",
    'elig': "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4' stroke='GR'/>",
    'code': "<rect x='4' y='3' width='16' height='18' rx='2'/><path d='M10 10l-2.5 2.5L10 15M14 10l2.5 2.5L14 15' stroke='GR'/>",
    'pay': "<rect x='3' y='6' width='18' height='13' rx='2'/><path d='M3 10h18'/><path d='M7 15h4' stroke='GR'/>",
    'report': "<path d='M4 20V10M10 20V4M16 20v-7M22 20H2'/><path d='M4 10l6-4 6 5 5-4' stroke='GR'/>",
}
STEPS = [('01', 'Billing Review<br>and Onboarding', 'audit'), ('02', 'Eligibility and<br>Referral Check', 'elig'), ('03', 'Coding and<br>Charge Capture', 'code'),
         ('04', 'Scrub and Submit', 'onboard'), ('05', 'Post Payments,<br>Audit Takebacks', 'pay'), ('06', 'Denials, A/R<br>and Reporting', 'report')]
W, H = 1100, 960
cx, cy, R, nw, nh = W / 2, H / 2, 355, 350, 112
nodes = lines = ''
for k, (n, t, ic) in enumerate(STEPS):
    c = B if k < 3 else G            # steps 1-3 blue, 4-6 green (as the numbered icons on the left)
    tint = '#EAF5FF' if c == B else '#EEF6E7'
    a = math.radians(-90 + 60 * k)
    x, y = cx + R * math.cos(a), cy + R * math.sin(a)
    lines += f"<line x1='{cx}' y1='{cy}' x2='{x:.0f}' y2='{y:.0f}' stroke='#A9C8DE' stroke-width='3'/>"
    svg = (f"<svg viewBox='0 0 24 24' width='38' height='38' fill='none' stroke='{B}' stroke-width='1.7' stroke-linecap='round' "
           f"stroke-linejoin='round'>{ICONS[ic].replace('GR', G)}</svg>")
    nodes += (f"<div class='node' style='left:{x - nw / 2:.0f}px;top:{y - nh / 2:.0f}px;border-color:{c}'>"
              f"<div class='ic' style='background:{tint}'>{svg}</div>"
              f"<div><div class='st' style='color:{c}'>STEP {n}</div><div class='tt'>{t}</div></div></div>")
html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>
html,body{{margin:0;background:transparent;font-family:Poppins,sans-serif}}
#c{{position:relative;width:{W}px;height:{H}px}} svg.l{{position:absolute;inset:0}}
.halo{{position:absolute;left:{cx-232}px;top:{cy-232}px;width:464px;height:464px;border-radius:50%;background:linear-gradient(160deg,#D6E7F3,#DDEBDD)}}
.ring{{position:absolute;left:{cx-200}px;top:{cy-200}px;width:400px;height:400px;border-radius:50%;border:3px solid #BBD4E6;box-sizing:border-box}}
.core{{position:absolute;left:{cx-178}px;top:{cy-178}px;width:356px;height:356px;border-radius:50%;background:radial-gradient(circle at 40% 30%,#0C78B8,#04548A 70%);
 border:6px solid {G};box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center}}
.core:after{{content:'';position:absolute;inset:16px;border-radius:50%;border:1px solid rgba(255,255,255,.28)}}
.core .a{{font-size:34px;font-weight:600;line-height:1.2}} .core .b{{font-size:26px;font-weight:600;line-height:1.3}}
.core .bar{{width:84px;height:4px;border-radius:2px;background:{G};margin:18px 0 14px}} .core .c{{font-size:17px;opacity:.9}}
.node{{position:absolute;width:{nw}px;height:{nh}px;box-sizing:border-box;background:#fff;border:3px solid;border-radius:20px;display:flex;align-items:center;gap:16px;padding:0 20px}}
.ic{{flex:0 0 64px;height:64px;border-radius:14px;display:flex;align-items:center;justify-content:center}}
.st{{font-size:15px;font-weight:600;letter-spacing:.12em}} .tt{{font-size:20px;font-weight:600;color:{N};line-height:1.25;margin-top:3px;white-space:nowrap}}
</style></head><body><div id='c'><svg class='l' width='{W}' height='{H}'>{lines}</svg>
<div class='halo'></div><div class='ring'></div>
<div class='core'><div class='a'>South Dakota</div><div class='b'>Medical Billing</div><div class='bar'></div><div class='c'>Six Steps</div></div>
{nodes}</div></body></html>"""
open(sys.argv[1], 'w').write(html)
