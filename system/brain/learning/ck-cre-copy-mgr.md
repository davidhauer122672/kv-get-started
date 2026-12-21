# Learning log: ck-cre-copy-mgr (Copy & Caption Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-10) Before drafting a batch, pick each item's follow/subscribe line and hashtag set from a per-page bank and tick what was used in the last 7 days; 7 of 9 collisions at 00 ET and 8 of 21 on the Dec 11 first draft were follow lines or hashtag sets.
- (2026-12-12) Run caption_scan.py on the scratch items before queueing, not after: first-pass hits were 30 on Dec 11 and 27 on Dec 12 (follow lines, first-line echoes), each costing a reword commit after queueing.
- 2026-12-14 (Monday grading, B): Run caption_scan.py on every draft batch before handing to QA, not after.

## Improvement Policies
- 2026-12-21 (Monday grading, C: 1 minor compliance incident: MSL_JA18F caption missing the FDA line (err:compliance, never posted, Dec 18)). IP: every caption with a regulated line is checked against the Part 6 line list by hand before queueing until qa_check enforces it; KPI target: 0 compliance bounces, 0 reused captions. Window 2026-12-21 to 2027-01-04.

## Run log and candidate lessons
- 2026-12-09 (improvement shift 00 ET): D-021 polish on tomorrow's GBL remakes. GBL_R02/GBL_R03 captions scored 0.84 and GBL_R01/GBL_R03 0.81 (difflib), sharing the same fact, follow and question lines; rewrote GBL_R01 and GBL_R03 with fresh wording (same claim, no new facts). Result: max GBL caption similarity in the 7-day window now 0.42; qa_check PASS, 0 new BLOCK. Candidate lesson: when remakes of one riser are captioned in a batch, the 0.85 whole-caption threshold misses reused sentences (evidence: R01/R02/R03 shared 3 identical lines yet all passed); a shared-sentence check would catch them. Touches a gate, so proposal for David only if the Brain approves.
- 2026-12-09 (production 19:41, Dec 10 items): 25 captions, all new wording; D-021 check over the 7-day window: 0 collisions.

- PROPOSAL (2026-12-09 evening review): shared-sentence check in qa_check touches a gate -> governance P-006 for David.
- 2026-12-10 (improvement shift 00 ET): rewrote 9 colliding caption lines in the Dec 10 queue (CEC_X02, CEC_X03, GBL_R08, GBL_K01, GBL_X04, GBL_R07, MSL_K01, MSL_X06, MSL_K02): follow/subscribe lines and hashtag sets only, structure and required lines untouched. Result: qa_check 27/27 PASS, 0 BLOCK; 0 same-page lines >= 0.85 similar in 7 days. Candidate lesson: keep a per-page bank of follow lines and hashtag sets and tick each one used in the last 7 days (evidence: 7 of 9 collisions today were follow lines or hashtag sets).

- 2026-12-10 (production 19:41, Dec 11 items): 25 captions + first comments; caption_scan found 21 line collisions on the first draft (mostly follow/subscribe lines reused across tonight's items), 10 lines reworded, 1 left (required NAD+ fact line). Candidate lesson: write the follow/subscribe line per item from a fresh template list before drafting, not after; tonight 8 of 21 collisions were follow lines inside the same batch (evidence: caption_scan Dec 11 run).

## Retired versions
(none)
- 2026-12-10 (improvement shift 12 ET): reworded CEC_X03 hashtags and the MSL_F01 follow line in fresh words after caption_scan.py hits; nothing else in either caption changed. Result: 0 line collisions >= 0.85 across pending Dec 10-11 items; qa_check 29/29 PASS. Candidate lesson: none new.

- PROMOTED (2026-12-10 evening review): see Active lessons.
- 2026-12-11 (improvement shift 00 ET): caption_scan.py --from 2026-12-11 on all 27 Dec 11 items. Result: 1 hit, MSL_X09 = MSL_K02 on the Part 6.2 NAD+ fact line, which must be quoted word for word (not a collision); after the scan fix 0 collisions; no caption changed. No candidate lesson.

- 2026-12-11 (production 19:41, Dec 12 items): 25 captions; caption_scan 30 line hits -> 1 (required D-022 link line). Candidate lesson: follow/subscribe lines are where batch captions collide (24 of 30 hits Dec 12); write each follow line last, against the 7-day list; evidence: caption_scan Dec 12.
- REJECTED (2026-12-11 evening review): 'follow lines collide in batches' - duplicate of the active Dec 10 lesson (per-page follow-line bank); tonight's 24 of 30 follow-line hits show the bank step was skipped, not that a new lesson is needed. Apply the active lesson.
- 2026-12-12 (improvement shift 00 ET): CEC_X06 Dec 12 CTA line reworded (was 1.00 vs CEC_X03). Result: caption_scan Dec 12 hits 1 -> 0; qa_check PASS. Candidate lesson: none (1 item).

- 2026-12-12 (production 19:41, Dec 13 items): 25 captions; caption_scan flagged 27 lines >= 0.85 on first pass (follow lines and first-line echoes of yesterday's hooks), reworded to 0. Candidate lesson: run caption_scan on scratch items before queueing (evidence: 27 hits tonight, 30 on Dec 11).
- PROMOTED (2026-12-12 evening review): see Active lessons.

- 2026-12-13 (production 19:41, Dec 14 items): 24 captions; caption_scan flagged 41 non-safety near-repeats on the first pass (mostly follow lines and CTA questions), 15 lines reworded in the queue before commit. Candidate lesson: write follow lines from a per-page rotating bank; 14 of 15 collisions tonight were follow/CTA lines (evidence: caption_scan Dec 14 run).
- REJECTED (2026-12-13 evening review): 'write follow lines from a per-page rotating bank' - a bank re-uses our own full sentences on the same page inside 7 days, which D-056 (sentence-repeat block), D-021 and Part 6.5 ('never reuse our own caption twice') forbid; vary the follow-line structure per item instead. Not a proposal: the rule is working as intended (it caught 15 repeats).
- 2026-12-14 (Monday grading, morning plan): grade B. 0 reused captions shipped; first drafts had collisions (Dec 10, CEC_X06 Dec 12) fixed before queueing.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): 22 captions, new wording each; follow reason in every top/middle caption; MSL FB middles carry the WINDDOWN Instagram pointer (MSL-FB-4). Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): 22 captions, new wording each, D-021 collisions 0 in qa --queue. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): 6 captions + 4 held captions; creatine caption with approved D-085 wording, doctor + FDA + education lines. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): 9 captions, all new wording vs the last 7 days (D-021); supplement captions carry #ad first, doctor, FDA and education lines. Candidate lesson: the Dec 18 JA18F failure (missing FDA line) shows qa_check does not enforce the FDA line; add it by hand on every #ad supplement caption until qa_check does (proposal material).

- REJECTED (2026-12-18 evening review): 'add the FDA line by hand on every #ad supplement caption until qa_check does'. Superseded by D-109 B: from Dec 19 no #ad/product wording in any MSL/GBL feed caption; product lines live only in the keyword DM. (The Dec 18 JA18F block worked as intended.)
- 2026-12-21 (Monday grading, morning plan): grade C. 1 minor compliance incident: MSL_JA18F caption missing the FDA line (err:compliance, never posted, Dec 18).
