#!/usr/bin/env python3
"""Two-part 3-round swap reels (about 18 s each) re-cut from our own duel files. 0 credits.
Usage: python3 build_two_part.py MSL|GBL 1|2 OUT.mp4   (same needs as build_swap12.py)"""
import copy, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
import build_swap12 as b
HOOK = {'MSL': 'Still hungry after 9 PM?', 'GBL': 'Brows fighting you today?'}
PICK = {('MSL', 1): ['Noodles', 'Pretzels', 'Sugary cereal'], ('MSL', 2): ['Nachos', 'Greasy chips', 'Cocoa'],
        ('GBL', 1): ['Tweezers', 'Ceiling light', 'Brush down'], ('GBL', 2): ['Hot wax strip', 'Rough towel', 'Dull stub']}
END1 = ['Part 2 is tomorrow', 'Follow so you', "don't miss it"]
def main(page, part, out):
    c = copy.deepcopy(b.CFG[page]); c['hook'] = HOOK[page]; W, H = b.W, b.H; T = tempfile.mkdtemp(); parts = []
    if part == 1: c['end'] = END1
    rounds = [next(r for r in c['rounds'] if r[2] == name) for name in PICK[page, part]]
    enc = ['-r', '30', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-an']
    for i, (f, s, l, r, a, z, x) in enumerate(rounds, 1):
        im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); b.head(d, c, f'Part {part} of 2 · Round {i} of 3', 0)
        a, z = a / 100 * H, z / 100 * H; d.rectangle((W / 2 - 40, a, W / 2 + 40, z), fill='white')
        b.box(d, (4, a, W / 2 - 4, z), l, b.RED, 'white', 60); b.box(d, (W / 2 + 4, a, W - 4, z), r, b.GREEN, 'white', 60)
        if x or i == 3:
            top, bot = x or (z / H * 100 + 1.5, z / H * 100 + 8.5)
            b.box(d, (60, top / 100 * H, W - 60, bot / 100 * H), c['ask'], c['bg'], c['ink'], 58)
        p, v = f'{T}/o{i}.png', f'{T}/p{i}.mp4'; im.save(p); parts.append(v)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s), '-t', '4.9', '-i', f'{b.ROOT}/v/{f}.mp4', '-i', p, '-filter_complex', 'overlay=0:0', *enc, v], check=True)
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); d.rounded_rectangle((60, 560, W - 60, 1240), 40, fill=c['bg'])
    for k, t in enumerate(c['end']): d.text((W / 2, 700 + k * 130), t, font=b.fit(d, t, 96, 860), fill=c['gold'] if k == 1 else c['ink'], anchor='mm')
    d.text((W / 2, 1150), 'AI-generated · cartoon characters', font=ImageFont.truetype(b.F, 32), fill=c['ink'], anchor='mm'); im.save(f'{T}/e.png')
    f = rounds[-1]; v = f'{T}/p9.mp4'; parts.append(v)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(f[1]), '-t', '3', '-i', f'{b.ROOT}/v/{f[0]}.mp4', '-i', f'{T}/e.png', '-filter_complex', '[0]boxblur=30:3[q];[q][1]overlay=0:0', *enc, v], check=True)
    open(f'{T}/l.txt', 'w').write(''.join(f"file '{q}'\n" for q in parts))
    subprocess.run([sys.executable, f'{b.ROOT}/system/story/make_music_bed.py', f'{T}/m.wav', '20'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-i', f'{T}/m.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
if __name__ == '__main__':
    sys.exit('STOP: this cuts reels from duels that are on hold since Dec 27 2026. Finished files stay. New 3-D videos follow system/agency/LIVE_ANIMATION.md (D-137).')
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
