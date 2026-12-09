# Learning log: ck-qac-disclosure (Disclosure & Platform Policy Reviewer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
(none yet)

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (improvement shift 06 ET): routing/disclosure audit of today's keyword posts. MSL_T02 offered WINDDOWN (DM sends the disclosed NAD+ affiliate link) with affiliate=false and TikTok/YouTube pending; set affiliate=true, TikTok skip:branded, YouTube skip:policy (system/README.md branded-content rule, Compendium 6.4), and the Facebook copy no longer offers WINDDOWN (automation is Instagram-only). CEC_T01 (UNWIND -> magnesium link) set affiliate=true (Facebook only, no routing change). Result: 2 items corrected before their 12:20/19:20 slots, qa_check 7/7 PASS, 0 BLOCK. Candidate lesson: when a caption offers a live keyword whose DM carries an affiliate line, affiliate must be true, but qa_check only checks affiliate items, so the flag can be missed (evidence: MSL_T02, CEC_T01 both false while GBL_T01 BROWS was true); a qa_check rule deriving affiliate from KEYWORDS_LIVE would be a gate change for David.

## Retired versions
(none)
