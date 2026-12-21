"""Upload ../assets (Arkansas infographics, WebP) to the Media Library with alt text; ids saved to ../media.json (re-runs skip uploaded files)."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
A = os.path.join(HERE, '..', 'assets')
REG = os.path.join(HERE, '..', 'media.json')
TYPES = {'.webp': 'image/webp', '.svg': 'image/svg+xml'}
alts = json.load(open(os.path.join(A, 'alts.json')))
reg = json.load(open(REG)) if os.path.exists(REG) else {}
for f in sorted(alts):
    if f in reg:
        continue
    ext = os.path.splitext(f)[1]
    d = None
    for attempt in range(4):
        r = subprocess.run(['curl', '-sS', '-m', '120', '-X', 'POST', '-H', mcp.AUTH, '-H', f'Content-Type: {TYPES[ext]}',
                            '-H', f'Content-Disposition: attachment; filename="{f}"', '--data-binary', '@' + os.path.join(A, f),
                            mcp.API + 'wp/v2/media?_fields=id,source_url'], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            if 'id' in d:
                break
            print('refused', f, r.stdout[:200]); d = None; break
        except ValueError:
            time.sleep(4)
    if not d:
        continue
    if alts[f]:
        for attempt in range(3):
            try:
                mcp.rest('POST', f'wp/v2/media/{d["id"]}?_fields=id', {'alt_text': alts[f]})
                break
            except RuntimeError:
                time.sleep(5)
    reg[f] = {'id': d['id'], 'url': d['source_url']}
    json.dump(reg, open(REG, 'w'), indent=1)
    print(f, d['id'])
print(len(reg), 'in media.json')
