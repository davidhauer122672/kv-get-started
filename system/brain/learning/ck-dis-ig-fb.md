# Learning log: ck-dis-ig-fb (Instagram & Facebook Publisher)
SOP version: v2 (2026-12-21). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-09) Buffer refuses first comments on Facebook reels (4 of 4 on Dec 9). Never rely on the FB first comment for a disclosure or link; it lives in the caption (D-022, now D-099: no FB first comments).
- (2026-12-21, v2 from D-112/P-032) After any timeout or error, read the page's posts from the last 10 minutes before a retry; never retry when a matching post exists.

## Improvement Policies
(none: v2 starts clean; IPs of v1 closed by the replacement)

## Run log and candidate lessons
- 2026-12-21 (Monday grading, morning plan 07:44 ET): grade F. SOP v1 retired, v2 written in sops.py and agents rebuilt (build_org.py). Learning log reset to approved lessons only.

## Retired versions
- **v1 (2026-12-08 to 2026-12-21)**, retired 2026-12-21 by the Brain (Monday grading, BOT_FRAMEWORK 5). Reason: F: serious compliance incident (over-cap post): a Windsor timeout retry on 2026-12-17 published a duplicate MSL Facebook reel (post 102648042679059_1160377263573875, same video and caption as MSL_JA17F), so MSL FB carried 4 posts (Part 2 cap of 3, Part 2.3 never the same file twice; P-032). Second graded week in a row below B (C on 2026-12-14: first comment on 100% missed).
  v1 SOP: steps: 'Reels, carousels, first comments, covers on IG and FB'; checks: 'first comment on 100%'; idle: verify yesterday's posts are live. No read-before-retry, no per-channel count before posting.
  v2 source: best peer = approved Distribution rules: D-112/P-032 read-before-retry (Decision Desk 2026-12-20), D-099 no FB first comments, D-109/P-030 one file once per channel; plus the bot's own approved lesson below.
  Role, mission, reporting line and every Compendium rule unchanged. The full v1 run log is in git history (system/brain/learning/ck-dis-ig-fb.md at commit 335f546).
