"""Render the Vermont commercial market infographic (BCBSVT and MVP) to HTML.
usage: python3 make_market.py out.html   then capture #c with a transparent background and save as WebP.
All labels are taken from the 'Billing BCBSVT and MVP Claims in Vermont' copy."""
import sys
B, G, N = '#0367A1', '#7EB13E', '#13314F'


def ico(path, c):
    return (f"<svg viewBox='0 0 24 24' width='30' height='30' fill='none' stroke='{c}' stroke-width='1.8' "
            f"stroke-linecap='round' stroke-linejoin='round'>{path}</svg>")


SHIELD = "<path d='M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z'/><path d='M9 12l2 2 4-4'/>"
USERS = "<circle cx='9' cy='8' r='3.2'/><path d='M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6'/><circle cx='17' cy='9' r='2.6'/><path d='M16 14.2c2.9.3 5 2.6 5 5.8'/>"
STORE = "<path d='M4 9l1.5-5h13L20 9'/><path d='M4 9h16v2a3 3 0 0 1-6 0 3 3 0 0 1-4 0 3 3 0 0 1-6 0z'/><path d='M5 13v7h14v-7'/>"
BOOK = "<path d='M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z'/><path d='M4 19V5'/><path d='M9 8h6M9 11h4'/>"
BLDG = "<rect x='5' y='3' width='14' height='18' rx='1.5'/><path d='M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2'/>"
CHECK = "<path d='M5 12.5l4.5 4.5L19 7.5'/>"

html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>
html,body{{margin:0;background:transparent;font-family:Poppins,sans-serif;color:{N}}}
#c{{position:relative;width:900px;height:890px}}
svg.l{{position:absolute;inset:0}}
.top{{position:absolute;left:220px;top:10px;width:460px;height:64px;border-radius:32px;background:{N};color:#fff;font-size:22px;font-weight:600;
 display:flex;align-items:center;justify-content:center;gap:12px}}
.card{{position:absolute;top:130px;width:380px;height:340px;box-sizing:border-box;background:#fff;border-radius:24px;border:3px solid;padding:26px 28px;
 box-shadow:0 18px 40px rgba(19,49,79,.10)}}
.hd{{display:flex;align-items:center;gap:14px}} .ic{{width:56px;height:56px;border-radius:16px;display:flex;align-items:center;justify-content:center}}
.nm{{font-size:30px;font-weight:700;letter-spacing:.02em}}
.big{{font-size:54px;font-weight:700;line-height:1;margin-top:14px}} .big small{{font-size:20px;font-weight:500;color:#55657A;margin-left:8px}}
.lbl{{font-size:17px;color:#55657A;margin-top:8px;line-height:1.45}}
.tag{{display:inline-block;margin-top:16px;padding:7px 14px;border-radius:14px;font-size:13.5px;line-height:1.45;font-weight:600}}
.mk{{position:absolute;left:60px;top:510px;width:780px;height:92px;box-sizing:border-box;border-radius:20px;background:#EAF5FF;border:2px dashed {B};
 display:flex;align-items:center;gap:18px;padding:0 28px}}
.mk .t{{font-size:14px;font-weight:600;letter-spacing:.12em;color:{B}}} .mk .s{{font-size:19px;font-weight:600}}
.rb{{position:absolute;top:670px;width:300px;height:76px;border-radius:18px;color:#fff;font-size:20px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:12px}}
.res{{position:absolute;left:250px;top:800px;width:400px;height:72px;border-radius:36px;background:#fff;border:3px solid {G};font-size:20px;font-weight:600;
 display:flex;align-items:center;justify-content:center;gap:12px;box-shadow:0 12px 28px rgba(19,49,79,.10)}}
.side{{position:absolute;left:325px;top:626px;width:250px;text-align:center;font-size:14px;font-weight:600;color:#55657A;letter-spacing:.08em}}
</style></head><body><div id='c'>
<svg class='l' width='900' height='890'>
 <path d='M450 74 V100 H240 V130 M450 100 H660 V130' fill='none' stroke='#A9C8DE' stroke-width='3'/>
 <path d='M240 470 V510 M660 470 V510' fill='none' stroke='#A9C8DE' stroke-width='3'/>
 <path d='M210 602 V670 M690 602 V670' fill='none' stroke='#A9C8DE' stroke-width='3' stroke-dasharray='6 6'/>
 <path d='M210 746 V775 H450 V800 M690 746 V775 H450' fill='none' stroke='{G}' stroke-width='3'/>
</svg>
<div class='top'>{ico(USERS, '#fff')}The commercial market of Vermont</div>
<div class='card' style='left:50px;border-color:{B}'>
 <div class='hd'><div class='ic' style='background:#EAF5FF'>{ico(SHIELD, B)}</div><div class='nm' style='color:{B}'>BCBSVT</div></div>
 <div class='big' style='color:{B}'>1/3</div>
 <div class='lbl'>BCBSVT covers about one third<br>of all Vermonters</div>
 <div class='tag' style='background:#EAF5FF;color:{B}'>The only health insurer based in the state</div>
</div>
<div class='card' style='left:470px;border-color:{G}'>
 <div class='hd'><div class='ic' style='background:#EEF6E7'>{ico(BLDG, G)}</div><div class='nm' style='color:{G}'>MVP</div></div>
 <div class='big' style='color:{G}'>1/4</div>
 <div class='lbl'>About a quarter of the market:<br>MVP, UnitedHealthcare and Cigna together</div>
 <div class='tag' style='background:#EEF6E7;color:#5C8A27'>Large employers can use other plans like Cigna and UnitedHealthcare</div>
</div>
<div class='mk'><div class='ic' style='background:#fff'>{ico(STORE, B)}</div>
 <div><div class='t'>THE STATE MARKETPLACE</div><div class='s'>BCBSVT and MVP are the only two options</div></div></div>
<div class='side'>TWO SETS OF RULES</div>
<div class='rb' style='left:60px;background:{B}'>{ico(BOOK, '#fff')}Rules of BCBSVT</div>
<div class='rb' style='left:540px;background:{G}'>{ico(BOOK, '#fff')}Rules of MVP</div>
<div class='res'>{ico(CHECK, G)}Keep the claims separate</div>
</div></body></html>"""
open(sys.argv[1], 'w').write(html)
