"""Render a 9:16 GTA 6 Moments clip from official Rockstar screenshots.
Usage: render.py spec.json out.mp4
spec: {"hook": "...", "shots": [["file.jpg", "label", "L"|"R"|"C"], ...], "sec": 2.2}
Silent audio track (the campaign sound is added in TikTok Studio). No AI label (real game media).
"""
import json, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont

spec = json.load(open(sys.argv[1])); out = sys.argv[2]
D = os.path.dirname(os.path.abspath(__file__)); SH = os.path.join(D, 'shots'); TMP = os.path.join(D, 'tmp'); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1920
BOLD = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
if not os.path.exists(BOLD):
    BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def overlay(hook, label, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, 70); y = 300
    for ln in wrap(d, hook, f, W - 140):
        tw = d.textlength(ln, font=f); x = (W - tw) / 2
        d.rounded_rectangle([x - 22, y - 10, x + tw + 22, y + 86], 18, fill=(0, 0, 0, 170))
        d.text((x, y), ln, font=f, fill=(255, 255, 255, 255)); y += 100
    if label:
        f2 = ImageFont.truetype(BOLD, 58); tw = d.textlength(label, font=f2); x = (W - tw) / 2; y2 = 1420
        d.rounded_rectangle([x - 26, y2 - 12, x + tw + 26, y2 + 78], 16, fill=(255, 64, 160, 235))
        d.text((x, y2), label, font=f2, fill=(255, 255, 255, 255))
    im.save(path)

sec = spec.get('sec', 2.2); parts = []
for i, (fn, label, pan) in enumerate(spec['shots']):
    ov = os.path.join(TMP, f'ov{i}.png'); overlay(spec['hook'], label, ov)
    src = os.path.join(SH, fn)
    sw, sh = Image.open(src).size
    sc_h = int(H * 1.12); sc_w = int(sw * sc_h / sh); sc_w += sc_w % 2
    span = sc_w - W
    x0, x1 = {'L': (0.15, 0.30), 'R': (0.70, 0.55), 'C': (0.42, 0.58)}[pan]
    xe = f"({x0}+({x1}-{x0})*t/{sec})*{span}"
    ye = f"({sc_h - H})*0.5*(1-t/{sec})"
    seg = os.path.join(TMP, f'seg{i}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(sec), '-i', src, '-i', ov,
        '-filter_complex', f"[0]scale={sc_w}:{sc_h},crop={W}:{H}:'{xe}':'{ye}',format=yuv420p[b];[b][1]overlay=0:0,fps=30",
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', seg], check=True)
    parts.append(seg)
lst = os.path.join(TMP, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
    '-c:v', 'copy', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out], check=True)
print(out)
