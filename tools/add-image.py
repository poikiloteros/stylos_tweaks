#!/usr/bin/env python3
"""Add a project image to the site, or replace one.

    python3 tools/add-image.py ~/Desktop/screenshot.png
    python3 tools/add-image.py ~/Desktop/screenshot.png papyrus-tracing
    python3 tools/add-image.py ~/Desktop/new-version.png portrait-painter --was sofia-sharomazova

Writes AVIF and WebP copies at several widths into assets/images/projects/ and lists
the image in js/images.js, which is what the Console's image picker shows. Deploy the
folder afterwards: the picker can only offer images that are on the server.

The name defaults to the file's own name, lower-cased and hyphenated. Using a name
that is already listed replaces that image. --was keeps an old file name working for
any work whose image field still points at it. Needs Pillow 11.3 or later (AVIF).
"""

import argparse
import datetime
import json
import os
import re
import sys

from PIL import Image, features

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SITE, 'assets', 'images', 'projects')
MANIFEST = os.path.join(SITE, 'js', 'images.js')
PREFIX = 'window.STYLOS_IMAGES = '

STEPS = (480, 800, 1200, 1600, 2400)
NEAR = 0.15
AVIF_Q, AVIF_SPEED = 56, 4
WEBP_Q = 80


def slug(s):
    s = re.sub(r'[‘’\']', '', s.lower())
    s = s.replace('&', ' and ')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def widths_for(w):
    top = min(w, STEPS[-1])
    out = [s for s in STEPS if s < top]
    if out and top - out[-1] < top * NEAR:
        out.pop()
    return out + [top]


def fallback_of(widths):
    under = [x for x in widths if x <= 1200]
    return under[-1] if under else widths[0]


def read_manifest():
    if not os.path.exists(MANIFEST):
        return {}
    text = open(MANIFEST, encoding='utf-8').read().strip()
    if not text.startswith(PREFIX):
        sys.exit('js/images.js is not in the expected form; not touching it.')
    return json.loads(text[len(PREFIX):].rstrip(';'))


def write_manifest(data):
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        f.write(PREFIX + json.dumps(data, indent=2, ensure_ascii=False) + ';\n')


def add(src, name, was, added):
    if not features.check('avif'):
        sys.exit('This Pillow cannot write AVIF. pip3 install -U pillow')
    im = Image.open(src)
    im.load()
    if im.mode in ('RGBA', 'LA', 'P'):
        rgba = im.convert('RGBA')
        if rgba.getchannel('A').getextrema()[0] == 255:
            im = rgba.convert('RGB')
        else:
            im = rgba
    elif im.mode != 'RGB':
        im = im.convert('RGB')

    data = read_manifest()
    old = data.get(name)
    if old:
        for w in old['widths']:
            for ext in ('avif', 'webp'):
                p = os.path.join(OUT, '%s-%d.%s' % (name, w, ext))
                if os.path.exists(p):
                    os.remove(p)

    W, H = im.size
    widths = widths_for(W)
    os.makedirs(OUT, exist_ok=True)
    sizes = {}
    for w in widths:
        h = round(H * w / W)
        v = im if w == W else im.resize((w, h), Image.LANCZOS)
        a = os.path.join(OUT, '%s-%d.avif' % (name, w))
        b = os.path.join(OUT, '%s-%d.webp' % (name, w))
        v.save(a, 'AVIF', quality=AVIF_Q, speed=AVIF_SPEED)
        v.save(b, 'WEBP', quality=WEBP_Q, method=6)
        sizes[w] = (os.path.getsize(a), os.path.getsize(b))

    entry = {
        'w': W, 'h': H,
        'widths': widths,
        'fallback': fallback_of(widths),
        'added': added or (old or {}).get('added') or datetime.date.today().isoformat(),
        'was': sorted(set(((old or {}).get('was') or []) + (was or []))),
    }
    data[name] = entry
    write_manifest(data)

    print('%s  %dx%d' % (name, W, H))
    for w in widths:
        print('  %5d  avif %7.1f KB   webp %7.1f KB' % (w, sizes[w][0] / 1024, sizes[w][1] / 1024))
    print('  Console path: ./assets/images/projects/%s-%d.webp' % (name, entry['fallback']))


def main():
    ap = argparse.ArgumentParser(description='Add a project image to the site.')
    ap.add_argument('source', help='the image file: PNG, JPEG, WebP or HEIC as Pillow reads it')
    ap.add_argument('name', nargs='?', help='the name it is listed under; default from the file name')
    ap.add_argument('--was', action='append', default=[],
                    help='an old file name (without extension) that should keep resolving to this image')
    ap.add_argument('--added', help='the date to list it under, YYYY-MM-DD; default today')
    a = ap.parse_args()
    name = slug(a.name or os.path.splitext(os.path.basename(a.source))[0])
    if not name:
        sys.exit('Could not make a name from that; pass one as the second argument.')
    add(a.source, name, [slug(x) for x in a.was], a.added)


if __name__ == '__main__':
    main()
