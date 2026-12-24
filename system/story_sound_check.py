#!/usr/bin/env python3
"""story_sound_check.py - no Story goes out silent (David, Dec 23 2026: "The newest my story has no sound. Fix that").

Usage: python3 system/story_sound_check.py STORY.mp4 [STORY2.mp4 ...]
Run on the exact file about to be uploaded, for every Story on every page. Blocks (exit 1) when a file has no audio
stream, is too quiet to hear (mean below -35 dB; a muted track reads about -91 dB), or goes silent for more than 1 s.
BLOCK means do not post: put David's recorded voice or system/story/music_bed.m4a on it and check again.
"""
import re, subprocess, sys

MIN_MEAN_DB, MAX_GAP = -35.0, 1.0

def check(f):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-map', '0:a:0', '-af',
                        f'silencedetect=noise=-45dB:d={MAX_GAP},volumedetect', '-f', 'null', '-'],
                       capture_output=True, text=True)
    m = re.search(r'mean_volume: (-?[\d.]+) dB', r.stderr)
    if r.returncode or not m:
        return None, ['no readable audio track']
    mean, errs = float(m.group(1)), []
    if mean < MIN_MEAN_DB:
        errs.append(f'mean volume {mean} dB (needs {MIN_MEAN_DB} dB or louder)')
    for s in re.findall(r'silence_start: (-?[\d.]+)', r.stderr):
        errs.append(f'silent for more than {MAX_GAP} s from {max(0, float(s)):.1f} s')
    return mean, errs

if __name__ == '__main__':
    files = sys.argv[1:]
    if not files:
        sys.exit(__doc__)
    bad = 0
    for f in files:
        mean, errs = check(f)
        print(f"{'BLOCK' if errs else 'PASS'} {f} (mean {mean} dB)" + ''.join(f'\n  - {e}' for e in errs))
        bad += bool(errs)
    sys.exit(1 if bad else 0)
