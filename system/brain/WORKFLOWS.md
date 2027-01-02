# Coastalkey bot workflows: who works with whom (v1, 2026-12-08)
Each run below is executed by the named bots in order, each following its SOP (`.claude/agents/<bot>.md`) and
BOT_FRAMEWORK.md. Arrows are handoffs; every handoff carries the 5-line report.

## New source (any time David uploads)
ck-int-src-mgr (log, dedupe, dates) → ck-int-doc-analyst + ck-int-video-analyst (extract) → ck-int-fact-checker
(claims) → ck-int-comp-mgr (ViralHunter cross-reference, D-026) → ck-int-lead (verdicts + 10 questions) → ck-brain
(asks David; PROVEN items into library/skills; Compendium sync) → ck-str-lead (use cases).

## Morning plan 07:43
ck-ops-lead (health: connectors, compendium_check) → ck-int-comp-mgr (formats_check) → ck-str-plan-mgr + ck-str-calendar
(27-slot grid, keyword rotation, long-form slot) → ck-str-funnel (only live keywords) → ck-qac-lead (qa_check on today's
queue) → ck-brain (approve/hold, digest to David). Mondays: ck-ana-lead supplies KPI data → ck-brain grades all bots
(bot_eval.py) and applies Improvement Policies or replacements.

## Posting slots, hourly at :22
**Since Dec 28 2026, 6:16 AM ET (P-045, D-136 (1)): replies only.** The task is now "Coastalkey comment replies", every 3 hours at :22 ET
(8 runs a day, not 24). It publishes nothing; replies are logged in system/metrics/replies_log.csv. A day without a commit is normal when there was
no comment to answer. Undo: old text and hourly schedule are kept by "Supervisor of all content". The steps below apply only if posting is switched back on.
ck-dis-pub-mgr → ck-dis-ig-fb / ck-dis-tt-yt (one channel per item; items with `"trial": true` go out through Windsor
instagram_create_video_post with trial_params {graduation_strategy: SS_PERFORMANCE} and is_ai_generated true, D-098) → ck-qac-disclosure (labels) → ck-dis-replier +
ck-dis-dm-ops (replies, DM health) → ck-dis-community-mgr → ck-dis-lead (report; incidents to ck-ops-lead).

## Production 19:41
**D-108 first steps (every night):** (1) refresh the scoreboard with Windsor IG/FB/TikTok (last 14 days) via
`python3 system/viral_scoreboard.py --ig .. --fb .. --tt .. --write`; (2) queue Flow manifest items for tomorrow;
(3) one-change double downs for the top entries in `system/viral/own_risers.json` not doubled in the last 72 h;
(4) fill the rest from PROVEN families, at most 1 LOSING-family test per channel; (5) `qa_check --queue` must show no
"D-108" errors before the run ends.

D-100 (from Dec 18): the grid is filled from today's reference packs (system/viral/refs/<date>.json, written by the
daily ViralHunter run at 17:47). ck-str-plan-mgr assigns ONE reference per video; ck-cre-script-mgr builds the packet
with skill ck-viral-recreate (same length, beats, shot order, text style, script and sales move; only the avatar's
race/look and the background change); ck-qac-original checks the copy is close AND that no footage, voice, audio or
face was reused. qa_check blocks items without reference{url,views,comments,likes,length_s,hook_text,beats,script,
sales_tactic}, matching beats/length, copy_changes, pain, solution and psych_trigger. Render (D-104): recreates use the course method, skill ck-genjutsu-craft (Drive motion folder -> media_import_url ->
hf_mult_motion_control with the cast base image); first one shipped Dec 18 (MSL_G01I, Ray, 56 credits).
Health (D-103): MSL/GBL health items also draw from system/viral/refs/health_dfy_src018.json; captions follow the
habit-list model (skill ck-supplement-dfy-library), funnel job tagged with ck-health-funnel-loop, NAD+/creatine lines per
ck-nad-dfy-library / ck-creatine-dfy-library (D-085 unchanged).
GBL (D-102): 1 Facebook slot a day is the Brow Selfie Try-On (skill ck-brow-selfie-tryon, pack
system/viral/refs/brow_selfie_tryon.json); the other GBL brow videos stay on the proven store-approach formats (80/20).
If fewer references qualify than
slots, recreate the best reference again with a different cast member and background rather than fall back to old
formats.
ck-ana-mgr (metrics) → ck-ana-analyst (scores) → ck-ana-remake (G5 briefs) → ck-str-plan-mgr (tomorrow's grid) →
ck-cre-script-mgr with ck-cre-hook-writer + ck-cre-scriptwriter → ck-cre-copy-mgr with ck-cre-caption-writer →
ck-cre-lead (sign-off) → ck-pro-lead → ck-pro-prompt-eng + ck-cre-cast-keeper → **ck-qac-prompt-audit (PASS stamp; D-072 gate: no prompt reaches Flow or Higgsfield without it)** → ck-pro-video-mgr + ck-pro-motion →
ck-pro-post-mgr with ck-pro-editor + ck-pro-graphics → ck-qac-mgr with ck-qac-health, ck-qac-disclosure,
ck-qac-original → ck-qac-lead → ck-pro-asset-lib (host, queue) → `python3 system/fb_links.py --from <tomorrow> --write` (PAUSED by D-109 from Dec 19, CEO T-07)
(D-097 Facebook product links) + `qa_check.py --queue` again → ck-brain (report to David).
From Dec 16 (D-098) production also builds, for the next day: 3 Instagram Trial Reels per IG page (MSL, GBL) as hook
variants of rendered comparisons (realistic people, real objects or an allowed 3-D look, D-137; `hook_reoverlay.py`, `"trial": true`, posted with trial_params SS_PERFORMANCE at IG slots +30 min,
see system/growth/approved.md D-098-TRIAL-1) and, Dec 17-23, 1 duel per IG page opening on a 3-second AI reaction bridge
(D-096-BRIDGE-1, `"test": "BRIDGE"`).

## Evening review 21:13
**YouTube (P-058, D-144 (1), Desk Dec 31 2026):** use the latest system/metrics/raw/yt_<date>.json from the 03:13 ET improvement-shift read; read Windsor YouTube only if that file is missing (the quota is used up by 21:13 ET).
**TikTok (P-059, D-146 (1), Desk Jan 1 2027):** take TikTok per-video views, average watch and likes from Buffer includeMetrics; use Windsor tiktok_organic only for followers and full-watched rate (Windsor per-video video_views read 0 on every row Dec 18 - Jan 1). Owner ck-ana-lead.
**D-108:** save the Windsor IG/FB/TikTok 14-day pulls to system/metrics/raw/<date>_{ig,fb,tt}.json and run
`python3 system/viral_scoreboard.py ... --write`; name new risers (own_risers.json) and LOSING families in the push.
ck-ana-lead + ck-ana-analyst (score today) → ck-ana-experiments (test verdicts) → ck-ana-remake (risers) → ck-brain
(promote or reject every bot's candidate lessons, ledger, governance proposals, Compendium sync).

## Weekly
ViralHunter refresh is DAILY from Dec 17 (D-100, 17:47): ck-int-comp-mgr + ck-int-trend-scout + ck-int-video-analyst write the reference packs. Monday:
ck-rev-lead + ck-rev-affiliate-mgr (scorecard, RPM, link checks), ck-str-portfolio (page stages), bot grading.

## Improvement shift (once a day 3:13 AM ET, D-030, D-035)
ck-brain picks the 5 highest-value backlog items (D-062) across all bots (BOT_FRAMEWORK.md section 4 order) and runs those
bots: fixes first, then polishing tomorrow's queue, research for proof, reusable assets, SOP refinement. No posting,
no governance changes, no credits beyond the day's pace, proven methods only.

## Daily Spy (D-065, 6:41 AM ET, before the morning plan)
ck-int-trend-scout + ck-int-comp-mgr run skill ck-spy: Meta Ad Library + organic outliers per bucket -> system/spy/<date>.md and spy_library.json -> briefs into formats_library.json (source "spy"), Story briefs into system/story/PROGRAM.md, offer intel to ck-rev-lead, brand-pitch drafts to ck-rev-partnerships (D-066: Brain approves; deals stay with David).

## Growth Council (D-067, 4:17 PM ET daily)
Implement David-approved items (system/growth/approved.md) -> 9 channel agents (cg-*) 15-min sprints -> ck-brain review (BRAIN-OK/CHANGE/REJECT) -> DIGEST to David for approval. See system/growth/GROWTH_COUNCIL.md.
