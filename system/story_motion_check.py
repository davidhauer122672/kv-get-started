#!/usr/bin/env python3
"""story_motion_check.py - no still picture on David's My Story (David, Dec 27 2026: "Still frames are not acceptable on my FB
my story." "Remove any stills now").

Usage: python3 system/story_motion_check.py F1.mp4 [F2.mp4 ...]
Run on the exact file about to be uploaded. Three bands of the frame are checked (top, middle, bottom; the caption line is
left out). A slow zoom or slide over a photo is still a still: before two moments are compared, zoom and slide are taken out.
BLOCK (exit 1) when no band shows real movement for 1.5 s or more, when one band stays frozen for 3 s or more, or when the
file has no moving picture at all. BLOCK means do not post: replace that part with real video, never with a push-in on a photo.
It cannot tell a zoom over a photo in the top band from a calm real clip while the avatar moves below: use only clips known to be video.
Needs ffmpeg and numpy.
"""
import subprocess, sys
import numpy as np

W, H, FPS, STEP = 108, 192, 4, 2                    # compare moments 0.5 s apart, four starts a second
BANDS = {'top': (6, 64), 'middle': (72, 126), 'bottom': (167, 188)}   # rows of 192; captions sit at 133 to 160
MOVING, FROZEN = 1.3, .25                            # grey levels left after zoom and slide are removed (real video: 2 and up)

def warp(a, z, dx, dy):
    y = (np.arange(H) - H / 2) / z + H / 2 + dy
    x = (np.arange(W) - W / 2) / z + W / 2 + dx
    y, x = np.clip(y, 0, H - 1.001), np.clip(x, 0, W - 1.001)
    yi, xi = y.astype(int), x.astype(int); fy, fx = (y - yi)[:, None], (x - xi)[None]
    p = a[yi][:, xi] * (1 - fx) + a[yi][:, xi + 1] * fx
    q = a[yi + 1][:, xi] * (1 - fx) + a[yi + 1][:, xi + 1] * fx
    return p * (1 - fy) + q * fy

def left_over(a, b):
    """Smallest difference per band over small zooms and slides."""
    best = {k: 99.0 for k in BANDS}
    for z in (.988, .991, .994, .997, 1, 1.003, 1.006, 1.009, 1.012):
        for dx in (-.8, -.4, 0, .4, .8):
            for dy in (-.8, -.4, 0, .4, .8):
                d = np.abs(warp(a, z, dx, dy) - b)[:, 3:-3]
                for k, (s, e) in BANDS.items():
                    best[k] = min(best[k], float(d[s:e].mean()))
    return best

def longest(flags):
    r = best = at = 0
    for i, f in enumerate(flags):
        r = r + 1 if f else 0
        if r > best: best, at = r, i - r + 1
    return (best / FPS + (STEP - 1) / FPS if best else 0.0), at / FPS

def check(f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-an', '-vf', f'fps={FPS},scale={W}:{H}:flags=area,gblur=sigma=1.6', '-f', 'rawvideo',
                        '-pix_fmt', 'gray', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8)
    if p.returncode or len(a) < W * H * (STEP + 2): return ['no moving picture in this file'], {}
    a = a.reshape(-1, H, W).astype(np.float32)
    rows = [left_over(a[i], a[i + STEP]) for i in range(len(a) - STEP)]
    errs = []
    n, at = longest([max(r.values()) < MOVING for r in rows])
    if n >= 1.5: errs.append(f'whole picture is still for {n:.1f} s from {at:.1f} s')
    for k in BANDS:
        n, at = longest([r[k] < FROZEN for r in rows])
        if n >= 3: errs.append(f'{k} part is frozen for {n:.1f} s from {at:.1f} s')
    return errs, {k: round(float(np.median([r[k] for r in rows])), 2) for k in BANDS}

if __name__ == '__main__':
    if not sys.argv[1:]: sys.exit(__doc__)
    bad = 0
    for f in sys.argv[1:]:
        errs, med = check(f)
        print(('BLOCK ' if errs else 'PASS ') + f, med, *errs, sep='\n  ' if errs else ' ')
        bad |= bool(errs)
    sys.exit(bad)
