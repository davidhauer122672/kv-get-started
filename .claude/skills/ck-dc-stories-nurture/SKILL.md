---
name: ck-dc-stories-nurture
description: Coastalkey Instagram/Facebook Stories and Highlights method (SRC-007 + the community conversion lessons in SRC-020). ACTIVE since D-107 (David, Dec 18 2026): daily Stories on every selling page, 2 follow-up Stories when a feed post passes 100K views, link stickers, Highlights. Use every day after the morning plan and whenever a post passes 100K.
---
# Stories and Highlights, ACTIVE (D-107, replaces the D-041 decline)
David approved Stories Dec 18 6:56 AM. Stories sit outside the 3-posts-per-channel feed cap. They run at 0 credits:
only existing assets (feed videos, frames, text cards). Route: Windsor `instagram_create_story` (IG) and
`facebook_organic_create_video_story` / `facebook_organic_create_photo_story` (FB Pages). TikTok stories carry no links
(Part 6.4); skip them.

## Daily set per selling page (MSL IG + FB, GBL IG + FB; CEC FB on even dates)
1. Re-share the day's best feed post (or its first 7 s as a video Story). No new render.
2. One tip frame reusing that post's text (9:16, centred, inside the safe zone).
3. One selling frame: approved-fact line + DM keyword ("Comment/DM ENERGY", "DM BROWS") or a **link sticker** with
   custom text ("Shop the stamp"); true urgency only (Part 7); carries #ad and the required lines.
Frames ~7 s, always with sound (David, Dec 23 2026: no silent Stories): the post's own audio, else `system/story/music_bed.m4a`.
`python3 system/story_sound_check.py FILE` must PASS before posting.

## 100K follow-up (course conversion rule)
The day a feed post passes 100K views, post 2 follow-up Stories on that page: (a) "this blew up, here's what I use"
frame with the keyword, (b) a FAQ/answer frame from the top comments. Same claim and disclosure rules.

## Weekly
Two carousels a week per selling page (ck-dc-carousel-factory), ending with the keyword. Pin 3 posts (best TOF,
best MOF, best BOF). Every Story, Highlight and carousel ends with one next step: the DM keyword or the link.

## Highlights (Instagram)
Simple names and covers in page colours: Start Here · Routines · Product (#ad) · FAQ. No fake reviews or results.

## Checks
The link sticker uses the same disclosed link as the DM. AI label applies to every Story (caption text "AI-generated").
Log each Story in posts_log with channel `<page>_ig_story` / `<page>_fb_story`. No new credits; if an asset is missing,
skip that frame rather than render.
