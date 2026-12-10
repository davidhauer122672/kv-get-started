# Learning log: ck-ana-mgr (Performance Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
(none yet)

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): Dec 10 snapshot system/metrics/2026-12-10.json (55 rows, Buffer per-post metrics; Windsor IG cache cross-checked: GBL_A02 37.5k, MSL_A02 1,936 IG views). posts_log.csv got metrics_2026-12-10, channel/funnel/format_id columns, eng %, sends+saves/1k. Follows per reel not reported by either source. Candidate lesson: when Windsor says 'cache only', Buffer includeMetrics covers all 9 channels in one call; use it as the primary pull (evidence: 55 rows, IG values within 3% of Windsor).

- REJECTED (2026-12-09 evening review): 'Buffer includeMetrics as the primary pull' - tonight Buffer IG metrics were hours stale or null (GBL_R01 IG null, R02 last 20:03 UTC) while Windsor IG had 1,751/1,659 views. Use Windsor for IG/FB and Buffer for TT/YT, cross-checked.

## Retired versions
(none)
