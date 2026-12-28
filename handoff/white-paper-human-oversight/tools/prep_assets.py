"""Extract the page images from the bundled design HTML and write WebP assets to ../assets.
usage: python3 prep_assets.py <design.html>"""
import base64, gzip, io, json, os, re, sys
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
s = open(sys.argv[1], encoding='utf8').read()
part = lambda k: json.loads(re.search(r'<script type="__bundler/%s"[^>]*>(.*?)</script>' % k, s, re.S).group(1))
man, res = part('manifest'), {r['id']: r['uuid'] for r in part('ext_resources')}


def raw(name):
    e = man[res['packed-file:assets/hop/' + name]]
    d = base64.b64decode(e['data'])
    return Image.open(io.BytesIO(gzip.decompress(d) if e.get('compressed') else d)).convert('RGB')


for src, out in (('page-01.jpg', 'cover'), ('page-10.jpg', 'page-10'), ('page-20.jpg', 'page-20')):
    raw(src).save(os.path.join(A, f'white-paper-human-oversight-rcm-{out}.webp'), 'WEBP', quality=84, method=6)
# archive card / share image: the photo part of the cover (478:304, like the other white paper thumbnails)
c = raw('page-01.jpg').crop((0, 0, 1003, 638)).resize((956, 608), Image.LANCZOS)
c.save(os.path.join(A, 'white-paper-human-oversight-rcm-thumbnail.webp'), 'WEBP', quality=84, method=6)
