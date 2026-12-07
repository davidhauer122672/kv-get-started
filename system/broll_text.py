#!/usr/bin/env python3
"""broll_text.py - course SOP "B-roll + text" video: AI-host B-roll clip + on-screen hook.
Usage: python3 broll_text.py config.json
Config: clip, out, hook (1-3 short lines, \\n allowed), sub (e.g. "(READ CAPTION)"), handle, ai_label (default "AI-generated"),
        loop_to (seconds, optional: loop the clip up to this length), y (hook top position 0-1, default 0.16)
Text is drawn with Pillow onto a transparent PNG and overlaid with ffmpeg (1080x1920, H.264, AAC silent track if no audio).
"""
import json, sys, subprocess, os, tempfile
from PIL import Image, ImageDraw, ImageFont
C = json.load(open(sys.argv[1]))
W, H = 1080, 1920
def font(name, size):
    for d in ('/usr/share/fonts/truetype/google-fonts', os.path.expanduser('~/Library/Fonts'), '/Library/Fonts'):
        p = os.path.join(d, name)
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
FB, FM = font('Poppins-Bold.ttf', 66), font('Poppins-Medium.ttf', 40)
img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
def wrap(text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out
y = int(H * C.get('y', 0.16))
for line in wrap(C['hook'], FB, W - 140):
    d.text((W // 2, y), line, font=FB, fill=(255, 255, 255), anchor='mt', stroke_width=6, stroke_fill=(30, 18, 40))
    y += 82
if C.get('sub'):
    y += 14
    d.text((W // 2, y), C['sub'], font=FM, fill=(248, 188, 139), anchor='mt', stroke_width=4, stroke_fill=(30, 18, 40))
small = font('Poppins-Medium.ttf', 30)
d.text((W // 2, H - 150), C.get('ai_label', 'AI-generated'), font=small, fill=(255, 255, 255, 230), anchor='mt', stroke_width=3, stroke_fill=(30, 18, 40))
d.text((W // 2, H - 105), C.get('handle', ''), font=small, fill=(255, 255, 255, 230), anchor='mt', stroke_width=3, stroke_fill=(30, 18, 40))
tmp = tempfile.mkdtemp(); ov = os.path.join(tmp, 'ov.png'); img.save(ov)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', C['clip']], capture_output=True, text=True).stdout or 0)
inp = ['-stream_loop', '-1'] if C.get('loop_to') and C['loop_to'] > dur else []
length = C.get('loop_to') or dur
has_audio = bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', C['clip']], capture_output=True, text=True).stdout.strip())
cmd = ['ffmpeg', '-y', '-loglevel', 'error', *inp, '-i', C['clip'], '-i', ov]
if not has_audio: cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']
cmd += ['-filter_complex', f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[b];[b][1:v]overlay=0:0,format=yuv420p[v]',
        '-map', '[v]', '-map', '0:a' if has_audio else '2:a', '-t', str(length), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
        '-c:a', 'aac', '-b:a', '128k', '-r', '30', '-movflags', '+faststart', C['out']]
subprocess.run(cmd, check=True); print('wrote', C['out'])
