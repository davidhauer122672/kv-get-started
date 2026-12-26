# Learning log: ck-pro-asset-lib (Asset Librarian)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-11) When a hosted file is replaced under the same name, pin its video_url_alt to the fixing commit (jsdelivr @commit) in the same run; the @branch CDN can keep serving the old cut (GBL_R09, GBL_R11, MSL_R06, Dec 11).
- (2026-12-12) Host every upload copy in one host call and queue the night's items in one queue commit after qa_check (Dec 12: 24 videos + 5 slides, 25 items, 1 push instead of 25), still through pipeline.py queue add.

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): Hosted 22 videos + 15 carousel images on media/v (raw URLs 200), queued 25 items via pipeline queue add.

- 2026-12-10 (production 19:41, Dec 11 items): hosted 45 files then the re-rendered videos on the media branch; 25 items queued with exactly one channel each.

## Retired versions
(none)
- 2026-12-11 (improvement shift 06 ET): pinned video_url_alt of GBL_R09, GBL_R11, MSL_R06 (re-rendered 00 ET under the same names) to commit 4712381; primary raw URLs verified 200 at the new sizes. Result: 0 Dec 11 items whose backup route can serve a stale cut (was 3). Candidate lesson: when a hosted file is replaced in place, pin its jsdelivr alt to the fixing commit the same run, because the @branch CDN cache can keep the old file (evidence: 3 items; cache not checkable from the cloud).

- 2026-12-11 (production 19:41, Dec 12 items): hosted 25 upload copies (all < 3.8 MB, 200 on raw), queued 25, one channel each. No candidate lesson.
- PROMOTED (2026-12-11 evening review): see Active lessons.

- 2026-12-12 (production 19:41, Dec 13 items): Hosted 24 upload copies + 5 carousel slides in one host call; queued 25 items in one queue commit after qa_check. Candidate lesson: one batched queue commit instead of 25 queue-add pushes (evidence: tonight 1 push vs 25).
- PROMOTED (2026-12-12 evening review): see Active lessons.
- 2026-12-13 (improvement shift 03 ET): link check of all 30 Dec 13 hosted files. Result: 30/30 raw.githubusercontent.com URLs return 200; jsdelivr alts unreachable from the cloud proxy (sandbox limit, not a broken link). Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): One host call (32 files, commit 964600d), 24 queue adds; raw URLs 200. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade A. 0 broken links; 154/154 published from hosted URLs.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): one host call (22 files, commit 7459c95), one queue commit (28089ca); raw URL 200. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): 22 files hosted (commit 8dde31e), 22 items queued, fb_links.py wrote 5 FB links. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): 10 files hosted on media (commit 1bc7d0e); 6 queued; 4 held M4 cuts in prepackets/D100_M4_held_2026-12-18.json. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Hosted 9 upload copies (all < 3.8 MB) and queued 9; fb_links added the Solae link to GBL_R67. Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade A. 0 broken links; every queued item has video_url + jsDelivr alt.
- 2026-12-25 (improvement shift 03:13 ET): hosting check of the 19 pending approved items (Dec 22 duels, backup for the D-117 nights to Dec 27): 19/19 video_url files present in v/ on media (3.4-5.8 MB), every item has a jsDelivr video_url_alt. Result: 0 missing files. Candidate lesson: none.
- 2026-12-26 (improvement shift 03:13 ET): new asset system/growth/unposted_inventory.py -> system/growth/handoff/unposted_files.md (19 approved unposted MSL/GBL items for the Dec 28 hand-over, files, lengths, same-file-ran-on, seasonal-wording flag on 6). Link check: 19/19 raw.githubusercontent URLs HTTP 200, 19/19 files in v/; jsDelivr not reachable from the cloud runner (allowlist 403), so read n/a, not broken. Lane-tag file names verified by still (GBL_F03 = v/GBL_T22_d22x_up.mp4 Marisol 18.4 s; MSL_F14 = v/MSL_T22_d22x_up.mp4 Joan 13.0 s). Result: 0 broken links. Candidate lesson: in cloud runs, check only raw URLs and mark jsDelivr n/a (evidence: 19/19 jsDelivr 403 from the proxy while 19/19 raw = 200, Dec 26).
