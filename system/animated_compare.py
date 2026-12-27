#!/usr/bin/env python3
"""animated_compare.py - assemble the "two characters react to food/habit pairs" format
(matches @nutri_balance_zone / @diet.xperts top videos).
Usage: python3 animated_compare.py config.json
Config keys:
  out, theme ("night" | "blush"), title (fixed top title), brand (small name under the label),
  handle, clips: [{file, label, dur}]  (file = image-to-video clip for one pair, label like "Late Coffee VS Chamomile"),
  end_line (optional last-clip caption, e.g. "Which swap are you trying first?"), ai_tag ("AI-generated")
Each clip is scaled/cropped to 1080x1920, trimmed to dur (default 6 s), title + label + brand + "Follow!" are burned in,
a soft music bed and a pop on every pair start are mixed in. H.264 + AAC, 30 fps.
"""
import json, sys, os, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

CFG = json.load(open(sys.argv[1]))
import os as _os; sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__))); import no_cartoons; no_cartoons.require_realistic(CFG)  # D-134
W, H, FPS = 1080, 1920, 30
FONT_DIRS = ['/usr/share/fonts/truetype/google-fonts/', '/Library/Fonts/', os.path.expanduser('~/Library/Fonts/')]
def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
FB = lambda s: font('Poppins-Bold.ttf', s); FM = lambda s: font('Poppins-Medium.ttf', s)
GOLD, WHITE, SHADOW = (255, 206, 84), (255, 255, 255), (0, 0, 0, 170)

def text_c(d, y, txt, f, fill, stroke=5):
    w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

def overlay(label, last):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    text_c(d, 150, CFG['title'], FB(78), WHITE, 6)
    text_c(d, H - 330, label, FB(60), GOLD, 5)
    if CFG.get('brand'): text_c(d, H - 245, CFG['brand'], FM(40), WHITE, 3)
    d.text((50, H - 170), 'Follow!', font=FB(54), fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    tag = CFG.get('ai_tag', 'AI-generated')
    tw = d.textlength(tag, font=FM(30)); d.text((W - 50 - tw, 60), tag, font=FM(30), fill=WHITE, stroke_width=2, stroke_fill=(0, 0, 0))
    if CFG.get('handle'):
        hw = d.textlength(CFG['handle'], font=FM(34)); d.text((W - 50 - hw, H - 160), CFG['handle'], font=FM(34), fill=WHITE, stroke_width=2, stroke_fill=(0, 0, 0))
    if last and CFG.get('end_line'): text_c(d, 300, CFG['end_line'], FB(56), GOLD, 5)
    return im

def music(path, total, starts):
    sr = 44100; n = int(total * sr); t = np.arange(n) / sr; x = np.zeros(n)
    chords = [[261.63, 329.63, 392.0], [220, 261.63, 329.63], [174.61, 220, 261.63], [196, 246.94, 293.66]]
    for i in range(int(total / 2) + 1):
        s = int(i * 2 * sr); e = min(n, s + int(2.4 * sr))
        if s >= n: break
        tt = t[s:e] - t[s]; env = np.minimum(1, tt / 0.4) * np.exp(-tt * 0.6)
        for f in chords[i % 4]: x[s:e] += 0.045 * np.sin(2 * np.pi * f * tt) * env
    for p in starts:
        s = int(p * sr); e = min(n, s + int(0.12 * sr)); tt = t[s:e] - t[s]
        x[s:e] += 0.22 * np.sin(2 * np.pi * (900 - 3000 * tt) * tt) * np.exp(-tt * 40)
    fe = int(1.2 * sr); x[-fe:] *= np.linspace(1, 0, fe)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.int16(np.clip(x, -1, 1) * 32767).tobytes())

def main():
    tmp = tempfile.mkdtemp(); parts = []; starts = []; acc = 0.0
    clips = CFG['clips']
    for i, c in enumerate(clips):
        dur = float(c.get('dur', 6)); ov = os.path.join(tmp, f'ov{i}.png'); overlay(c['label'], i == len(clips) - 1).save(ov)
        part = os.path.join(tmp, f'p{i}.mp4')
        vf = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},'
              f'tpad=stop_mode=clone:stop_duration={dur},trim=duration={dur},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0[o]')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', c['file'], '-i', ov, '-filter_complex', vf, '-map', '[o]', '-an',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', part], check=True)
        parts.append(part); starts.append(acc); acc += dur
    lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    wav = os.path.join(tmp, 'm.wav'); music(wav, acc, starts)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac',
                    '-b:a', '128k', '-shortest', '-movflags', '+faststart', CFG['out']], check=True)
    print('wrote', CFG['out'], f'{acc:.1f}s')

if __name__ == '__main__':
    main()
