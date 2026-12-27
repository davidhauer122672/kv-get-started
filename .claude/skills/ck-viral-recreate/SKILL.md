---
name: ck-viral-recreate
description: Coastalkey D-100 method for building every Mind & Sleep Lab and Glow & Brow Lab video as a close copy of one named viral reference (only the avatar's race/look and the background change). Use for every script packet, prompt, edit and QA of a short-form video from Dec 18 2026.
---

# Viral recreate (D-100, David Dec 17 2026 1:31 AM)

> **Changed Dec 27 (D-130):** the format, hook type and pacing are still copied; the words and pictures are our own.

David: our videos look nothing like the competitors' and get few views and little interaction. From Dec 18 every
MSL/GBL video recreates ONE viral reference so closely that a viewer would recognise the format, pacing, script and
sales move. Two things change: the avatar (race and look; our labeled AI cast) and the background. Everything else
is copied. Results are judged against the reference's numbers.

## 1. Pick the reference (daily ViralHunter run, system/viral/refs/<date>.json)
- From ViralHunter (viralhunter.app, page buckets, last 21 days), ranked by interaction (D-076): comments >= 300,
  likes >= 500, comments per 1,000 views >= 0.3. Prefer the reference whose CTA sells (keyword comment, link,
  product) and whose audience is ours (women 50+ beauty for GBL; sleep/energy/mobility 50+ for MSL).
- The reference must be the same kind of video we can render: a person or AI character talking, demoing or reacting.
  If the winners in a bucket are not duels, we do not make duels for that bucket.

- GBL brow stamp: also use the standing pack system/viral/refs/brow_selfie_tryon.json (SRC-017, skill
  ck-brow-selfie-tryon) for the daily Facebook innovation slot (D-102, 80/20 split).

- Health (MSL/GBL): standing pack system/viral/refs/health_dfy_src018.json (SRC-018, skills ck-supplement-dfy-library,
  ck-nad-dfy-library, ck-creatine-dfy-library, ck-supplement-ranking); tag the job with ck-health-funnel-loop and render
  with ck-genjutsu-craft (the reference reel is the Genjutsu motion reference, D-104).

## 2. Break it down (reference pack, one JSON object per reference)
url, creator, views, likes, comments, shares, posted, length_s, hook_text (frame 1 words), hook_spoken (first line),
beats (one per shot: seconds, what is seen, camera/framing, on-screen text and its position, spoken line),
script (every spoken line in order), caption (structure + CTA), sales_tactic (keyword, link, product reveal,
before/after, social proof, scarcity-free urgency), psych_trigger (identification "if you're over 50...",
curiosity gap, open loop, relief, social proof, authority, surprise), pain (what hurts, in feeling words),
solution (what fixes it, when it lands), music/sound type, text style (font weight, color, box), cut rhythm.
Get the script from the video's captions/ViralHunter transcript; write it out in full.

## 3. Copy it (script packet)
- Same length (+/- 1 s), same number of beats, same shot order, framing, camera moves, text positions, text style,
  cut rhythm, sound type, hook timing and CTA placement.
- Script (D-130, David Dec 27, replaces word-for-word copying): keep the reference's hook type, order, rhythm and emotional
  turn, and write every line in our own words with one useful thing the reference does not have. Health and product
  statements are approved facts (Compendium 6.2). Add "script" to copy_changes. Captions go on even if the reference has none.
- Avatar: our labeled cast member of a different race/look than the reference person, same age band, same wardrobe
  style and energy. Background: a different room/location of the same kind (kitchen -> different kitchen).
- Pain must be visible or spoken by 3 s; the solution is shown before the CTA; the CTA sells (keyword comment or
  Facebook caption link) the way the reference does.
- Fill the queue item: reference{...}, beats[...] (same count), length_s, copy_changes ["avatar","background"]
  (+ "facts"/"cta" when used), pain, solution, psych_trigger, hook_id = reference id, emotion, interaction_ask.
  qa_check.py blocks the item if any of these are missing or the beats/length don't match.

## 4. Footage and labels (D-104)
The reference reel may be downloaded and used as the Higgsfield Genjutsu motion reference with our cast image (course
method, skill ck-genjutsu-craft). The avatar (race/look) and the background must change; the creator's on-screen text
is removed; we never post their file, voice or face unchanged and never name them. Platform-licensed music by name is
fine. AI label on.

## 5. Judge it against the reference
At 24 h and 72 h compare our views, comments per 1,000 and follows per 1,000 with the reference's. Below 10% of the
reference's comments per 1,000 at 72 h: recreate the next-ranked reference, and note in system/brain/knowledge.md
which beat we got wrong (hook, avatar fit, pacing, text). A recreate that reaches 50%+ gets 3 more variations (G5).

## 6. One reference, one file per channel (morning plan holds, Dec 17)
- Never queue the same mp4 on two channels (Part 2.3): render a separate cut per channel from the same generation
  (different end card and caption, at least a 0.5 s trim or reframe), each with its own video_url.
- Instagram cut ends on the comment keyword (BROWS, STRONG...). Facebook cut ends on "Tap the link in the caption"
  and its caption carries the D-097 product link; never put a comment keyword on a Facebook video.
- Cast budget: a host appears at most once per page per day on IG and once on FB (D-084); rotate Linda, Joan, Ray,
  Dee, Marisol, Kayla across the day's recreates before reusing anyone. Creatine/STRONG goes on exactly 1 post a day (D-085).
- Put each recreate in a slot whose funnel matches the reference's sales move (keyword CTA = middle; product link = bottom).
