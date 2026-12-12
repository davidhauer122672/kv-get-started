#!/usr/bin/env python3
"""checklist_card.py - G4 free checklist image (1080x1350) for a keyword DM.
Usage: python3 system/checklist_card.py config.json
Config: out, title, subtitle, items [[label, text]...] (<= 7), footer_lines [..] (disclosed affiliate line etc.),
        small (AI label / disclaimer line), colors {bg, card, border, accent, ink, quiet} as hex.
"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
C = json.load(open(sys.argv[1])); W, H = 1080, 1350; GF = '/usr/share/fonts/truetype/google-fonts/'
F = lambda n, s: ImageFont.truetype(GF + n, s)
col = {k: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for k, v in C['colors'].items()}
im = Image.new('RGB', (W, H), col['bg']); d = ImageDraw.Draw(im)
d.rounded_rectangle((50, 50, W - 50, H - 50), 40, fill=col['card'], outline=col['border'], width=6)
ts = 60
while ts > 40 and d.textlength(C['title'], font=F('Poppins-Bold.ttf', ts)) > W - 170: ts -= 2
d.text((W // 2, 110), C['title'], font=F('Poppins-Bold.ttf', ts), fill=col['accent'], anchor='mt')
d.text((W // 2, 192), C['subtitle'], font=F('Poppins-Medium.ttf', 32), fill=col['quiet'], anchor='mt')
y = 275; f = F('Poppins-Medium.ttf', 34); fb = F('Poppins-Bold.ttf', 34)
for lab, txt in C['items']:
    d.rounded_rectangle((105, y + 4, 139, y + 38), 8, outline=col['border'], width=4)
    d.text((165, y), lab + '  ', font=fb, fill=col['accent']); x = 165 + d.textlength(lab + '  ', font=fb)
    if x + d.textlength(txt, font=f) <= W - 90: d.text((x, y), txt, font=f, fill=col['ink']); y += 92
    else: d.text((165, y + 44), txt, font=f, fill=col['ink']); y += 118
y += 10
for t in C.get('footer_lines', []):
    d.text((W // 2, y), t, font=F('Poppins-Medium.ttf', 27), fill=col['accent'], anchor='mt'); y += 40
d.text((W // 2, H - 110), C.get('small', 'AI-generated page'), font=F('Poppins-Medium.ttf', 24), fill=col['quiet'], anchor='mt')
im.save(C['out'], quality=92); print('wrote', C['out'])
