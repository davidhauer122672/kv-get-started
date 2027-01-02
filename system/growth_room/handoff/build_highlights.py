#!/usr/bin/env python3
"""Growth Room GR03: short Story videos for the Instagram Highlights (board task G7). 0 credits, our own clips and music.
Rebuilt Dec 30 2026 to David's text rule of Dec 29 (system/agency/STANDING_RULES.md, "Text on videos"): words under the person's feet,
outlined letters, no box or shading, and never more than 4 words on screen, the AI label included.
Jan 2 2027: a word between *stars* is the one key word of that screen and is drawn in yellow (lesson L-003).
Usage: python3 build_highlights.py [NAME ...]   -> v/stories/<NAME>.mp4 (1080x1920, 30 fps, 9 s, 3 shots of 3 s)"""
import os, subprocess, sys
from PIL import ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
BED = f'{R}/system/story/music_bed.m4a'
J1, J2 = 'MSL_F14_S1_flow_20261222', 'MSL_F14_S2_flow_20261222'
W1 = 'MSL_F08_S1_flow_20261216'   # Joan at a garden wall, knee lifts (Jan 2 2027)
D1, D2 = 'GBL_F02_S1_flow_20261219', 'GBL_F02_S2_flow_20261219'
# shot = (clip, start s, zoom for Joan or pixels to move up for Dee, line of 3 words at most)
V = {
 'MSL_H1_start_here': [(J1, 5.0, 1.2, 'New here?'), (J2, 0.0, 1.3, 'Small evening habits'), (J2, 5.0, 1.2, 'Follow for more')],
 'MSL_H2_free_diary': [(J1, 0.0, 1.2, 'Awake at 3?'), (J2, 4.4, 1.3, 'Free sleep diary'), (J1, 3.5, 1.2, 'Just message us')],
 'MSL_H3_our_plan': [(J2, 5.0, 1.2, 'Paid 30-night plan'), (J2, 0.0, 1.3, 'Tracker included'), (J1, 5.0, 1.2, 'See our bio')],
 'MSL_S0102_one_move': [(W1, 2.0, -230, '*Stiff* after sitting?'), (W1, 4.0, -230, 'One *easy* move'), (W1, 5.0, -230, '*Follow* for more')],
 'MSL_H4_free_chair': [(W1, 2.0, -230, '*Stiff* after sitting?'), (W1, 4.0, -230, '*Free* chair plan'), (W1, 5.0, -230, 'Just *message* us')],
 'GBL_H1_start_here': [(D1, 0.2, 280, 'New here?'), (D2, 4.0, 280, 'Easy brow habits'), (D1, 4.6, 280, 'Follow for more')],
 'GBL_H2_free_checklist': [(D2, 5.0, 280, 'Brows looking *thin?*'), (D1, 2.4, 280, '*Free* brow checklist'), (D1, 5.0, 280, 'DM us *BROWS*')],
 'GBL_H3_our_plan': [(D1, 5.0, 280, 'Paid 30-day plan'), (D2, 2.0, 280, 'Brow map included'), (D1, 1.0, 280, 'See our bio')],
}
esc = lambda s: s.replace("'", '\u2019').replace(':', '\\:').replace(',', '\\,').replace('?', '\\?')
def words(line, y):
    """One drawtext per piece of the line, side by side and centred as one line; the piece between stars is yellow."""
    font, whole, out = ImageFont.truetype(F, 78), line.replace('*', ''), ''
    x0, done = (1080 - font.getlength(whole)) / 2, ''
    for k, part in enumerate(line.split('*')):
        if part.strip():
            lead = part[:len(part) - len(part.lstrip())]
            x = x0 + font.getlength(done + lead)
            out += (f"drawtext=fontfile={F}:text='{esc(part.strip())}':fontsize=78:fontcolor={'0xFFD23F' if k % 2 else 'white'}:borderw=8:bordercolor=black:"
                    f"x={x:.0f}:y={y - 24}:y_align=font,")
        done += part
    return out
def build(n):
    a, f = [], ''
    for i, (c, s, z, line) in enumerate(V[n]):
        assert len(line.split()) <= 3, line      # plus the one-word AI label = 4 at most
        a += ['-ss', str(s), '-t', '3', '-i', f'{R}/v/{c}.mp4']
        up, z = z < 0, abs(z)                    # a minus sign = move the picture up, as for Dee
        if n.startswith('MSL') and not up:                  # zoom, keep the floor under her feet in the picture
            f += f"[{i}:v]scale={int(1080*z/2)*2}:{int(1920*z/2)*2}:flags=lanczos,crop=1080:1920:(iw-1080)/2:ih-1920,fps=30,setsar=1,"
            ty = 1548 if z <= 1.2 else 1520
        else:
            k = 120 if up else 60                # move the picture up and lengthen the strip of floor under her shoes
            f += (f"[{i}:v]scale=1080:1920,fps=30,setsar=1,split[a{i}][b{i}];[a{i}]crop=1080:{1920-z-k}:0:{z}[t{i}];"
                  f"[b{i}]crop=1080:{k}:0:{1920-k},scale=1080:{z+k}:flags=bicubic[u{i}];[t{i}][u{i}]vstack,")
            ty = 1620 if up else 1580
        f += (words(line, ty) +
              f"drawtext=fontfile={F}:text='AI-generated':fontsize=40:fontcolor=white:borderw=5:bordercolor=black:x=(w-tw)/2:y={ty+102},"
              f"format=yuv420p,trim=duration=3,setpts=PTS-STARTPTS[v{i}];")
    f += '[v0][v1][v2]concat=n=3:v=1:a=0[v];[3:a]atrim=0:9,treble=g=4,loudnorm=I=-14:TP=-1.5:LRA=7,afade=t=out:st=8.5:d=0.5,aresample=44100[a]'
    out = f'{R}/v/stories/{n}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-ss', '4', '-i', BED, '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', '9', '-c:v', 'libx264',
                    '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True); print(out)
if __name__ == '__main__':
    for n in sys.argv[1:] or V: build(n)
