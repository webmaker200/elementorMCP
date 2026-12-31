"""python3 assets.py <folder with the design's unpacked images>   WebP copies in ../assets, uploaded once to the Media Library (../media.json)."""
import glob, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'assets'); MJ = os.path.join(HERE, '..', 'media.json')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
P = 'neurosurgery-billing-'
L = {'00': ('doctor-reading-brain-scan-film', 1400, 'Doctor at a desk holding up a film of brain scans'),
     '01': ('brain-and-cervical-spine-scan-on-tablet', 1200, 'Clinician showing a scan of the brain and cervical spine on a tablet'),
     '02': ('surgeons-in-loupes-operating', 1400, 'Two surgeons in headlights and loupes leaning over an operation'),
     '03': ('eeg-headset-adjustment', 1400, 'Clinician adjusting an EEG headset on a patient while holding a tablet'),
     '04': ('clinicians-at-a-computer', 900, 'Three clinicians from one practice working together at a computer'),
     '05': ('doctor-holding-head-scan-film', 1400, 'Doctor in a white coat reading a film of head scans'),
     '06': ('maximus-pms-dashboard', 1452, 'Maximus practice management dashboard with claims, charges and A/R aging charts')}
M = json.load(open(MJ)) if os.path.exists(MJ) else {}


def one(k):
    name, w, alt = L[k]
    if k in M:
        return
    src = [f for f in glob.glob(os.path.join(sys.argv[1], k + '*')) if not f.endswith('.txt')][0]
    im = Image.open(src); im = im.convert('RGBA' if im.mode in ('RGBA', 'P', 'LA') else 'RGB')
    if w and im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    f = os.path.join(A, P + name + '.webp')
    im.save(f, 'WEBP', **({'quality': 84, 'method': 6} if w else {'lossless': True}))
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
old = json.load(open(os.path.join(HERE, '..', '..', 'ophthalmology', 'media.json')))   # the product icons are in the library already
M.update({k: old[o] for k, o in (('07', 'b6aa0c70'), ('08', '8de9b7c8'), ('09', 'd34b0b4a'), ('10', '3cea701a'))})
json.dump(M, open(MJ, 'w'), ensure_ascii=False, indent=1)
print(len(M))
