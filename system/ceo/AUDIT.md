# The studio audit (D-131, asked for by David on Dec 27, 2026)
David: "build an audit team for every agent in the Coastalkey Studio ... give each a specialized role that performs checks and
balances ... Coastalkey digital CEO oversees the audit and makes all necessary Studio adjustments."
In this file "the Digital CEO" means the Coastalkey Studio CEO (`dh-ceo`), working through the Decision Desk at 10:13 PM ET.
The "Marketing team: Digital CEO audit" at 4:41 AM ET is a different run: it alone passes or fails Buffer posts for the shared brands.

## Seats
With the 12 seats on (`python3 system/agency/staffing.py` says so), 3 auditors check 21 agents: each seat's own question and two of its duty questions a
week, longest unseen first. "Division lead" below then means the seat, and a third failed round goes to the Studio CEO. An older id in
this file means its seat (system/agency/ROSTER.md, "Old name, new seat"). `audit_run.py` reads old log lines the same way.

## First: who checks the CEO
The Decision Desk is the CEO's own run, so KEEL (`au-lead`) works as a separate, fresh agent and writes its line before the Desk decides
anything. This happens every Sunday and on any night a fault of `dh-ceo` is due. The Desk may add a `"reply"`, never edit the line, and
cannot close it. Steps: `system/ceo/DECISION_DESK.md`, "Before anything else".

## What the audit looks at, and how often
Auditors look at each AGENT once a week. They do not stand between a video and the feed. Before a piece goes out it is checked by
GAVEL (`ck-qac-lead`) and CHECKMATE (`ck-qac-mgr`) here, and by the Marketing team's 4:41 AM audit for the shared brands. So "stopped before it
goes out" below is their job; an auditor who finds a serious fault tells them and the CEO in the same run.

## Every night, in the Decision Desk
1. Run `python3 system/agency/audit_run.py`. If it says BROKEN RECORDS, fix those lines first.
2. For each auditor it names for tonight (KEEL is done already, see above), open `.claude/agents/<auditor>.md` and work through that auditor's list as the auditor.
   Take the sample yourself, open the real file or live post, and write one line per agent in `system/agency/audits/log.json`.
   If a tool is missing or a post cannot be opened, write NOT CHECKED and say what was missing. Never guess.
3. Look again at every open fault that is due. Fixed: add `"closed": "<date>, <what you saw>"`. Not fixed: next step of the ladder below.
4. Decide on each FAIL (see "Who decides"), log it in decision_log.md, and write the order where the owner's next run reads it.
5. Lessons due to be judged again: follow `system/agency/LEARNING_LOOP.md`, steps 5 to 7.
6. **Sunday:** first fill in the five goal lines in `system/agency/audits/goals.json`: read each measure, write up, flat, down or unknown, and
   the change you made because of it. No sales figures. Then run it with `--write`. It saves the week's page in `system/agency/audits/`. The Brain takes
   the Monday grades from this page: only an agent with a PASS or a FAIL gets a letter, the others show NOT DUE or NOT CHECKED. It does
   not grade itself or the CEO.

A line looks like this:
`{"date": "2026-12-27", "auditor": "au-build", "agent": "ck-pro-editor", "item": "3 files of Dec 22", "verdict": "FAIL", "evidence": "file or link", "level": "minor", "fix": "...", "owner": "ck-pro-editor", "due": "2026-12-29"}`

## When something fails
| what | what happens |
|---|---|
| Minor | The owner fixes it before the slot. The auditor looks again. |
| Failed three times, or the same fault twice in a week | It goes to the division lead. A reserve piece fills the slot. The step that causes it is changed. |
| Serious: banned claim, missing AI label or #ad, copied work, wrong channel, private data | Stopped before it goes out, and the Digital CEO is told in the same run. |
| A serious finding about the CEO | au-lead writes it into the report word for word and David gets it in one line. |

## Who decides
**The Digital CEO decides anything that can be undone:** pass or hold Studio work, reorder tasks, change a checklist or an agent's
goal, add or drop a lesson, start or stop a test, pause a format, a series or a channel's new production, move a job to another
agent. Each decision has an owner, the evidence and a line on how to undo it.

**David decides:** payments, subscriptions and credits; sign-ins; legal and tax; deleting; account changes; lifting a stop he set;
changing his rules; and closing, renaming, converting or giving away a channel. The CEO may recommend dropping a niche, with
numbers, and may pause its production. Where D-110 reads wider than this, this list wins.

## Fair play
- Nobody checks their own work. au-lead is checked by au-gate; the other auditors are checked by au-lead, who reopens two of their verdicts a week.
- No work in the period is NOT DUE. It is not a pass. From Dec 28 the Marketing team fills the shared feeds, so an empty Coastalkey slot there is not a miss.
- The sample is the agent's own work. If it made nothing in the period, that is NOT DUE. A fault in a Marketing team post is a finding for
  that project, not a FAIL for our agent. Its audit does not read this log, so list such findings under "For viral content" in the
  Desk's report; the Studio's project chat passes them on. Advice from our lesson list does not bind its calendar.
- David allowed extra posts before 6 PM on Dec 27, 2026, only. They are no fault for ALMANAC, LIGHTHOUSE or TOWER.
- Psalms videos: report only.
- The repository is public: counts and ids only. No names, sales figures, addresses or private links.
