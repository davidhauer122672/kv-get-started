#!/usr/bin/env python3
"""overlay_cut.py - lane E/D cutter: join raw takes, scale to 1080x1920, burn timed centered text, AI label, loudnorm.

Usage: python3 system/overlay_cut.py CONFIG.json
CONFIG: {"out": "path.mp4",
  "clips": [{"src": "raw.mp4", "ss": 0, "t": 5.0}],            # joined in order (hard cuts)
  "band": {"src": "other.mp4", "y0": 0, "y1": 470},           # optional: copy a pixel band from an aligned cut
  "label": "AI-generated · Linda is an AI character",          # small label, whole video
  "keep_audio": true,                                          # concat the clips' own audio + loudnorm -14 LUFS (else silent)
  "label_y": 1745,
  "texts": [{"text": "Line", "start": 0, "end": 2.5, "y": 820, "size": 76, "color": "white"|"yellow"|"#hex",
             "box": true, "maxw": 920}]}
Text is centred horizontally; y is the top of the block. Every block stays inside x 80-1000 (D-023 safe zone).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
COL = {'white': (255, 255, 255), 'yellow': (255, 214, 10)}


def wrap(draw, text, font, maxw):
    out = []
    for para in text.split('\n'):
        words, line = para.split(), ''
        for w in words:
            cand = (line + ' ' + w).strip()
            if draw.textlength(cand, font=font) <= maxw or not line:
                line = cand
            else:
                out.append(line); line = w
        out.append(line)
    return out


def text_png(t, path):
    font = ImageFont.truetype(FONT, t.get('size', 72))
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lines = wrap(d, t['text'], font, t.get('maxw', 900))
    asc, desc = font.getmetrics(); lh = int((asc + desc) * 1.08)
    y = t['y']
    col = COL.get(t.get('color', 'white'), None) or tuple(int(t['color'][i:i + 2], 16) for i in (1, 3, 5))
    if t.get('box', True):
        w = max(d.textlength(l, font=font) for l in lines)
        pad = 22
        d.rounded_rectangle([540 - w / 2 - pad, y - pad / 2, 540 + w / 2 + pad, y + lh * len(lines) + pad / 2], 24,
                            fill=(15, 18, 30, 170))
    for l in lines:
        w = d.textlength(l, font=font); x = 540 - w / 2
        assert x >= 60 and x + w <= 1020, f'text outside safe zone: {l!r}'
        for dx, dy in ((3, 3), (2, 2)):
            d.text((x + dx, y + dy), l, font=font, fill=(0, 0, 0, 160))
        d.text((x, y), l, font=font, fill=col + (255,), stroke_width=t.get('stroke', 0), stroke_fill=(0, 0, 0, 255))
        y += lh
    img.save(path)


def main(cfg_path):
    c = json.load(open(cfg_path)); tmp = tempfile.mkdtemp()
    inputs, filt = [], []
    for i, cl in enumerate(c['clips']):
        inputs += ['-ss', str(cl.get('ss', 0)), '-t', str(cl['t']), '-i', cl['src']]
        filt.append(f'[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[v{i}]')
    n = len(c['clips'])
    keep = c.get('keep_audio')
    if keep:
        for i in range(n):
            filt.append(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{c["clips"][i]["t"]},asetpts=PTS-STARTPTS[a{i}]')
        filt.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[base][acat]')
        filt.append('[acat]loudnorm=I=-14:TP=-1.5:LRA=11[aout]')
    else:
        filt.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[base]')
    total = sum(cl['t'] for cl in c['clips'])
    k = n; last = 'base'
    if c.get('band'):
        b = c['band']; inputs += ['-i', b['src']]
        filt.append(f'[{k}:v]scale=1080:1920,fps=30,crop=1080:{b["y1"] - b["y0"]}:0:{b["y0"]}[band]')
        filt.append(f'[{last}][band]overlay=0:{b["y0"]}:shortest=1[b0]'); last = 'b0'; k += 1
    texts = list(c.get('texts', []))
    if c.get('label'):
        texts.append({'text': c['label'], 'start': 0, 'end': total + 1, 'y': c.get('label_y', 1745), 'size': 30, 'box': False})
    for j, t in enumerate(texts):
        p = os.path.join(tmp, f't{j}.png'); text_png(t, p)
        inputs += ['-loop', '1', '-t', str(total), '-i', p]
        filt.append(f'[{last}][{k}:v]overlay=0:0:enable=\'between(t,{t["start"]},{t["end"]})\'[o{j}]'); last = f'o{j}'; k += 1
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + [
        '-f', 'lavfi', '-t', str(total), '-i', 'anullsrc=r=44100:cl=stereo',
        '-filter_complex', ';'.join(filt), '-map', f'[{last}]', '-map', '[aout]' if keep else f'{k}:a',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k',
        '-t', str(total), '-movflags', '+faststart', c['out']]
    subprocess.run(cmd, check=True)
    print(json.dumps({'out': c['out'], 'dur': total}))


if __name__ == '__main__':
    main(sys.argv[1])
