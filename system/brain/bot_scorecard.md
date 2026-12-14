# Bot scorecard draft, week ending 2026-12-14 (bot_eval.py; the Brain assigns grades A/B/C/F)

Window: 2026-12-07 to 2026-12-14. Publish: 154/154 published ok. QA: 104 pass, 49 block. Compendium: in sync.

| bot | data signal | learning entries | KPI (SOP) | grade |
|---|---|---|---|---|
| `ck-brain` | compendium in sync | 29 | every decision cites evidence, David only gets decisions that are his | not self-graded: SERIOUS incident Dec 13 (GBL_LF01 spoken age + 4th GBL IG post); the Brain's own SOP change is David's (P-022, P-023) |
| `ck-int-lead` | see sources/ and library counts | 0 | no verdict without evidence, exactly 10 questions | **A**: SRC-010..012 each logged with 10 numbered questions (compendium_check enforces); 0 verdicts without evidence |
| `ck-int-src-mgr` | see sources/ and library counts | 0 | 0 duplicates re-uploaded, every link inventoried | **B**: no duplicate re-upload found, but 0 run-log entries this week to evidence the inventory |
| `ck-int-comp-mgr` | see sources/ and library counts | 20 | every entry has url, views, age, captured, no competitor words copied | **A**: formats_check --write every run (20 entries), D-076 gate applied, 0 cold formats in use |
| `ck-int-doc-analyst` | see sources/ and library counts | 0 | zero missed sections, structure only, no reusable text | **B**: no missed-section report, 0 run-log entries |
| `ck-int-video-analyst` | see sources/ and library counts | 0 | breakdown within 24 h, no footage stored or reused | **B**: no late breakdown found, 0 run-log entries |
| `ck-int-trend-scout` | see sources/ and library counts | 0 | every candidate dated, dedupe with known_index.py | **B**: no undated candidate found, 0 run-log entries |
| `ck-int-fact-checker` | see sources/ and library counts | 5 | 0 unsupported claims shipped | **C**: 1 minor incident: the held GBL_R02 tweezers clause shipped Dec 9 |
| `ck-str-lead` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 0 | mix and cap adherence 100% | **B**: mix 15/9-10/2-3 held every day; cap adherence missed once (GBL IG 4 on Dec 13 via the out-of-grid long form) |
| `ck-str-plan-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 17 | plan ready by 08:00 ET, only usable, non-cold formats | **A**: plan on time every day, 27/27 queued Dec 10-14 on the grid, only usable non-cold formats |
| `ck-str-funnel` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 6 | no keyword offered before it is live | **A**: 0 non-live keywords offered (HAIRLINE/NAILPEN kept out) |
| `ck-str-calendar` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 5 | 0 cap or spacing violations | **B**: grid spacing 100% in queue.json; the Dec 13 GBL IG 4th post was outside the queue and not caught by the calendar check |
| `ck-str-portfolio` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 0 | proposals carry evidence | **B**: no proposal without evidence, 0 run-log entries |
| `ck-cre-lead` | QA 104 pass / 49 block | 5 | avg watch >= 50% on new posts | **C**: avg watch >= 50% missed by more than 20%: best IG posts 44-46% (GBL_X10, MSL_R18), one-shot cast reels skip 50-60%, GBL_LF01 4% |
| `ck-cre-script-mgr` | QA 104 pass / 49 block | 4 | packets 1 day ahead, hook centered (D-023) | **A**: packets 1 day ahead all week, hooks inside the D-064 zone |
| `ck-cre-copy-mgr` | QA 104 pass / 49 block | 10 | 0 reused captions | **B**: 0 reused captions shipped; first drafts had collisions (Dec 10, CEC_X06 Dec 12) fixed before queueing |
| `ck-cre-hook-writer` | QA 104 pass / 49 block | 12 | skip rate < 25%, never a competitor's words | **C**: skip < 25% missed by more than 20% (readable IG skip 31-79%) + 1 minor rework (Dec 11 hook repeat) |
| `ck-cre-scriptwriter` | QA 104 pass / 49 block | 8 | on-time packets, approved facts only | **C**: spoken personal ages written into 6 long-form packets (Part 5.2/14); one such line shipped via GBL_LF01 |
| `ck-cre-caption-writer` | QA 104 pass / 49 block | 15 | 0 compliance bounces | **C**: 3 minor incidents (Dec 9 held clause, Dec 10 21 collisions, Dec 11 "treats" block) |
| `ck-cre-cast-keeper` | QA 104 pass / 49 block | 6 | consistency >= 90% | **A**: cast consistent across renders, Walt CEC reference added, 0 cast bounces |
| `ck-pro-lead` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 5 | on-time delivery, budget on pace | **A**: on time every day; Higgsfield 1,039.75 of 3,000 vs ~1,355 pace |
| `ck-pro-video-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 5 | <= 1.3 renders per usable clip | **A**: first-try usable 100% (19/19, 36/36), <= 1.3 renders per usable clip |
| `ck-pro-post-mgr` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 6 | 100% spec pass | **C**: 100% spec pass missed: 3 first-pass misses (AI label Dec 10, no-hook renders Dec 11, failed/short renders Dec 12) |
| `ck-pro-prompt-eng` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 7 | first-try usable >= 70% | **C**: first-try usable >= 70% met, but 1 minor incident (MSL_X19 packet bounced at the D-072 audit) |
| `ck-pro-motion` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 5 | 0 competitor clips used | **A**: 0 competitor clips used |
| `ck-pro-editor` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 8 | spec pass first time | **A**: no spec bounce traced to the edit step; beat_y lesson promoted Dec 13 |
| `ck-pro-graphics` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 7 | on-brand 100% | **A**: on-brand 100% (carousel reach is a format issue, D-063) |
| `ck-pro-asset-lib` | queued per day 12-07:3/27, 12-08:6/27, 12-09:5/27, 12-10:28/27, 12-11:27/27, 12-12:30/27, 12-13:27/27, 12-14:27/27 | 7 | 0 broken links | **A**: 0 broken links; 154/154 published from hosted URLs |
| `ck-qac-lead` | QA 104 pass / 49 block | 11 | 0 platform strikes | **C**: 0 platform strikes met; 1 minor incident (CEC_T01 shipped with the wrong FB CTA Dec 9) |
| `ck-qac-mgr` | QA 104 pass / 49 block | 10 | 100% items checked | **C**: QA miss Dec 11: passed 3 renders with no hook text (self-caught before posting) |
| `ck-qac-prompt-audit` | QA 104 pass / 49 block | 1 | 100% of submitted prompts carry a PASS stamp, pain stated by 3 s (short) or first 25% (long); solution done before the CTA | **C**: gate miss: 6 long-form packets PASSed with spoken personal ages (minor, nothing shipped from a PASS) |
| `ck-qac-health` | QA 104 pass / 49 block | 14 | 0 claim violations | **B**: 0 banned claims shipped; GBL_R37 "at 62" caption only caught on the Dec 14 rescan |
| `ck-qac-disclosure` | QA 104 pass / 49 block | 10 | 100% labeled | **A**: 100% labeled (#ad, AI labels) on 154 published |
| `ck-qac-original` | QA 104 pass / 49 block | 10 | 0 IP claims | **A**: 0 IP claims, 0 copied words |
| `ck-dis-lead` | publish 154/154 published ok | 0 | 0 missed slots | **A**: 0 missed slots: 154/154 published |
| `ck-dis-pub-mgr` | publish 154/154 published ok | 3 | >= 98% publish success | **A**: 154/154 published ok (>= 98%) |
| `ck-dis-community-mgr` | publish 154/154 published ok | 0 | reply to 100% within 24 h | **B**: near-zero organic comments to answer; 0 run-log entries |
| `ck-dis-ig-fb` | publish 154/154 published ok | 1 | first comment on 100% | **C**: first comment on 100% missed: Buffer refuses FB-reel first comments, GBL IG Windsor comment access failing |
| `ck-dis-tt-yt` | publish 154/154 published ok | 0 | 0 policy errors | **A**: 0 policy errors on TikTok/YouTube (no #ad, keyword or AI host) |
| `ck-dis-replier` | publish 154/154 published ok | 0 | reply quality checks pass | **B**: no bad reply found, 0 run-log entries |
| `ck-dis-dm-ops` | publish 154/154 published ok | 0 | all live keywords working, both IG accounts free of messaging restrictions (evening check, D-045); pause a trigger at the first warning | **B**: live keywords working; IG restriction check not possible from cloud runs; 0 run-log entries |
| `ck-ana-lead` | 7 metrics snapshots in 7 d | 2 | decisions backed by data | **A**: every review decision cited Windsor/Buffer evidence |
| `ck-ana-mgr` | 7 metrics snapshots in 7 d | 7 | snapshot daily | **C**: snapshot daily met; 1 minor incident (Dec 13 LF01/LF01B mislabel) |
| `ck-ana-analyst` | 7 metrics snapshots in 7 d | 9 | every post scored at 24 h and 72 h | **B**: IG/FB scored at 24 h and 72 h; TikTok/YouTube unscored (not readable) |
| `ck-ana-experiments` | 7 metrics snapshots in 7 d | 0 | 1 decisive test/week | **C**: 1 decisive test/week missed: 0 tests decided, 0 run-log entries |
| `ck-ana-remake` | 7 metrics snapshots in 7 d | 6 | remakes queued within 24 h | **A**: G5 sets for MSL_V01, MSL_V02 and GBL_R15 queued within 24 h |
| `ck-rev-lead` | see revenue_log.csv | 0 | RPM >= $0.50 by day 30 | **B**: RPM KPI due at day 30; 0 tracked sales yet; 0 run-log entries |
| `ck-rev-affiliate-mgr` | see revenue_log.csv | 0 | 0 broken affiliate links | **B**: no broken-link report logged this week |
| `ck-rev-leadmagnet` | see revenue_log.csv | 0 | signups 30% of DMs once live | **B**: lead magnet not live yet; 0 run-log entries |
| `ck-rev-partnerships` | see revenue_log.csv | 0 | pitch-ready at 10k followers | **B**: not yet at 10k followers; 0 run-log entries |
| `ck-ops-lead` | compendium in sync | 6 | 0 silent failures | **A**: 0 silent failures; every incident surfaced in reviews |
| `ck-ops-sysadmin` | compendium in sync | 3 | runner success >= 98% | **A**: runner success 154/154 |

## Grades 2026-12-14 (Brain, morning plan; first graded week under D-029)
A 21 · B 17 · C 13 · F 0 (51 staff bots; ck-brain not self-graded). Replacements: none (no serious incident by a bot,
no second C week yet). B = one targeted lesson added to the bot's Active lessons; C = dated Improvement Policy (window to 2026-12-28) in its learning log.
Bots with 0 run-log entries were graded B unless system data showed the KPI (BOT_FRAMEWORK 2: every run is logged).
Constraint question (Part 12): what stops 10x volume? Not production (27/27 queued daily, 154/154 published) but proof of
demand: 0 keyword comments and engagement < 2% on every post. Fix: hooks (ck-cre-hook-writer IP) and the pain-first frame 1.
