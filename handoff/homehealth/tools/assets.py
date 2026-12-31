"""python3 assets.py <folder with the design's unpacked images>   WebP copies in ../assets, uploaded once to the Media Library (../media.json).
The dashboard is the same file as on the neurosurgery page, so it is not uploaded again."""
import glob, json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'assets'); MJ = os.path.join(HERE, '..', 'media.json')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
P = 'home-health-billing-'
# key: (file name, new width or 0 to keep the design's file as it is, alt text)
L = {'cd596658': ('nurse-showing-care-plan-on-tablet', 1400, 'Home health nurse showing an older patient her care plan on a tablet'),
     '30c73503': ('nurse-taking-notes-at-home', 1300, 'Home health nurse taking notes while an older patient talks on a sofa at home'),
     '4f0e7f8a': ('doctor-discussing-coverage', 0, 'Doctor discussing coverage with a patient across a desk'),
     'f7d8a9d6': ('clinician-entering-patient-data', 0, 'Clinician entering patient details on a tablet'),
     '1ecaf520': ('clinician-working-on-laptop', 0, 'Clinician in a white coat working on a laptop'),
     'f8823dcd': ('typing-claims-on-laptop', 0, 'Hands typing on a laptop beside a stethoscope'),
     '0eb20c9e': ('nurse-checking-blood-pressure', 900, 'Smiling nurse checking a patient’s blood pressure'),
     'c3416ed9': ('clinician-completing-patient-form', 0, 'Clinician completing a patient form on a clipboard'),
     '7df8d300': ('billing-specialist-at-desk', 0, 'Billing specialist smiling at a desk with a laptop'),
     '04f653a9': ('smiling-clinician-with-stethoscope', 0, 'Smiling clinician in glasses with a stethoscope')}
# the four product icons are the ophthalmology page's files under this page's own names, so that they carry an alt text here without changing that page
ICONS = {'c0a19f21': ('icon-maximus-pms', 'Maximus PMS logo'), '2c505001': ('icon-healus-ehr', 'HealUs EHR logo'),
         'c4fb2d4c': ('icon-salus-ai-scribe', 'Salus AI Scribe logo'), '84fe27a5': ('icon-sophus-ai-coder', 'Sophus AI Coder logo')}
L.update({k: (n, 0, a) for k, (n, a) in ICONS.items()})
M = json.load(open(MJ)) if os.path.exists(MJ) else {}


def one(k):
    name, w, alt = L[k]
    if k in M:
        return
    src = os.path.join(HERE, '..', '..', 'ophthalmology', 'assets', f'ophthalmology-billing-{name}.webp') if k in ICONS else glob.glob(os.path.join(sys.argv[1], k + '*'))[0]
    im = Image.open(src).convert('RGB'); f = os.path.join(A, P + name + '.webp')
    if w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); im.save(f, 'WEBP', quality=80, method=6)
    else:
        shutil.copy(src, f)
    for _ in range(5):
        r = subprocess.run(['curl', '-sS', '-m', '90', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: image/webp', '-H', f'Content-Disposition: attachment; filename="{os.path.basename(f)}"',
                            '--data-binary', '@' + f, mcp.API + 'wp/v2/media?_fields=id,source_url'], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout); d['id']; break
        except (ValueError, KeyError):
            continue
    mcp.rest('POST', f'wp/v2/media/{d["id"]}?_fields=id', {'alt_text': alt, 'title': name.replace('-', ' ').capitalize()})
    M[k] = {'id': d['id'], 'url': d['source_url'], 'alt': alt, 'w': im.width, 'h': im.height}
    print(k, im.size, os.path.getsize(f), d['source_url'].split('/')[-1])


with ThreadPoolExecutor(3) as ex:
    list(ex.map(one, L))
M['d3beaa98'] = json.load(open(os.path.join(HERE, '..', '..', 'neurosurgery', 'media.json')))['06']   # same dashboard picture
json.dump(M, open(MJ, 'w'), ensure_ascii=False, indent=1)
print(len(M))
