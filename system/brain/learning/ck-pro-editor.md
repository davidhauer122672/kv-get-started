# Learning log: ck-pro-editor (Video Editor)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- 2026-12-18 evening review: Render the 3 perfection stills before the upload copy; fix collisions there (4 of 4 collisions on Dec 18 showed in the first still).
- (Dec 13, Brain, D-074) Talking long form and the 3 serif-test talking shorts: edit with system/longform/render_longform.py --plan, caption_style serif; per-beat loudness + 10 ms fades are automatic; run voice_check.py on all talking clips before the edit.
- (2026-12-13) On cartoon duel footage set beat_y / end_y per footage set from a 0.1 s / mid / end frame check before rendering: the default beat_y 1180 sat on the characters on both the brain (MSL_X19 family) and brow (GBL_X12 family) clips; moved to 880 / 1560 and 1380 / 1560, frame check 22/22 clean (D-064 safe zone).
- (2026-12-15) On the Dec 14 kitchen host clips (Joan/Linda JL1 footage) place the hook below the faces (hook_y ~890), not the default 400 (4 JL1 arms + MSL_F07 showed the hook over the faces on the first still check).
- (2026-12-16) On full-body host clips put the hook below the waist line (hook_y >= 1000), and on clips where the host stands up check the frame after the stand, not frame 1 (5 host videos had the hook on hair at 300; MSL_F09 hook over Ray's face after standing).
- (2026-12-21, Monday grading B) On riser re-cuts, blur and cover every old burned text band fully and check the top band on the first still (GBL_T21 needed a widened top band).

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (improvement shift 12 ET): GBL_R03 (Dec 10 08:20 IG): burned-in top-edge hook blurred out and a new 2-line hook drawn in the safe zone above the faces ('Sparse brows after 50?' / 'Tweezers vs a spoolie'), on-screen emoji removed; built the reusable tool system/hook_reoverlay.py (output verified byte-identical to the hand render on 3 frames). Result: 0 credits, 3 frames checked (0 s, 3.5 s, 6.3 s): hook clear of the top UI band, faces and labels untouched, cover frame 5.7 s shows the new hook. Candidate lesson: pre-D-023 renders on a soft-bokeh background can be fixed free by blur-band + re-overlay instead of a re-generation (evidence: GBL_R03; needs >= 3 items before promotion).
- 2026-12-09 (production 19:41, Dec 10 items): Re-cuts blur the old top title and bottom Follow/handle row (edges, D-023) and redraw pair labels lower in the safe zone.

- PENDING (2026-12-09 evening review): blur-band + re-overlay fix - frame checks only; promote once >= 3 such items have 24 h watch/skip data.

- 2026-12-10 (production 19:41, Dec 11 items): frame checks at 0.8/8/15/21.5 s on all 17 videos; hook moved below the face on the two selfie-style videos (GBL_X05, GBL_X06).

## Retired versions
(none)
- 2026-12-10 (improvement shift 12 ET): frame-checked Dec 11 MSL_F01/MSL_F02 (6 frames each) and frame 0.8 s of 13 pending Dec 10 videos. Result: F01/F02 23.01 s, hook centred, AI label throughout, end comment card; all 13 Dec 10 hooks clear of the top UI band (GBL_R03 standard), 0 re-overlays needed, 0 credits. Candidate lesson: none (checks only).

- 2026-12-11 (production 19:41, Dec 12 items): frame-checked 25 videos at 0.1 / 9 / 21.6 s. No candidate lesson.

- 2026-12-12 (production 19:41, Dec 13 items): Christmas bed on brow + Dee & Kayla posts; 'Read caption' on middles/bottoms. Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): Beat and end-cue heights moved off the characters (beat_y 880 / end_y 1560 on brain clips, 1380 / 1560 on brow clips). Candidate lesson: on cartoon duel clips, set beat_y per footage from a frame check (default 1180 sits on the characters).
- PROMOTED (2026-12-13 evening review): beat_y per footage from a frame check (see Active lessons).
- 2026-12-14 (improvement shift 03 ET): GBL_X13 pre-packet render (B30, BROWS bottom refill for the held GBL_LF01B): 0-credit re-cut of GBL_V01, 8.5 s, burned text blurred (bands 30-415 / 1440-1890 px), frame check pass after 1 band widening. Candidate lesson: V01-family footage needs top band to y 415 and bottom band from y 1440 to clear 'Would you try this?' and the Follow row (evidence: first render showed both; 1 item).
- 2026-12-14 (Monday grading, morning plan): grade A. no spec bounce traced to the edit step; beat_y lesson promoted Dec 13.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-14 (evening review, Brain): candidate 'V01-family band positions' NOT PROMOTED: 1 render, below the 3-item proof bar; re-propose after 3 frame checks agree.

- 2026-12-15 (production 19:41, Dec 16 items): still checks found hooks over faces on host clips (fixed hook_y 890/900) and over brain tops (hook_y 330); NT loudness first pass -17.4 LUFS, fixed to -14.5. Candidate lesson: on the Dec 14 kitchen host clips put the hook below the face (hook_y ~890), not at the default 400 (evidence: 4 JL1 arms + MSL_F07).

- 2026-12-15 (evening review 21:13 ET, Brain): host-clip hook_y lesson PROMOTED (5 items).

- 2026-12-16 (production 19:41, Dec 17 items): Host clips: hook_y 300 sat on the hosts' hair on 5 videos; moved to 890/1010; MSL_F09 hook over Ray's face when he stands (380 -> 1150). Candidate lesson: on full-body host clips put the hook below the waist line (hook_y >= 1000), on standing-up shots check the frame after the stand, not frame 1 (evidence: 6 videos).

- 2026-12-16 (evening review 21:13 ET, Brain): full-body host clip hook_y >= 1000 / check after the stand lesson PROMOTED (6 videos).

- 2026-12-17 (production 19:41, Dec 18 items): Fixed before queueing: M1 CTA over the hands (y 1340 -> 1480), orphan "core." wrap, dangling "·" in the follow line; NT upload copy re-encoded at 1.65 Mbps (3.85 -> 3.50 MB). Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Fixed: hook-wrap collisions, orphan words, CTA/follow overlaps, NT title over the action. Candidate lesson: render 3 stills BEFORE the upload copy; every collision tonight was visible in the first still check.

- PROMOTED (2026-12-18 evening review): render the 3 perfection stills BEFORE writing the upload copy (every collision on Dec 18: GBL hook wrap, X19 hook box, MSL_V01 CTA lines, NT title, was visible in the first still). Evidence: 4 items, own run log; process step, no rule change.

- 2026-12-19 (improvement shift 03:13 ET): new 0-credit tool system/end_card_swap.py (blur band from T, centred 2-line card, audio untouched); 6 renders (GBL_R34_IG19, MSL_R14_IG19, GBL_R67_nl, GBL_X19_nk, MSL_X22_nk, MSL_JA19I_nk), frames before/at/after each swap checked, 0 redos. Candidate lesson: none yet (needs 3 production uses).

- 2026-12-20 (improvement shift 03:13 ET): end_card_swap.py crashed on start (missing `import os, subprocess, sys`; the Dec 19 commit lost the import line) -> fixed; 2 renders: GBL_R25_IG20_rw (IG reward line at 20.05 s), GBL_R50_x20 (stale 'Part 7 tomorrow' card replaced at 19.95 s); cut frame found by a band-diff scan (30 fps), stills before/at/after T checked, 0 redos, 0 credits. Candidate lesson: when a cross-post reuses an old riser file, check its end card for a dated promise ('Part N tomorrow') as well as keyword/link asks (evidence: R50 Dec 16 file, R57 Dec 17 flag; 2 items, needs 1 more).

- 2026-12-21 (improvement shift 03:13 ET): built system/subline_fix.py (blur the old boxed line, redraw it in house style, 0 credits) and re-rendered MSL_T21_d21_up + _d21x_up with '5 snack duels: pick a side' (22.97 s kept, audio copied, 0 freezes, same filenames so queue URLs are unchanged; the jsDelivr alt may serve the old file until its cache clears). Candidate lesson: none yet (1 use).
- 2026-12-21 (Monday grading, morning plan): grade B. spec pass mostly first time; Dec 18 4 of 4 text collisions needed rework (caught on the first still); lesson promoted.
- 2026-12-24 (improvement shift 03:13 ET): 0-credit end-card re-cuts with end_card_swap.py: MSL_R09D22 -> v/MSL_R22_d22_sd.mp4 ('free wind-down list' card replaced by 'Comment 1 or 2 for the free sleep diary' + follow line, D-119 (6); hold released to pending as the Desk wrote); GBL IG GBL_W22/GBL_D22/GBL_T22 -> *_d22_br.mp4 (card now 'Comment BROWS for our free 7-Day Soft-Brow Checklist' + 'Follow for a 10-second brow fix every day', so screen = caption). 4 files, stills before/at/after the swap checked, lengths and audio unchanged, old files kept. Candidate lesson: when a caption's reward keyword changes, re-cut the end card in the same run (evidence: GBL_W22/D22/T22 and MSL_R09D22 sat 1-2 days with screen and caption disagreeing, flagged by the Dec 23 shift and the D-119 Desk).
