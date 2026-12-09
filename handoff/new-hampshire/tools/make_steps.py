"""Render the NH Medicaid care-management steps illustration (5 nodes on a winding path) to HTML.
usage: python3 make_steps.py out.html   then capture #c with a transparent background and save as WebP."""
import sys
B, G, N = '#0367A1', '#7EB13E', '#13314F'
ICONS = {
    'enroll': "<rect x='4' y='3' width='16' height='18' rx='2'/><path d='M8 8h8M8 12h5'/><circle cx='15.5' cy='16' r='2.5' stroke='GR'/>",
    'cred': "<circle cx='12' cy='8' r='4'/><path d='M8.5 12.5L7 21l5-2.5 5 2.5-1.5-8.5' stroke='GR'/>",
    'verify': "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4' stroke='GR'/>",
    'send': "<path d='M4 12l16-8-6 16-3-7z'/><path d='M11 13l9-9' stroke='GR'/>",
    'appeal': "<path d='M20 11a8 8 0 1 1-2.3-5.7'/><path d='M20 4v5h-5' stroke='GR'/>",
}
STEPS = [('1', 'Enroll with<br>NH Medicaid', 'enroll'), ('2', 'Credential with<br>three plans', 'cred'), ('3', 'Verify the plan<br>before the visit', 'verify'),
         ('4', 'Send to the<br>right payer', 'send'), ('5', 'Correct and<br>appeal in time', 'appeal')]
W, H, nw, nh, gap = 640, 1000, 370, 132, 50
xs = [40, 230, 40, 230, 40]
nodes, pts = '', []
for k, (n, t, ic) in enumerate(STEPS):
    c = B if k % 2 == 0 else G
    tint = '#EAF5FF' if c == B else '#EEF6E7'
    x, y = xs[k], 40 + k * (nh + gap)
    pts.append((x + nw / 2, y + nh / 2))
    svg = (f"<svg viewBox='0 0 24 24' width='40' height='40' fill='none' stroke='{B}' stroke-width='1.7' stroke-linecap='round' "
           f"stroke-linejoin='round'>{ICONS[ic].replace('GR', G)}</svg>")
    nodes += (f"<div class='node' style='left:{x}px;top:{y}px;border-color:{c}'><div class='num' style='background:{c}'>{n}</div>"
              f"<div class='ic' style='background:{tint}'>{svg}</div><div class='tt'>{t}</div></div>")
path = f"M{pts[0][0]} {pts[0][1]} " + ' '.join(f"C{a[0]+150} {a[1]+40}, {b[0]+150 if b[0] < a[0] else b[0]-150} {b[1]-40}, {b[0]} {b[1]}" for a, b in zip(pts, pts[1:]))
html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>
html,body{{margin:0;background:transparent;font-family:Poppins,sans-serif}}
#c{{position:relative;width:{W}px;height:{H}px}} svg.l{{position:absolute;inset:0}}
.blob{{position:absolute;left:60px;top:90px;width:520px;height:820px;border-radius:260px;background:linear-gradient(170deg,#EAF5FF,#E4F1E2)}}
.node{{position:absolute;width:{nw}px;height:{nh}px;box-sizing:border-box;background:#fff;border:3px solid;border-radius:22px;display:flex;align-items:center;gap:16px;
 padding:0 22px 0 30px;box-shadow:0 14px 30px rgba(15,45,78,.10)}}
.num{{position:absolute;left:-20px;top:-18px;width:46px;height:46px;border-radius:50%;color:#fff;font-weight:700;font-size:20px;display:flex;align-items:center;
 justify-content:center;border:4px solid #fff}}
.ic{{flex:0 0 68px;height:68px;border-radius:16px;display:flex;align-items:center;justify-content:center}}
.tt{{font-size:21px;font-weight:600;color:{N};line-height:1.3}}
</style></head><body><div id='c'><div class='blob'></div>
<svg class='l' width='{W}' height='{H}'><path d='{path}' fill='none' stroke='#9CD8F6' stroke-width='4' stroke-dasharray='10 10' stroke-linecap='round'/></svg>
{nodes}</div></body></html>"""
open(sys.argv[1], 'w').write(html)
