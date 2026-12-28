# Bot scorecard draft, week ending 2026-12-28 (bot_eval.py; the Brain assigns grades A/B/C/F)

Window: 2026-12-21 to 2026-12-28. Publish: 24/25 published ok. QA: 44 pass, 0 block. Compendium: in sync.

| bot | data signal | learning entries | KPI (SOP) | grade |
|---|---|---|---|---|
| `ck-brain` | compendium in sync | 20 | every decision cites evidence, David only gets decisions that are his | **not self-graded** (au-number checks the Brain): Dec 27 au-number FAIL minor (Dec 21 grades), fix replied Dec 27; merged ck-ops-lead FAIL serious (contact details) fixed by D-136 (7), contact_cleanup --check 0 lines; ck-ops-sysadmin PASS |
| `ck-int-trend-scout` | see sources/ and library counts | 2 | every candidate dated, dedupe with known_index.py | **C** (1 minor): au-source FAIL Dec 27, 16 s GBL TikTok idea in adopt_next.md against the 7-8 s rule; already fixed (idea now 7-8 s, 62 s lists dropped). Improvement Policy written |
| `ck-pro-video-mgr` | queued per day 12-21:22/27, 12-22:22/27 | 1 | <= 1.3 renders per usable clip | **C** (1 minor): merged ck-pro-post-mgr FAIL Dec 27, 37 of 39 feed files near -30 LUFS; level step added to 5 render scripts. ca-short-cut PASS (7 TikTok cuts). Improvement Policy written |
| `ck-qac-mgr` | QA 44 pass / 0 block | 3 | 100% items checked | **C** (1 minor): own PASS (3 bad test items blocked), but merged ck-qac-lead FAIL Dec 27, gate never opened the video file so 39 quiet files passed; qa_check now blocks under -20 LUFS. Improvement Policy written |
| `ck-dis-pub-mgr` | publish 24/25 published ok | 2 | >= 98% publish success | **NOT CHECKED**: no audit line in 7 days (au-gate audits Thursday); data only: 24/25 published ok |
| `ck-dis-community-mgr` | publish 24/25 published ok | 9 | reply to 100% within 24 h | **NOT CHECKED**: no audit line in 7 days (au-gate Thursday) |
| `ck-ana-lead` | 20 metrics snapshots in 7 d | 9 | decisions backed by data | **A**: au-number PASS Dec 27, 4 Instagram figures behind the Dec 26 lessons re-read within 1%; 0 incidents |
| `ck-rev-lead` | see revenue_log.csv | 1 | RPM >= $0.50 by day 30 | **NOT CHECKED**: no audit line in 7 days (au-number Monday, tonight) |

Not in the bot_eval table (staffing ON, D-132): Showrunners `cg-gbl-ig`, `cg-msl-ig`, `cg-cec-fb` and the 9 unchanged agents (`cg-david-fb`, `cr-*`) have no PASS/FAIL in 7 days: **NOT CHECKED** or **NOT DUE** (cr-* NOT DUE, 0 real leads); `cg-gbl-yt` is off (PASS Dec 27, no letter needed). `dh-ceo` is checked by au-lead (FAIL minor Dec 27, fix due Dec 30), not by the Brain.

## Grades 2026-12-28 (Brain, morning plan; first week graded from the audit page, D-131)
A 1 · B 0 · C 3 · F 0 · NOT CHECKED 3 (8 graded seats; ck-brain not self-graded). Last week (51 staff bots, before D-132): A 16 · B 30 · C 2 · F 3.
Rule used (au-number fault of Dec 27, fix "grade from the audit page"): only a PASS or FAIL in system/agency/audits/ in the last 7 days gets a letter; a FAIL in a duty merged into a seat counts for the seat.
**Replacements (F):** none. No seat had 2 C weeks in a row or a serious incident of its own; the one serious fault (contact details, merged ck-ops-lead in the ck-brain seat) was fixed by D-136 (7) and is the Brain's own seat, judged by au-number. build_org.py not run (no SOP changed). No bot added or removed.
**C = Improvement Policy (window to 2027-01-11):** `ck-int-trend-scout`, `ck-pro-video-mgr`, `ck-qac-mgr` (in each learning log). **B:** none. **A:** `ck-ana-lead`, its re-read-within-1% check is the template for the other seats' numbers.
