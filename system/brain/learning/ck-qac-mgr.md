# Learning log: ck-qac-mgr (QA Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-10) Check the on-screen AI label at a mid-video frame (~8 s and ~15 s), not only frame 1: 16 of 17 Dec 11 videos had it only under the 3 s hook until the 8 s frame check.
- (2026-12-11) After a batch of re-cuts, check frame 0.1 s of every video for hook text; qa_check cannot see it (GBL_R09, GBL_R11, MSL_R06 shipped to the queue with no hook on Dec 10 and were caught only at 00 ET Dec 11).
- (2026-12-21, Monday grading B) For every cross-post, open the last-3-s still and check it against the target platform rules before PASS.

## Improvement Policies
- 2026-12-28 IP (Brain, Monday grade C; window to 2027-01-11): failure: merged ck-qac-lead duty, au-gate FAIL Dec 27, qa_check never opened the video file, so 39 quiet files passed. Fix: qa_check.py now blocks a new item under -20 LUFS (tested on GBL_F03); the gate reads the file, not only the caption. KPI: 0 quiet files pass at the next queue add (au-gate re-check due 2027-01-03).
- 2026-12-14 (Monday grading, C: QA miss Dec 11: passed 3 renders with no hook text (self-caught before posting)). IP: frame check at 0.1 s on every video before the production QA pass, not only in the 00 ET sweep. Target: 0 render defects past production QA. Window 2026-12-14 to 2026-12-28.

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): qa_check 25/25 PASS; queue check from Dec 10: 0 errors; caps 3 per channel x 9; 2 h spacing OK.

- 2026-12-10 (production 19:41, Dec 11 items): qa_check 25/25 PASS, 0 BLOCK; caption_scan 1 advisory hit (required NAD+ fact line). Candidate lesson: check the on-screen AI label at a mid-video frame, not only frame 1: tonight 16 of 17 videos had it only under the 3 s hook until the frame check at 8 s caught it (evidence: chk3 frames).
- 2026-12-28 (morning plan, Monday grade): C from the audit page (merged qac-lead fault); own PASS on 3 bad test items. Candidate lesson: a gate that reads only the caption misses file faults; open the file (evidence: 39 quiet files passed, au-gate Dec 27).

## Retired versions
(none)
- 2026-12-10 (improvement shift 12 ET): QA sweep of the 13 pending Dec 10 videos + 2 Dec 11 items: hook placement, TikTok product check on GBL_X01 (spoolie only, no product or brand). Result: 0 fixes needed beyond the 2 caption collisions; qa_check 29/29 PASS, 0 BLOCK. Candidate lesson: none.

- PROMOTED (2026-12-10 evening review): see Active lessons.
- 2026-12-11 (improvement shift 00 ET): frame-checked all 19 Dec 11 videos at 0.1 s (+ 0/0.5/1/2/3/6/10/15/20/22.5 s on suspects) and slide 1 of all 8 carousels. Result: 19/19 23.0 s 1080x1920, 8/8 carousels 1080x1350; 3 defects found, GBL_R09 (YT 11:20), GBL_R11 (TT 14:20), MSL_R06 (YT 18:20) had no hook text at any point (empty blurred band), passed the 19:41 QA and qa_check; handed to ck-pro-post-mgr, fixed before the first slot. Candidate lesson: when re-cuts are made in a batch, check frame 0.1 s of every video for hook text, not only the label frames, because qa_check cannot see burned-in text (evidence: 3 of 13 Dec 11 beats_render re-cuts hookless, 0 caught at 19:41).
- 2026-12-11 (improvement shift 12 ET): frame + caption QA of the 2 queued Dec 12 items (MSL_F03, CEC_F01): 8 frames each, 23.01 s, hook centered from frame 1, AI label throughout, Read-caption cue on MSL_F03; 2/2 pass first time, 0 edits. Candidate lesson: none new.

- 2026-12-11 (production 19:41, Dec 12 items): qa_check 25/25 PASS, queue-wide Dec 12 0 ERROR (pre-existing Dec 7/10 errors unchanged). No candidate lesson.
- PROMOTED (2026-12-11 evening review): see Active lessons.
- INCIDENT 2026-12-11 (QA miss, minor, caught before posting): the Dec 10 19:41 QA passed GBL_R09, GBL_R11, MSL_R06 with no hook text; caught by this bot's 00 ET frame check and fixed before their slots. Counted at Monday grading.
- 2026-12-12 (improvement shift 00 ET): frame 0.1 s + spec sweep of all 27 Dec 12 renders. Result: 27/27 at 1080x1920, 23.0 s, audio, hook and AI label visible at 0.1 s; 0 fixes. Candidate lesson: none; observation for review: hook block at ~22-35% height vs D-023 'dead center'.

- 2026-12-12 (production 19:41, Dec 13 items): Frame check 0.1 / 12 / 21.5 s on all 24 videos; qa_check 27/27 Dec 13 PASS. Candidate lesson: none.
- NOTE (2026-12-12 evening review): the hook-height observation (block at ~21-35% of frame height, beats_render hook_y 400, vs D-023 'dead center') went to David as P-019; no change until he decides. Not counted as an incident.
- 2026-12-13 (improvement shift 03 ET): frame 0.1 / 21.6 s + spec sweep of all 26 Dec 13 videos and the 5 GBL_K06 slides. Result: 26/26 at 1080x1920, 23.01-23.03 s, audio, hook and AI label at 0.1 s; Read-caption cue 12/12 middle+bottom; keyword on screen only on the 2 IG bottoms; 0 fixes. Candidate lesson: none (Flow lane B hook height added to P-019 evidence).

- 2026-12-13 (production 19:41, Dec 14 items): Frame sheet of 22 videos at 0.1 s / mid / end: hook on frame 1 22/22, AI label 22/22, Read caption on 11/11 middle+bottom videos. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade C. QA miss Dec 11: passed 3 renders with no hook text (self-caught before posting).
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): 3 stills per video (6 for NT) on all 22; every flaw fixed before queueing. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): 3 stills per video, 6 for NT; 4 flaw types fixed before queueing. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): 3 stills per video, 6 for NT; all pass after fixes. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): qa_check 9/9 PASS. Candidate lesson: none.

- 2026-12-19 (improvement shift 03:13 ET): D-108 slot-floor errors MSL IG and GBL IG (2 of 3) cleared; 2 new IG items + 7 re-pointed videos; qa_check --queue 22/22 PASS, 0 errors. Candidate lesson: none beyond ck-qac-disclosure (cross-post end cards).

- 2026-12-21 (improvement shift 03:13 ET): still-check of all 12 Dec 21 MSL/GBL files (0.1 s / middle / last 1.5 s + freezedetect): 0 freezes, AI label and hook in the safe zone on all 12, end-card reward on all 6 IG files; 1 defect: MSL_T21 (+ _d21x) sub-hook said '4 snack duels' while the video has 5 duels and the caption says five (qa_check reads captions only). Fixed before the 09:20 TT slot. Candidate lesson: on duel videos, count the clip labels against the on-screen duel number before queueing (evidence: MSL_T21 Dec 21; GBL_R50 stale 'Part 7' card Dec 20).
- 2026-12-21 (Monday grading, morning plan): grade B. 100% items checked by qa_check; qa_check reads captions only, so 9 cross-post end cards passed the production gate.
- 2026-12-28 (improvement shift 03:13 ET, Quality Gate seat): read-only preflight of every Buffer post booked for the nights of Dec 28-29 (177 posts read, 30 scheduled/draft MSL/GBL/CEC checked) with the new reusable `system/ops/buffer_preflight.py`. Result: 10 of 10 scheduled posts pass (AI label, words, closing line, TT follow line, GBL TT 7.6/7.8 s, FB video, 6 PM-6 AM, 1 per channel-night, no 7-day first-line repeat); 4 drafts would break a rule if scheduled (GBL TT 10.0 s 6b298e384e287f72e3d49797, GBL TT 7-image draft 6b2bb1f2366f7359f71491a2, GBL IG carousel 6b2bb1f1e0a6947c4972ab0d against G3, GBL FB 31.4 s to confirm avatar); 1 false flag cleared (CEC "reverse" = bank refund). Written to growth_room/handoff/GR05_buffer_preflight_dec28-29.md; nothing edited in Buffer. Candidate lesson: since the Marketing team books the feeds, run the preflight on Buffer itself, not only `qa_check --queue` (queue had 0 items today while Buffer held 10 scheduled posts and 4 rule-breaking drafts; evidence: this run).
- 2026-12-29 (improvement shift 03:13 ET, Quality Gate seat): read-only Buffer preflight for the nights of Dec 29-30 (171 posts read, 29 scheduled + 18 drafts) -> system/growth_room/handoff/GR08_buffer_preflight_dec29-30.md. Result: per-night counts inside the 3-a-day cap; 6 scheduled GBL TikTok posts carry #ad + "Comment PEN" + commission (Part 6.4), 4 without a follow line (D-077); 4 GBL FB posts repeat the sent first line "Get your kit here" (D-021); 17 feed #ad/link posts already with David (D-138 (3)); 2 GBL FB brow duels to frame-check for D-137; 1 MSL TT sleep post without the education line; a 10th Buffer channel (YouTube 6b32c771...) listed, not judged. Nothing edited. Candidate lesson: when the Marketing team books a product series, check TikTok copies against Part 6.4 separately from D-109 B, because 6.4 is a platform rule and need not wait for David (evidence: GR08, 6 of 6 GBL TT nail-pen/brow posts).
- 2026-12-30 (improvement shift 03:13 ET, Quality Gate seat): read-only Buffer preflight for the nights of Dec 30-31 (183 posts read, 28 scheduled + 22 drafts) -> system/growth_room/handoff/GR10_buffer_preflight_dec30-31.md. Result: 21 flagged posts; 3 new Part 6.4 GBL TikTok posts on Dec 31 outside the D-140 list; 1 Buffer posting error (MSL YT 6b3199c5d04507edc8a83d0d, daily posting limit); 3 "cure" flags cleared as gel-nail wording. Candidate lesson: read each booked post's Buffer error field in the preflight, not only its caption (evidence: the One Move calf-raise error and the Dec 29 wall press-up left as draft were invisible to the caption checks).
- 2026-12-31 (improvement shift 03:13 ET, Quality Gate seat): read-only Buffer preflight for the nights of Dec 31 - Jan 1 (188 posts read, 22 scheduled + 25 drafts, error field read on all) -> system/growth_room/handoff/GR11_buffer_preflight_dec31-jan1.md. Result: 21 flagged posts; 3 new Part 6.4 GBL TikTok posts on Jan 1 outside the D-140/D-142 lists; 0 Buffer errors (Dec 30 MSL YT error cleared, Short sent); 3 identical MSL YT drafts for one slot. Candidate lesson: run the preflight two nights ahead every shift, because each Desk list names only posts already seen and the team books new Part 6.4 TikTok copies daily (evidence: GR08 6, GR10 +3, GR11 +3).
- 2027-01-01 (improvement shift 03:13 ET): read-only Buffer preflight for the nights of Jan 1 - Jan 2 (198 posts read, 25 scheduled + 25 drafts, error field read on all) -> system/growth_room/handoff/GR13_buffer_preflight_jan1-2.md. Result: 21 flagged posts; 3 new Part 6.4 GBL TikTok nail-pen posts on Jan 2 (no follow line), the 3 Jan 1 ones still booked; 6 GBL FB posts repeat a first line sent 8 times in 7 days; 0 Buffer errors; MSL wall press-up passes on all 4 channels; night counts inside the cap. Candidate lesson: none new (4th shift in a row with +3 Part 6.4 TikTok copies, supports the Dec 31 two-nights-ahead candidate).
