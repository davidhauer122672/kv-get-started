# The studio audit (D-131, asked for by David on Dec 27, 2026)
David: "build an audit team for every agent in the Coastalkey Studio ... give each a specialized role that performs checks and
balances ... Coastalkey digital CEO oversees the audit and makes all necessary Studio adjustments."
In this file "the Digital CEO" means the Coastalkey Studio CEO (`dh-ceo`), working through the Decision Desk at 10:13 PM ET.
The "Marketing team: Digital CEO audit" at 4:41 AM ET is a different run: it alone passes or fails Buffer posts for the shared brands.

## Every night, in the Decision Desk
1. Run `python3 system/agency/audit_run.py`. If it says BROKEN RECORDS, fix those lines first.
2. For each auditor it names for tonight, open `.claude/agents/<auditor>.md` and work through that auditor's list as the auditor.
   Take the sample yourself, open the real file or live post, and write one line per agent in `system/agency/audits/log.json`.
   If a tool is missing or a post cannot be opened, write NOT CHECKED and say what was missing. Never guess.
3. Look again at every open fault that is due. Fixed: add `"closed": "<date>, <what you saw>"`. Not fixed: next step of the ladder below.
4. Decide on each FAIL (see "Who decides"), log it in decision_log.md, and write the order where the owner's next run reads it.
5. Lessons due to be judged again: follow `system/agency/LEARNING_LOOP.md`, steps 5 to 7.
6. **Sunday:** run it with `--write`. It saves the week's page in `system/agency/audits/`. All 83 agents have then been looked at
   before the Monday grades. The Brain takes the verdicts from this page and does not grade itself or the CEO.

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
- Psalms videos: report only.
- The repository is public: counts and ids only. No names, sales figures, addresses or private links.
