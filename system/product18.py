#!/usr/bin/env python3
"""product18.py - short affiliate product video built only from the brand's own photos and claims.
Usage: python3 product18.py config.json
Config keys:
  out, theme ("blush" | "night"), handle, hook (big opening line), hook_sub,
  scenes: [{img, title, sub, dur}]  (img = path to a brand product photo; dur in seconds),
  cta_title, cta_line, keyword (e.g. "BROWS"), credit (e.g. "Product photos: Solae"), ad_tag ("#ad")
Hook 2.5 s + scenes + CTA 3.5 s. 1080x1920, 30 fps, H.264 + AAC.
"""
import json, sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CFG = json.load(open(sys.argv[1]))
FPS, W, H = 30, 1080, 1920
HOOK, CTA = 2.5, 3.5
SCENES = CFG['scenes']
TOTAL = HOOK + sum(s['dur'] for s in SCENES) + CTA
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
    'blush': dict(top=(250, 236, 230), bot=(238, 214, 206), text=(92, 52, 40), accent=(190, 110, 90), sub=(130, 90, 78)),
    'night': dict(top=(18, 24, 48), bot=(8, 10, 24), text=(240, 236, 255), accent=(255, 214, 120), sub=(190, 190, 220)),
}
T = THEMES[CFG.get('theme', 'blush')]

def bg():
    g = np.linspace(0, 1, H)[:, None, None]
    a = np.array(T['top'])[None, None, :] * (1 - g) + np.array(T['bot'])[None, None, :] * g
    return Image.fromarray(np.repeat(a, W, axis=1).astype(np.uint8))
BG = bg()

def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w_ in para.split():
            t = (cur + ' ' + w_).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: out.append(cur); cur = w_
        out.append(cur)
    return out

def ctext(d, y, text, f, fill, maxw=W - 140, lh=1.15):
    for ln in wrap(d, text, f, maxw):
        w_ = d.textlength(ln, font=f)
        d.text(((W - w_) / 2, y), ln, font=f, fill=fill)
        y += int(f.size * lh)
    return y

IMGS = {}
def photo(path):
    if path not in IMGS:
        im = Image.open(path).convert('RGB'); s = 900 / im.width
        IMGS[path] = im.resize((900, int(im.height * s)), Image.LANCZOS)
    return IMGS[path]

def card(im, k):
    """Ken-Burns zoom (k from 0..1) inside a rounded white frame."""
    z = 1.0 + 0.08 * k
    w, h = int(900 * z), int(im.height * z)
    big = im.resize((w, h), Image.LANCZOS)
    x0, y0 = (w - 900) // 2, (h - im.height) // 2
    crop = big.crop((x0, y0, x0 + 900, y0 + im.height))
    mask = Image.new('L', crop.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, crop.width, crop.height], 40, fill=255)
    return crop, mask

def ease(x): return 1 - (1 - min(max(x, 0), 1)) ** 3

def frame(t):
    im = BG.copy(); d = ImageDraw.Draw(im)
    if t < HOOK:
        a = ease(t / 0.5)
        y = ctext(d, 560 - int(40 * (1 - a)), CFG['hook'], FB(96), T['accent'])
        ctext(d, y + 30, CFG.get('hook_sub', ''), FM(52), T['sub'])
        ph = photo(SCENES[0]['img']); c, m = card(ph, t / HOOK)
        c = c.resize((600, int(c.height * 600 / 900))); m = m.resize(c.size)
        im.paste(c, ((W - 600) // 2, 1080), m)
    elif t < TOTAL - CTA:
        t0 = HOOK
        for s in SCENES:
            if t < t0 + s['dur']: break
            t0 += s['dur']
        k = (t - t0) / s['dur']
        ctext(d, 230, s['title'], FB(80), T['text'])
        ph = photo(s['img']); c, m = card(ph, k)
        y = 560
        im.paste(c, ((W - 900) // 2, y), m)
        ctext(d, y + c.height + 50, s.get('sub', ''), FM(54), T['sub'])
    else:
        a = ease((t - (TOTAL - CTA)) / 0.4)
        y = ctext(d, 600, CFG['cta_title'], FB(86), T['accent'])
        kw = CFG['keyword']; f = FB(130); w_ = d.textlength(kw, font=f)
        bx0, by0 = (W - w_) / 2 - 50, y + 60
        d.rounded_rectangle([bx0, by0, bx0 + w_ + 100, by0 + 200], 40, fill=T['accent'])
        d.text(((W - w_) / 2, by0 + 15), kw, font=f, fill=(255, 255, 255))
        ctext(d, by0 + 260, CFG['cta_line'], FM(52), T['sub'])
    # persistent labels
    d.text((60, 70), CFG.get('ad_tag', '#ad'), font=FB(44), fill=T['accent'])
    cr = CFG.get('credit', '')
    if cr:
        w_ = d.textlength(cr, font=FM(32)); d.text((W - 60 - w_, 80), cr, font=FM(32), fill=T['sub'])
    d.text((60, H - 110), CFG.get('handle', ''), font=FM(36), fill=T['sub'])
    return im

def audio(path):
    sr = 44100; n = int(TOTAL * sr); t = np.arange(n) / sr
    chords = [[261.63, 329.63, 392.0], [220, 261.63, 329.63], [174.61, 220, 261.63], [196, 246.94, 293.66]]
    x = np.zeros(n)
    for i in range(int(TOTAL / 2) + 1):
        ch = chords[i % 4]; s = int(i * 2.0 * sr); e = min(n, s + int(2.4 * sr))
        if s >= n: break
        tt = t[s:e] - t[s]; env = np.minimum(1, tt / 0.4) * np.exp(-tt * 0.6)
        for f in ch: x[s:e] += 0.05 * np.sin(2 * np.pi * f * tt) * env
    cuts = [0.05, HOOK]; acc = HOOK
    for s in SCENES: acc += s['dur']; cuts.append(acc)
    for p in cuts:
        s = int(p * sr); e = min(n, s + int(0.12 * sr)); tt = t[s:e] - t[s]
        x[s:e] += 0.22 * np.sin(2 * np.pi * (900 - 3000 * tt) * tt) * np.exp(-tt * 40)
    fe = int(1.5 * sr); x[-fe:] *= np.linspace(1, 0, fe)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.int16(np.clip(x, -1, 1) * 32767).tobytes())

if __name__ == '__main__':
    out = CFG['out']; tmp = out + '.audio.wav'; audio(tmp)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', tmp, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '128k',
                          '-t', f'{TOTAL:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k in range(int(TOTAL * FPS)):
        p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(tmp); print('wrote', out, f'{TOTAL:.1f}s')
