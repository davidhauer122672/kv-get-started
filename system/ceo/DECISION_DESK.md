# Decision Desk (D-110, Dec 19 2026)
The Digital CEO's nightly run (cloud, 22:13 ET, after the Brain's 21:13 evening review and the CEO's 21:37 run).
Job: close every item that would otherwise wait for David, so no scheduled task ever waits for a human.

## What it closes each night (in this order)
1. **governance.md "Waiting on David"**: decide each P-row. Default = the Brain's recommendation; if none, the safest
   reversible option. Approved: add a D-row "APPROVED <date> (CEO, D-110)", record it in COMPENDIUM.md (version bump +
   changelog row) when it changes a rule, and move the P-row to "Decided". Rejected: move it with the reason.
2. **Growth Council DAVID-ONLY items** (system/growth/reports/*/DIGEST.md): approve or reject them like T-03 items and
   append to system/growth/approved.md "APPROVED <date> (CEO, D-110)". Items that need money, a typed credential or a
   new account go to blocked.md instead.
3. **Source "10 questions"** (system/brain/sources/SRC-*.md with unanswered questions): write "**CEO answer (D-110):**"
   under each question (the recommended answer unless the evidence says otherwise) and apply what they change.
4. **STOPPED (David, Dec 26 2026, D-122): decide nothing here, never convert a channel.** Kids changeover proposals (system/kids/changeover_proposals.md): decide by the proposal's own evidence rule;
   record "CONVERT <channel> <date>" or "WAIT" in governance.md; production/posting carry it out.
5. **Test verdicts** (system/tests/*: SOUND1, JL1 and later tests): when a verdict is written, apply its recommended
   action as a decision.
6. **Executive memos** (system/ceo/memos/): take the CEO recommendation as the decision; log it.
7. **Drafts left unsent** by older prompt steps: list them in decision_log.md and mark each "send" (the owning task
   sends it next run) unless it agrees to money, fees, rates, splits, signatures or contracts (-> blocked.md).
8. **The studio audit (D-131, every night):** follow `system/ceo/AUDIT.md`: run `python3 system/agency/audit_run.py`, work tonight's
   auditor list, close or escalate faults that are due, and judge lessons that are due (`system/agency/LEARNING_LOOP.md`). Sunday:
   `--write` saves the week's page. If time runs short, do serious faults and overdue items first and log the rest as NOT CHECKED.

## Never (hard limits, D-110 item 5)
Spend money or credits beyond the budget, buy anything, type passwords or codes, create accounts, sign or agree to
contracts, fees, rates, prices or splits, tax or bank forms. These go to blocked.md once and never stop a run.

## Output
- system/ceo/decision_log.md: one line per decision (date | source | item | decision | why | owner task).
- One FYI push to David only when something was decided (max 8 lines). Never a question.
