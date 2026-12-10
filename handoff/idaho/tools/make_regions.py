"""Render the Idaho regions map infographic (Lewiston to Pocatello) to HTML.
usage: python3 make_regions.py out.html   then capture #c with a transparent background and save as WebP.
The outline is a simplified Idaho border; labels come from the 'Medical Billing Services from Lewiston to Pocatello' copy."""
import sys
B, G, N = '#0367A1', '#7EB13E', '#13314F'
W, H = 900, 900
# simplified border (lon, lat)
BORDER = [(-117.04, 49.0), (-116.05, 49.0), (-116.05, 47.98), (-115.72, 47.45), (-115.3, 47.25), (-114.6, 46.65), (-114.33, 45.47),
          (-113.8, 45.6), (-113.45, 45.06), (-112.85, 44.36), (-112.4, 44.45), (-111.47, 44.55), (-111.05, 44.48), (-111.05, 42.0),
          (-117.03, 42.0), (-117.03, 43.84), (-116.92, 44.1), (-117.24, 44.3), (-116.9, 44.85), (-116.47, 45.57), (-116.92, 45.99),
          (-117.04, 46.43), (-117.04, 49.0)]
LON0, LON1, LAT0, LAT1 = -117.4, -110.7, 41.7, 49.2
X0, X1, Y0, Y1 = 330, 846, 40, 860   # 1 deg lon = cos(45) deg lat


def xy(lon, lat):
    return X0 + (lon - LON0) / (LON1 - LON0) * (X1 - X0), Y0 + (LAT1 - lat) / (LAT1 - LAT0) * (Y1 - Y0)


pts = ' '.join(f'{x:.0f},{y:.0f}' for x, y in (xy(*p) for p in BORDER))
CITIES = [('Lewiston', -117.0, 46.42, B), ('Boise', -116.2, 43.62, B), ('Pocatello', -112.45, 42.87, G)]
# (label, anchor city / point, card position, colour)
CARDS = [('North and North-Central Idaho', xy(-116.5, 46.9), (0, 250), B),
         ('Boise and the Treasure Valley', xy(-116.2, 43.62), (0, 660), B),
         ('Rural and Frontier Idaho', xy(-113.8, 44.2), (595, 90), G)]
dots = ''
for n, lon, lat, c in CITIES:
    x, y = xy(lon, lat)
    dots += (f"<circle cx='{x:.0f}' cy='{y:.0f}' r='13' fill='{c}' opacity='.18'/><circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='{c}' stroke='#fff' stroke-width='3'/>"
             f"<text x='{x + (-14 if n == 'Pocatello' else 14):.0f}' y='{y + 30:.0f}' text-anchor='{'end' if n == 'Pocatello' else 'start'}' font-size='25' font-weight='600' fill='{N}'>{n}</text>")
lines = cards = ''
for t, (ax, ay), (cx, cy), c in CARDS:
    ex, ey = (cx + 290, cy + 50) if cx < 300 else (cx + 145, cy + 100)
    lines += f"<path d='M{ax:.0f} {ay:.0f} L{ex} {ey}' stroke='{c}' stroke-width='2.5' stroke-dasharray='6 6' fill='none'/>"
    cards += (f"<div class='cd' style='left:{cx}px;top:{cy}px;border-color:{c}'><span class='dot' style='background:{c}'></span>{t}</div>")
html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>
html,body{{margin:0;background:transparent;font-family:Poppins,sans-serif;color:{N}}}
#c{{position:relative;width:{W}px;height:{H}px}} svg{{position:absolute;inset:0;font-family:Poppins,sans-serif}}
.cd{{position:absolute;width:290px;min-height:80px;box-sizing:border-box;background:#fff;border:3px solid;border-radius:18px;padding:12px 16px;
 display:flex;align-items:center;gap:12px;font-size:25px;font-weight:600;line-height:1.25;box-shadow:0 14px 30px rgba(19,49,79,.12)}}
.dot{{flex:0 0 14px;height:14px;border-radius:50%}}
</style></head><body><div id='c'>
<svg width='{W}' height='{H}'>
 <defs><linearGradient id='g' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#EAF5FF'/><stop offset='1' stop-color='#E6F1DC'/></linearGradient></defs>
 <polygon points='{pts}' fill='url(#g)' stroke='{B}' stroke-width='4' stroke-linejoin='round'/>
 {lines}{dots}
</svg>
{cards}
</div></body></html>"""
open(sys.argv[1], 'w').write(html)
