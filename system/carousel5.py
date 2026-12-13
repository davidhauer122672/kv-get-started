#!/usr/bin/env python3
"""carousel5.py - Growth plan G2 5-slide carousel (1080x1350, 4:5) from a winning video.
Usage: python3 carousel5.py config.json
Config: out_prefix (writes <prefix>_1.jpg ... _5.jpg), video (source winner, frames used as backgrounds),
        frame_times [5 seconds], theme ("blush"|"night"), handle, ai_label,
        slides: [{title, body (optional, \\n allowed), small (optional)}] x5  (slide 1 = hook, 2-4 = points,
        5 = checklist + send line). v_align "center" (default, D-023) or "top" (legacy); center_y (0.5; a slide may override it, e.g. 0.68 to sit below centered faces).
        No emoji in on-screen text (Compendium Part 9).
"""
import json, sys, os, subprocess, tempfile, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter

C = json.load(open(sys.argv[1]))
W, H = 1080, 1350
GF = '/usr/share/fonts/truetype/google-fonts/'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
ACC = {'blush': (255, 170, 200), 'night': (255, 206, 84), 'MSL': (207, 176, 122), 'GBL': (216, 164, 143), 'CEC': (224, 170, 99)}[C.get('theme', 'blush')]  # MSL/GBL/CEC = brand system v2 metals
def F(n, s): return ImageFont.truetype(GF + n, s)
def is_emoji(ch): return ord(ch) > 0x2100 and unicodedata.category(ch) in ('So', 'Sk')
def emoji_img(ch, size):
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox() or (0, 0, 136, 128)); return im.resize((max(1, int(size * im.width / im.height)), size), Image.LANCZOS)

def draw(im, d, text, y, font, fill, maxw=W - 160, align='center', x0=80):
    text = text.replace('️', '').replace('‍', ''); sz = font.size
    for para in text.split('\n'):
        words, lines, cur = para.split(' '), [], ''
        for w in words:
            t = (cur + ' ' + w).strip()
            wid = d.textlength(''.join(c for c in t if not is_emoji(c)), font=font) + int(sz * 0.95) * sum(is_emoji(c) for c in t)
            if wid <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        for ln in lines:
            segs, buf = [], ''
            for ch in ln:
                if is_emoji(ch):
                    if buf: segs.append(('t', buf)); buf = ''
                    segs.append(('e', ch))
                else: buf += ch
            if buf: segs.append(('t', buf))
            tw = sum(d.textlength(s, font=font) if k == 't' else emoji_img(s, sz).width + 4 for k, s in segs)
            x = (W - tw) / 2 if align == 'center' else x0
            for k, s in segs:
                if k == 't': d.text((x, y), s, font=font, fill=fill, stroke_width=4, stroke_fill=(25, 20, 25)); x += d.textlength(s, font=font)
                else: e = emoji_img(s, sz); im.alpha_composite(e, (int(x), int(y + sz * 0.12))); x += e.width + 4
            y += int(sz * 1.32)
    return y

def frame(t, path):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t), '-i', C['video'], '-frames:v', '1', path], check=True)
    im = Image.open(path).convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    l, tp = (im.width - W) // 2, min(int(C.get('crop_top', (im.height - H) // 2)), im.height - H); return im.crop((l, tp, l + W, tp + H))

tmp = tempfile.mkdtemp(); outs = []
for i, sl in enumerate(C['slides']):
    bg = frame(C['frame_times'][i], os.path.join(tmp, f'f{i}.png'))
    if i > 0: bg = bg.filter(ImageFilter.GaussianBlur(6))
    im = bg.convert('RGBA'); shade = Image.new('RGBA', (W, H), (20, 12, 20, 70 if i == 0 else 140)); im.alpha_composite(shade)
    d = ImageDraw.Draw(im)
    def block(img, dr, y0):
        y = draw(img, dr, sl['title'], y0, F('Poppins-Bold.ttf', 72 if i == 0 else 60), (255, 255, 255))
        if sl.get('body'):
            y += 30
            y = draw(img, dr, sl['body'], y, F('Poppins-Medium.ttf', 50), (255, 255, 255), align='left' if i == 4 else 'center', x0=140)
        if sl.get('small') and C.get('v_align', 'center') == 'center':
            y += 40; y = draw(img, dr, sl['small'], y, F('Poppins-Bold.ttf', 44), ACC)
        return y
    if C.get('v_align', 'center') == 'center':  # D-023: text block dead center in the safe zone (default)
        scratch = Image.new('RGBA', (W, H)); hgt = block(scratch, ImageDraw.Draw(scratch), 0)
        block(im, d, int(H * sl.get('center_y', C.get('center_y', 0.5)) - hgt / 2))
    else:  # legacy top layout (pre-D-023)
        block(im, d, 110 if i == 0 else 180)
        if sl.get('small'):
            draw(im, d, sl['small'], H - 300 if i else H - 220, F('Poppins-Bold.ttf', 44), ACC)
    sm = F('Poppins-Medium.ttf', 28)
    d.text((W // 2, H - 80), f"{C.get('ai_label', 'AI-generated')}  ·  {C.get('handle', '')}  ·  {i + 1}/5", font=sm, fill=(255, 255, 255), anchor='mt', stroke_width=3, stroke_fill=(0, 0, 0))
    out = f"{C['out_prefix']}_{i + 1}.jpg"; im.convert('RGB').save(out, quality=90); outs.append(out)
print(json.dumps(outs))
