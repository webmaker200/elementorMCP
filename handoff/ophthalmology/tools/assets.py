"""python3 assets.py <folder with the design's unpacked images>   WebP copies in ../assets, uploaded once to the Media Library (../media.json)."""
import glob, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'assets'); MJ = os.path.join(HERE, '..', 'media.json')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
P = 'ophthalmology-billing-'
L = {'0e999c8a': ('optometrist-fitting-trial-lens-frame', 1400, 'Optometrist fitting a trial lens frame on a smiling patient'),
     'adce0711': ('trial-frame-lens-change', 1200, 'Optometrist changing a lens in a trial frame worn by a patient'),
     'a11ccf73': ('young-patient-slit-lamp-exam', 1200, 'Eye doctor examining a young patient at a slit lamp'),
     'a1c09d32': ('patient-slit-lamp-exam', 1600, 'Eye doctor examining a patient at a slit lamp'),
     'eaf232cc': ('specialist-at-laptop', 1080, 'Billing specialist smiling at a desk with a laptop'),
     '2f6765b8': ('eye-close-up-slit-lamp', 2400, 'Close view of a patient’s eye lit by a slit lamp'),
     'dfa33b44': ('hands-holding-trial-lens-frame', 1400, 'Hands holding up a trial lens frame'),
     '9ededf27': ('sophus-ai-coder-dashboard', 1900, 'Sophus AI coder dashboard with the next claim to code, daily progress and quality scores'),
     '6a8b6326': ('trial-lens-frame-adjustment', 1400, 'Hands adjusting a trial lens frame beside a slit lamp'),
     'b6aa0c70': ('icon-healus-ehr', 0, ''), '8de9b7c8': ('icon-salus-ai-scribe', 0, ''), 'd34b0b4a': ('icon-sophus-ai-coder', 0, ''), '3cea701a': ('icon-maximus-pms', 0, '')}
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
json.dump(M, open(MJ, 'w'), ensure_ascii=False, indent=1)
print(len(M))
