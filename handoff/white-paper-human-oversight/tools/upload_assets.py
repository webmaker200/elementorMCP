"""Upload ../assets/* to the Media Library once (registry: ../media.json)."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
A, REG = os.path.join(HERE, '..', 'assets'), os.path.join(HERE, '..', 'media.json')
W = 'white-paper-human-oversight-rcm-'
ALT = {W + 'cover': 'Cover of the white paper: a clinician reviewing performance data with a colleague',
       W + 'page-10': 'White paper page 10: a three-level decision authority model',
       W + 'page-20': 'White paper page 20: the oversight scorecard',
       W + 'thumbnail': 'A clinician reviewing performance data with a colleague'}
for k in ('cover', 'thumbnail'):  # December 2026 edition
    ALT[W + k + '-december-2026'] = ALT[W + k]
TYPES = {'.webp': 'image/webp'}
reg = json.load(open(REG)) if os.path.exists(REG) else {}
for f in sorted(os.listdir(A)):
    name, ext = os.path.splitext(f)
    if name in reg:
        continue
    d = None
    for _ in range(5):
        hit = [m for m in mcp.rest('GET', 'wp/v2/media?per_page=20&_fields=id,source_url&search=' + name) if m['source_url'].endswith('/' + f)]
        if hit:
            d = hit[0]; break
        r = subprocess.run(['curl', '-sS', '-m', '60', '-X', 'POST', '-H', mcp.AUTH, '-H', f'Content-Type: {TYPES[ext]}',
                            '-H', f'Content-Disposition: attachment; filename="{f}"', '--data-binary', '@' + os.path.join(A, f),
                            mcp.API + 'wp/v2/media?_fields=id,source_url'], capture_output=True, text=True)
        try:
            j = json.loads(r.stdout)
            if 'id' in j:
                d = j; break
            print(r.stdout[:200])
        except ValueError:
            pass
        time.sleep(3)
    mcp.rest('POST', f'wp/v2/media/{d["id"]}?_fields=id', {'alt_text': ALT.get(name, ''), 'title': name})
    reg[name] = {'id': d['id'], 'url': d['source_url']}
    json.dump(reg, open(REG, 'w'), indent=1)
    print(name, d['id'], d['source_url'])
