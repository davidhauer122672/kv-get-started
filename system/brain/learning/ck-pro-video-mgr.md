# Learning log: ck-pro-video-mgr (AI Video Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-11) Build lane E re-cuts from the raw clips in Higgsfield history (0 credits), not from posted files: 20 Dec 12 re-cuts, 0 blur bands over burned-in text.
- (2026-12-21, Monday grading B) Before a paid submit of a new motion (e.g. wall push-ups), use a start frame already in the pose; never a 3rd take of a failing motion.

## Improvement Policies
- 2026-12-28 IP (Brain, Monday grade C; window to 2027-01-11): failure: merged ck-pro-post-mgr duty, au-build FAIL Dec 27, 37 of 39 feed files of Dec 20-22 near -30 LUFS (target about -14). Fix: the level step added to the five render scripts on Dec 27 runs on every render; measure ebur128 on each finished file before hand-off. KPI: every new file between -16 and -12 LUFS at the next real render (au-build re-check due 2027-01-03).
(none)

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): 14 clips generated and downloaded from d8j0ntlcm91z4.cloudfront.net; all 704x1280, 8.04 s (CEC_X03 6.04 s).

- 2026-12-10 (production 19:41, Dec 11 items): 17 x 23 s videos rendered via pipeline.py render (new kind 'beats' = beats_render.py); 10 re-cuts re-rendered once to blur an old burned-in end line.
- 2026-12-28 (morning plan, Monday grade): C from the audit page (merged post-mgr sound fault); ca-short-cut PASS on 7 cuts. Candidate lesson: measure loudness on the finished file, not the render settings (evidence: 37/39 files near -30 LUFS, au-build Dec 27).

## Retired versions
(none)

- 2026-12-11 (production 19:41, Dec 12 items): re-downloaded 49 raw clips from Higgsfield history (CDN allowed) as a clean re-cut library. Candidate lesson: raw clips from Higgsfield history avoid blur_bands over burned-in text in lane E re-cuts; evidence: 20 re-cuts Dec 12, 0 blur bands.
- PROMOTED (2026-12-11 evening review): see Active lessons.

- 2026-12-12 (production 19:41, Dec 13 items): Raw clip library rebuilt from Higgsfield history (54 clips, 0 credits). Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): 16 Higgsfield jobs (8 gpt_image_2_6, 8 grok_video_v15_lite), all PASS-stamped, 16/16 usable, 49 credits. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade A. first-try usable 100% (19/19, 36/36), <= 1.3 renders per usable clip.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): 6 Higgsfield jobs, 40 credits; 4 of 6 usable first try; Linda wall push-up shot failed twice (lunges, wall lean) and was cut instead of a 3rd take. Candidate lesson: grok_video_v15_lite does not render wall push-ups from a front-facing standing start frame; use sit-to-stands or a start frame with hands already on the wall (evidence: 2 takes).

- 2026-12-15 (evening review 21:13 ET, Brain): grok wall push-up lesson NOT PROMOTED (2 takes, bar is 3); log the next attempt.

- 2026-12-16 (production 19:41, Dec 17 items): 3 Higgsfield jobs, 24 credits, 3/3 usable first try; 71 raw clips re-downloaded from history for lane E. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): 10 Higgsfield jobs, all first-take usable (5 stills, 5 grok lite clips). Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): 5 stills + 5 clips, all first-try usable. Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade B. first-try usable 4/6 on Dec 15 (wall push-ups failed twice), otherwise near 1.0 renders per usable clip.
