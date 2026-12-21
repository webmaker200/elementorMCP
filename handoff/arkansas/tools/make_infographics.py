"""Render the two Arkansas infographics to HTML (labels come from the doc's own copy for each section).
usage: python3 make_infographics.py OUTDIR   -> OUTDIR/ar-traditional-medicaid.html, OUTDIR/ar-medicaid-12-month-rule.html
Then render_webp.js captures #c with a transparent background and saves WebP under 100 KB."""
import os, sys

B, G, N, R = '#0367A1', '#7EB13E', '#13314F', '#C0392B'
HEAD = """<!doctype html><html><head><meta charset='utf-8'>
<link href='https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap' rel='stylesheet'>
<style>html,body{margin:0;background:transparent;font-family:Poppins,sans-serif;color:%s} *{box-sizing:border-box}
%s</style></head><body>%s</body></html>"""


def ico(path, c, s=34, w=1.9):
    return (f"<svg viewBox='0 0 24 24' width='{s}' height='{s}' fill='none' stroke='{c}' stroke-width='{w}' "
            f"stroke-linecap='round' stroke-linejoin='round'>{path}</svg>")


BLDG = "<path d='M3 21h18'/><path d='M5 21V10l7-5 7 5v11'/><path d='M9 21v-6h6v6'/><path d='M3 10h18'/>"
DOC = "<path d='M6 3h8l4 4v14H6z'/><path d='M14 3v4h4'/><path d='M9 12h6M9 16h6'/>"
USER = "<circle cx='12' cy='8' r='4'/><path d='M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5'/>"
CODE = "<path d='M8 8l-4 4 4 4'/><path d='M16 8l4 4-4 4'/><path d='M13.5 6l-3 12'/>"
TAG = "<path d='M3 12V4h8l10 10-8 8z'/><circle cx='7.5' cy='8' r='1.5'/>"
SEND = "<path d='M21 3L10 14'/><path d='M21 3l-7 18-4-7-7-4z'/>"
CLOCK = "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>"
FLAG = "<path d='M5 21V4'/><path d='M5 4h11l-2 4 2 4H5'/>"
GLASS = "<path d='M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9'/>"


def traditional():
    css = f"""
#c{{position:relative;width:900px;height:900px}}
.top{{position:absolute;left:150px;top:10px;width:600px;height:76px;border-radius:38px;background:{N};color:#fff;font-size:25px;font-weight:600;
 display:flex;align-items:center;justify-content:center;gap:14px}}
.prog{{position:absolute;left:110px;top:128px;width:680px;padding:22px 28px;border-radius:22px;background:#EAF5FF;border:3px solid {B};text-align:center}}
.prog b{{display:block;font-size:30px;font-weight:700;color:{B}}} .prog span{{font-size:21px;color:{N};font-weight:500}}
.doc{{position:absolute;left:70px;top:305px;width:760px;border-radius:24px;background:#fff;box-shadow:0 22px 48px rgba(19,49,79,.14);overflow:hidden;border:2px solid #D6E8F5}}
.dh{{background:{B};color:#fff;font-size:22px;font-weight:600;padding:16px 28px;display:flex;align-items:center;gap:12px}}
.row{{display:flex;align-items:center;gap:20px;padding:20px 28px;border-top:1px solid #E4EEF6}}
.ic{{flex:0 0 58px;width:58px;height:58px;border-radius:16px;background:#EAF5FF;display:flex;align-items:center;justify-content:center}}
.tx{{font-size:22px;font-weight:600;line-height:1.3}} .tx small{{display:block;font-size:17px;font-weight:500;color:#5B6B7F;margin-top:3px}}
.bad{{color:{R}}}
.pa{{position:absolute;left:70px;top:778px;width:760px;height:104px;border-radius:22px;background:{G};color:#fff;display:flex;align-items:center;gap:22px;padding:0 30px;
 box-shadow:0 16px 36px rgba(126,177,62,.32)}}
.pa b{{font-size:40px;font-weight:700;white-space:nowrap}} .pa span{{font-size:20px;font-weight:500;line-height:1.35}}
"""
    rows = [(USER, 'One billing provider’s charges', 'for services to one beneficiary per claim'),
            (CODE, 'NCCI applies to all the claim submissions', '<span class="bad">A conflict as per NCCI rules: the claim is denied</span>'),
            (TAG, 'National modifiers accepted', 'Arkansas Medicaid accepts claims with national modifiers'),
            (SEND, 'Free tools to submit claims electronically', 'Arkansas Medicaid gives them to healthcare providers')]
    body = (f"<div id='c'><svg width='900' height='900' style='position:absolute;inset:0'>"
            f"<path d='M450 86 V128 M450 236 V305' stroke='#A9C8DE' stroke-width='3' fill='none'/>"
            f"<path d='M450 752 V778' stroke='{G}' stroke-width='3' fill='none'/></svg>"
            f"<div class='top'>{ico(BLDG, '#fff', 32)}Arkansas Department of Human Services</div>"
            f"<div class='prog'><b>Traditional Arkansas Medicaid</b><span>Fee-for-service · the state is billed directly</span></div>"
            f"<div class='doc'><div class='dh'>{ico(DOC, '#fff', 28)}Medicaid claim</div>"
            + ''.join(f"<div class='row'><div class='ic'>{ico(i, B, 30)}</div><div class='tx'>{t}<small>{s}</small></div></div>" for i, t, s in rows)
            + f"</div><div class='pa'>{ico(CLOCK, '#fff', 46)}<b>35 days</b><span>to request reconsideration of a<br>denied prior authorization</span></div></div>")
    return HEAD % (N, css, body)


def twelve_month():
    W = 900
    x0, x1 = 80, 820
    ticks = ''.join(f"<div class='tk' style='left:{x0 + (x1 - x0) * m / 12 - 1}px'></div><div class='tn' style='left:{x0 + (x1 - x0) * m / 12 - 20}px'>{m}</div>"
                    for m in range(1, 12))
    lanes = [('Medicaid claims', B, 0), ('Medicare and Medicaid', B, 1), ('Corrections', G, 2)]
    lane_html = ''.join(f"<div class='ln' style='top:{330 + k * 86}px;background:linear-gradient(90deg,{c}22,{c}55)'><span style='background:{c}'>{t}</span></div>"
                        for t, c, k in lanes)
    css = f"""
#c{{position:relative;width:{W}px;height:790px}}
.law{{position:absolute;left:80px;top:10px;padding:10px 20px;border-radius:12px;background:{N};color:#fff;font-size:20px;font-weight:600}}
.h{{position:absolute;left:80px;top:72px;font-size:40px;font-weight:700;color:{B};line-height:1.15}}
.h small{{display:block;font-size:22px;font-weight:500;color:{N};margin-top:6px}}
.bar{{position:absolute;left:{x0}px;top:220px;width:{x1 - x0}px;height:16px;border-radius:8px;background:linear-gradient(90deg,{B},{G})}}
.tk{{position:absolute;top:212px;width:2px;height:32px;background:#fff;opacity:.9}}
.tn{{position:absolute;top:250px;width:40px;text-align:center;font-size:17px;font-weight:600;color:#5B6B7F}}
.st{{position:absolute;left:{x0 - 14}px;top:214px;width:28px;height:28px;border-radius:50%;background:#fff;border:5px solid {B}}}
.stl{{position:absolute;left:{x0 - 20}px;top:166px;font-size:18px;font-weight:600;color:{B}}}
.en{{position:absolute;left:{x1 - 20}px;top:150px}}
.enl{{position:absolute;left:{x1 - 210}px;top:166px;width:180px;text-align:right;font-size:18px;font-weight:600;color:{G}}}
.cut{{position:absolute;left:{x1}px;top:236px;width:0;height:330px;border-left:3px dashed {G}}}
.ln{{position:absolute;left:{x0}px;width:{x1 - x0}px;height:62px;border-radius:14px;display:flex;align-items:center;padding-left:14px}}
.ln span{{color:#fff;font-size:20px;font-weight:600;padding:10px 18px;border-radius:10px}}
.nt{{position:absolute;left:{x0}px;top:612px;width:{x1 - x0}px;border-radius:22px;background:#fff;border:2px solid #D6E8F5;box-shadow:0 18px 40px rgba(19,49,79,.12);
 display:flex;align-items:center;gap:22px;padding:26px 30px}}
.nt .ic{{flex:0 0 70px;width:70px;height:70px;border-radius:18px;background:#FDF3F1;display:flex;align-items:center;justify-content:center}}
.nt b{{display:block;font-size:24px;font-weight:700;color:{N};line-height:1.3}} .nt span{{font-size:18px;color:#5B6B7F;font-weight:500;line-height:1.4}}
"""
    body = (f"<div id='c'><div class='law'>42 CFR 447.45</div>"
            f"<div class='h'>12 months<small>from the date of service</small></div>"
            f"<div class='stl'>Date of service</div><div class='enl'>12 months</div><div class='en'>{ico(FLAG, G, 40, 2.2)}</div>"
            f"<div class='bar'></div>{ticks}<div class='st'></div><div class='cut'></div>{lane_html}"
            f"<div class='nt'><div class='ic'>{ico(CLOCK, R, 38)}</div><div><b>Working with other insurers does not stop the 12-month clock</b>"
            f"<span>File Medicaid even without answers from other insurers</span></div></div></div>")
    return HEAD % (N, css, body)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'ar-traditional-medicaid.html'), 'w').write(traditional())
    open(os.path.join(out, 'ar-medicaid-12-month-rule.html'), 'w').write(twelve_month())
    print('ok')
