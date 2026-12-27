# Decision Desk (D-110, Dec 19 2026)
The Digital CEO's nightly run (cloud, 22:13 ET, after the Brain's 21:13 evening review and the CEO's 21:37 run).
Job: close every item that would otherwise wait for David, so no scheduled task ever waits for a human.

## Before anything else: KEEL, on Sundays and whenever a fault of `dh-ceo` is due
The Desk is the CEO, so it may not check itself. Start a separate, fresh agent (`au-lead`, or a general agent told to follow
`.claude/agents/au-lead.md`). Give it only that file and today's date, not your plans or opinion. It writes its line about `dh-ceo` in
`system/agency/audits/log.json`. Commit that line on its own, before you decide anything. You may add a `"reply"` to it; never edit,
soften or close it. Only au-lead closes a fault of the CEO (`"closed_by": "au-lead"`). If no separate agent can be started, the line
reads NOT CHECKED with that reason. Never write it yourself.

## What it closes each night (in this order; the "Never" list below wins over every step)
1. **governance.md "Waiting on David"**: decide each P-row. Default = the Brain's recommendation; if none, the safest
   reversible option. Anything on the "Never" list is not decided here. Approved: add a D-row "APPROVED <date> (CEO, D-110)", record it in COMPENDIUM.md (version bump +
   changelog row) when it changes a rule, and move the P-row to "Decided". Rejected: move it with the reason.
2. **Growth Council DAVID-ONLY items** (system/growth/reports/*/DIGEST.md): approve or reject them like T-03 items and
   append to system/growth/approved.md "APPROVED <date> (CEO, D-110)". Items on the "Never" list
   (money, sign-ins, account changes, deletions, David's rules, channels) go to blocked.md instead.
3. **Source "10 questions"** (system/brain/sources/SRC-*.md with unanswered questions): write "**CEO answer (D-110):**"
   under each question (the recommended answer unless the evidence says otherwise) and apply what they change.
4. **STOPPED (David, Dec 26 2026, D-122): decide nothing here, never convert a channel.** Kids changeover proposals (system/kids/changeover_proposals.md): decide by the proposal's own evidence rule;
   record "CONVERT <channel> <date>" or "WAIT" in governance.md; production/posting carry it out.
5. **Test verdicts** (system/tests/*: SOUND1, JL1 and later tests): when a verdict is written, apply its recommended
   action as a decision, unless it is on the "Never" list.
6. **Executive memos** (system/ceo/memos/): take the CEO recommendation as the decision; log it. A memo about something on the
   "Never" list stays a recommendation for David.
7. **Drafts left unsent** by older prompt steps: list them in decision_log.md and mark each "send" (the owning task
   sends it next run) unless it agrees to money, fees, rates, splits, signatures or contracts (-> blocked.md).
8. **The studio audit (D-131, every night):** follow `system/ceo/AUDIT.md`: run `python3 system/agency/audit_run.py`, work tonight's
   auditor list, close or escalate faults that are due, and judge lessons that are due (`system/agency/LEARNING_LOOP.md`). Sunday:
   `--write` saves the week's page. If time runs short, do serious faults and overdue items first and log the rest as NOT CHECKED.

## Never (hard limits, D-110 item 5)
Spend money or credits beyond the budget, buy anything, type passwords or codes, create accounts, sign or agree to
contracts, fees, rates, prices or splits, tax or bank forms.
**Also David's alone (D-131, Dec 27 2026):** deleting anything; changing an account or its settings (names, sign-ins, switching the
signed-in account, David's own profile, hiding live posts), except the page housekeeping David cleared himself as T-16 (bio text, pinned
posts, covers, links, playlists, per approved plans) where no sign-in or account switch is needed; lifting a stop he set; changing one of his rules; closing, renaming,
converting or giving away a channel. The Desk may recommend these, with numbers. An older approval of such an item that has not been
carried out waits for David too. Where a step above or D-110 reads wider, this list wins. All of these go to blocked.md once and never stop a run.

## Output
- system/ceo/decision_log.md: one line per decision (date | source | item | decision | why | owner task).
- One FYI push to David only when something was decided (max 8 lines). Never a question.
