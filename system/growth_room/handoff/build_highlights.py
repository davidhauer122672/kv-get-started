#!/usr/bin/env python3
"""Growth Room GR03: six short Story videos for the Instagram Highlights (board task G7). 0 credits, our own clips and music.
Usage: python3 build_highlights.py [NAME ...]   -> v/stories/<NAME>.mp4 (1080x1920, 30 fps, about 9 s)
Each video: 3 shots of 3 s with a new framing each, one short line per shot, AI label the whole time."""
import os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
BED = f'{R}/system/story/music_bed.m4a'
J1, J2 = 'MSL_F14_S1_flow_20261222', 'MSL_F14_S2_flow_20261222'
M1, M2, D1, D2 = 'GBL_F03_S1_flow_20261222', 'GBL_F03_S2_flow_20261220', 'GBL_F02_S1_flow_20261219', 'GBL_F02_S2_flow_20261219'
# shot = (clip, start s, zoom, x centre 0-1, y centre 0-1, text y, line 1, line 2 in the page colour)
V = {
 'MSL_H1_start_here': [(J1, 5.0, 1.5, .5, .42, 1230, 'New here?', 'Start here'), (J2, 0.0, 2.0, .5, .42, 1230, 'Small habits', 'for women over 50'),
                       (J2, 5.0, 1.6, .5, .42, 1230, 'Our host is AI', 'Follow for easy evenings')],
 'MSL_H2_free_diary': [(J1, 0.0, 2.0, .5, .42, 1230, 'Woke up at 3 AM?', 'Write it down'), (J2, 4.4, 1.5, .5, .42, 1230, 'One line', 'each morning, 7 days'),
                       (J2, 5.0, 2.1, .5, .42, 1230, 'Free sleep diary', 'Just message us')],
 'MSL_H3_our_plan': [(J2, 5.0, 1.6, .5, .42, 1230, 'Want a full month?', '30 small steps'), (J2, 0.0, 2.0, .5, .42, 1230, 'Tracker included', 'Print it at home'),
                     (J2, 5.0, 2.2, .5, .42, 1230, 'Our paid plan', '2nd link in our bio')],
 'GBL_H1_start_here': [(M1, 0.2, 1.0, .5, .5, 1230, 'New here?', 'Start here'), (D1, 4.6, 1.5, .5, .36, 1230, 'Easy brow habits', 'for women over 50'),
                       (M1, 3.8, 1.0, .5, .5, 1230, 'Our hosts are AI', 'Follow for quick brow fixes')],
 'GBL_H2_free_checklist': [(M2, 1.4, 1.0, .5, .5, 1230, 'Brows looking thin?', 'Start small'), (D2, 4.0, 1.5, .5, .36, 1230, 'One small step', 'a day, 7 days'),
                           (M2, 4.8, 1.15, .5, .5, 1230, 'Free checklist', 'DM us BROWS')],
 'GBL_H3_our_plan': [(M1, 5.0, 1.0, .5, .5, 1230, 'Want a full month?', '30 small steps'), (M2, 0.2, 1.15, .5, .5, 1230, 'Brow map included', 'Print it at home'),
                     (D1, 1.0, 1.5, .5, .36, 1230, 'Our paid plan', '2nd link in our bio')],
}
esc = lambda s: s.replace('"', '\u201d').replace("'", '\u2019').replace(':', '\\:').replace(',', '\\,').replace('?', '\\?')
def build(n):
    col = '0xF2B05E' if n.startswith('MSL') else '0xF4C7C3'
    a, f = [], ''
    for i, (c, s, z, cx, cy, ty, l1, l2) in enumerate(V[n]):
        a += ['-ss', str(s), '-t', '3', '-i', f'{R}/v/{c}.mp4']
        f += (f"[{i}:v]scale={int(1080*z/2)*2}:{int(1920*z/2)*2}:flags=lanczos,crop=1080:1920:'min(max(iw*{cx}-540,0),iw-1080)':'min(max(ih*{cy}-960,0),ih-1920)',fps=30,setsar=1,"
              f"drawbox=x=60:y={ty-35}:w=960:h=245:color=black@0.5:t=fill,"
              f"drawtext=fontfile={F}:text='{esc(l1)}':fontsize=82:fontcolor=white:x=(w-tw)/2:y={ty},"
              f"drawtext=fontfile={F}:text='{esc(l2)}':fontsize=62:fontcolor={col}:x=(w-tw)/2:y={ty+108},"
              f"drawtext=fontfile={F}:text='AI-generated video':fontsize=44:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=14:x=(w-tw)/2:y={ty+240},"
              f"trim=duration=3,setpts=PTS-STARTPTS[v{i}];")
    f += '[v0][v1][v2]concat=n=3:v=1:a=0[v];[3:a]atrim=0:9,treble=g=4,loudnorm=I=-14:TP=-1.5:LRA=7,afade=t=out:st=8.5:d=0.5,aresample=44100[a]'
    out = f'{R}/v/stories/{n}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-ss', '4', '-i', BED, '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', '9', '-c:v', 'libx264',
                    '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True); print(out)
for n in sys.argv[1:] or V: build(n)
