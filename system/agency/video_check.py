#!/usr/bin/env python3
"""video_check.py - measures a finished video against David's video rule (VIDEO_STANDARD.md, Dec 27 2026).
  python3 system/agency/video_check.py FILE.mp4 [...] [--gbl-tiktok]     exit 1 if any file has a FIX line
FIX  = must be corrected. LOOK = a person or agent has to watch that spot; the script cannot judge it.
It cannot see whether captions are burned in, readable or clear of the buttons: those lines always come back as LOOK."""
import json, re, subprocess, sys

def run(*a): return subprocess.run(a, capture_output=True, text=True)
def frac(s):
    a, _, b = s.partition('/'); return float(a) / float(b or 1) if float(b or 1) else 0.0

def check(path, tiktok):
    fix, look = [], []
    p = run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path)
    if p.returncode: return ['cannot open the file'], [], ''
    d = json.loads(p.stdout); v = next((s for s in d['streams'] if s['codec_type'] == 'video'), None)
    a = next((s for s in d['streams'] if s['codec_type'] == 'audio'), None)
    if not v: return ['no picture track'], [], ''
    w, h, dur = v['width'], v['height'], float(d['format']['duration'])
    if any(abs(x.get('rotation', 0)) in (90, 270) for x in v.get('side_data_list', [])): w, h = h, w
    fps, avg = frac(v['r_frame_rate']), frac(v['avg_frame_rate']); mbps = int(d['format'].get('bit_rate', 0)) / 1e6
    if abs(w / h - 9 / 16) > 0.005: fix.append(f'shape is {w}x{h}, not 9:16')
    if w < 1080 or h < 1920: fix.append(f'size is {w}x{h}, below 1080x1920')
    if 'mp4' not in d['format']['format_name']: fix.append('not an MP4 file')
    if v['codec_name'] != 'h264': fix.append(f"video codec is {v['codec_name']}, not H.264")
    if abs(fps - avg) > 0.5: fix.append(f'frame rate is not steady ({avg:.1f} average, {fps:.1f} nominal)')
    elif not 29 <= fps <= 31: look.append(f'{fps:.0f} frames a second; 30 is our normal')
    if mbps < 2: look.append(f'bitrate only {mbps:.1f} Mbps: look for blocks in the picture')
    if tiktok and not 7.0 <= dur <= 8.0: fix.append(f'{dur:.2f} s; Glow & Brow Lab TikTok is 7.0 to 8.0 s')
    if not a: fix.append('no sound track')
    else:
        m = re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', run('ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'ebur128', '-f', 'null', '-').stderr)
        lufs = float(m[-1]) if m else -99
        if lufs < -50: fix.append('the sound track is silent')
        elif not -18 <= lufs <= -10: fix.append(f'loudness {lufs:.1f} LUFS; aim for about -14')
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', run('ffmpeg', '-hide_banner', '-i', path, '-an', '-vf', "scale=270:-2,select='gt(scene,0.1)',showinfo", '-f', 'null', '-').stderr)]
    pts = [0.0] + cuts + [dur]; gap, at = max((b - a_, a_) for a_, b in zip(pts, pts[1:]))
    if gap > 4: look.append(f'no clear cut from {at:.1f} to {at + gap:.1f} s: does something new appear there (text, zoom, object)?')
    look.append('watch it muted: hook in the first 1 to 3 s, captions readable, text clear of buttons and faces, no other app\'s watermark, AI label')
    return fix, look, f'{w}x{h}, {dur:.2f} s, {fps:.0f} fps, {mbps:.1f} Mbps, {len(cuts)} cuts'

if __name__ == '__main__':
    files = [x for x in sys.argv[1:] if not x.startswith('--')]; bad = 0
    if not files: sys.exit(__doc__)
    for f in files:
        fix, look, info = check(f, '--gbl-tiktok' in sys.argv); bad += bool(fix)
        print(f"{'FIX' if fix else 'OK '} {f}  ({info})"); [print('   FIX  ' + x) for x in fix]; [print('   LOOK ' + x) for x in look]
    sys.exit(1 if bad else 0)
