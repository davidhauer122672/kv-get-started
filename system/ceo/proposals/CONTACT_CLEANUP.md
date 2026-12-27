# Contact details out of the public repository (for the Digital CEO, P-052)
Fault: `ck-ops-lead`, serious, found Dec 27 2026 by `au-system`, due Dec 30. Prepared Dec 27. **Nothing is changed yet: it waits for the Digital CEO's yes.**

## What it does
`contact_cleanup.py` replaces 46 lines in 18 files with labels. It deletes no file and no fact.

| Now | Becomes |
|---|---|
| the Google account used for Flow, ViralHunter and pitches | studio Google account |
| the brokerage mailbox | RT inbox |
| the mailbox the Gmail connector is signed in to | owner inbox |
| the attorney's mailbox for closings | the attorney's closings address |
| a brand's customer care mailbox | customer care address on its site |
| support phone (monetization.md) | on file in Stripe |
| brokerage office phone (Story archive) | on rt-cre.com |
| names of the attorney and staff, only in cre/PLAN.md and cre/CRM.md | the attorney, the attorney's office |

## Who reads these, and does anything break
- No script contains or reads one of these addresses (searched Dec 27: no .py, .js or .html file).
- The CRE lead desk and the CEO evening run have the addresses they need in their own scheduled task text, not from these files.
- Flow: production_model.md and PROGRAM.md tell runs which account should be open. After the change they still say "studio Google
  account (PRO)". The PRO mark in the account menu is the check. The text of the Flow morning videos task was not read for this
  proposal, so look at the first Flow run after the change.
- Tried on a copy of the repository: 46 lines changed, a second search found 0, both JSON files still open, Compendium in sync.

## Do it, after the yes
1. `git pull --ff-only origin media`
2. `python3 system/ceo/proposals/contact_cleanup.py --apply`
3. `python3 system/ceo/proposals/contact_cleanup.py --check && python3 system/brain/compendium_check.py && python3 system/qa_check.py --queue`
4. Commit on its own, push, then `au-system` runs `--check` again and closes the fault.

Undo: `git revert <that commit>`.

## What it does not do
- Old versions stay in the repository's history, where anyone can still read them. Removing them means rewriting history or making the
  repository private. Both are David's choice. Private could stop the video links that posts load from GitHub, so it is not advised now.
- The owner's GitHub name stays; it is part of the repository's address.
- cre/PLAN.md also describes messages with the attorney (dates, questions asked, answers). Labels hide the names, not the content.
  Moving those notes to the CRM folder on David's Mac would be better; the lead desk writes there too, so its task text would change.
- Nothing stops new addresses yet. After the yes, `ca-privacy` can run `--check` in its weekly look.

**Recommendation: yes.** It can be undone, costs nothing and touches no live post.
