#!/usr/bin/env python3
"""story_build.py - D-107 daily Story video (0 credits): first 7 s of an existing feed video + a keyword card.

Usage: python3 system/story_build.py SRC.mp4 OUT.mp4 "DM us WINDDOWN" "for the free 7-night checklist" [--ad]
  - 7 s of the source (scaled/padded to 1080x1920, 30 fps) with a small "AI-generated video" tag,
  - then a 4 s dark card: line 1 (keyword ask), line 2 (what they get), footer "AI-generated. General education."
    (--ad adds "#ad (affiliate link)" to the footer for product cards).
  - sound: the source clip's own audio for its 7 s, then the owned music bed (system/story/music_bed.m4a) under the
    card; if the source has no audible sound the bed plays for all 11 s.
Result: 11 s H.264 + AAC, under 5 MB. The build ends with story_sound_check.py and exits 1 (file removed) if the Story
would be silent: never post a file this script did not pass. Check two stills (3 s and 9 s) before posting.
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_sound_check import check
src, out, l1, l2 = sys.argv[1:5]
ad = '--ad' in sys.argv
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
esc = lambda s: s.replace("\\", "\\\\").replace("'", "\u2019").replace(':', '\\:').replace('%', '\\%')
foot = 'AI-generated. General education.' + (' #ad (affiliate link)' if ad else '')
fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1,"
      f"drawtext=fontfile={F}:text='AI-generated video':fontsize=34:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=12:x=(w-tw)/2:y=1560[a];"
      f"[1:v]drawtext=fontfile={F}:text='{esc(l1)}':fontsize=64:fontcolor=white:x=(w-tw)/2:y=780,"
      f"drawtext=fontfile={F}:text='{esc(l2)}':fontsize=52:fontcolor=0xF5C6D6:x=(w-tw)/2:y=900,"
      f"drawtext=fontfile={F}:text='{esc(foot)}':fontsize=30:fontcolor=white@0.8:x=(w-tw)/2:y=1560,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];")
BED = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'story', 'music_bed.m4a')
FMT = 'aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo'
vol = re.search(r'mean_volume: (-?[\d.]+)', subprocess.run(['ffmpeg', '-nostats', '-t', '7', '-i', src, '-map', '0:a:0', '-af', 'volumedetect',
                '-f', 'null', '-'], capture_output=True, text=True).stderr)
if vol and float(vol.group(1)) > -50:
    fc += (f"[0:a:0]{FMT},loudnorm=I=-16:TP=-1.5,{FMT},apad,atrim=0:7,afade=t=out:st=6.6:d=0.4[s];"
           f"[2:a]{FMT},atrim=0:4.4,afade=t=in:d=0.4,afade=t=out:st=4:d=0.4,adelay=6600:all=1[m];"
           "[s][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.84:level=disabled[snd]")
else:
    fc += f"[2:a]{FMT},atrim=0:11,afade=t=in:d=0.2,afade=t=out:st=10.5:d=0.5[snd]"

subprocess.run(['ffmpeg', '-y', '-v', 'error', '-t', '7', '-i', src, '-f', 'lavfi', '-t', '4', '-i', 'color=c=0x1d1a2b:s=1080x1920:r=30',
                '-i', BED,
                '-filter_complex', fc, '-map', '[v]', '-map', '[snd]', '-c:a', 'aac', '-b:a', '128k', '-ar', '44100', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                '-movflags', '+faststart', out], check=True)
mean, errs = check(out)
if errs:
    os.remove(out)
    sys.exit(f'BLOCK {out}: ' + '; '.join(errs))
print(f'{out} (sound OK, mean {mean} dB)')
