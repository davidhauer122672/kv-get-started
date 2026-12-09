"""hook_reoverlay.py - move a burned-in top-edge hook into the safe zone without new credits (D-020, D-023).

Blurs the band that holds the old hook (same background, no hard box), then draws a new centered hook block
(pain point first, no emoji on screen) lower in the frame, clear of the top UI edge and above the faces that
hold the center zone. Free local render (ffmpeg + PIL); always frame-check the result before queueing.

usage: python3 system/hook_reoverlay.py IN.mp4 OUT.mp4 "Line 1 (pain point)" "Line 2" \
         [--band-y 95 --band-h 220 --text-y 215 --sizes 74,64]
First used: GBL_R03 (improvement shift 2026-12-09 12 ET).
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
W, H = 1080, 1920


def main():
    a = argparse.ArgumentParser()
    a.add_argument('src'); a.add_argument('out'); a.add_argument('lines', nargs='+')
    a.add_argument('--band-y', type=int, default=95); a.add_argument('--band-h', type=int, default=220)
    a.add_argument('--text-y', type=int, default=215); a.add_argument('--sizes', default='74,64')
    o = a.parse_args()
    sizes = [int(s) for s in o.sizes.split(',')]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = o.text_y
    for i, t in enumerate(o.lines):
        f = ImageFont.truetype(FONT, sizes[min(i, len(sizes) - 1)]); w = d.textlength(t, font=f)
        if w > W - 160: raise SystemExit(f'line too wide for the safe zone: {t!r}')
        d.text(((W - w) / 2, y), t, font=f, fill=(255, 255, 255), stroke_width=5, stroke_fill=(25, 20, 25))
        y += int(f.size * 1.3)
    png = os.path.join(tempfile.mkdtemp(), 'hook.png'); im.save(png)
    fc = (f'[0:v]split[a][b];[b]crop={W}:{o.band_h}:0:{o.band_y},boxblur=28:3[bl];'
          f'[a][bl]overlay=0:{o.band_y}[m];[m][1:v]overlay=0:0')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o.src, '-i', png, '-filter_complex', fc, '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart',
                    o.out], check=True)
    print('wrote', o.out)


if __name__ == '__main__':
    main()
