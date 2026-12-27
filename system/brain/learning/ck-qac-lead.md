# Learning log: ck-qac-lead (Chief Compliance Officer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- 2026-12-17 evening review: Until qa_check has the P-030 tests: after any manual queue swap, count Linda per channel per day (D-084) and compare video_url across channels for the same date (Part 2.3) before sign-off.
(none yet)
- (2026-12-21, Monday grading B) Add the last-3-s end-card still to the production gate for every cross-post (evidence: 9 items Dec 19-20).

## Improvement Policies
- 2026-12-14 (Monday grading, C: 0 platform strikes met; 1 minor incident (CEC_T01 shipped with the wrong FB CTA Dec 9)). IP: any QA flag raised after approval must be fixed or the item held before its slot; recheck flagged items at 13:00 and 17:30. Target: 0 flagged items shipping unchanged. Window 2026-12-14 to 2026-12-28.

## Run log and candidate lessons
- 2026-12-09 (morning plan 07:43 ET): qa_check --queue: 7/7 PASS, 0 BLOCK (funnel warnings cleared). Frame check of all 5 Dec 9 videos: hooks are top-third (rendered Dec 7-8, before D-020/D-023, grandfathered). Brain: 4 approved (GBL_R01, GBL_R02, MSL_T02 IG only, CEC_T01), 1 held (MSL_R01, kiwi fact, P-004). Candidate lesson: none.
- 2026-12-09 (production 19:41, Dec 10 items): Approved 25 items for Dec 10; 0 held.

- INCIDENT (minor, 2026-12-09): CEC_T01 (FB bottom) shipped with 'Comment UNWIND' instead of D-022's 'Link's in the caption' CTA; approved at 07:43 and flagged by ck-qac-disclosure at 18 ET but not changed before 19:22. No disclosure missing (no link or pitch in the post). Next FB bottom (CEC_X03 Dec 10) uses the D-022 CTA.
- 2026-12-10 (morning plan 07:43 ET): qa_check --queue: 27/27 PASS, 0 BLOCK (warnings are first_comment / first_comment_fb fields only). Brain: 25 pending Dec 10 items approved (GBL_R03 and GBL_K01 newly; 23 re-confirmed), 2 already posted, 0 held. Candidate lesson: none.
- 2026-12-10 (improvement shift 18 ET): queue QA before the 18:22 slot: 29 PASS, 1 BLOCK (GBL_A01_RP1, David-instructed IG repost at 17:46, posted) + day-level errors GBL IG 4 > 3 and GBL 13 > 12. Not caused by any bot; cause recorded in daily_plan.md for the runner and evening review, nothing changed. Result: 0 new BLOCKs; all pending GBL items PASS on their own. Candidate lesson: none (one case).

- 2026-12-10 (production 19:41, Dec 11 items): approved the batch for queue; noted grok clips are 704x1280 upscaled to 1080x1920.

## Retired versions
(none)

- 2026-12-11 (morning plan 07:44 ET): qa_check --queue on Dec 11: 27/27 PASS, 0 BLOCK; warnings = channel-blind first-comment noise (P-010). Candidate lesson: none.

- 2026-12-11 (production 19:41, Dec 12 items): approved 25; flagged lane A deviation as P-014. No candidate lesson.
- 2026-12-12 (morning plan 07:4x ET): qa_check --queue: 27/27 Dec 12 PASS, 0 BLOCK; warnings only P-010 noise. Candidate lesson: none.

- 2026-12-12 (production 19:41, Dec 13 items): Dec 13 queue 27/27 PASS, 0 BLOCK. Candidate lesson: none.
- 2026-12-13 (morning plan 07:44 ET): qa_check --queue: 27/27 Dec 13 PASS, 0 BLOCK; warnings only P-010 noise; bottom captions re-read clean. Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): qa_check 27/27 Dec 14 PASS, 0 BLOCK, no --force. Note: qa_check blocked A03/A05 riser remakes (no own-riser exception) -> P-020. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade C. 0 platform strikes met; 1 minor incident (CEC_T01 shipped with the wrong FB CTA Dec 9).
- 2026-12-14 (morning plan 07:43 ET): qa_check --queue Dec 14: 27/27 PASS, 0 cap errors (after LF01B archived); GBL_X13 PASS standalone and in-queue. Result: 0 blocks. Candidate lesson: none.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.
- 2026-12-15 (improvement shift 03 ET): Dec 15 queue audited against D-092/D-093: duels 9 of 18 IG/FB/TT slots (60% of non-JL1 vs 80%), 0 TikTok 61+ s duels, 0 TikTok Instagram pointers; found qa_check D-077 blocks the D-093 pointer (tooling conflict, for the evening review). Queue: 22 PASS, only BLOCK = held CEC_F04 (pre-existing). Candidate lesson: run a rule-change audit on the queued day in the first run after any new decision, since the production run can be built minutes before it (evidence: D-092/D-093 approved 13-43 min after the Dec 15 production started).
- 2026-12-15 (morning plan 07:44 ET): qa_check --queue Dec 15: 22 PASS, 1 BLOCK = CEC_F04 (already held, D-091, skipped by the runner). Result: 0 new blocks. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): qa_check 22/22 PASS; --queue from Dec 16 0 errors. Candidate lesson: none.

- 2026-12-15 (evening review 21:13 ET, Brain): rule-change audit lesson NOT PROMOTED (1 event); keep doing it in the morning plan, it is already the morning plan's job.

- 2026-12-16 (improvement shift 03 ET): QA audit of the 22 Dec 16 items vs D-092/D-093/D-096 and the Dec 15 Growth directives. Result: 0 new BLOCKs, 1 gap (D-096-PIN-1 missing on 9 duels, fixed by ck-cre-caption-writer); qa_check --queue 22/22 PASS after the fix. Candidate lesson: none.
- 2026-12-16 (morning plan 07:44 ET): qa_check --queue Dec 16: 22/22 PASS, 0 BLOCK. Result: 0 blocks. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): qa_check --queue --from 2026-12-17: 22/22 PASS, 0 errors. Candidate lesson: none.
- 2026-12-17 (improvement shift 03 ET): D-084 audit of the Dec 17 queue: Linda twice on MSL IG (MSL_L02 + MSL_V01I) and MSL FB (MSL_JA17F + MSL_V01F); qa_check has no D-084 test so both passed. Result: flagged to the morning plan with a reversible fix (hold V01I/F, reinstate MSL_X22/MSL_R42). Candidate lesson: after any manual queue swap, count Linda per channel by hand until a qa_check test exists (evidence: 2 breaches today, both from the 01:40 swap).
- 2026-12-17 (morning plan 07:44 ET): qa_check --queue: 26/26 PASS before; after the morning-plan holds all live Dec 17 items PASS. Gate review beyond qa_check found 2 identical video files on IG+FB pairs (GBL_V01, MSL_V01) and D-084 Linda doubles; qa_check tests neither. Result: 3 held, 3 restored. Candidate lesson: compare video_url across channels for the same date before sign-off (evidence: GBL_V01I/F, MSL_V01I/F).

- 2026-12-17 (production 19:41, Dec 18 items): qa_check --queue --from 2026-12-18: 6/6 PASS (warns: first comments). Candidate lesson: none.

- PROMOTED (2026-12-17 evening review): Until qa_check has the P-030 tests: after any manual queue swap, count Linda per channel per day (D-084) and compare video_url across channels for the same date (Part 2.3) before sign-off. Evidence: own run log 2026-12-17; enforces an existing rule, no rule change.

- 2026-12-18 (morning plan 07:43 ET): qa_check --queue 11/11 PASS (warns only: posting run writes first comments; GBL_X18 bottom without ad flag = keyword-DM pattern since D-092). 0 holds.
- 2026-12-18 (improvement shift 08 ET): GBL_X18 psych_trigger metadata fixed (reference's 'men 60+' -> women 60+); qa_check --queue 11/11 PASS after the edit, 0 new BLOCK. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Approved 9. Candidate lesson: none.
- 2026-12-19 (morning plan 07:44 ET): qa_check --queue 22/22 PASS (warns: first_comment by posting run); 0 holds. Candidate lesson: none.

- 2026-12-20 (improvement shift 03:13 ET): still-check of the 3 Dec 20 riser cross-posts (qa_check reads captions only): GBL_R25_IG20 end card lacked the D-108.7 reward (caption had it) and GBL_R50_FA20/TI20 promised 'Part 7 tomorrow' (part 7 ran Dec 17); both fixed before their slots, queue 22/22 PASS, 0 errors. Candidate lesson: cross-posts of pre-Dec-19 files need a last-3-s still in the perfection_check, not only 0.3/11.5/21.5 s (evidence: R25, R50, plus 7 Dec 19 cross-posts fixed the same way = 9 items).
- 2026-12-20 (morning plan 07:43 ET): qa_check --queue 22/22 PASS (warns: first_comment by posting run); 0 holds. Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade B. 0 platform strikes; end-card gaps on 9 cross-posts were self-caught before their slots, not at the production gate.
- 2026-12-21 (morning plan 07:44 ET): qa_check --queue 22/22 PASS with the D-112 spoken-age gate live (warns: first_comment by posting run); 0 holds. Candidate lesson: none.
- 2026-12-22 (improvement shift 03:13 ET): qa_check --queue 21/21 PASS before and after the caption polish (warns: first_comment by posting run on FB/TT/YT; legacy T17 on MSL_M22); all 21 Dec 22 video files present, lengths match length_s; GBL_F03 and MSL_F14 frames match their captions (labels on screen, AI line); compendium in sync. Candidate lesson: none.
- 2026-12-22 (morning plan 07:45 ET): qa_check --queue 22/22 PASS (warns: first_comment by posting run; legacy T17 on MSL_M22); 0 holds; 0 funnel fixes. Candidate lesson: none.
- 2026-12-23 (improvement shift 03:13 ET): qa_check --queue (today) 0 items; --from 2026-12-22: 22/22 PASS before and after the caption edits; scratch run with the 21 pending Dec 22 items re-dated to Dec 23 shows no new BLOCK and clears the 3 GBL-IG-2 warnings (the only error there, the MSL YT slot floor, comes from the simulation, not the queue). compendium_check in sync. Open for the evening review: the on-screen end cards of these files still say 'Comment 1 or 2 for our free ... Checklist' (Dec 19-20 swaps), so the caption and the video now offer different asks until G-20261222-GBL-IG-3 logs a passed DM test. Candidate lesson: none.
- 2026-12-23 (morning plan 07:43 ET): qa_check --queue: 0 items dated Dec 23; --from 2026-12-22 22/22 PASS (warns only); 4 night picks re-approved, 0 held. Candidate lesson: none.
- 2026-12-24 (improvement shift 03:13 ET): qa_check --queue (today) 0 items; --from 2026-12-22 22/22 PASS (warns only) after the 4 re-cuts; scratch run with the 19 pending items re-dated to Dec 24: 0 BLOCK; caption_scan --only-pending: 23 advisory line repeats, all the fixed template lines (msl_sleep_diary_ladder.md IG/FB asks, G-20261222-GBL-FB-2), left as approved; compendium_check in sync. Candidate lesson: none.
- 2026-12-24 (morning plan 07:43 ET): qa_check --queue --from 2026-12-22: 22/22 PASS, 0 ERROR/BLOCK; plain --queue (from today) has no items (D-117, production off). Candidate lesson: none.
- 2026-12-25 (morning plan 07:43 ET): qa_check --queue: 0 items dated Dec 25; --from 2026-12-22 22/22 PASS (warns only); 0 approved, 0 held today. Candidate lesson: none.
- 2026-12-26 (improvement shift 03:13 ET): qa_check --queue: 0 items today; --from 2026-12-22 22/22 PASS, 0 BLOCK. MSL_M22 (tonight's only open channel-night, MSL YT) re-checked: 8.01 s 1080x1920, stills 0.1/2/7.5 s show hook on frame 1, AI label, end card; caption vs last night's Marketing YT sit-to-stand Short similarity 0.06 (different move, no D-021 issue); raw URL 200. compendium in sync. Candidate lesson: none.
- 2026-12-27 (improvement shift 03:13 ET): qa_check --queue: 0 items today; --from 2026-12-22 22/22 PASS, 0 BLOCK; compendium in sync. Frame-1 check of the 5 seasonal files: GBL_D22 x2 neutral burned text (usable re-captioned), GBL_T22 burned 'Holiday photos... before the party' (needs 0-credit re-overlay), MSL_W22 x2 burned 'Holiday cookie raid / 12 Snack Duels of Christmas' on a Christmas set (skip till next December); written into handoff/post_holiday_captions.md. Candidate lesson: seasonal items should be judged by burned text AND set, not caption only (evidence: 3 of 6 flagged items have seasonal burned text, 2 a seasonal set; 1 item only).
- 2026-12-27 (morning plan 07:43 ET, cloud): qa_check --queue: 0 items today; --from 2026-12-22 22/22 PASS, 0 ERROR. No approve/hold change.
