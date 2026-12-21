# Learning log: ck-pro-prompt-eng (Prompt Engineer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-09) grok_video_v15_lite costs 1 credit per second at 480p and 720p alike: render at 720p (estimate_video_cost Dec 9; 14 clips at 8 credits, 1 at 6).
- (2026-12-10) grok_video_v15_lite bills 1 credit per second (5-15 s), so a 23 s one-shot post = one 15 s + one 8 s clip from the same start frame for 23 credits with one join (MSL_X09, GBL_X06, CEC_X04; 36/36 first-try usable).
- (2026-12-12) Leave sound words (e.g. 'soft room tone') out of Veo 3.1 Lite prompts in Flow: 5 'audio generation failed' outputs in 3 runs (Dec 10, 11, 12), all on prompts with a sound line; the retakes without it rendered (MSL_F04 S1 retake, CEC/MSL walk retakes).
- (2026-12-21, Monday grading B) Check the packet keyword against both qa_check and prompt_audit keyword lists before submitting.

## Improvement Policies
- 2026-12-14 (Monday grading, C: first-try usable >= 70% met, but 1 minor incident (MSL_X19 packet bounced at the D-072 audit)). IP: self-run prompt_audit.py on every packet before handoff, checking the CTA clip carries the live keyword on screen. Target: 0 audit bounces. Window 2026-12-14 to 2026-12-28.

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): 15 stills (gpt_image_2_6, 0.75 each) + 14 clips (grok_video_v15_lite 720p, 8 s = 8 credits, one 6 s = 6): all usable first time, 0 rerolls. Candidate lesson: grok lite clips cost 1 credit per second at 480p and 720p alike, so use 720p (evidence: estimate_video_cost Dec 9).

- PROMOTED (2026-12-09 evening review): see Active lessons.

- 2026-12-10 (production 19:41, Dec 11 items): 18 gpt_image_2_6 stills + 18 grok_video_v15_lite clips; first-try usable 36/36 (100%). Candidate lesson: grok_video_v15_lite costs 1 credit per second at any length 5-15 s, so one 15 s + one 8 s clip from the same start frame gives a 23 s one-shot post for 23 credits with fewer joins (evidence: estimate_video_cost 10 s = 10, 15 s = 15; MSL_X09, GBL_X06, CEC_X04).

## Retired versions
(none)

- PROMOTED (2026-12-10 evening review): see Active lessons.
- 2026-12-11 (improvement shift 06 ET): built system/brain/prompt_library.md from the full Dec 10-11 still prompts (Higgsfield history, read-only): cast descriptors, 8 one-shots, 6 split/problem-solution halves, A01 cartoon template. Result: 0 -> 20 reusable first-try-usable prompts on file. No candidate lesson.

- 2026-12-11 (production 19:41, Dec 12 items): 8 gpt_image_2_6 stills + 11 grok clips, first-try usable 19/19 (two split-screen T10 stills held their divider for 15 + 8 s). Candidate lesson: a split-screen still animates cleanly for both a 15 s and an 8 s grok clip from the same frame (MSL_X11, GBL_X08), so T10 costs 23.75 credits per 23 s; evidence: 2 items Dec 12, 4 clips usable.
- REJECTED (2026-12-11 evening review): 'split-screen still animates cleanly for 15 + 8 s grok clips' - 2 items, below the 3-item bar. Flow 'audio generation failed' on walking prompts (3 failures Dec 10-11, all refunded): log it as a candidate with evidence next run.
- 2026-12-12 (improvement shift 06 ET): 5 draft start-frame prompts for Dec 13 packets (shared pattern + locked descriptors; first Dee/Kayla descriptor drafted). Result: drafts in daily_plan, untested, 0 credits; lane estimate ~119 credits if all lane D. Candidate lesson: none.

- 2026-12-12 (production 19:41, Dec 13 items): 11 stills + 17 clips first-try usable 28/28 (gpt_image_2_6 + grok_video_v15_lite). Candidate lesson: the shared pattern also held for new casts (Dee & Kayla, Evelyn & Walt) on first try (evidence: GBL_X09, CEC_X07 frames).
- PROMOTED (2026-12-12 evening review): see Active lessons.
- REJECTED (2026-12-12 evening review): 'shared pattern held for new casts on first try' - 2 new-cast items (GBL_X09, CEC_X07), below the 3-item bar. Also not promoted: 'check every Veo shot to the last frame' (1 item, MSL_F04 S1).

- 2026-12-13 (production 19:41, Dec 14 items): Packets GBL_X12, MSL_X19 (8 stills + 8 clips); MSL_X19 first audit FIX (CTA clip lacked 'Comment WINDDOWN' on_screen), fixed and PASS. Candidate lesson: on bottom packets, fill the CTA clip's on_screen with the keyword line before the first audit (1 FIX tonight).
- REJECTED (2026-12-13 evening review): 'fill the CTA clip on_screen with the keyword line before the first audit' - 1 item (MSL_X19), below the bar.
- INCIDENT (2026-12-13 evening review, minor, first-pass quality): MSL_X19 packet bounced once at ck-qac-prompt-audit (CTA clip lacked 'Comment WINDDOWN' on_screen); fixed and PASS before any submit. Counted in Monday's first-pass rate.
- 2026-12-14 (Monday grading, morning plan): grade C. first-try usable >= 70% met, but 1 minor incident (MSL_X19 packet bounced at the D-072 audit).
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): 3 packets (NT_E03, MSL_L01, GBL_X16) + 1 redo prompt naming the cause. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): Packets NT_E04, MSL_L02. MSL_L02 BLOCKed: STRONG is not in prompt_audit LIVE_KEYWORDS (qa_check has it) -> keyword kept off the packet. Candidate lesson: prompt_audit.py and qa_check.py keyword lists differ (STRONG); propose syncing them.

- 2026-12-16 (evening review 21:13 ET, Brain): keyword-list mismatch is a tool fix, not a lesson: filed as P-029 for David.

- 2026-12-17 (production 19:41, Dec 18 items): Packets MSL_JA18_linda, MSL_JA18_joan, NT_E05 written (stills + 2-clip doorway transition). Candidate lesson: none.
- 2026-12-18 (improvement shift 08 ET): Added measured Brow Habit Choices beat sheet (22.94 s, 4x5 s + end card) and used-pairs pointer to prompt_library A01. Result: 1 reusable asset. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Packets NT_E06, GBL_R65 (style ref c31020bd for the brow characters). Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade B. first-try usable >= 70%; MSL_L02 packet bounce (keyword list mismatch, tool fix P-029).
