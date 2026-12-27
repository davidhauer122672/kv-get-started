#!/usr/bin/env python3
"""comparison_c1.py - Growth plan G1 recipe C1 "A vs B" (8-12 s) with G2 send line and G3 "Team 1 or Team 2".
Usage: python3 comparison_c1.py config.json
Config: out, hook (top line, emoji ok), left_label, right_label (e.g. "1 Tweezers", "2 Spoolie"),
        team_line (default "Team 1 or Team 2? Comment 1 or 2 👇"), send_line (shown from send_at s), send_at (default 3),
        clips: [{file, dur, speed}] (speed < 1 slows the clip), hold (seconds of frozen end frame, default 1.5),
        handle, ai_label, theme ("blush" | "night")
Layout: hook at top for the whole video; labels sit over the left/right halves; team line low-middle;
send line near the bottom. The last `hold` seconds freeze the final frame (clean split screen + both labels = cover frame).
"""
import json, sys, os, subprocess, tempfile, wave, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont

C = json.load(open(sys.argv[1]))
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import no_cartoons; no_cartoons.require_realistic(C)  # D-134
W, H, FPS = 1080, 1920, 30
GF = '/usr/share/fonts/truetype/google-fonts/'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
ACC = {'blush': (255, 170, 200), 'night': (255, 206, 84)}[C.get('theme', 'blush')]
def F(n, s): return ImageFont.truetype(GF + n, s)

def is_emoji(ch): return ord(ch) > 0x2100 and unicodedata.category(ch) in ('So', 'Sk')
def emoji_img(ch, size):
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox() or (0, 0, 136, 128)); return im.resize((max(1, int(size * im.width / im.height)), size), Image.LANCZOS)

def line(im, d, text, y, font, fill, cx=W // 2, maxw=W - 140, stroke=6):
    """centered text with emoji; wraps; returns next y"""
    text = text.replace('️', '')
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(''.join(c for c in t if not is_emoji(c)), font=font) + int(font.size * 0.95) * sum(is_emoji(c) for c in t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); sz = font.size
    for ln in lines:
        segs, buf = [], ''
        for ch in ln:
            if is_emoji(ch):
                if buf: segs.append(('t', buf)); buf = ''
                segs.append(('e', ch))
            else: buf += ch
        if buf: segs.append(('t', buf))
        wid = sum(d.textlength(s, font=font) if k == 't' else emoji_img(s, sz).width + 4 for k, s in segs)
        x = cx - wid / 2
        for k, s in segs:
            if k == 't': d.text((x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=(20, 20, 20)); x += d.textlength(s, font=font)
            else: e = emoji_img(s, sz); im.alpha_composite(e, (int(x), int(y + sz * 0.12))); x += e.width + 4
        y += int(sz * 1.3)
    return y

def overlay(show_send, final):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    line(im, d, C['hook'], 120, F('Poppins-Bold.ttf', 66), (255, 255, 255))
    lf = F('Poppins-Bold.ttf', 74 if final else 58)
    ly = int(H * (0.60 if final else 0.63))
    line(im, d, C['left_label'], ly, lf, ACC, cx=W // 4, maxw=W // 2 - 40)
    line(im, d, C['right_label'], ly, lf, ACC, cx=3 * W // 4, maxw=W // 2 - 40)
    line(im, d, C.get('team_line', 'Team 1 or Team 2? Comment 1 or 2 👇'), int(H * 0.72), F('Poppins-Bold.ttf', 46), (255, 255, 255), maxw=W - 60)
    if show_send and C.get('send_line'): line(im, d, C['send_line'], int(H * 0.81), F('Poppins-Bold.ttf', 44), ACC, stroke=5)
    s = F('Poppins-Medium.ttf', 30)
    d.text((W // 2, H - 110), C.get('ai_label', 'AI-generated') + '  ·  ' + C.get('handle', ''), font=s, fill=(255, 255, 255), anchor='mt', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

def music(path, total):
    sr = 44100; n = int(total * sr); t = np.arange(n) / sr; x = np.zeros(n); beat = 60 / 112
    prog = [[261.63, 329.63, 392.0], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66]]
    for b in range(int(total / beat) + 1):
        s = int(b * beat * sr); e = min(n, s + int(beat * sr))
        if s >= n: break
        tt = t[s:e] - t[s]
        for f in prog[(b // 4) % 4]: x[s:e] += 0.05 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 4)
        x[s:e] += 0.3 * np.sin(2 * np.pi * (60 + 80 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18)
    fe = int(0.8 * sr); x[-fe:] *= np.linspace(1, 0, fe)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.int16(np.clip(x, -1, 1) * 32767).tobytes())

def run(cmd): subprocess.run(cmd, check=True)

def main():
    tmp = tempfile.mkdtemp(); send_at = float(C.get('send_at', 3)); hold = float(C.get('hold', 1.5))
    # 1) body: concat clips (with speed), crop to 9:16
    parts = []
    for i, c in enumerate(C['clips']):
        sp = float(c.get('speed', 1)); dur = float(c.get('dur', 5)); p = os.path.join(tmp, f'c{i}.mp4')
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', c['file'], '-filter_complex',
             f'[0:v]setpts=PTS/{sp},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},'
             f'tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},setpts=PTS-STARTPTS,format=yuv420p[v]',
             '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', p]); parts.append(p)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    body = os.path.join(tmp, 'body.mp4'); run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', body])
    bdur = sum(float(c.get('dur', 5)) for c in C['clips'])
    # 2) final hold frame
    last = os.path.join(tmp, 'last.png'); run(['ffmpeg', '-y', '-loglevel', 'error', '-sseof', '-0.1', '-i', body, '-frames:v', '1', last])
    # 3) overlays
    o1, o2, o3 = (os.path.join(tmp, f'o{k}.png') for k in (1, 2, 3))
    overlay(False, False).save(o1); overlay(True, False).save(o2); overlay(True, True).save(o3)
    total = bdur + hold; wav = os.path.join(tmp, 'm.wav'); music(wav, total)
    fc = (f'[0:v][2:v]overlay=0:0:enable=\'lt(t,{send_at})\'[a];[a][3:v]overlay=0:0:enable=\'gte(t,{send_at})\'[b];'
          f'[1:v]scale={W}:{H},loop=loop={int(hold * FPS)}:size=1:start=0,fps={FPS},trim=duration={hold},setpts=PTS-STARTPTS[h];'
          f'[h][4:v]overlay=0:0[hf];[b][hf]concat=n=2:v=1:a=0,format=yuv420p[v]')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', body, '-loop', '1', '-i', last, '-i', o1, '-i', o2, '-i', o3, '-i', wav,
         '-filter_complex', fc, '-map', '[v]', '-map', '5:a', '-t', str(total), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
         '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '128k', '-r', str(FPS), '-movflags', '+faststart', C['out']])
    print('wrote', C['out'], f'{total:.1f}s')

if __name__ == '__main__':
    main()
