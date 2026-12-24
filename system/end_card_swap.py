#!/usr/bin/env python3
"""end_card_swap.py - replace a burned-in text line from time T to the end, 0 credits (D-108.7, Part 6.4, D-109).

Blurs the band y0-y1 from T onward (same background, no hard box edge) and draws a centred 2-line card
(Poppins Bold 50 px, dark rounded box) in it. Audio copied untouched. Use it to:
  - add the comment reward on IG/FB duels ("Comment 1 or 2 for our free" / "7-Day Soft-Brow Checklist"), D-108.7;
  - strip a keyword ask from TikTok/YouTube/Facebook copies of an Instagram file (Part 6.4; EverSell is IG-only);
  - strip "Link is in the caption" from Facebook end cards after D-109.
Find T and the band with frame stills (or a band-diff scan); re-check frames before/at/after T before queueing.
Each line must fit 880 px (about 30 characters at 50 px).

usage: python3 system/end_card_swap.py IN.mp4 OUT.mp4 T Y0 Y1 "Line 1" "Line 2" ["Line 3" ...]
(2 lines as before; extra lines added 2026-12-24 so a keyword line and the follow promise fit one card;
 the band Y0-Y1 must be taller than the card: lines x 65 px + 36.)
First used: improvement shift 2026-12-19 (GBL_R34_IG19, MSL_R14_IG19, GBL_R67, X19/X22/JA19I cross-posts).
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
src, out, t0, y0, y1 = sys.argv[1:6]; lines = sys.argv[6:]
assert len(lines) >= 2, 'need at least 2 lines'
t0=float(t0); y0=int(y0); y1=int(y1)
FONT='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
W,H=1080,1920
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
f=ImageFont.truetype(FONT,50)
ws=[d.textlength(t,font=f) for t in lines]; mw=max(ws)
assert mw<=W-200, ('too wide',mw)
lh=int(50*1.3); bh=lh*len(lines)+36; by=(y0+y1)//2-bh//2
d.rounded_rectangle(((W-mw)/2-30,by,(W+mw)/2+30,by+bh),radius=22,fill=(25,20,25,190))
y=by+16
for t,w in zip(lines,ws):
    d.text(((W-w)/2,y),t,font=f,fill=(255,255,255)); y+=lh
png=out+'.png'; im.save(png)
bh2=y1-y0
fc=(f"[0:v]split[a][b];[b]crop={W}:{bh2}:0:{y0},boxblur=20:2[bl];"
    f"[a][bl]overlay=0:{y0}:enable='gte(t,{t0})'[c];[c][1:v]overlay=0:0:enable='gte(t,{t0})',format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-loop','1','-i',png,'-filter_complex',fc,'-map','[v]','-map','0:a?',
  '-c:v','libx264','-preset','veryfast','-crf','20','-c:a','copy','-shortest','-movflags','+faststart',out],check=True)
os.remove(png)
