#!/usr/bin/env python3
"""12-round left/right swap reel (64 s) re-cut from our own duel files. 0 credits.
Usage: python3 build_swap12.py MSL|GBL OUT.mp4   (needs ffmpeg, Pillow, Poppins)
Old burned text (old hooks, retired 'free list' lines) is covered by solid panels; the AI label stays on screen throughout."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); W, H = 1080, 1920
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
RED, GREEN = (200, 38, 48), (22, 128, 72)
# (file, start s, left tag, right tag, tag panel top %, bottom %, extra cover (top %, bottom %) or None)
X, W20, W21 = 'MSL_X22_d17_up', 'MSL_W20_d20_up', 'MSL_W21_d21_up'
R50, R57, R65, X12, X14 = 'GBL_R50_d16_up', 'GBL_R57_d17_up', 'GBL_R65_d19_up', 'GBL_X12_d14_up', 'GBL_X14_d15_up'
CFG = {
 'MSL': dict(hook='Kitchen raid after 10 PM?', top=17.3, bot=33.8, bg=(11, 22, 38), ink=(243, 237, 226), gold=(242, 176, 94),
  end=['Follow for a', 'new night swap', 'every evening'], ask='Which round would you lose?', rounds=[
  (X, 0, 'Ice cream', 'Banana', 60, 69.6, None), (X, 5.07, 'Hot wings', 'Warm oats', 60, 69.6, None),
  (X, 10.07, 'Sour gummies', 'Pumpkin seeds', 60, 69.6, None), (W20, 0, 'Cocoa', 'Warm milk', 60.5, 67.5, None),
  (W21, 0, 'Noodles', 'Plain toast', 68.7, 75.3, None), (W20, 5.07, 'Pretzels', 'Walnuts', 60.5, 67.5, None),
  (W21, 5.07, 'Sugary cereal', 'Yogurt', 68.7, 75.3, None), (W20, 10.07, 'Greasy chips', 'Popcorn', 60.5, 67.5, None),
  (W21, 10.07, 'Nachos', 'Apple slices', 68.7, 75.3, None), (W20, 15.07, 'Cola', 'Warm mug', 60.5, 67.5, (71, 81)),
  (X, 15.07, 'Wine', 'Cherry juice', 60, 69.6, (70.3, 78.6)), (W21, 15.07, 'Big light', 'Small lamp', 68.5, 74.6, (75, 84))]),
 'GBL': dict(hook='Brows looking harsh?', top=16.3, bot=35.2, bg=(46, 31, 34), ink=(246, 233, 227), gold=(244, 199, 195),
  end=['Follow for a', '10-second brow fix', 'every day'], ask='Which round would you lose?', rounds=[
  (R50, 5.07, 'Black marker', 'Soft brown', 70.5, 80.5, None), (R50, 0, 'Tweezers', 'Spoolie', 70.5, 80.5, None),
  (R57, 5.07, 'Ceiling light', 'Window light', 60, 67.5, None), (R50, 10.07, 'Hot wax strip', 'Clear gel', 70.5, 80.5, None),
  (X14, 4.87, 'Clumpy wand', 'Clean spoolie', 60, 67.5, None), (R57, 10.07, 'Rough towel', 'Soft cloth', 60, 67.5, None),
  (X12, 5.07, 'Blocky front', 'Blended', 62, 76.8, None), (R50, 15.07, 'Dull stub', 'Sharp pencil', 70.5, 80.5, None),
  (R65, 5.07, 'Brush down', 'Brush up', 62, 74.5, None), (X12, 10.07, 'Steamy blast', 'Lukewarm', 66, 76.8, None),
  (R57, 15.07, 'Sleep in it', 'Remover', 60, 67.5, None), (X14, 14.47, 'Car mirror', 'Calm minute', 60, 69.8, (70, 82))])}
def fit(d, t, size, w):
    while d.textlength(t, font=ImageFont.truetype(F, size)) > w: size -= 2
    return ImageFont.truetype(F, size)
def box(d, a, t, fill, ink, size):
    d.rounded_rectangle(a, 26, fill=fill); f = fit(d, t, size, a[2] - a[0] - 36)
    d.text(((a[0] + a[2]) / 2, (a[1] + a[3]) / 2), t, font=f, fill=ink, anchor='mm')
def head(d, c, l2, low=0):
    y0, y1 = c['top'] / 100 * H, c['bot'] / 100 * H; h = y1 - y0
    d.rounded_rectangle((40, y0, W - 40, y1 + low), 34, fill=c['bg']); cx = W / 2
    d.text((cx, y0 + h * .30), c['hook'], font=fit(d, c['hook'], 78, 900), fill=c['ink'], anchor='mm')
    d.text((cx, y0 + h * .62), l2, font=fit(d, l2, 54, 900), fill=c['gold'], anchor='mm')
    d.text((cx, y0 + h * .86), 'AI-generated · cartoon characters', font=ImageFont.truetype(F, 30), fill=c['ink'], anchor='mm')
def main(page, out):
    c = CFG[page]; T = tempfile.mkdtemp(); parts = []; n = len(c['rounds'])
    enc = ['-r', '30', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-an']
    for i, (f, s, l, r, a, b, x) in enumerate(c['rounds'], 1):
        im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); head(d, c, f'Round {i} of {n}: left or right?', 48 if f in (X12, X14) else 0)
        a, b = a / 100 * H, b / 100 * H; d.rectangle((W / 2 - 40, a, W / 2 + 40, b), fill='white'); box(d, (4, a, W / 2 - 4, b), l, RED, 'white', 60); box(d, (W / 2 + 4, a, W - 4, b), r, GREEN, 'white', 60)
        if x: box(d, (60, x[0] / 100 * H, W - 60, x[1] / 100 * H), c['ask'], c['bg'], c['ink'], 58)
        p = f'{T}/o{i}.png'; im.save(p); v = f'{T}/p{i:02d}.mp4'; parts.append(v); src = f'{ROOT}/v/{f}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s), '-t', '4.75' if f == X14 else '4.9', '-i', src, '-i', p, '-filter_complex', 'overlay=0:0', *enc, v], check=True)
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); d.rounded_rectangle((60, 560, W - 60, 1240), 40, fill=c['bg'])
    for k, t in enumerate(c['end']): d.text((W / 2, 700 + k * 130), t, font=fit(d, t, 96, 860), fill=c['gold'] if k == 1 else c['ink'], anchor='mm')
    d.text((W / 2, 1150), 'AI-generated · cartoon characters', font=ImageFont.truetype(F, 32), fill=c['ink'], anchor='mm'); im.save(f'{T}/e.png')
    v = f'{T}/p99.mp4'; f = c['rounds'][0]; parts.append(v)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(f[1]), '-t', '3.5', '-i', f'{ROOT}/v/{f[0]}.mp4', '-i', f'{T}/e.png', '-filter_complex', '[0]boxblur=30:3[b];[b][1]overlay=0:0', *enc, v], check=True)
    open(f'{T}/l.txt', 'w').write(''.join(f"file '{q}'\n" for q in parts))
    subprocess.run([sys.executable, f'{ROOT}/system/story/make_music_bed.py', f'{T}/m.wav', '66'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/l.txt', '-i', f'{T}/m.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
if __name__ == "__main__":
    sys.exit('STOP: this cuts reels from duels that are on hold since Dec 27 2026. Finished files stay. New 3-D videos follow system/agency/LIVE_ANIMATION.md (D-137).')
    main(sys.argv[1], sys.argv[2])
