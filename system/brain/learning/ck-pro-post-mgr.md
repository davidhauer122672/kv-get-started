# Learning log: ck-pro-post-mgr (Post-Production Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
(none yet)

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): New renderer system/beats_render.py (segments, blur bands, centered hook, beats, team line, Read caption, AI label). 22 videos rendered, upload copies 3.54-3.65 MB, all 1080x1920.

- 2026-12-10 (production 19:41, Dec 11 items): covers at 1000 ms on every video; persistent centered 'AI-generated' tag added after QA found new-clip segments had the label only during the 3 s hook.

## Retired versions
(none)

- INCIDENT 2026-12-10 (QA bounce, minor, caught before queueing): 16 of 17 Dec 11 videos carried the on-screen AI label only under the 3 s hook; ck-qac-mgr's 8 s frame check caught it and a persistent tag was added. Nothing shipped without the label. First-pass quality miss, counted at Monday grading.
