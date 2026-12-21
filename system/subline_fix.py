"""subline_fix.py - replace one burned-in boxed text line (e.g. a wrong duel count in the sub-hook) without new credits.

Blurs the old box region hard (removes the old words, keeps the scene's colour), lays a dark rounded box of the same
size on top, and writes the new line centered in it in the house style (Poppins Bold, white, dark stroke). Free local
render (ffmpeg + PIL). Frame-check the result (0.1 s, middle, last 1.5 s) before queueing.

usage: python3 system/subline_fix.py IN.mp4 OUT.mp4 "New line" --box X,Y,W,H [--size 54] [--alpha 215]
First used: MSL_T21 (improvement shift 2026-12-21 03 ET): "4 snack duels: pick a side" -> "5 snack duels" (the video
has 5 duels, the caption says five).
"""
import argparse, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
W, H = 1080, 1920


def main():
    a = argparse.ArgumentParser()
    a.add_argument('src'); a.add_argument('out'); a.add_argument('line')
    a.add_argument('--box', required=True, help='X,Y,W,H of the old text box in pixels (1080x1920 frame)')
    a.add_argument('--size', type=int, default=54); a.add_argument('--alpha', type=int, default=215)
    a.add_argument('--fill', default='34,22,14', help='box RGB sampled from the old box')
    o = a.parse_args()
    x, y, w, h = [int(v) for v in o.box.split(',')]
    fill = tuple(int(v) for v in o.fill.split(',')) + (o.alpha,)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), radius=min(28, h // 3), fill=fill)
    f = ImageFont.truetype(FONT, o.size); tw = d.textlength(o.line, font=f)
    if tw > w - 30: raise SystemExit(f'line too wide for the box: {o.line!r} ({tw:.0f} px > {w - 30})')
    asc, desc = f.getmetrics(); ty = y + (h - (asc + desc)) / 2
    d.text((x + (w - tw) / 2, ty), o.line, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=(25, 20, 25))
    png = os.path.join(tempfile.mkdtemp(), 'line.png'); im.save(png)
    fc = (f'[0:v]split[a][b];[b]crop={w}:{h}:{x}:{y},boxblur=20:4[bl];'
          f'[a][bl]overlay={x}:{y}[m];[m][1:v]overlay=0:0')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o.src, '-i', png, '-filter_complex', fc, '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart',
                    o.out], check=True)
    print('wrote', o.out)


if __name__ == '__main__':
    main()
