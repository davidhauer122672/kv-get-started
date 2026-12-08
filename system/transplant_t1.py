#!/usr/bin/env python3
"""transplant_t1.py - TRANSPLANT T1 "old way vs 2026 way" format (format_recipes.md, J5 test).
Usage: python3 transplant_t1.py config.json
Config: out, handle, ai_label (default "AI-generated"), music ("upbeat"),
        scenes: [{file, text, dur}]  (3 scenes: HOOK old way / PAYOFF new way / CTA group shot; text may contain emoji)
Each clip is cropped to 1080x1920; one centered white line with dark shadow sits in the upper third (emoji drawn with
Noto Color Emoji). Small AI label + handle at the bottom. Upbeat synthetic music bed, no voice.
"""
import json, sys, os, subprocess, tempfile, wave, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont

C = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
GF = '/usr/share/fonts/truetype/google-fonts/'
FB = ImageFont.truetype(GF + 'Poppins-Bold.ttf', 70)
FS = ImageFont.truetype(GF + 'Poppins-Medium.ttf', 32)
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'

def is_emoji(ch):
    return ord(ch) > 0x2100 and unicodedata.category(ch) in ('So', 'Sk', 'Mn', 'Cf')

def emoji_img(ch, size):
    f = ImageFont.truetype(EMO, 109)
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox() or (0, 0, 136, 128))
    return im.resize((int(size * im.width / im.height), size), Image.LANCZOS)

def runs(text):
    out, cur, emo = [], '', None
    for ch in text:
        e = is_emoji(ch)
        if ch == '️': continue
        if emo is None or e == emo: cur += ch
        else: out.append((emo, cur)); cur = ch
        emo = e
    if cur: out.append((emo, cur))
    return out

def wrap(d, text, maxw):
    words, lines, line = text.split(' '), [], ''
    for w in words:
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=FB) <= maxw: line = t
        else: lines.append(line); line = w
    lines.append(line); return lines

def overlay(text):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = int(H * C.get("y", 0.11))
    for line in wrap(d, text, W - 160):
        parts = runs(line); widths = []
        for e, s in parts:
            widths.append(sum(emoji_img(c, 72).width + 6 for c in s) if e else d.textlength(s, font=FB))
        x = (W - sum(widths)) / 2
        for (e, s), wd in zip(parts, widths):
            if e:
                for c in s:
                    ei = emoji_img(c, 72); im.alpha_composite(ei, (int(x), y + 8)); x += ei.width + 6
            else:
                d.text((x, y), s, font=FB, fill=(255, 255, 255), stroke_width=6, stroke_fill=(20, 20, 20)); x += wd
        y += 92
    lab = C.get('ai_label', 'AI-generated')
    d.text((W // 2, H - 170), lab, font=FS, fill=(255, 255, 255), anchor='mt', stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((W // 2, H - 125), C.get('handle', ''), font=FS, fill=(255, 255, 255), anchor='mt', stroke_width=3, stroke_fill=(0, 0, 0))
    return im

def music(path, total):
    sr = 44100; n = int(total * sr); t = np.arange(n) / sr; x = np.zeros(n)
    bpm = 116; beat = 60 / bpm
    prog = [[261.63, 329.63, 392.0], [196.0, 246.94, 293.66], [220.0, 261.63, 329.63], [174.61, 220.0, 261.63]]
    nb = int(total / beat) + 1
    for b in range(nb):
        s = int(b * beat * sr); e = min(n, s + int(beat * sr))
        if s >= n: break
        tt = t[s:e] - t[s]
        ch = prog[(b // 4) % 4]
        env = np.exp(-tt * 5)
        for f in ch: x[s:e] += 0.05 * np.sin(2 * np.pi * f * tt) * env
        x[s:e] += 0.35 * np.sin(2 * np.pi * (60 + 80 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18)  # kick
        if b % 2:  # off-beat hat
            hs = int(s + beat / 2 * sr); he = min(n, hs + int(0.04 * sr))
            if hs < n: x[hs:he] += 0.06 * np.random.uniform(-1, 1, he - hs)
    fe = int(1.0 * sr); x[-fe:] *= np.linspace(1, 0, fe)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.int16(np.clip(x, -1, 1) * 32767).tobytes())

def main():
    tmp = tempfile.mkdtemp(); parts = []; acc = 0.0
    for i, s in enumerate(C['scenes']):
        dur = float(s.get('dur', 5)); ov = os.path.join(tmp, f'ov{i}.png'); overlay(s['text']).save(ov)
        part = os.path.join(tmp, f'p{i}.mp4')
        vf = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},'
              f'tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0,format=yuv420p[o]')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', s['file'], '-i', ov, '-filter_complex', vf, '-map', '[o]', '-an',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', part], check=True)
        parts.append(part); acc += dur
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    wav = os.path.join(tmp, 'm.wav'); music(wav, acc)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '128k', '-shortest', '-movflags', '+faststart', C['out']], check=True)
    print('wrote', C['out'], f'{acc:.1f}s')

if __name__ == '__main__':
    main()
