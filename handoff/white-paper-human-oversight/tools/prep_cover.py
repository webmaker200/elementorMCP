"""Cover + thumbnail from page 1 of the published PDF (December 2026 edition).
usage: pdftoppm -r 200 -f 1 -l 1 -png paper.pdf cover && python3 prep_cover.py cover-01.png"""
import os, sys
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
c = Image.open(sys.argv[1]).convert('RGB').resize((1003, 1298), Image.LANCZOS)
c.save(os.path.join(A, 'white-paper-human-oversight-rcm-cover-december-2026.webp'), 'WEBP', quality=84, method=6)
c.crop((0, 0, 1003, 638)).resize((956, 608), Image.LANCZOS).save(
    os.path.join(A, 'white-paper-human-oversight-rcm-thumbnail-december-2026.webp'), 'WEBP', quality=84, method=6)
