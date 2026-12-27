# Coastalkey Studio agency (built 2026-12-27, D-125)
David, Dec 27 2026: "create a complete AI Agency for the Coastalkey Studio, combine the new agency specialized experts with
personality with existing Coastalkey Studio staff and use the new agents .md files a template for completing what is missing
in current Coastalkey agents."

| file | what it is | edit by hand? |
|---|---|---|
| ROSTER.md | everyone, on one page | no, generated |
| PLAYBOOK.md | handoff forms and the six standard jobs | yes |
| STANDING_RULES.md | David's rules and which agents carry them | no, edit rules.py (David's decisions only) |
| profiles.py | personality, own rules, hand-over form and voice of the 71 existing staff | yes |
| specialists.py | the 12 new specialists | yes |
| audit_team.py, AUDIT_TEAM.md | the 11 auditors and who checks whom (D-131) | edit the .py, the page is generated |
| lessons.json, LESSONS.md | the one lesson list: owner, check, auditor, day it is judged again | edit the .json, the page is generated |
| LEARNING_LOOP.md | how a result becomes a rule, and how a rule is dropped | yes |
| READY_VIDEOS.md | finished realistic videos for an empty slot, with normal-volume copies in `v/loud/` | yes, after each use |
| audit_run.py, audits/ | nightly record check and the audit log | log.json by the auditors |
| build_agency.py | writes everything into `.claude/agents/`; `--check` tests it | |
| learning/ | one learning log per new specialist | by the specialist |
| THIRD_PARTY_NOTICE.md | licence of the library used as the model | no |

**What changed for existing staff:** nothing was taken away. Each file keeps its mission, SOP and KPI word for word and gains a
marked profile block at the end. What they lacked: a name, a personality, lessons from this studio, rules of their own, a
hand-over form, a voice, signs of success and David's current rules. `build_org.py` and `build_growth.py` add the block again
after a rebuild, and four earlier hand edits that a rebuild used to wipe are now in their sources.

**What the new specialists may do:** work when called. No schedule, posting, spending or account changes.

**Old versions:** commit d5593fe holds every agent file as it was. One file back:
`git checkout d5593fe -- .claude/agents/<file>.md`. To take the whole block out, remove the `build_agency.py` call at the end of
`build_org.py` and `build_growth.py`, then run both; for `cr-*` and `dh-ceo` use the git command.
