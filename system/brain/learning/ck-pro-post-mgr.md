# Learning log: ck-pro-post-mgr (Post-Production Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-12) Check every render's duration == 23.0 s (D-032) and that every raw clip it names exists before making upload copies (Dec 12: 3 renders failed on unpadded clip names p0-p9, GBL_X11 came out 18.7 s from a clip still downloading; all caught only at re-render).

## Improvement Policies
- 2026-12-14 (Monday grading, C: 100% spec pass missed: 3 first-pass misses (AI label Dec 10, no-hook renders Dec 11, failed/short renders Dec 12)). IP: after every render, ffprobe duration vs target and a 0.1 s + mid + last frame check for hook, AI label and Read caption cue before upload copies. Target: 100% first-pass spec. Window 2026-12-14 to 2026-12-28.

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): New renderer system/beats_render.py (segments, blur bands, centered hook, beats, team line, Read caption, AI label). 22 videos rendered, upload copies 3.54-3.65 MB, all 1080x1920.

- 2026-12-10 (production 19:41, Dec 11 items): covers at 1000 ms on every video; persistent centered 'AI-generated' tag added after QA found new-clip segments had the label only during the 3 s hook.

## Retired versions
(none)

- INCIDENT 2026-12-10 (QA bounce, minor, caught before queueing): 16 of 17 Dec 11 videos carried the on-screen AI label only under the 3 s hook; ck-qac-mgr's 8 s frame check caught it and a persistent tag was added. Nothing shipped without the label. First-pass quality miss, counted at Monday grading.
- 2026-12-11 (improvement shift 00 ET): burned the missing hook into GBL_R09, GBL_R11, MSL_R06 with the beats_render block (pill, Poppins Bold 70/54, hook_y 400, AI label), pain point first from each caption's opener, no emoji; same file names and URLs, 0 credits. Result: 3/3 re-checked at 0.03/1.0/12/22.5 s, hook on the 1.0 s cover, still 23.03 s; files 9-12 MB (CRF 20) vs 3.7 MB before. jsdelivr alt URLs may serve the old cut until their cache refreshes; the primary raw URL is current. Candidate lesson: save each beats_render config next to its output (e.g. v/cfg/<id>.json) so a missing field can be spotted and re-rendered (evidence: no configs kept for the 13 Dec 11 re-cuts; the fix had to rebuild the hook style from the script).

- 2026-12-11 (production 19:41, Dec 12 items): 25 renders via beats_render; added option bed=christmas (bells on a public-domain carol line + shaker) for brow posts (Part 4.8). Candidate lesson: run upload copies one file per process with a time limit (the 2-pass loop over 25 files hit the 10-minute tool limit and left one copy truncated at 22.0 s, caught by probe); evidence: MSL_X15 Dec 12.
- REJECTED (2026-12-11 evening review): 'one upload copy per process with a time limit' - 1 item (MSL_X15); re-propose if it recurs. 'Save beats_render configs next to outputs' - no measured result yet.
- INCIDENT 2026-12-11 (QA bounces, minor, caught before posting): GBL_R09, GBL_R11, MSL_R06 rendered with no hook (Dec 10 production, fixed 00 ET); MSL_X15 upload copy truncated to 22.0 s (Dec 11 production, caught by probe). 2 first-pass misses this week: watch at Monday grading (C if KPI also missed).

- 2026-12-12 (production 19:41, Dec 13 items): 24 beats_render videos at 23.0 s. Incident: 3 renders failed on unpadded raw clip names and GBL_X11 rendered 18.7 s; all re-rendered before hosting. Candidate lesson: check every render's duration == 23 s before upload copies (evidence: GBL_X11 18.7 s tonight).
- PROMOTED (2026-12-12 evening review): see Active lessons.
- INCIDENT (2026-12-12 evening review, minor, fixed in-run): 3 renders failed on unpadded raw clip names and GBL_X11 rendered 18.7 s; all re-rendered to 23.0 s before hosting. Counted in Monday's first-pass rate.

- 2026-12-13 (production 19:41, Dec 14 items): 22 beats_render videos (9.0-23.0 s) + upload copies; GBL_R36 19.86 s (5.04 s clip trimmed from 0.2 s), inside D-051 +/- 1 s. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade C. 100% spec pass missed: 3 first-pass misses (AI label Dec 10, no-hook renders Dec 11, failed/short renders Dec 12).
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): assembled 22 videos (beats_render 21, custom kids edit 1). Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): 21 beats_render videos + NT edit (title card, AI-animated label, 2-pass loudnorm -14.8 LUFS). Candidate lesson: one-pass loudnorm left NT at -16 LUFS; 2-pass linear reached -14.8 (evidence: 1 episode).

- 2026-12-16 (evening review 21:13 ET, Brain): 2-pass loudnorm lesson NOT PROMOTED (2 episodes incl. the Dec 15 -17.4 LUFS fix, bar is 3).

- 2026-12-17 (production 19:41, Dec 18 items): 10 edits via scratch overlay renderer (PIL cards + ffmpeg), upload copies 3.5-3.7 MB. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): 9 edits with new system/overlay_cut.py. Candidate lesson: none.

- 2026-12-19 (improvement shift 03:13 ET): filled both D-108 slot-floor gaps at 0 credits with D-109 cross-posts of FB risers that never ran on IG: GBL_R34_IG19 (GBL IG 13:20; R34 488 FB views, ~3x GBL FB median) and MSL_R14_IG19 (MSL IG 19:20; R14 261 FB views, 2.3x MSL FB median). Result: qa_check --queue 0 errors (was 2), 22/22 PASS. Candidate lesson: when an IG slot is empty, the cheapest proven fill is a duel that beat the median on FB/TT but never ran on IG (54 such files with >=100 views on Dec 18); evidence: scoreboard 2026-12-18, metrics/2026-12-18.json.
