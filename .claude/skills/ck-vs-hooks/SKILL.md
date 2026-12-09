---
name: ck-vs-hooks
description: Coastalkey hook library from SRC-002 (7 viral hook formats, 4.3M-15.4M views, Nov 23-26 2026). Use when writing the first 4-6 seconds of any Glow & Brow Lab brow-stamp video, or a transplant-arm post on any page.
---
# Viral hook formats (SRC-002, "Eyebrow Stamp Winning Content - December 2026")
Library ids: transplant T01, T04-T09 in `system/formats_library.json` (all TOP tier, fresh to Jan 22-25 2027 under
D-011). Record the id in the queue item's `format_id` and `format_source`. Usable in any slot (top, middle, bottom).

## Rules that always apply (BRAIN.md gates win over this skill)
- Write NEW wording every time. The lines below are structures and our own examples, never the course's or the
  competitor's lines. Never paste a line from the source doc.
- Hook on frame 1, dead center in the safe zone (D-023), readable in under 2 s, pain point first then keyword (D-020). Plan hook line + `cover_offset_ms` BEFORE
  generating (J1). Arc: hook -> tension -> payoff -> CTA (J2).
- On-screen "AI-generated demo" label + platform AI label. AI characters never say they use, bought or own the
  product ("my brows now", "where I got mine" are banned). Use third person or a caption-only CTA "for the link".
- No invented personal ages in dialogue. Age labels over a labeled AI character are fine ("Her: 58").
- Motion comes from our own or stock footage, or plain AI generation; never another creator's clip (D-004).
- Fails must be harmless and comic (no fire, no injuries, no real-person humiliation).
- Keyword: GBL = BROWS (live), NAD+ GLOW angle = RADIANT (live). Never offer BROW, GLOW or any keyword not in
  `qa_check.py` KEYWORDS_LIVE. TikTok copies drop the "comment WORD" line (branded-content rule).

## The 7 formats
| id | name | views | hook length | structure | brow-stamp build |
|----|------|-------|-------------|-----------|------------------|
| T04 | Problem vs Solution | 13M / 1 day | 4 s of 18 s | absurd exaggerated problem shot -> "Vs..." card -> product fixes it | over-the-top brow fail (brows drawn on wildly uneven, mirror double-take) -> "Vs..." -> stamp press, clean brow |
| T05 | Skeptical Partner | 11.3M / 1 day | 4 s of 12 s | no text; a reaction creates tension, reveal resolves it | she hands him the stamp and asks him to try it on her; he looks doubtful; press; her mirror reaction wins him over. Consent always shown; never a stranger touching someone; never anger or threat |
| T06 | Prototype vs Final Product | 10M / 1 day | 5 s of 15 s | homemade "prototype" fails -> "Vs..." -> real product; also "The Concept" / "The Idea" | a cut potato or rubber stamp dipped in cocoa leaves a blob brow -> "Vs..." -> real stamp print. Most repeated format on the course tracker (5 of 40) |
| T07 | Don't Let Them See This | 8.9M / 1 day | 4 s of 17 s | text calls out one audience and says not to show them | call out a brow audience (sparse brows, over-plucked in the 90s, pencil users), then the stamp demo |
| T01 | Back Then vs Now | 15.4M / 2 days | 4 s of 15 s | comic public fail of the old way -> "Vs..." -> "in 2026" | old way (stencil slipping, pencil snapping) -> "Vs..." -> "brows in 2026" stamp press. Existing recipe TRANSPLANT T1 |
| T08 | Stop Buying Things | 5M / 1 day | whole 6 s | partner's complaint as text; product in frame from second 1; twist: partner tries it too | text: partner complaint about online beauty buys; she stamps her brow; last beat he is curious about the stamp. No age in the line |
| T09 | Best One Doesn't Exist | 4.3M / 1 day | 4 s of 18 s | split screen race, old way left, product right, "10 min vs 10 sec" labels | pencil on one brow vs stamp on the other, timer labels, stamp finishes first |

## Our own example lines (rewrite again per post; never reuse twice)
- T04: "Brows by guesswork 😩 / Vs... / Brows by stamp ✨"
- T06: "Kitchen prototype 🥔 / Vs... / The real thing 😍"
- T07: "Do NOT show this to anyone who over-plucked in '99 🤫"
- T09: "Pencil: 9 min / Stamp: 9 sec ⏱️"
- T08: Partner: "Another beauty gadget from the internet?" / She: 🙃 ... he picks it up.

## How production uses it
1. Planner picks the hook id for the slot (rotate; no hook twice in a row per page).
2. ck-cre-hook-writer writes 5 options on that structure; script manager picks one and sets the cover frame.
3. The body follows a brow-stamp beat sheet (skill ck-brow-stamp-videos) or the page's recipe.
4. Tag `test_arm: "transplant"` when the hook comes from outside the niche (all 7 do), until Dec 21 (J5).
5. Evening review scores by format_id; 2 fails on one hook id = rest it for 7 days.
