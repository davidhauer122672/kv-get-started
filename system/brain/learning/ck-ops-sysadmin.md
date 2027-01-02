# Learning log: ck-ops-sysadmin (Systems & Automation Engineer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-21, Monday grading B) Log runner success per day with the failing route named.

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-10 (improvement shift 00 ET): qa_check --queue on Dec 10: 27/27 PASS but 34 WARN lines, and all 34 are channel-blind first-comment warnings (TikTok/YouTube items warned for comments those connectors cannot post; IG items for first_comment_fb; FB items for first_comment). Every item already has the field its one channel uses. Result: 0 real warnings hidden in 34. Candidate lesson (touches qa_check, so a proposal if approved): warn only for the field the item's channel uses, so real warnings stand out (evidence: 34/34 noise on Dec 10).

## Retired versions
(none)

- SENT TO DAVID 2026-12-10 evening review as proposal P-010 (changes qa_check, a shared tool). (lesson: 'warn only for the field the item's channel uses...')
- 2026-12-11 (improvement shift 00 ET): caption_scan.py now skips the 4 Compendium 6.2 approved-fact lines (NAD+ ENERGY, NAD+ GLOW, magnesium, Solae stamp) like the other required lines; advisory script only, no gate changed. Result: false positives 1 -> 0 on the Dec 11 queue. Candidate lesson: any line the Compendium requires word for word belongs in the scan's skip list (evidence: MSL_X09/MSL_K02 hit; 1 item).
- REJECTED (2026-12-11 evening review): 'required word-for-word lines go in caption_scan's skip list' - 1 item; the fix is already in the script, no lesson needed.
- 2026-12-12 (improvement shift 00 ET): caption_scan.py drops URLs before comparing lines (advisory script, no gate changed). Result: two CTAs that shared only the disclosed link fell from 0.94 to about 0.84. Candidate lesson: none (1 item).
- 2026-12-14 (Monday grading, morning plan): grade A. runner success 154/154.
- 2026-12-21 (Monday grading, morning plan): grade B. runner success 143/146 = 97.9% (failures = Windsor YouTube sign-in); 0 run-log entries.
- 2026-12-22 (improvement shift 03:13 ET): caption_scan.py skips the page follow-promise lines (D-083 follow reason; D-112(10) GBL line fixed word for word), like the other rule-required lines; advisory script, no gate changed. Result: Dec 22 scan 298 -> 20 hits before rewording (275 of the 298 were follow promises), so the real collisions were visible and fixed (0 after). Candidate lesson: none.
- 2026-12-29 (improvement shift 03:13 ET): system/ops/buffer_preflight.py (read-only helper, not a gate): night cap now 1 to Dec 27 (D-117) and 3 after (D-109 C/D) instead of a flat "2+"; new TikTok Part 6.4 flag (#ad, affiliate, commission, link in bio, comment-WORD); channels outside the 9 are listed and not judged. Result on the Dec 29-30 read: false "2+" flags 28 -> 0, 6 real 6.4 flags found, 1 unknown channel listed instead of printed as "? ?". Candidate lesson: none.
- 2026-12-30 (improvement shift 03:13 ET): system/ops/buffer_preflight.py (read-only helper, not a gate): "cure" followed within 25 characters by light / lamp / gel is skipped in the banned-word scan (gel-nail sense); tested: "cure with the light" and "cure the gel" pass, "this cures headaches" and "gel cures wrinkles" still flag. Result: 3 false flags removed on the Dec 31 nail-pen posts. Candidate lesson: none.
- 2026-12-31 (improvement shift 03:13 ET): system/ops/buffer_preflight.py (read-only helper, not a gate): prints any Buffer error on a post; skips the D-123 Tyndale NLT credit line (amzn.to) in the feed-link check. Tested: credit line alone passes, an extra amzn.to + #ad still flags, an error object prints. Result: 2 false D-109 B flags removed on the MSL YT Psalm drafts. Candidate lesson: none.
- 2027-01-01 (improvement shift 03:13 ET): buffer_preflight.py (read-only helper, not a gate): the D-021 check now prints one flag per post (newest matching sent post + count) instead of one per match. Tested on today's read: the same 10 posts flagged as before, GBL FB lines cut from 8 repeated flags to 1. Result: GR13 readable without losing a flag. Candidate lesson: none.
- 2027-01-02 (improvement shift 03:13 ET): buffer_preflight.py (read-only helper, not a gate) now ends with the count per channel per ET night (scheduled + drafts, e.g. 'GBL TT 3+1d'). Tested on today's read: same 20 flags as before the change, night lines match the hand count. Result: GR15 cap line copied from the tool, not counted by hand. Candidate lesson: none.
