# Learning log: ck-dis-tt-yt (TikTok & YouTube Publisher)
SOP version: v2 (2026-12-21). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-21, v2 from P-033) Send isAiGenerated true on every YouTube Short and confirm it with get_post after posting; a caption label alone is not the platform label (10 Shorts Dec 17-20).
- (2026-12-21, v2 from D-112/P-032) Read the channel's last 10 minutes of posts before any retry; never retry when a matching post exists.

## Improvement Policies
(none: v2 starts clean; IPs of v1 closed by the replacement)

## Run log and candidate lessons
- 2026-12-21 (Monday grading, morning plan 07:44 ET): grade F. SOP v1 retired, v2 written in sops.py and agents rebuilt (build_org.py). Learning log reset to approved lessons only.

## Retired versions
- **v1 (2026-12-08 to 2026-12-21)**, retired 2026-12-21 by the Brain (Monday grading, BOT_FRAMEWORK 5). Reason: F: serious compliance incident (missing platform AI label, Part 6.3): 10 MSL YouTube Shorts posted Dec 17-20 went out with Buffer isAiGenerated false (MSL_F07, MSL_JB16Y, MSL_R45, MSL_V02Y, MSL_F09, MSL_V03Y, MSL_X22_YO19, MSL_R18_YO19, MSL_W20_YO20, MSL_F13_YO20; P-033). Captions and on-screen labels said AI-generated, but the platform flag was missing; posts_log said 'AI label on'.
  v1 SOP: steps: 'TikTok and YouTube Shorts with branded-content and policy rules'; checks: '0 policy errors'; idle: retry YouTube backlog. No platform AI-flag send or get_post confirmation step.
  v2 source: best peer = approved rules: P-033 (Decision Desk 2026-12-20: isAiGenerated true on every Short + get_post check), D-112/P-032 read-before-retry, Part 6.4 TikTok rules; ck-qac-disclosure 2026-12-19 end-card audit method.
  Role, mission, reporting line and every Compendium rule unchanged. The full v1 run log is in git history (system/brain/learning/ck-dis-tt-yt.md at commit 335f546).
