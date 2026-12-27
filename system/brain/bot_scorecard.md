# Bot scorecard draft, week ending 2026-12-21 (bot_eval.py; the Brain assigns grades A/B/C/F)

Window: 2026-12-14 to 2026-12-21. Publish: 143/146 published ok. QA: 176 pass, 2 block. Compendium: in sync.

**Corrected Dec 27 2026 (audit fault "Grades of Dec 21"):** ten B grades rested on "0 run-log entries" and named no result of the agent's own, so they
now read NOT CHECKED. `ck-ops-sysadmin` keeps its B: its line names a measured result (143 of 146 posts published, 97.9%). Monday grades come from the audit page;
no evidence reads NOT CHECKED.

| bot | data signal | learning entries | KPI (SOP) | grade |
|---|---|---|---|---|
| `ck-brain` | compendium in sync | 24 | every decision cites evidence, David only gets decisions that are his | not self-graded: no Brain incident this week; Brain duties ran on time (morning plans, evening reviews, production, ledger on pace) |
| `ck-int-lead` | see sources/ and library counts | 1 | no verdict without evidence, exactly 10 questions | **NOT CHECKED** (was B): 0 new sources this week (inbox empty every day); SRC-001..021 10-question sets closed by the Desk; 0 run-log entries |
| `ck-int-src-mgr` | see sources/ and library counts | 2 | 0 duplicates re-uploaded, every link inventoried | **NOT CHECKED** (was B): no duplicate re-upload found; 0 run-log entries to evidence the inventory |
| `ck-int-comp-mgr` | see sources/ and library counts | 16 | every entry has url, views, age, captured, no competitor words copied | **A**: formats_check --write every run (13 entries), D-076 gate, 0 cold formats queued, known_index dedupe of refs Dec 18-19 |
| `ck-int-doc-analyst` | see sources/ and library counts | 2 | zero missed sections, full reference pack: script and beats (D-100) | **NOT CHECKED** (was B): no missed-section report; 0 run-log entries |
| `ck-int-video-analyst` | see sources/ and library counts | 2 | breakdown within 24 h, no footage stored or reused | **NOT CHECKED** (was B): no late breakdown found; 0 run-log entries |
| `ck-int-trend-scout` | see sources/ and library counts | 2 | every candidate dated, dedupe with known_index.py | **NOT CHECKED** (was B): spy candidates dated; several spy runs blocked (no browser in cloud); 0 run-log entries |
| `ck-int-fact-checker` | see sources/ and library counts | 6 | 0 unsupported claims shipped | **A**: 0 unsupported claims shipped (5 entries); D-109 no-product feed held |
| `ck-str-lead` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 2 | mix and cap adherence 100% | **B**: D-109 mix held from Dec 19 (21 adult/day); cap miss once: MSL FB 4 posts Dec 17 (runner duplicate, outside the queue); Dec 18 transition day 11/27 |
| `ck-str-plan-mgr` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 19 | plan ready by 08:00 ET, only usable, non-cold formats | **B**: plan ready every morning; 21/21 D-109 grid Dec 19-21; Dec 18 11/27 (D-100 recreates short) and MSL_F10 Flow raw orphaned |
| `ck-str-funnel` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 8 | no keyword offered before it is live | **A**: 0 non-live keywords offered; D-109 feed scan 0 #ad/affiliate/links every day |
| `ck-str-calendar` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 9 | 0 cap or spacing violations | **B**: queue spacing 100% (>= 2 h, 3 per channel); the Dec 17 MSL FB duplicate (outside the queue) was not caught by the calendar check |
| `ck-str-portfolio` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 2 | proposals carry evidence | **NOT CHECKED** (was B): no proposal without evidence; 0 run-log entries |
| `ck-cre-lead` | QA 176 pass / 2 block | 7 | avg watch >= 50% on new posts | **B**: duel-series posts held 10.9-12.1 s of 20 s (55-60% watch: GBL_R57 62%, MSL_W20 12.0 s); D-100 recreates 2-5 s pulled the week average down (stopped by D-109); within 20% of 50% |
| `ck-cre-script-mgr` | QA 176 pass / 2 block | 6 | packets 1 day ahead, hook centered (D-023) | **A**: packets 1 day ahead all week; hooks centered pain-first (D-023) |
| `ck-cre-copy-mgr` | QA 176 pass / 2 block | 7 | 0 reused captions | **C**: 1 minor compliance incident: MSL_JA18F caption missing the FDA line (err:compliance, never posted, Dec 18) |
| `ck-cre-hook-writer` | QA 176 pass / 2 block | 9 | skip rate < 25%, the reference hook kept (D-100) | **B**: duel hooks pain-first and winning (risers skip 24.5-27%); failing hooks were D-100 reference hooks (kept by rule); 2 weak adopt_next hooks flagged before production |
| `ck-cre-scriptwriter` | QA 176 pass / 2 block | 8 | on-time packets, approved facts only | **B**: 0 new spoken-age lines; 6 older long-form packets still wait for the D-112 re-audit |
| `ck-cre-caption-writer` | QA 176 pass / 2 block | 15 | 0 compliance bounces | **B**: 0 compliance bounces; 1 QA rework (NT caption missed the subscribe ask, fixed before queueing); D-096 pins 9/9 PASS |
| `ck-cre-cast-keeper` | QA 176 pass / 2 block | 8 | consistency >= 90% | **A**: cast consistent across renders; 0 cast bounces |
| `ck-pro-lead` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 6 | on-time delivery, budget on pace | **A**: on time every night; Higgsfield 2,488.7 of 3,000 on Dec 21 vs ~2,500 pace; 511.3 left = ~46.5/day |
| `ck-pro-video-mgr` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 7 | <= 1.3 renders per usable clip | **B**: first-try usable 4/6 on Dec 15 (wall push-ups failed twice), otherwise near 1.0 renders per usable clip |
| `ck-pro-post-mgr` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 9 | 100% spec pass | **F**: 2 C weeks in a row (Dec 14 C; this week 9 D-109 cross-posts queued with rule-breaking end cards, caught only by the 03:13 shift) -> SOP v1 retired, v2 from ck-pro-editor's approved lessons |
| `ck-pro-prompt-eng` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 9 | first-try usable >= 70% | **B**: first-try usable >= 70%; MSL_L02 packet bounce (keyword list mismatch, tool fix P-029) |
| `ck-pro-motion` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 6 | 0 competitor clips used | **A**: 0 competitor clips used |
| `ck-pro-editor` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 14 | spec pass first time | **B**: spec pass mostly first time; Dec 18 4 of 4 text collisions needed rework (caught on the first still); lesson promoted |
| `ck-pro-graphics` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 7 | on-brand 100% | **A**: on-brand 100% |
| `ck-pro-asset-lib` | queued per day 12-14:30/27, 12-15:23/27, 12-16:22/27, 12-17:26/27, 12-18:11/27, 12-19:22/27, 12-20:22/27, 12-21:22/27 | 6 | 0 broken links | **A**: 0 broken links; every queued item has video_url + jsDelivr alt |
| `ck-qac-lead` | QA 176 pass / 2 block | 21 | 0 platform strikes | **B**: 0 platform strikes; end-card gaps on 9 cross-posts were self-caught before their slots, not at the production gate |
| `ck-qac-mgr` | QA 176 pass / 2 block | 9 | 100% items checked | **B**: 100% items checked by qa_check; qa_check reads captions only, so 9 cross-post end cards passed the production gate |
| `ck-qac-prompt-audit` | QA 176 pass / 2 block | 9 | 100% of submitted prompts carry a PASS stamp, pain stated by 3 s (short) or first 25% (long); solution done before the CTA | **B**: 100% PASS stamps on submitted prompts; D-112 spoken-age block live from Dec 21; re-audit of 6 LF packets pending |
| `ck-qac-health` | QA 176 pass / 2 block | 11 | 0 claim violations | **A**: 0 claim violations shipped |
| `ck-qac-disclosure` | QA 176 pass / 2 block | 8 | 100% labeled | **C**: 100% labeled missed: platform AI flag false on 10 MSL YouTube Shorts (P-033) not caught by the disclosure check until the evening reviews; good catch of 7 end-card errors Dec 19 |
| `ck-qac-original` | QA 176 pass / 2 block | 6 | 0 IP claims | **A**: 0 IP claims, 0 copied words |
| `ck-dis-lead` | publish 143/146 published ok | 1 | 0 missed slots | **B**: 3 of 146 not published (NT_E06/E07: Windsor YouTube 166686 signed out; 1 error) and the Dec 17 FB duplicate |
| `ck-dis-pub-mgr` | publish 143/146 published ok | 1 | >= 98% publish success | **B**: 143/146 published (97.9% vs >= 98%, within 20%); duplicate retry on Dec 17 (owner replaced: ck-dis-ig-fb v2) |
| `ck-dis-community-mgr` | publish 143/146 published ok | 82 | reply to 100% within 24 h | **B**: replies to all audience comments within 24 h (very few organic comments); 79 run-log entries |
| `ck-dis-ig-fb` | publish 143/146 published ok | 2 | first comment on 100% | **F**: serious incident: duplicate MSL FB reel Dec 17 = 4 posts on one channel (over-cap, P-032); C last week -> SOP v1 retired, v2 written |
| `ck-dis-tt-yt` | publish 143/146 published ok | 1 | 0 policy errors | **F**: serious incident: platform AI flag false on 10 MSL YouTube Shorts (P-033, Part 6.3) -> SOP v1 retired, v2 written |
| `ck-dis-replier` | publish 143/146 published ok | 12 | reply quality checks pass | **A**: reply quality checks pass on every logged reply (6 entries) |
| `ck-dis-dm-ops` | publish 143/146 published ok | 2 | all live keywords working, both IG accounts free of messaging restrictions (evening check, D-045); pause a trigger at the first warning | **NOT CHECKED** (was B): live keywords working; IG restriction check not possible from cloud runs; 0 run-log entries |
| `ck-ana-lead` | 13 metrics snapshots in 7 d | 9 | decisions backed by data | **A**: every review decision cited Windsor evidence (own_risers, scoreboard) |
| `ck-ana-mgr` | 13 metrics snapshots in 7 d | 7 | snapshot daily | **A**: metrics snapshot daily (13 in 7 days); 0 mislabels |
| `ck-ana-analyst` | 13 metrics snapshots in 7 d | 17 | every post scored at 24 h and 72 h | **B**: IG/FB scored at 24 h and 72 h every day; TikTok views and YouTube unreadable |
| `ck-ana-experiments` | 13 metrics snapshots in 7 d | 9 | 1 decisive test/week | **B**: 1 decisive test: G5 one-render layer test judged Dec 20 (keep as cost tool); JL1 stopped by D-109 with 0 scored pairs |
| `ck-ana-remake` | 13 metrics snapshots in 7 d | 16 | remakes queued within 24 h | **A**: own_risers double downs queued within 24 h (MSL_D20/D21, GBL_D20/D21, X22 FB cross-post) |
| `ck-rev-lead` | see revenue_log.csv | 2 | RPM >= $0.50 by day 30 | **NOT CHECKED** (was B): RPM KPI due day 30; D-109 moved sales into the keyword DM; 0 run-log entries |
| `ck-rev-affiliate-mgr` | see revenue_log.csv | 2 | 0 broken affiliate links | **B**: no broken-link report logged; D-109 removed links from feeds |
| `ck-rev-leadmagnet` | see revenue_log.csv | 2 | signups 30% of DMs once live | **NOT CHECKED** (was B): free checklists live as comment rewards (D-108.7); 0 run-log entries |
| `ck-rev-partnerships` | see revenue_log.csv | 2 | pitch-ready at 10k followers | **NOT CHECKED** (was B): not at 10k followers; Dec 13 pitches wait for the Gmail account switch; 0 run-log entries |
| `ck-ops-lead` | compendium in sync | 8 | 0 silent failures | **A**: 0 silent failures: every blocked run (Chrome, Windsor YouTube, Gmail) logged in blocked.md and reviews |
| `ck-ops-sysadmin` | compendium in sync | 1 | runner success >= 98% | **B**: runner success 143/146 = 97.9% (failures = Windsor YouTube sign-in); 0 run-log entries |


## Grades 2026-12-21 (Brain, morning plan; second graded week under D-029)
A 16 · B 30 · C 2 · F 3 (51 staff bots; ck-brain not self-graded). Last week: A 21 · B 17 · C 13 · F 0.
**Replacements (F, BOT_FRAMEWORK 5):** `ck-dis-ig-fb` (serious: over-cap duplicate MSL FB reel Dec 17, P-032), `ck-dis-tt-yt`
(serious: platform AI flag false on 10 MSL YouTube Shorts, P-033), `ck-pro-post-mgr` (2 C weeks in a row: cross-post end cards).
Each: SOP v1 archived under "Retired versions" in its learning log, SOP v2 written in sops.py (version field; build_org.py
now prints it) from the best peer's approved lessons and the Decision Desk 2026-12-20 rules, learning log reset to approved
lessons, agents rebuilt (`build_org.py`: 51 bots). Role, mission, reporting line and every Compendium rule unchanged; no bot added or removed.
**C = Improvement Policy (window to 2027-01-04):** `ck-cre-copy-mgr` (MSL_JA18F missing FDA line, not posted), `ck-qac-disclosure`
(YouTube AI flag not caught). **B = one lesson each** (30 bots, in Active lessons). Last week's 13 C bots: 1 replaced (post-mgr), 1
replaced for a new serious incident (ig-fb), 11 lifted to A/B (fact-checker A, ana-mgr A, others B).
Constraint question (Part 12): what stops 10x? Not production (21/21 D-109 posts queued daily, 143/146 published) but reach
on FB/TT and comments: duel risers hold 55-60% watch, yet 0 organic keyword comments. Fix stays the D-109 model (risers, double downs, one test).
