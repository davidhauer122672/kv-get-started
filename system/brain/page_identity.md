# Style guide: D-014 (David, Dec 8): "Style guide is based on each individual post that is referenced"
There is no fixed per-page visual style. **Every post copies the look of the reference post its `format_id` names**:
setting type, light, colour grade, camera angle and motion, text style and position, font weight, music mood, pacing
and length. The Script Manager writes a "style sheet" line into each script packet from the reference (or its
breakdown), and the Originality Reviewer checks that we copied the style, not the footage, words or people.

What stays constant per page (identity = who and what, not how it looks):
| | Mind & Sleep Lab (MSL) | Glow & Brow Lab (GBL) | Calm Evening Club (CEC) |
|---|---|---|---|
| Promise | Better evenings and energy after 50, research-first | Easy beauty that works with your age | Slow, calm evenings, Facebook community |
| Cast (D-013, cast.md) | Joan, Ray, Joan & Ray | Marisol, Dee, Dee & Kayla | Evelyn, Evelyn & Walt |
| Keywords | ENERGY (NAD+), WINDDOWN (checklist) | BROWS (Solae/checklist), RADIANT (NAD+ GLOW angle, D-016; renamed from GLOW Dec 8) | UNWIND (magnesium checklist) |
| Labels | AI label in caption + platform; health footer | AI label; "AI-generated demo. Results vary." | AI label; health footer |
| Funnel/day | 5 top · 4 middle · 1 bottom (+1 middle until Dec 28) | 5 top · 4 middle · 1 bottom (+1 top +1 bottom until Dec 28) | 2 top · 1 middle · 1 bottom (1/day until Dec 28) |
Brand colours are used only on our own graphics (checklists, carousel covers, end frames, profile art).
Brand system v2 "Luxe" (David, Dec 13 2026, replaces the old colours; live on all page accounts):
| | Mind & Sleep Lab | Glow & Brow Lab | Calm Evening Club |
|---|---|---|---|
| Mark | gold crescent moon + star | rose-gold brow arch + sparkle | gold half-sun over horizon lines |
| Field | midnight #0B1626 -> #162A45 | noir #151012 -> #2E1F22 | evergreen #13241E -> #22392F |
| Metal | champagne gold #CFB07A | rose gold #D8A48F | amber gold #E0AA63 |
| Ink | ivory #F3EDE2 | blush ivory #F6E9E3 | cream #F4EEDF |
| Tagline | Better evenings. Deeper sleep. Research first. | Effortless beauty that works with your age. | Slow evenings. Soft light. Good company. |
Type: wordmarks Italiana (spaced caps), taglines Cormorant Garamond Italic, small text Montserrat Light.
Assets and generator: system/brand/ (render_brand.py; avatars 1080, FB covers 1640x624, YT banners 2560x1440).
Video closing cards: set "page": "MSL|GBL|CEC" in flow23 configs to place the page mark above the closing card (no added length).
Checklists (system/checklists/configs) and carousel themes MSL/GBL/CEC use these colours (rebuilt Dec 13 at the same URLs).
GBL media kit: system/brand/GBL_media_kit.pdf (real Windsor numbers; refresh monthly).
The Coastalkey studio logo is NOT part of this system: keep the current Coastalkey logo unchanged (David, Dec 13).
