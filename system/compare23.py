#!/usr/bin/env python3
"""compare23.py - "Swap this for this" animated comparison video (top format in ViralHunter Health bucket).
Usage: python3 compare23.py config.json
Config keys:
  out, title (header, 2 lines max), hook (big opening line), pairs:[{bad,bad_label,good,good_label,fact}],
  tiles_dir, end_title, end_line, end_cta, handle, disclaimer, theme ("night" | "blush" | "dusk")
Exactly 23.0 s, 1080x1920, 30 fps, H.264 + AAC.
"""
import json, sys, os, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CFG = json.load(open(sys.argv[1]))
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import no_cartoons; no_cartoons.require_realistic(CFG)  # D-134
FPS, TOTAL, W, H = 30, 23.0, 1080, 1920
FONT_DIRS = ['/usr/share/fonts/truetype/google-fonts/', '/Library/Fonts/', os.path.expanduser('~/Library/Fonts/')]
def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()
FB = lambda s: font('Poppins-Bold.ttf', s)
FM = lambda s: font('Poppins-Medium.ttf', s)

THEMES = {
    'night': dict(top=(14, 22, 48), bot=(36, 48, 92), text=(255, 255, 255), accent=(255, 205, 90), sub=(200, 210, 235), card=(255, 255, 255, 235)),
    'blush': dict(top=(250, 236, 230), bot=(238, 214, 206), text=(92, 52, 40), accent=(190, 110, 90), sub=(130, 90, 78), card=(255, 255, 255, 240)),
    # Calm Evening Club: dusk lavender -> plum, apricot accent (matches the cup-and-moon logo)
    'dusk': dict(top=(58, 36, 74), bot=(118, 84, 140), text=(255, 247, 238), accent=(248, 188, 139), sub=(231, 221, 240), card=(255, 255, 255, 238)),
}
T = THEMES[CFG.get('theme', 'night')]
GREEN, RED = (46, 184, 92), (232, 64, 64)

def bg():
    g = np.linspace(0, 1, H)[:, None]
    top, bot = np.array(T['top']), np.array(T['bot'])
    arr = (top * (1 - g) + bot * g)[:, None, :].repeat(W, 1)
    im = Image.fromarray(arr.astype('uint8'), 'RGB')
    if CFG.get('theme', 'night') in ('night', 'dusk'):
        d = ImageDraw.Draw(im); rng = np.random.default_rng(7)
        for _ in range(140):
            x, y = rng.integers(0, W), rng.integers(0, int(H * 0.7)); r = rng.choice([1, 1, 2])
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    return im
BG = bg()
TILES = {}
def tile(name, size):
    key = (name, size)
    if key not in TILES:
        im = Image.open(os.path.join(CFG['tiles_dir'], name + '.png')).convert('RGBA')
        im.thumbnail((size, size), Image.LANCZOS); TILES[key] = im
    return TILES[key]

def ease_out_back(t):
    t = max(0.0, min(1.0, t)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def ctext(d, y, text, f, fill, maxw=W - 120, stroke=0, sfill=None, lh=1.15):
    for ln in wrap(d, text, f, maxw):
        w_ = d.textlength(ln, font=f)
        d.text(((W - w_) / 2, y), ln, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        y += int(f.size * lh)
    return y

def badge(d, cx, cy, ok, r=46):
    col = GREEN if ok else RED
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=6)
    if ok:
        d.line([(cx - 22, cy + 2), (cx - 6, cy + 20), (cx + 24, cy - 18)], fill=(255, 255, 255), width=12, joint='curve')
    else:
        d.line([(cx - 18, cy - 18), (cx + 18, cy + 18)], fill=(255, 255, 255), width=12)
        d.line([(cx + 18, cy - 18), (cx - 18, cy + 18)], fill=(255, 255, 255), width=12)

HOOK_END, END_LEN = 2.6, 3.4
pairs = CFG['pairs']; PAIR = (TOTAL - HOOK_END - END_LEN) / len(pairs)
handle = CFG.get('handle', '')

def header(d):
    y = 110
    for ln in CFG['title'].split('\n'):
        f = FB(64); w_ = d.textlength(ln, font=f)
        d.text(((W - w_) / 2, y), ln, font=f, fill=T['text']); y += 78
    return y

def frame(t):
    im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA')
    if t < HOOK_END:
        k = ease_out_back(t / 0.5)
        f = FB(int(96 * max(0.3, k)))
        ctext(d, 600, CFG['hook'], f, T['accent'], stroke=4, sfill=(0, 0, 0, 120) if CFG.get('theme') in ('night', 'dusk') else None)
        p0 = pairs[0]
        b = tile(p0['bad'], 380); g = tile(p0['good'], 380)
        im2 = im.convert('RGBA'); im2.alpha_composite(b, (int(W * 0.27 - b.width / 2), 1060)); im2.alpha_composite(g, (int(W * 0.73 - g.width / 2), 1060))
        d2 = ImageDraw.Draw(im2); badge(d2, int(W * 0.27), 1010, False); badge(d2, int(W * 0.73), 1010, True)
        ctext(d2, 1560, CFG.get('hook_sub', 'Save this for tonight'), FM(52), T['sub'])
        im = im2.convert('RGB')
    elif t < TOTAL - END_LEN:
        i = int((t - HOOK_END) // PAIR); lt = (t - HOOK_END) - i * PAIR; p = pairs[i]
        im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
        header(d)
        d.text((W - 170, 52), f'{i + 1}/{len(pairs)}', font=FM(44), fill=T['sub'])
        # cards
        cy = 470; ch = 760
        for side, (name, label, ok, delay) in enumerate([(p['bad'], p['bad_label'], False, 0.0), (p['good'], p['good_label'], True, 0.35)]):
            k = ease_out_back((lt - delay) / 0.45)
            if k <= 0: continue
            cx = int(W * (0.27 if side == 0 else 0.73)); cw = 470
            card = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle([0, 0, cw - 1, ch - 1], 48, fill=T['card'], outline=(GREEN if ok else RED) + (255,), width=10)
            tl = tile(name, 380); card.alpha_composite(tl, (int((cw - tl.width) / 2), 70 + int((420 - tl.height) / 2)))
            lf = FB(46); lines = wrap(cd, label, lf, cw - 50); yy = 520
            for ln in lines[:2]:
                wl = cd.textlength(ln, font=lf); cd.text(((cw - wl) / 2, yy), ln, font=lf, fill=(40, 40, 50)); yy += 56
            cd.text(((cw - cd.textlength('AVOID' if not ok else 'TRY THIS', font=FM(36))) / 2, ch - 90), 'AVOID' if not ok else 'TRY THIS', font=FM(36), fill=(GREEN if ok else RED))
            s = max(0.05, k); card = card.resize((max(1, int(cw * s)), max(1, int(ch * s))), Image.LANCZOS)
            im.alpha_composite(card, (int(cx - card.width / 2), int(cy + ch / 2 - card.height / 2)))
            if k > 0.6: badge(d, cx, cy - 10, ok)
        # arrow
        if lt > 0.3:
            ay = cy + 300; d.polygon([(500, ay - 30), (580, ay), (500, ay + 30)], fill=T['accent'] + (255,))
        if lt > 0.7:
            ctext(d, 1300, p['fact'], FM(48), T['text'], maxw=W - 160)
        im = im.convert('RGB')
    else:
        lt = t - (TOTAL - END_LEN); k = ease_out_back(lt / 0.5)
        im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
        y = ctext(d, 520, CFG['end_title'], FB(int(84 * max(0.3, k))), T['accent'])
        y = ctext(d, y + 40, CFG['end_line'], FM(56), T['text'])
        y = ctext(d, y + 60, CFG['end_cta'], FB(58), T['text'])
        ctext(d, 1640, CFG.get('disclaimer', ''), FM(34), T['sub'])
        im = im.convert('RGB')
    d = ImageDraw.Draw(im)
    if handle:
        d.text((60, H - 110), handle, font=FM(36), fill=T['sub'])
    return im

def audio(path):
    sr = 44100; n = int(TOTAL * sr); t = np.arange(n) / sr
    chords = [[220, 277.18, 329.63], [196, 246.94, 293.66], [174.61, 220, 261.63], [196, 246.94, 293.66]]
    x = np.zeros(n)
    for i, ch in enumerate(chords * 3):
        s = int(i * 2.0 * sr); e = min(n, s + int(2.4 * sr))
        if s >= n: break
        tt = t[s:e] - t[s]; env = np.minimum(1, tt / 0.4) * np.exp(-tt * 0.6)
        for f in ch: x[s:e] += 0.05 * np.sin(2 * np.pi * f * tt) * env
    pops = [0.05] + [HOOK_END + i * PAIR + o for i in range(len(pairs)) for o in (0.0, 0.35)] + [TOTAL - END_LEN]
    for p in pops:
        s = int(p * sr); e = min(n, s + int(0.12 * sr)); tt = t[s:e] - t[s]
        x[s:e] += 0.25 * np.sin(2 * np.pi * (900 - 3000 * tt) * tt) * np.exp(-tt * 40)
    fade = np.ones(n); fe = int(1.5 * sr); fade[-fe:] = np.linspace(1, 0, fe); x *= fade
    x = np.int16(np.clip(x, -1, 1) * 32767)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())

if __name__ == '__main__':
    out = CFG['out']; tmp = out + '.audio.wav'; audio(tmp)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', tmp, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '128k',
                          '-t', str(TOTAL), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k in range(int(TOTAL * FPS)):
        p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(tmp); print('wrote', out)
