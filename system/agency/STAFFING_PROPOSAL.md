# D-132 (was P-051): 12 working seats instead of 83 agents
**APPROVED by David, Dec 27, 2026, 4:48 PM ET: "Studio staffing design is approved." INSTALLED Dec 27, 11:10 PM ET, after the Desk and its audit had finished; the orders moved to system/growth_room/handoff/ORDERS.md. The text below is what was approved.**

Asked for by David on Dec 27, 2026, 3:20 PM ET (a staffing redesign). Designed by the "viral content" project, checked and prepared here the same
day. It was filed for the Decision Desk; David then approved it himself.

## Recommendation: APPROVE, with the changes below
**Why.** 30 of the 52 Studio agents had no log entry after Dec 21, and the 12 specialists of Dec 27 have none. Work stalls between agents, not inside them: finished
pieces waited with nobody named to answer. From Dec 28 the Marketing team fills the shared feeds, so 83 roles have even less to do.
Fewer owners, each with one measure and a deadline to answer, fits that better.

**Against.** One seat now holds up to ten duties, so a duty can be forgotten. The auditors look at two duties per seat each week, so a full
round of the largest seat takes about five weeks (serious faults still stop at once). All of this is new, with no result yet.

## What changes
| seat (file) | takes over |
|---|---|
| Studio CEO (dh-ceo) | ck-str-lead, ck-str-portfolio |
| Operations and Traffic (ck-brain) | ck-ops-lead, ck-ops-sysadmin, ca-traffic, ca-treasurer, ck-str-calendar, ck-str-plan-mgr, ck-pro-asset-lib |
| Research Desk (ck-int-trend-scout) | ck-int-lead, ck-int-src-mgr, ck-int-comp-mgr, ck-int-doc-analyst, ck-int-video-analyst, ca-listener |
| Glow & Brow Showrunner (cg-gbl-ig) | cg-gbl-fb, cg-gbl-tt, ck-cre-hook-writer, ck-cre-script-mgr, ck-cre-copy-mgr, ck-cre-scriptwriter, ck-cre-caption-writer, ca-search |
| Mind & Sleep Showrunner (cg-msl-ig) | cg-msl-fb, cg-msl-tt, cg-msl-yt, ca-showrunner, ck-cre-lead, ca-brand |
| The Catch Showrunner (cg-cec-fb) | none |
| Video Maker (ck-pro-video-mgr) | ck-pro-lead, ck-pro-post-mgr, ck-pro-prompt-eng, ck-pro-motion, ck-pro-editor, ck-pro-graphics, ca-short-cut, ca-sound, ck-cre-cast-keeper |
| Studio Quality Gate (ck-qac-mgr) | ck-qac-lead, ck-qac-health, ck-qac-disclosure, ck-qac-original, ck-qac-prompt-audit, ck-int-fact-checker, ca-true-look, ca-privacy |
| Publisher (ck-dis-pub-mgr) | ck-dis-lead, ck-dis-ig-fb, ck-dis-tt-yt |
| Community Manager (ck-dis-community-mgr) | ck-dis-replier, ck-dis-dm-ops |
| Results Analyst (ck-ana-lead) | ck-ana-mgr, ck-ana-analyst, ck-ana-experiments, ck-ana-remake, ca-proof |
| Revenue Manager (ck-rev-lead) | ck-rev-affiliate-mgr, ck-rev-leadmagnet, ck-rev-partnerships, ca-offer, ck-str-funnel |

Unchanged: cg-david-fb and the eight cr- agents. Off: cg-gbl-yt (its channel is stopped). Auditors 11 to 3: au-lead (the CEO, and two rechecks a
week), au-gate (showrunners, Video Maker, Quality Gate, Publisher, Community, and au-lead's work), au-number (the rest). The questions of all 11 stay in use.
Every agent still has an auditor, as David asked. Also new: a handoff table (who gives what to whom, by when, one measure), seven working rules, one inbox.

## What we changed in the design
1. **The live-post check (ca-proof) goes to the Results Analyst, not the Publisher.** Nobody checks their own work (AUDIT.md).
2. **All three showrunners use the writing skills.** The design gave hooks, scripts and captions to Glow & Brow only, and series and brand to Mind & Sleep only.
3. **Merged agents stay readable** as expert pages in system/agency/experts/, with name, character, rules, checks and forms. Nothing is deleted.
4. **Six channel agents leave a short note at the old place,** because the Growth Council task calls them by file name.
5. **Lessons for both brands get one owner and name the other brand's showrunner too** (L-019, L-020, L-022).
6. **The CEO keeps the name "Studio CEO".** David uses "digital CEO", and scheduled tasks name it that way.
7. **A deadline starts nothing.** If a seat has no run before it, the item stays open and its next run answers it first.
8. **A seat gains no powers.** No new posting rights, schedule or budget.

## Not part of this proposal
The run changes (one research run at 3:43 AM, one run instead of 4:23 and 5:07 AM). They overlap P-045 to P-048, which are decided on their own, and
changing staff and schedule in the same week would hide which one helped. Look at them again on Jan 4.

## Tested on a copy
Branch `staffing-12-seats`, switched off. On: all 83 agents placed once, no rule of David's lost from any seat, no line of an old page lost, all lessons in
force reach their new owners, the six open faults keep their dates. Off again: every agent file is identical to today's. Not tested: a real night.

## If approved (done by the project that filed this, after the Desk and the audit have finished)
```
# last commit with the 83 staff files: 08f8be4 (the tag push was refused by GitHub access here, so the commit number is the way back)
git fetch origin staffing-12-seats && git merge --no-ff FETCH_HEAD
python3 system/agency/staffing.py on
python3 system/agency/build_agency.py --check && python3 system/agency/audit_run.py && python3 system/brain/compendium_check.py
```
**Undo:** `python3 system/agency/staffing.py off`, commit, push. It restores all 94 files; lessons and audit lines written meanwhile are kept.

## When it is judged: Monday, Jan 4, 2027 (the week's numbers arrive that morning, about 7:20 AM ET)
Keep it if slots filled and first-time passes (Marketing team's reports) are no lower than the week before and more seats have a PASS or FAIL than were judged under
the old staff. Undo it if either number falls, or if a rule of David's was missed because its duty had moved.

### The week before, for comparison (counted by the Marketing team, received Dec 28, 2026)
Its own channels, Dec 21 to 27. Dec 21 and 22 are not counted, because its plan began Dec 23.
| measure | week before | note |
|---|---|---|
| Slots filled (one channel at one evening time, shown as sent in Buffer) | 60 of 61 (98%) | the miss: calf raises, Dec 27 |
| Passed the 4:41 AM ET audit first time | 60 of 68 (88%) | all 8 fails on Dec 27: five Facebook versions without a presenter, and "strays" for a regrowth claim on three channels |
| Finished file ready 48 hours ahead | 30 of 32 on the morning of Dec 28 | extra measure, no earlier week to compare; it does not decide the verdict |

**How the approved mark is read (written Dec 28, before any result).** The mark above stays as approved: a fall in either number points to undoing it.
Slots filled is almost at its ceiling, so it can show harm but hardly any gain. Cartoons ended on Dec 27, which can cause fails whatever the staffing.
So on Jan 4 list the reason for every fail and give first-time passes twice: with all fails, and without those caused only by the cartoon rule.
If the two readings disagree, tell David both, say which one was followed and why.

## Extra step on install night: move the orders (added Dec 27, 2026, 7:15 PM ET)
Only after the seats are ON:
1. `git mv system/growth_room/ORDERS.md system/growth_room/handoff/ORDERS.md`. The old path keeps a short pointer to the new one.
2. Change the path in system/growth_room/README.md, system/growth_room/skills/ck-growth-room.md and system/spy/adopt_next.md.
3. Check the Growth Room task's own text (1:04 AM ET). If it names the old path, the pointer tells it to write to the new file.
4. Tell the coordinator the new file name, so the Marketing team's Daily manager (4:26 PM ET) reads it from there. Until it confirms, keep both files the same.
Undo: move the file back.
