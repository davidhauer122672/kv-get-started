#!/usr/bin/env python3
"""story_build.py - D-107 daily Story video (0 credits): first 7 s of an existing feed video + a keyword card.

Usage: python3 system/story_build.py SRC.mp4 OUT.mp4 "DM us WINDDOWN" "for the free 7-night checklist" [--ad]
  - 7 s of the source (scaled/padded to 1080x1920, 30 fps) with a small "AI-generated video" tag,
  - then a 4 s dark card: line 1 (keyword ask), line 2 (what they get), footer "AI-generated. General education."
    (--ad adds "#ad (affiliate link)" to the footer for product cards).
Result: 11 s H.264, no audio, under 5 MB. Check two stills (3 s and 9 s) before posting.
"""
import subprocess, sys
src, out, l1, l2 = sys.argv[1:5]
ad = '--ad' in sys.argv
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
esc = lambda s: s.replace("\\", "\\\\").replace("'", "\u2019").replace(':', '\\:').replace('%', '\\%')
foot = 'AI-generated. General education.' + (' #ad (affiliate link)' if ad else '')
fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,setsar=1,"
      f"drawtext=fontfile={F}:text='AI-generated video':fontsize=34:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=12:x=(w-tw)/2:y=1560[a];"
      f"[1:v]drawtext=fontfile={F}:text='{esc(l1)}':fontsize=64:fontcolor=white:x=(w-tw)/2:y=780,"
      f"drawtext=fontfile={F}:text='{esc(l2)}':fontsize=52:fontcolor=0xF5C6D6:x=(w-tw)/2:y=900,"
      f"drawtext=fontfile={F}:text='{esc(foot)}':fontsize=30:fontcolor=white@0.8:x=(w-tw)/2:y=1560,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-t', '7', '-i', src, '-f', 'lavfi', '-t', '4', '-i', 'color=c=0x1d1a2b:s=1080x1920:r=30',
                '-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
                '-movflags', '+faststart', out], check=True)
print(out)
