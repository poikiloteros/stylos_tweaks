#!/usr/bin/env python3
"""Make a looping cut start on a chosen frame, so that frame can be its poster.

    python3 tools/rotate-loop.py FRAMES --start 30 --size 800x550 --crf 27 \\
        --out assets/videos/aphrodisias-3d-epigraphy-carousel

FRAMES is a folder of the cut's composed frames, frame-0000.jpg onwards (or .png).
The cut is re-ordered to run from --start to the end and then from the first frame
up to --start, and encoded the way the site's other cuts are: H.264 High, yuv420p,
BT.709, 30 fps, a keyframe every 60 frames, fast-start, no audio. The frame --start
is written beside it as the WebP poster.

This only works for a cut that loops — whose last frame is its first again — because
the old loop point ends up in the middle of the new cut. The script measures that join
and refuses a cut where it would show. A plate rests on its poster and dissolves into the
cut as it starts from frame 0; when the poster is frame 0 that dissolve is invisible, and
when it is not the reader sees one picture blend into another. Needs FFmpeg with libx264
and Pillow.
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops, ImageStat

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOIN_LIMIT = 2.0


def mean_diff(a, b):
    with Image.open(a) as x, Image.open(b) as y:
        x = x.convert('RGB').resize((480, 270))
        y = y.convert('RGB').resize((480, 270))
        return sum(ImageStat.Stat(ImageChops.difference(x, y)).mean) / 3


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('frames')
    ap.add_argument('--start', type=int, required=True)
    ap.add_argument('--size', required=True, help='WIDTHxHEIGHT, e.g. 800x550')
    ap.add_argument('--crf', type=int, required=True, help='27 for a row cut, 28 for a case cut')
    ap.add_argument('--out', required=True, help='path without extension, relative to the site folder')
    ap.add_argument('--fps', type=int, default=30)
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.frames, 'frame-*.jpg')) or glob.glob(os.path.join(args.frames, 'frame-*.png')))
    n = len(files)
    if not n or not 0 < args.start < n:
        sys.exit('need frames, and a --start between 1 and %d' % (n - 1))
    w, h = (int(v) for v in args.size.lower().split('x'))

    join = mean_diff(files[-1], files[0])
    if join > JOIN_LIMIT:
        sys.exit('the cut does not loop: its last frame differs from its first by %.2f/255 on average' % join)

    order = files[args.start:] + files[:args.start]
    ext = os.path.splitext(files[0])[1]
    out = os.path.join(SITE, args.out)
    tmp = tempfile.mkdtemp(prefix='rotate-loop-')
    try:
        for i, f in enumerate(order):
            os.symlink(os.path.abspath(f), os.path.join(tmp, 'frame-%04d%s' % (i, ext)))
        scale = 'scale=%d:%d:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1' % (w, h)
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
                        '-framerate', str(args.fps), '-start_number', '0', '-i', os.path.join(tmp, 'frame-%04d' + ext),
                        '-frames:v', str(n), '-vf', scale, '-an',
                        '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', str(args.crf),
                        '-g', '60', '-keyint_min', '30', '-sc_threshold', '0', '-pix_fmt', 'yuv420p',
                        '-color_primaries', 'bt709', '-colorspace', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                        '-movflags', '+faststart', out + '.mp4'], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    with Image.open(files[args.start]) as frame:
        frame.convert('RGB').resize((w, h), Image.Resampling.LANCZOS).save(out + '.webp', quality=82, method=6)

    print('%s.mp4  %d frames from %d, %.0f KB · old join %.2f/255, new join %.2f/255' % (
        args.out, n, args.start, os.path.getsize(out + '.mp4') / 1024, join,
        mean_diff(files[args.start - 1], files[args.start])))
    print('%s.webp  %.0f KB' % (args.out, os.path.getsize(out + '.webp') / 1024))


if __name__ == '__main__':
    main()
