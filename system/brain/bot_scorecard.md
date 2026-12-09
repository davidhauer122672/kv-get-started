# Bot scorecard draft, week ending 2026-12-08 (bot_eval.py; the Brain assigns grades A/B/C/F)

Window: 2026-12-01 to 2026-12-08. Publish: 27/27 published ok. QA: 15 pass, 1 block. Compendium: in sync.

| bot | data signal | learning entries | KPI (SOP) | grade |
|---|---|---|---|---|
| `ck-brain` | compendium in sync | 0 | every decision cites evidence, David only gets decisions that are his | Brain to grade |
| `ck-int-lead` | see sources/ and library counts | 0 | no verdict without evidence, exactly 10 questions | Brain to grade |
| `ck-int-src-mgr` | see sources/ and library counts | 0 | 0 duplicates re-uploaded, every link inventoried | Brain to grade |
| `ck-int-comp-mgr` | see sources/ and library counts | 0 | every entry has url, views, age, captured, no competitor words copied | Brain to grade |
| `ck-int-doc-analyst` | see sources/ and library counts | 0 | zero missed sections, structure only, no reusable text | Brain to grade |
| `ck-int-video-analyst` | see sources/ and library counts | 0 | breakdown within 24 h, no footage stored or reused | Brain to grade |
| `ck-int-trend-scout` | see sources/ and library counts | 0 | every candidate dated, dedupe with known_index.py | Brain to grade |
| `ck-int-fact-checker` | see sources/ and library counts | 0 | 0 unsupported claims shipped | Brain to grade |
| `ck-str-lead` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | mix and cap adherence 100% | Brain to grade |
| `ck-str-plan-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | plan ready by 08:00 ET, only usable, non-cold formats | Brain to grade |
| `ck-str-funnel` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | no keyword offered before it is live | Brain to grade |
| `ck-str-calendar` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | 0 cap or spacing violations | Brain to grade |
| `ck-str-portfolio` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | proposals carry evidence | Brain to grade |
| `ck-cre-lead` | QA 15 pass / 1 block | 0 | avg watch >= 50% on new posts | Brain to grade |
| `ck-cre-script-mgr` | QA 15 pass / 1 block | 0 | packets 1 day ahead, hook centered (D-023) | Brain to grade |
| `ck-cre-copy-mgr` | QA 15 pass / 1 block | 0 | 0 reused captions | Brain to grade |
| `ck-cre-hook-writer` | QA 15 pass / 1 block | 0 | skip rate < 25%, never a competitor's words | Brain to grade |
| `ck-cre-scriptwriter` | QA 15 pass / 1 block | 0 | on-time packets, approved facts only | Brain to grade |
| `ck-cre-caption-writer` | QA 15 pass / 1 block | 0 | 0 compliance bounces | Brain to grade |
| `ck-cre-cast-keeper` | QA 15 pass / 1 block | 0 | consistency >= 90% | Brain to grade |
| `ck-pro-lead` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | on-time delivery, budget on pace | Brain to grade |
| `ck-pro-video-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | <= 1.3 renders per usable clip | Brain to grade |
| `ck-pro-post-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | 100% spec pass | Brain to grade |
| `ck-pro-prompt-eng` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | first-try usable >= 70% | Brain to grade |
| `ck-pro-motion` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | 0 competitor clips used | Brain to grade |
| `ck-pro-editor` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | spec pass first time | Brain to grade |
| `ck-pro-graphics` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | on-brand 100% | Brain to grade |
| `ck-pro-asset-lib` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:2/27 | 0 | 0 broken links | Brain to grade |
| `ck-qac-lead` | QA 15 pass / 1 block | 0 | 0 platform strikes | Brain to grade |
| `ck-qac-mgr` | QA 15 pass / 1 block | 0 | 100% items checked | Brain to grade |
| `ck-qac-health` | QA 15 pass / 1 block | 0 | 0 claim violations | Brain to grade |
| `ck-qac-disclosure` | QA 15 pass / 1 block | 0 | 100% labeled | Brain to grade |
| `ck-qac-original` | QA 15 pass / 1 block | 0 | 0 IP claims | Brain to grade |
| `ck-dis-lead` | publish 27/27 published ok | 0 | 0 missed slots | Brain to grade |
| `ck-dis-pub-mgr` | publish 27/27 published ok | 0 | >= 98% publish success | Brain to grade |
| `ck-dis-community-mgr` | publish 27/27 published ok | 0 | reply to 100% within 24 h | Brain to grade |
| `ck-dis-ig-fb` | publish 27/27 published ok | 0 | first comment on 100% | Brain to grade |
| `ck-dis-tt-yt` | publish 27/27 published ok | 0 | 0 policy errors | Brain to grade |
| `ck-dis-replier` | publish 27/27 published ok | 0 | reply quality checks pass | Brain to grade |
| `ck-dis-dm-ops` | publish 27/27 published ok | 0 | all live keywords working | Brain to grade |
| `ck-ana-lead` | 2 metrics snapshots in 7 d | 0 | decisions backed by data | Brain to grade |
| `ck-ana-mgr` | 2 metrics snapshots in 7 d | 0 | snapshot daily | Brain to grade |
| `ck-ana-analyst` | 2 metrics snapshots in 7 d | 0 | every post scored at 24 h and 72 h | Brain to grade |
| `ck-ana-experiments` | 2 metrics snapshots in 7 d | 0 | 1 decisive test/week | Brain to grade |
| `ck-ana-remake` | 2 metrics snapshots in 7 d | 0 | remakes queued within 24 h | Brain to grade |
| `ck-rev-lead` | see revenue_log.csv | 0 | RPM >= $0.50 by day 30 | Brain to grade |
| `ck-rev-affiliate-mgr` | see revenue_log.csv | 0 | 0 broken affiliate links | Brain to grade |
| `ck-rev-leadmagnet` | see revenue_log.csv | 0 | signups 30% of DMs once live | Brain to grade |
| `ck-rev-partnerships` | see revenue_log.csv | 0 | pitch-ready at 10k followers | Brain to grade |
| `ck-ops-lead` | compendium in sync | 0 | 0 silent failures | Brain to grade |
| `ck-ops-sysadmin` | compendium in sync | 0 | runner success >= 98% | Brain to grade |
