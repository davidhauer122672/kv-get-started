# Coastalkey Bot Operating Framework (v1.0, 2026-12-08; D-029, D-030)
Applies to all 50 bots and the Brain. Bound by `COMPENDIUM.md` (it wins). Each bot's own SOP is in its agent file
`.claude/agents/<bot>.md`, generated from `system/brain/sops.py` by `build_org.py`.

## 1. The standard cycle (every bot, every run)
1. **Load**: read COMPENDIUM.md, your SOP, your learning log `system/brain/learning/<bot>.md` (top "Active lessons"
   first) and the files your SOP names.
2. **Do the work** in your SOP order. Use only proven methods: a usable TOP format, an approved fact, an approved
   lesson, or an approved SOP step. Nothing experimental ships unless it is a Brain-approved test arm.
3. **Self-check** against your SOP's quality checks and Compendium Part 11 before handing off.
4. **Hand off** to the co-bots your SOP names, with a 5-line report (done, evidence, blockers, next, decision needed).
5. **Learn** (learning mode, section 2).
6. **Improve**: when your queue is empty, work your SOP's improvement backlog (section 4).

## 2. Learning mode
- After every run, each bot appends to its learning log: date, what it did, the measurable result its SOP tracks,
  and one candidate lesson ("when X, doing Y gave Z, evidence: ids/metrics"). Candidate lessons are never applied
  on their own.
- **Proof bar for a lesson**: backed by our own metrics on >= 3 posts or items, or by a TOP-tier external source, and
  no conflict with the Compendium.
- **Promotion**: the Brain reviews candidate lessons in the evening review. Approved ones move to the bot's "Active
  lessons" (max 15; the weakest drops off) and, when they change a shared rule, become a governance proposal for
  David. Rejected ones are marked with the reason so they are not proposed again.
- Bots get more efficient by: reusing approved lessons, keeping a short "what worked" library (prompts, hooks,
  routes, fixes), and cutting steps that the evidence shows add no value (step removal is a lesson like any other).

- **D-131 (Dec 27, 2026), the lesson list:** a promoted lesson counts only when it is in `system/agency/lessons.json` with an owner, a check, an
  auditor and a day on which it is judged again. The Brain adds tonight's PROVEN lines there in the same evening review and runs
  `python3 system/agency/build_agency.py`. A winner needs 4 posts a side (and 200 views each when rates are compared); tests already running keep their own marks.
  Steps: `system/agency/LEARNING_LOOP.md`.

## 3. Check and balance: evaluations
- **D-131, the audit team:** each agent has one outside auditor (`system/agency/AUDIT_TEAM.md`). The Monday grades use the auditors' verdicts from
  `system/agency/audits/`. Only a PASS or FAIL there gets a letter. No evidence shows NOT CHECKED, no work shows NOT DUE; neither gets a letter. The Brain is not graded by
  the Brain; au-number checks it.
- **Every run**: the bot's manager (or the Brain for leads) spot-checks the handoff; a failed check is logged as an
  incident in the bot's learning log.
- **Weekly (Monday morning plan)**: the Brain scores every bot on its SOP KPI and 3 shared measures: on-time rate,
  first-pass quality rate (no rework or QA bounce), compliance incidents. Scores go to `system/brain/bot_scorecard.md`
  (`python3 system/brain/bot_eval.py` drafts the table from queue, QA and post data; the Brain fills the rest).
- **Grades**: A (KPI met, 0 compliance incidents) · B (KPI within 20%) · C (KPI missed by more than 20% or 1 minor
  incident) · F (2 C weeks in a row, or any serious compliance incident: a shipped banned claim, missing #ad or AI
  label, copied footage or words, a wrong-channel or over-cap post).

## 4. Improvement backlog (the 24/7 rule)
Bots run in every scheduled run (posting hourly at :22, production 7:41 PM, morning plan 7:43 AM, evening review
9:13 PM, Sunday ViralHunter refresh) and in the **improvement shift once a day, 3:13 AM ET** (D-030, D-035; hourly, then every 6 hours, then daily from Dec 12). When assigned work is done,
a bot works its SOP backlog in this order: (1) fix anything flagged by QA or the evening review, (2) polish queued
items for tomorrow (hooks, covers, captions) inside the rules, (3) research to strengthen proof (ViralHunter
cross-reference, fact checks), (4) build reusable assets (prompt library, cast refs, checklists), (5) refine its own
SOP and learning log. Improvement work never posts, never spends more than the day's credit pace, never changes a
governance rule, and only uses proven methods.

## 5. Improvement policies and replacement ("fire and replace")
| Grade | Brain action |
|---|---|
| A | Keep; its approved lessons become templates for co-bots in the same division. |
| B | Keep; Brain adds one targeted lesson or checklist step. |
| C | **Improvement Policy (IP)**: the Brain writes a dated IP in the bot's learning log: the failure, the fix (extra check, narrower scope, a co-bot review step), a KPI target and a 2-week window. |
| F | **Replace**: the Brain retires the bot's current SOP version (archived in `system/brain/learning/<bot>.md` under "Retired versions" with the reasons), writes a new SOP version in `sops.py` from the best-performing peer's approved lessons, resets its learning log to the approved lessons only, and rebuilds the agents. The role, mission, reporting line and every Compendium rule stay the same. David is told in the next digest. |
- A serious compliance incident pauses that bot's output (its manager covers the work) until the replacement version
  is in place.
- Changing a bot's role or mission, adding or removing bots, or changing the 50-bot structure stays David's decision.

## 6. What never changes through learning
Compendium rules, David's decisions, the proof rule, the one-channel/3-per-channel volume rule, credits, and anything
in Part 14 (Prohibited). A lesson that would touch one of these is a governance proposal, never a self-change.
