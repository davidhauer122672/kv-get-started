# Audit team: who checks whom (generated from audit_team.py, do not hand-edit)

David, Dec 27, 2026: "build an audit team for every agent in the Coastalkey Studio ... Coastalkey digital CEO oversees the audit". 3 auditors check 21 agents, each agent once a week. How a finding is handled and who decides: system/ceo/AUDIT.md. Results: system/agency/audits/.

The quality agents (`ck-qac-*`, ck-int-fact-checker, ca-proof, cr-compliance) go on checking pieces. The auditors check whether each agent, those included, does its job.

| auditor | job | agents | night | checked by |
|---|---|---|---|---|
| ⚖️ **KEEL** `au-lead` | Head of Audit | 1 | Sunday | `au-gate` |
| 🚨 **TRIPWIRE** `au-gate` | Quality Gate Auditor | 7 | Thursday | `au-lead` |
| 🧾 **TALLY** `au-number` | Numbers Auditor | 13 | Monday | `au-lead` |

## KEEL (`au-lead`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `dh-ceo` Studio CEO | Does each decision have an owner, proof and a way to undo it, and did anything that belongs to David get decided? | system/ceo/decision_log.md, system/ceo/briefs/ | An approval with no reason, the same item carried over three times, or money, a deletion, an account change or one of David's rules decided without him |

## TRIPWIRE (`au-gate`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `cg-gbl-ig` Glow & Brow Showrunner | Do its picks bring follows as well as views? | follows per 1,000 views | Views up and follows flat for 14 days with no change to the ending |
| `cg-msl-ig` Mind & Sleep Showrunner | Does it track whether night food swaps still win there, and pass that on to the Marketing team? | its reports, handoff/msl_ig.md, Instagram views against the median | The format lost twice and nobody said so (the Marketing team's own calendar is no fault of this agent) |
| `cg-cec-fb` The Catch Showrunner | Was one idea tried this week and measured against the Page's median? | system/growth/reports/, scorecard.md | Seven days of ideas with none tried |
| `ck-pro-video-mgr` Video Maker | How many tries did each usable clip need? | credit ledger, renders kept and thrown away | More than 1.3 tries per usable clip over a week |
| `ck-qac-mgr` Studio Quality Gate | Does the checklist catch a known bad item? | a bad test item in a scratch copy, python3 system/qa_check.py | The bad item passes |
| `ck-dis-pub-mgr` Publisher | Were failed posts retried and logged with the reason? | posts_log.csv error rows | An error row with no second try or no reason |
| `ck-dis-community-mgr` Community Manager | Did real comments get an answer within a day? | comments of the last 3 days | A real question left alone for more than 24 hours |

## TALLY (`au-number`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-brain` Operations and Traffic | Does every Monday grade rest on evidence, and does every PROVEN line become a lesson with an owner and a check? | system/brain/bot_scorecard.md, knowledge.md, system/agency/lessons.json | A grade given to an agent with no evidence, or a PROVEN line older than two days that is missing from the lesson list |
| `ck-int-trend-scout` Research Desk | Did a trend from the last 7 days reach a video while it was still rising? | system/spy/, system/spy/tiktok_trends/, system/spy/adopt_next.md | Trends listed for two weeks and none tried, or a trend with no date |
| `ck-ana-lead` Results Analyst | Do the numbers behind this week's biggest decision hold when read again? | the decision, the source tool | A figure off by more than 5 percent at the same post age |
| `ck-rev-lead` Revenue Manager | Does each offer have a live page, a price and a way to see visits? | offer pages, system/monetization_rulebook.md | An offer nobody can measure, or a price in two versions |
| `cg-david-fb` Growth: David Hauer (personal brand) on Facebook Profile & Stories | Does the advice win followers for our named channels, in David's own voice, with nothing invented? | system/growth/reports/, the last Story | Real estate, construction or job-seeking content in a Story, a still, or words put in David's mouth |
| `cr-hunter` Lead Hunter | Does every lead come from a public source that is named? | system/cre/ process files | A lead with no source, or any cold text or autodial |
| `cr-intake` Intake & Qualification | Is consent on file before a lead moves on? | intake process, counts only | A lead passed on with no consent |
| `cr-router` Lead Router | Did each lead go to one right desk with a reason? | routing log, counts only | A lead at two desks or with no reason |
| `cr-buyers` Buyer Network & Sales | Was each buyer's licence checked on the state site? | buyer list check dates | A buyer with no licence check date |
| `cr-admin` Referral Administration | Is every agreement on an approved form with a status under 14 days old? | status list, counts only | A form nobody approved, or a stale status |
| `cr-analyst` Market Analyst | Is each value a range with a public source and a date? | its last market note | A single exact value, or no source |
| `cr-funnel` Funnel Manager | Does the lead page show the brokerage name and work on a phone? | the live page | Missing brokerage name or a broken form |
| `cr-compliance` Compliance Officer | Would it stop a bad transfer? | one made-up bad case walked through its rules | The bad case gets through |
