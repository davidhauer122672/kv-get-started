# Learning log: ck-ana-mgr (Performance Manager)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-10) Subtract our own first comment before scoring comment rate: almost every IG/FB post shows 1 comment that is ours (MSL_K01 4v 1c, GBL_K02 37v 1c, MSL_K02 0v 1c, MSL_X01, GBL_R03).
- (2026-12-12) Buffer includeMetrics returns the same IG reel metrics as Windsor for every IG post (incl. Windsor-posted reels), within 1-3%: use it as the IG fallback when Windsor fails; FB/TT/YT there are still at-send zeros (evidence: GBL_R15, GBL_R16, MSL_R09, MSL_V01, MSL_V02, GBL_V01, MSL_X13).

## Improvement Policies
- 2026-12-14 (Monday grading, C: snapshot daily met; 1 minor incident (Dec 13 LF01/LF01B mislabel)). IP: match every IG media id to queue.json/posts_log before labelling a snapshot row. Target: 0 mislabels. Window 2026-12-14 to 2026-12-28.

## Run log and candidate lessons
- 2026-12-09 (production 19:41, Dec 10 items): Dec 10 snapshot system/metrics/2026-12-10.json (55 rows, Buffer per-post metrics; Windsor IG cache cross-checked: GBL_A02 37.5k, MSL_A02 1,936 IG views). posts_log.csv got metrics_2026-12-10, channel/funnel/format_id columns, eng %, sends+saves/1k. Follows per reel not reported by either source. Candidate lesson: when Windsor says 'cache only', Buffer includeMetrics covers all 9 channels in one call; use it as the primary pull (evidence: 55 rows, IG values within 3% of Windsor).

- REJECTED (2026-12-09 evening review): 'Buffer includeMetrics as the primary pull' - tonight Buffer IG metrics were hours stale or null (GBL_R01 IG null, R02 last 20:03 UTC) while Windsor IG had 1,751/1,659 views. Use Windsor for IG/FB and Buffer for TT/YT, cross-checked.

- 2026-12-10 (production 19:41, Dec 11 items): snapshot system/metrics/2026-12-11.json (57 rows: 15 IG from Windsor cache, the rest Buffer includeMetrics). Buffer metrics for 17 of 27 Dec 10 posts were still empty at 00:45 UTC; Windsor IG refresh is cache-only on this plan. Candidate lesson: the 'comments' count on our small posts is our own first comment (1 on almost every IG/FB post); subtract it before scoring comment rate (evidence: MSL_K01 4v 1c, GBL_K02 26v 1c, MSL_K02 0v 1c).

## Retired versions
(none)

- PROMOTED (2026-12-10 evening review): see Active lessons.

- REJECTED 2026-12-10 evening review: contradicted by today's data; 22 of 23 Buffer posts kept their at-send snapshot (metricsUpdatedAt = sentAt). Windsor stays primary for IG and FB; Buffer only for TikTok/YouTube, read later in the day. (lesson: 'when Windsor says 'cache only', Buffer includeMetrics...')
- 2026-12-11 (improvement shift 12 ET): Windsor IG + FB organic read 17:15 UTC (no cache age): 7 carousel reads and 2 riser-remake reads logged in daily_plan.md (shift 12 ET, item 2); Windsor FB post_video_views returns 0 on every video post, so FB video reach is read from post_impressions. Candidate lesson: none new.
- 2026-12-11 (improvement shift 18 ET): Windsor IG read 23:20 UTC for Dec 10-11 posts. Result: GBL_A01_RP1 2,641 views at ~24.5 h; MSL_RM_A02c 1,342 and GBL_RM_A02c 1,664, both flat since 12 ET (+4 / +33). Candidate lesson: none.

- 2026-12-11 (production 19:41, Dec 12 items): pulled Windsor IG (fresh) + FB + TikTok organic and Buffer includeMetrics; snapshot system/metrics/2026-12-12.json (64 rows), posts_log column metrics_2026-12-12T00:45Z (56 rows). Candidate lesson: Windsor tiktok_organic gives per-video likes, avg watch and new followers but no per-video views (views sit on the Account table), so TikTok views still need Buffer; evidence: 16 TT rows Dec 9-12, video_views is Account-level.
- REJECTED (2026-12-11 evening review): 'Windsor tiktok_organic has no per-video views' is a tool fact, not a method lesson; recorded in the evening review notes instead. Keep using Buffer for TT views (still at-send snapshot tonight).

- 2026-12-12 (production 19:41, Dec 13 items): Windsor IG + FB (incl. CEC page) read from cache (force_refresh not in plan, cache_age empty); TT/YT Dec 12 = Buffer at-send zeros. Snapshot system/metrics/2026-12-13.json (74 rows), posts_log column metrics_2026-12-13T00:50Z. Candidate lesson: Buffer includeMetrics already returns IG views/likes/shares for Buffer-posted IG reels, so when Windsor IG fails Buffer covers IG too (evidence: GBL_R15 4,284 Buffer vs 4,407 Windsor, GBL_R16 1,301 vs 1,473).
- PROMOTED (2026-12-12 evening review): see Active lessons.

- 2026-12-13 (production 19:41, Dec 14 items): 97-row snapshot (metrics/2026-12-14.json) from Buffer includeMetrics, Windsor IG matched; TT/FB/YT Dec 13 rows still at-send zeros. Candidate lesson: none new (Buffer = Windsor on IG already active).
- INCIDENT (2026-12-13 evening review, minor, data): system/metrics/2026-12-14.json labelled IG media 18122602100167084 (posted 22:26 UTC Dec 13) as GBL_LF01B; it is GBL_LF01 (GBL_LF01B is unposted, queued Dec 14 20:22). Corrected in the snapshot by the evening review. Check the IG media id against queue.json/posts_log before labelling.
- 2026-12-14 (Monday grading, morning plan): grade C. snapshot daily met; 1 minor incident (Dec 13 LF01/LF01B mislabel).
- 2026-12-14 (production 19:41, Dec 15 items): Windsor instagram 48 posts Dec 1-14 (cache fresh) + Buffer includeMetrics 60 sent posts Dec 11-15 (TT 13 / YT 14 / FB 19). Data gap: Windsor IG reports no reel follows; FB reels 0 reactions on most rows. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): Windsor instagram 54 posts Dec 2-16 (cache) + tiktok_organic 50 videos + Buffer includeMetrics Dec 13-16; FB 0 reactions on all Dec 15 rows; YT lag. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): Windsor IG 61 / TT 58 / FB 91 rows (14 d, incl. today) pulled; YT 2-day lag; Buffer not read (all Dec 16 posts via Windsor). Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): Windsor instagram 67 rows + tiktok_organic 67 rows (14 d incl. today) pulled; facebook_organic and YouTube not read tonight (FB 0 reactions since Dec 13; YT lag); Buffer not read. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Windsor instagram 70 rows (14 d incl. today, cache); TikTok/FB/YT not re-read (evening-review read stands). Candidate lesson: none new.
- 2026-12-21 (Monday grading, morning plan): grade A. metrics snapshot daily (13 in 7 days); 0 mislabels.
- 2026-12-26 (improvement shift 03:13 ET, G-20261225-MSL-YT-2): Buffer metrics for the 2 Marketing MSL YT Shorts: plank 4UD1U7HzKV0 153 views / 3 likes / 0 comments at ~19 h; sit-to-stand 4YeO3LJ8zpU reach: no data (metrics read 4 min after posting); Windsor youtube 166690 Dec 24-26: 0 per-video rows. Written to system/growth/handoff/msl_yt.md. Candidate lesson: none.
- 2026-12-30 (improvement shift 03:13 ET): Windsor YouTube readable after the quota reset (4 nights unreadable at 21:13 ET) -> system/metrics/raw/yt_2026-12-30.json (data to Dec 27, 2-3 day lag). Result: stand-up-without-hands 1,265 views Dec 25-27 (+5 subs), toe raises 714 + 423 (Dec 27), Psalm 23 +6 subs, snack-swap Shorts 1-4 views a day. Candidate lesson: read YouTube in the 03:13 shift, after the quota reset, instead of the evening review (evidence: 4 straight 21:13 reads blocked by the used-up daily quota, the 03:13 read worked first try).
- 2026-12-31 (improvement shift 03:13 ET): Windsor YouTube read after the quota reset (data to Dec 28) -> system/metrics/raw/yt_2026-12-31.json. Result: toe raises 714 + 423 (Dec 27) -> 195 + 164 (Dec 28); stand-up 758 peak Dec 26 -> 68 Dec 28; standing march 24 day 1 (+1 sub); Psalm 23 +6 subs Dec 26-27; snack swaps 0-4/day. Candidate lesson: none new (2nd straight 03:13 read worked first try, supports the Dec 30 candidate).
- 2027-01-01 (improvement shift 03:13 ET): Windsor YouTube last_7dT read after the quota reset (data to Dec 29) -> system/metrics/raw/yt_2027-01-01.json (first file under D-144 (1)). Result: toe raises 876 -> 359 -> 91 (Dec 27-29); stand-up 22 on Dec 29; standing march 24 -> 39 (only Short growing on day 2); Psalm 23 +6 subs Dec 26-27; 0 subs Dec 29; snack swaps 0-4/day. Candidate lesson: none new (3rd straight 03:13 read worked first try).
- 2027-01-02 (improvement shift 03:13 ET): Windsor YouTube last_7dT read (data to Dec 30, one day newer) -> system/metrics/raw/yt_2027-01-02.json. Result: standing march 24 -> 39 -> 27 (Dec 28-30, steadiest Short); calf raises 13 on day 1; toe raises 1,133 -> 359 -> 91 -> 5; stand-up 173 -> 68 -> 22; 0 subs Dec 29 and Dec 30. Candidate lesson: none new (4th straight 03:13 read worked first try).
