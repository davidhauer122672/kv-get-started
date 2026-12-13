#!/usr/bin/env python3
"""flow23.py - lane B (Flow) video at the D-051 length: join 1-N Veo shots (e.g. one 8 s shot for 7-10 s, 8 + 8 + 7 s for 23 s) and add timed centered text (D-023),
the AI label throughout and a closing question / CTA card. Production Model section 4, step 6.
Usage: python3 flow23.py config.json   (or via pipeline.py render, kind "flow23")
Config: {"clips": [s1, s2, s3], "durs": [8, 8, 7], "out": "...mp4",
         "texts": [{"t0": 0, "t1": 3.5, "lines": ["..."], "card": false}, ...],
         "ai_label": "AI-generated video", "handle": "@...", "y": 0.60, "keep_audio": true, "page": "MSL|GBL|CEC"}
"page" adds the brand-system page mark above the closing card (system/brand/, Dec 13).
Text sits dead center in the safe zone (captions at the bottom of the center zone, nothing on the edges).
A "card": true text gets a soft dark panel behind it (closing question card).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

C = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
def font(name, size):
    for d in ('/usr/share/fonts/truetype/google-fonts', os.path.expanduser('~/Library/Fonts'), '/Library/Fonts'):
        p = os.path.join(d, name)
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
FB, FS = font('Poppins-Bold.ttf', 70), font('Poppins-Medium.ttf', 30)
tmp = tempfile.mkdtemp()

def wrap(d, text, f, maxw):
    out, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: line = t
        else: out.append(line); line = w
    return out + [line]

def overlay(i, spec):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lines = [l for raw in spec['lines'] for l in wrap(d, raw, FB, W - 200)]
    lh = 84; block = lh * len(lines); y0 = int(H * C.get('y', 0.60)) - block // 2
    if spec.get('card'):
        d.rounded_rectangle([70, y0 - 40, W - 70, y0 + block + 30], radius=36, fill=(15, 20, 35, 185))
        # brand system v2: page mark (round avatar art) sits above the closing card; no extra video length
        mk = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'brand', f"{C.get('page', '')}_avatar.png")
        if C.get('page') and os.path.exists(mk):
            m = Image.open(mk).convert('RGBA').resize((150, 150))
            mask = Image.new('L', (150, 150), 0); ImageDraw.Draw(mask).ellipse([0, 0, 149, 149], fill=255)
            img.paste(m, (W // 2 - 75, max(40, y0 - 40 - 170)), mask)
    for k, l in enumerate(lines):
        d.text((W // 2, y0 + k * lh), l, font=FB, fill=(255, 255, 255), anchor='mt', stroke_width=6, stroke_fill=(20, 16, 30))
    # AI label + handle: small, inside the safe zone, below the text block
    d.text((W // 2, int(H * 0.78)), C.get('ai_label', 'AI-generated video'), font=FS, fill=(255, 255, 255, 235), anchor='mt', stroke_width=3, stroke_fill=(20, 16, 30))
    if C.get('handle'):
        d.text((W // 2, int(H * 0.78) + 40), C['handle'], font=FS, fill=(255, 255, 255, 235), anchor='mt', stroke_width=3, stroke_fill=(20, 16, 30))
    p = os.path.join(tmp, f'ov{i}.png'); img.save(p); return p

# 1) join the shots, trimmed to their durations, scaled/cropped to 1080x1920
durs = C.get('durs', [8, 8, 7]); total = sum(durs)
cmd = ['ffmpeg', '-y', '-loglevel', 'error']
for c in C['clips']: cmd += ['-i', c]
fc = ''
for k, (c, dd) in enumerate(zip(C['clips'], durs)):
    fc += (f'[{k}:v]trim=0:{dd},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}[v{k}];'
           f'[{k}:a]atrim=0:{dd},asetpts=PTS-STARTPTS,aresample=44100,afade=t=in:d=0.15,afade=t=out:st={dd - 0.2}:d=0.2[a{k}];')
fc += ''.join(f'[v{k}][a{k}]' for k in range(len(durs))) + f'concat=n={len(durs)}:v=1:a=1[v][a]'
joined = os.path.join(tmp, 'joined.mp4')
subprocess.run(cmd + ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', joined], check=True)

# 2) timed overlays
ovs = [overlay(i, s) for i, s in enumerate(C['texts'])]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', joined]
for o in ovs: cmd += ['-i', o]
chain, last = '', '0:v'
for i, s in enumerate(C['texts']):
    nxt = f'o{i}'
    chain += f"[{last}][{i + 1}:v]overlay=0:0:enable='between(t,{s['t0']},{s['t1']})'[{nxt}];"
    last = nxt
chain += f'[{last}]format=yuv420p[vout]'
af = ['-map', '0:a', '-c:a', 'aac', '-b:a', '128k'] if C.get('keep_audio', True) else ['-an']
subprocess.run(cmd + ['-filter_complex', chain, '-map', '[vout]', *af, '-t', str(total), '-c:v', 'libx264', '-preset', 'medium',
                      '-crf', '20', '-r', str(FPS), '-movflags', '+faststart', C['out']], check=True)
print('wrote', C['out'])
