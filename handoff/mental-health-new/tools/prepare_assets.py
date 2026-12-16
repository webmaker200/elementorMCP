"""Turn the design export's images and icon sprite into upload-ready files in ../assets.
usage: python3 prepare_assets.py <unpacked export dir>   (export unpacked with unpack.py: assets/, assets.json, icons.json)"""
import json, os, sys
from PIL import Image
SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
os.makedirs(OUT, exist_ok=True)
LOGOS = {  # design asset uuid prefix -> (file name, alt text)
    'f1f09ea0': ('mh-payer-medicare', 'Medicare'), '456d9065': ('mh-payer-medicaid', 'Medicaid'), 'd57c959c': ('mh-payer-optum', 'Optum'),
    'd2686781': ('mh-payer-carelon', 'Carelon Behavioral Health'), '06c42c79': ('mh-payer-magellan', 'Magellan Health'),
    '494a5f94': ('mh-payer-aetna', 'Aetna'), '06d69b44': ('mh-payer-evernorth', 'Cigna Evernorth'), '8176d932': ('mh-payer-bcbs', 'Blue Cross Blue Shield'),
    'e701e537': ('mh-payer-tricare', 'TRICARE'), 'deb61446': ('mh-ehr-simplepractice', 'SimplePractice'), 'f16a97a3': ('mh-ehr-therapynotes', 'TherapyNotes'),
    '7466d091': ('mh-ehr-valant', 'Valant'), '2116cb67': ('mh-ehr-theranest', 'TheraNest'), '65496586': ('mh-ehr-advancedmd', 'AdvancedMD'),
    '2b7a68d2': ('mh-ehr-healus', 'HealUs Electronic Health Record'),
}
info = json.load(open(os.path.join(SRC, 'assets.json')))
alts = {}
for u, v in info.items():
    p = u[:8]
    if not v['mime'].startswith('image/'):
        continue
    im = Image.open(os.path.join(SRC, 'assets', v['file']))
    if p == 'fc1e134c':            # hero photo: crop like the design (object-position 50% 40%), ~1.1:1
        w, h = im.size
        cw = int(h * 1.1)
        x0 = (w - cw) // 2
        im = im.convert('RGB').crop((x0, 0, x0 + cw, h)).resize((1000, int(1000 * h / cw)), Image.LANCZOS)
        name, alt = 'mh-hero-therapist-billing', 'mental health billing services for therapists'
        q = 78
        while True:
            im.save(f'{OUT}/{name}.webp', 'WEBP', quality=q, method=6)
            if os.path.getsize(f'{OUT}/{name}.webp') < 100_000 or q < 40:
                break
            q -= 6
    elif p in LOGOS:
        name, alt = LOGOS[p]
        im.save(f'{OUT}/{name}.webp', 'WEBP', quality=90, method=6)
    else:
        continue
    alts[name + '.webp'] = alt

ICONS = json.load(open(os.path.join(SRC, 'icons.json')))
COLORS = {'white': '#FFFFFF', 'blue': '#0367A1', 'green': '#7EB13E', 'red': '#D9534F'}
NEED = {
    'white': ['search', 'id', 'code', 'send', 'scale', 'dollar', 'receipt', 'chart', 'lock', 'doc', 'shield', 'spark', 'arrow', 'phone', 'check'],
    'blue': ['ban', 'calendar', 'refresh', 'hourglass', 'wallet', 'clock', 'id', 'phone', 'doc', 'spark', 'lock', 'shield', 'arrow'],
    'green': ['check', 'arrow', 'ban'],
    'red': ['x'],
}
for col, names in NEED.items():
    for n in names:
        body = ICONS['i-' + n]
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{COLORS[col]}" '
               f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')
        fn = f'mh-icon-{n}-{col}.svg'
        open(f'{OUT}/{fn}', 'w').write(svg)
        alts[fn] = ''
json.dump(alts, open(f'{OUT}/alts.json', 'w'), indent=1)
print(len(alts), 'files')
