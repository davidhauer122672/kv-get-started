# Learning log: ck-ops-sysadmin (Systems & Automation Engineer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
(none yet)

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-10 (improvement shift 00 ET): qa_check --queue on Dec 10: 27/27 PASS but 34 WARN lines, and all 34 are channel-blind first-comment warnings (TikTok/YouTube items warned for comments those connectors cannot post; IG items for first_comment_fb; FB items for first_comment). Every item already has the field its one channel uses. Result: 0 real warnings hidden in 34. Candidate lesson (touches qa_check, so a proposal if approved): warn only for the field the item's channel uses, so real warnings stand out (evidence: 34/34 noise on Dec 10).

## Retired versions
(none)

- SENT TO DAVID 2026-12-10 evening review as proposal P-010 (changes qa_check, a shared tool). (lesson: 'warn only for the field the item's channel uses...')
