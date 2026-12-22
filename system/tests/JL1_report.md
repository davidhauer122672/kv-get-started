# JL1 report: Joan vs Linda on Mind & Sleep Lab

Test D-087, Dec 15-21, 2026. New pairs stopped Dec 18 (D-109), so this scores the pairs that ran.
Figures read Dec 22, 08:45 ET (Windsor + Buffer), file `system/metrics/2026-12-22.json`, scored with
`python3 system/tests/ab_score.py --write`.

## The answer

- **Audience capture (follows per 1,000 views): no clear winner.**
- **Selling (keyword comments, DMs, link clicks per 1,000 views): no clear winner.**

This follows the rule we set before the test. A host had to win at least 9 of 14 pairs, with a 90% range
above zero. Pairs where a post had under 100 views don't count. Only 7 pairs ran, and **not one pair had both
posts over 100 views**. So no pair counted. There was nothing to score.

Also, no JL1 post got a single follow, real comment, share, save, keyword comment, DM or link click.
Even with more views, both hosts were tied at zero.

## Pairs that ran

| pair | Linda post | views | Joan post | views | counts? |
|---|---|---|---|---|---|
| Dec 15 A (selling) | Instagram JA15I | 112 | Facebook JA15F | 6 | no (Joan under 100) |
| Dec 15 B (audience) | TikTok JB15T | 173 | YouTube JB15Y | 61 | no (Joan under 100) |
| Dec 16 A | Facebook JA16F | 6 | Instagram JA16I | 77 | no (both under 100) |
| Dec 16 B | YouTube JB16Y | 31 | TikTok JB16T | 42 | no (both under 100) |
| Dec 17 A | Facebook JA17F | 18 | Instagram JA17I | 57 | no (both under 100) |
| Dec 17 B | TikTok JB17T | 65 | YouTube JB17Y | not posted (held) | no |
| Dec 19 A | Facebook JA19F | 0 | Instagram JA19I | 115 | no (Linda under 100) |

All posts were at least 68 hours old when read (oldest 165 h). None was under 24 hours.

## Measure tables

**Audience capture: follows per 1,000 views**

| pairs counted | Linda wins | Joan wins | average difference | 90% range | verdict |
|---|---|---|---|---|---|
| 0 of 14 | 0 | 0 | none | none | no clear winner |

**Selling: keyword comments + DMs + link clicks per 1,000 views**

| pairs counted | Linda wins | Joan wins | average difference | 90% range | verdict |
|---|---|---|---|---|---|
| 0 of 14 | 0 | 0 | none | none | no clear winner |

Raw selling numbers: 0 ENERGY comments on 4 Instagram posts, 0 MSL DMs (dm_log, Dec 15-22), 0 Facebook link clicks.

## Supporting signals (not counted; same channel only, so the platform doesn't decide)

| per 1,000 views | Linda | Joan |
|---|---|---|
| comments, shares, saves | 0 | 0 |
| watch share, Instagram | 38% (1 post) | 23-31% (3 posts) |
| watch share, TikTok | 31% (2 posts) | 17% (1 post) |
| average views, TikTok | 119 (2 posts) | 42 (1 post) |
| average views, Instagram | 112 (1 post) | 83 (3 posts) |

Linda held viewers a bit longer on the same channel. That is a hint only. The scripts and days differed, and
it is 1-3 posts per side.

**Best and worst posts**
- Linda best: **JB15T TikTok, 173 views, 31% watch.** The "brain won't switch off at bedtime" pain hook got
  TikTok to test it wider.
- Linda worst: **JA19F Facebook, 0 people reached.** Facebook did not show it at all.
- Joan best: **JA19I Instagram, 115 views, 31% watch.** New "Over 55 and told to slow down?" hook with an
  emotional pull and no #ad.
- Joan worst: **JA15F Facebook, 6 people reached.** #ad link post; Facebook barely showed it.

The biggest pattern is the channel, not the host. The 4 Facebook test posts reached 0-18 people each. Most other MSL
Facebook posts on the same days reached 120 to 5,000.

## What the data can't say

- It can't say which host is better. 0 of 14 pairs counted, and every result was zero.
- Only 7 of 14 pairs ran (D-109 stopped new pairs), and one of those 7 lost its YouTube half.
- Instagram and YouTube don't report follows per post, so capture there could not be measured at all.
- Posts were read at different ages (68-165 hours), not the same age as planned.
- Windsor served cached data (our plan can't force a refresh). TikTok views came from Buffer.
- Sales per host can't be split. The links are shared, and there were 0 clicks anyway.
- Watch share for Facebook and YouTube shows 0 in the CSV only because those platforms don't give it per post.

## Verdict and action (D-110)

**Decision (Digital CEO, Dec 22, 2026): No clear winner. Keep both hosts. Close JL1. Fold "JL2" into the D-109
model instead of running new pairs.**

Cast use per page:
- **Mind & Sleep Lab:** Joan and Linda both stay as main hosts. They take turns by day across the 3 daily videos.
  Odd dates: Linda hosts the new winner-format video and Joan the test video. Even dates: they swap. A double-down
  remake keeps the host of the original riser. Each video goes out on all 4 channels (D-109), so every host gets
  every platform.
- **JL2 (no extra posts):** every MSL video gets tagged with its host. The Monday ROI review (CEO T-13) reads follows
  and keyword DMs per 1,000 views by host. It uses only videos with at least 100 views, under the same 9-of-14 and
  90% rule. When one host wins, she becomes the main MSL host and the other moves to support.
- **Other pages:** no change. JL1 tested MSL only.

The Decision Desk records this in `system/ceo/decision_log.md` tonight (22:13 ET), and production follows it
from the next grid.
