# Learning log: ck-qac-original (Originality & IP Reviewer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-10) Scan each production batch against itself as well as the past 7 days, with hashtag lines compared as sets: same-batch repeats hit CEC_X01-X03, GBL_R06/R08, MSL_X04/X06, and same-day hashtag sets hit CEC_X03/X01, GBL_K01/R02, MSL_X06/X04 (system/caption_scan.py).

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): All footage is our own (riser re-cuts or new AI clips); no competitor text reused; captions unique within 7 days.
- 2026-12-10 (improvement shift 00 ET): same-page line scan of the 27 Dec 10 captions against Dec 3-10 (difflib, standard required lines excluded). Found 4 exact repeats (CEC follow line x3, GBL_R06/R08 subscribe line, GBL_K01 = GBL_R02 hashtags, MSL_X04 = MSL_X06 hashtags) and 4 lines at 0.93-0.97. Result: 9 lines reworded with ck-cre-copy-mgr; 0 same-page lines >= 0.85 left. Candidate lesson: when one production batch writes 3 captions for one page, the follow/subscribe line and hashtag set repeat inside the batch (evidence: CEC_X01-X03, GBL_R06/R08, MSL_X04/X06 on Dec 10); scan within the batch before queueing, not only against earlier days.
- 2026-12-10 (improvement shift 18 ET): caption_scan.py on pending Dec 10 evening items and Dec 11 items, plus a line-level scan of 2 Dec 11 bottom pre-packets against same-page Dec 4-10 captions. Result: 0 collisions >= 0.85 in the queue; the 2 closest pre-packet lines (0.72-0.76) reworded before handoff. Candidate lesson: none new.

- 2026-12-10 (production 19:41, Dec 11 items): own cast and own riser footage only; no competitor words; caption_scan run before queue add.

## Retired versions
(none)
- 2026-12-10 (improvement shift 12 ET): built system/caption_scan.py (read-only line-level D-021/P-006 scan, G3 line and required lines skipped, hashtag lines as sets) and ran it on pending Dec 10-11 items. Result: 2 collisions found and fixed (CEC_X03 hashtag set = CEC_X01 same day; MSL_F01 follow line 0.95 vs MSL_X01), 0 after; 0 credits. Candidate lesson: same-day hashtag sets slip past whole-caption checks and hand checks; scan hashtag lines as sets on every batch (evidence: CEC_X03 vs CEC_X01, GBL_K01 vs GBL_R02 and MSL_X06 vs MSL_X04 at 00 ET = 3 items).

- PROMOTED (2026-12-10 evening review): see Active lessons.
- 2026-12-11 (improvement shift 06 ET): line-level D-021 scan of the 3 Dec 12 bottom packets vs same-page Dec 5-12. Result: 3 lines caught and reworded (MSL question 1.00 vs MSL_X02, MSL CTA 0.79 vs MSL_K02, CEC hashtags 3 of 4 shared with CEC_X02); all lines now < 0.80. No candidate lesson.
- 2026-12-11 (improvement shift 18 ET): Line-level scan of the 3 Dec 12 drafts + same-day CEC format overlap check (two walk-then-add formats on CEC FB Dec 12). Result: 2 line collisions reworded; the two CEC posts kept to different moves (chair sit-to-stands vs rolls/circles/wall push). Candidate lesson: none.

- 2026-12-11 (production 19:41, Dec 12 items): reworded 11 follow/subscribe lines after caption_scan. No candidate lesson (see copy-mgr).

- 2026-12-12 (production 19:41, Dec 13 items): caption_scan 27 -> 0 hits after 2 reword passes. Candidate lesson: same as ck-cre-copy-mgr (scan before queueing).
- REJECTED (2026-12-12 evening review): duplicate of ck-cre-copy-mgr's lesson (scan before queueing), promoted there.

- 2026-12-13 (production 19:41, Dec 14 items): New wording on all 24; 15 near-repeat lines fixed; no competitor words. Candidate lesson: none (copy-mgr holds the follow-line lesson).
- 2026-12-14 (Monday grading, morning plan): grade A. 0 IP claims, 0 copied words.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): D-021 scan: 0 near-identical captions within 7 days; JL1 footage never repeats on the same channel. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): All footage our own Higgsfield/Flow renders; no reused caption. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): All 10 renders are our own Higgsfield takes; no creator footage/audio/face; music bed = our ElevenLabs beds from Dec 17. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): All renders our own; no reference footage, voice or audio reused. Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade A. 0 IP claims, 0 copied words.
