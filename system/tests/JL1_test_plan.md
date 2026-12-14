# JL1: Joan vs Linda host test (D-087, David Dec 14 2026, 5:10 PM)

**Question:** which host captures an audience and sells better on Mind & Sleep Lab: Joan (58, silver bob, cardigan,
cozy kitchen) or Linda (60, silver pixie, knit, wellness shop / home gym)?

**Window:** Dec 15 to Dec 21, 2026 (7 days). **Report:** Monday Dec 22 morning, then David decides.

## Design: matched pairs, one variable
Each day production makes 2 pairs on Mind & Sleep Lab. In a pair, both posts use the **same script, hook, format,
length, funnel stage, keyword or link and slot hour**. Only the host changes. Each post still lives on one channel
(D-017) and uses one of that channel's normal 3 daily slots, so the 27-post grid does not change.
- **Pair A, selling (Instagram vs Facebook):** a middle post with one product habit. Instagram uses keyword ENERGY.
  Facebook uses the #ad link in the caption. Measures keyword comments, DMs and link clicks per 1,000 views.
- **Pair B, audience (TikTok vs YouTube Shorts):** a top post, no product. Measures follows, watch share, shares and
  saves per 1,000 views.
- Hosts switch channels from day to day (`JL1_schedule.json`), so each host gets 3-4 days on each channel. That way
  the platform does not decide the result.
- Linda's daily creatine post (D-085) is **excluded**, because it sells a different product. The schedule puts
  Linda's test post on the other channel that day, so she never has 2 posts on one channel (D-084).
- Both hosts are labeled AI on every post. Neither says she uses the product. Both use the approved NAD+ facts only.

## Measures (per 1,000 views, read by the evening review each night and at 72 hours)
| measure | what it says |
|---|---|
| follows per 1k | audience capture (the main number) |
| comments, shares, saves per 1k | how strongly people connect |
| keyword comments + DMs + link clicks per 1k (pair A) | ability to sell |
| watch share (avg watch / length) | how well she holds attention |
| sales | ViralHunter total only (links are ViralHunter/Amazon Attribution, not Associates); per-host selling is read from keyword comments, DMs and Facebook post link clicks. A second ViralHunter link per host is requested only once the pages show steady clicks (David, Dec 14 5:39 PM) |

## Decision rule (set before any data, so the result can't be argued afterwards)
A host wins a measure only if she wins **at least 9 of the 14 pairs** and the average paired difference has a 90%
bootstrap range above zero (`system/tests/ab_score.py`). Pairs where either post has fewer than 100 views don't count.
Otherwise the verdict is "no clear winner". With our current reach (hundreds of views per post, few follows), an
honest "no clear winner" on follows is possible. In that case the report names the measures that did separate.

## Outcome actions (for David to approve Dec 22)
- **One host wins capture and selling:** she becomes the main Mind & Sleep Lab host, and the other moves to support.
- **Split result:** each host gets the job she won (e.g. Linda for audience posts, Joan for selling posts).
- **No clear winner:** keep both and run JL2 with the next big format.
