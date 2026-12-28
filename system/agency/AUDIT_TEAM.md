# Audit team: who checks whom (generated from audit_team.py, do not hand-edit)

David, Dec 27, 2026: "build an audit team for every agent in the Coastalkey Studio ... Coastalkey digital CEO oversees the audit". 11 auditors check 83 agents, each agent once a week. How a finding is handled and who decides: system/ceo/AUDIT.md. Results: system/agency/audits/.

The quality agents (`ck-qac-*`, ck-int-fact-checker, ca-proof, cr-compliance) go on checking pieces. The auditors check whether each agent, those included, does its job.

| auditor | job | agents | night | checked by |
|---|---|---|---|---|
| ⚖️ **KEEL** `au-lead` | Head of Audit | 1 | Sunday | `au-gate` |
| 🧭 **SEXTANT** `au-source` | Research Auditor | 7 | Tuesday | `au-lead` |
| 🪴 **TRELLIS** `au-plan` | Planning & Series Auditor | 7 | Tuesday | `au-lead` |
| 🖍️ **REDLINE** `au-story` | Story & Words Auditor | 9 | Wednesday | `au-lead` |
| 🔎 **LOUPE** `au-build` | Video Craft Auditor | 11 | Thursday | `au-lead` |
| 🚨 **TRIPWIRE** `au-gate` | Quality Gate Auditor | 8 | Friday | `au-lead` |
| 🛳️ **PORTHOLE** `au-reach` | Publishing & Community Auditor | 8 | Friday | `au-lead` |
| 📏 **YARDSTICK** `au-growth` | Channel Growth Auditor | 10 | Wednesday | `au-lead` |
| 🧾 **TALLY** `au-number` | Numbers Auditor | 6 | Monday | `au-lead` |
| 🪙 **SCALES** `au-money` | Money & Lead Desk Auditor | 14 | Monday | `au-lead` |
| 🔌 **CIRCUIT** `au-system` | Systems & Lessons Auditor | 2 | Saturday | `au-lead` |

## KEEL (`au-lead`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `dh-ceo` Studio CEO | Does each decision have an owner, proof and a way to undo it, and did anything that belongs to David get decided? | system/ceo/decision_log.md, system/ceo/briefs/ | An approval with no reason, the same item carried over three times, or money, a deletion, an account change or one of David's rules decided without him |

## SEXTANT (`au-source`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-int-lead` Chief Intelligence Officer | Does every verdict on a source rest on something you can open? | system/brain/sources/, system/brain/knowledge.md | A PROVEN verdict with only the source's own claim behind it |
| `ck-int-src-mgr` Source Intake Manager | Is every new source logged once, with no doubles? | system/brain/sources/, known_index.py | The same reel or lesson logged twice, or a new source missing after a day |
| `ck-int-comp-mgr` Competitor Watch Manager | Are the references in the format library young enough and above 3 times normal views? | system/formats_library.json, python3 system/formats_check.py | A usable format whose reference is cold or cannot be opened |
| `ck-int-doc-analyst` Document Analyst | Pick one document: did the notes catch every method in it? | the newest SRC file and its source | A method in the source that the notes skip without saying so |
| `ck-int-video-analyst` Video Breakdown Analyst | Watch one reference: do the shot times and hook in the breakdown match? | system/viral/, the reference link | Shot times off by more than a second, or a guess written as seen |
| `ck-int-trend-scout` Trend & Outlier Scout | Did a trend from the last 7 days reach a video while it was still rising? | system/spy/, system/spy/tiktok_trends/, system/spy/adopt_next.md | Trends listed for two weeks and none tried, or a trend with no date |
| `ck-int-fact-checker` Research & Fact Checker | Take three claims it checked in our own posts: does the approved-facts source say the same? | approved facts list, live captions | A claim stronger than its source, or a claim with no source |

## TRELLIS (`au-plan`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-str-lead` Chief Strategy Officer | Did the week's mix follow what the numbers said last week? | scoreboard, daily_plan.md, knowledge.md | More of a format the numbers rejected |
| `ck-str-plan-mgr` Editorial Planning Manager | Was the plan ready, and does each item name its reference and its goal? | system/brain/daily_plan.md | An item with no reference or no goal, or a plan that arrives after production starts |
| `ck-str-portfolio` Page Portfolio Analyst | Does each channel have a current stage and a clear reason to exist? | system/channels/, page_identity.md | A channel with 14 days of no growth and no written decision |
| `ck-str-funnel` Funnel Architect | Follow one post to its offer as a viewer: does every step work? | the live post, the offer page, checklists/urls.json | A dead step, a keyword that is not live, or a promise the next step does not keep |
| `ck-str-calendar` Content Calendar Scheduler | Were all our own posts inside 6 PM to 6 AM ET, with no two teams in one slot? | posts_log.csv, Buffer | One of our posts outside the hours, or a double booking we caused (extra posts of Dec 27 were allowed by David) |
| `ca-traffic` Schedule & Handoff Controller | Did each handoff between teams arrive and get an answer? | system/growth/handoff/, system/growth_room/handoff/ | A finished piece nobody picked up in 3 days |
| `ca-showrunner` Series Showrunner | Does each episode give a reason to see the next one, and do follows show it? | series captions, follows per 1,000 views | Three episodes in a row under 1 follow per 1,000 views with no change to the ending |

## REDLINE (`au-story`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-cre-lead` Creative Director | Is approved work holding people better than last month's? | average share watched, new posts against older ones | Approved pieces under the channel median three times in a row |
| `ck-cre-script-mgr` Script Manager | Are script packets complete and on time: hook, beats, on-screen words, ending? | script packets, production log | Production has to guess a missing part |
| `ck-cre-copy-mgr` Copy & Caption Manager | Is each of its captions new, correct and right for its platform? | last 10 captions of our own | A reused caption, a wrong link line, or a missing required line |
| `ck-cre-hook-writer` Hook Writer | Do five recent hooks keep more people past 3 seconds than the channel median? | skip rate or 3-second hold by post | Skip rate above the median on three of five |
| `ck-cre-scriptwriter` Short-Form Scriptwriter | Does the script hold one idea with the payoff early, in our own words? | last 5 scripts, STUDIO_REVIEW.md | Two ideas, a warm-up, or wording lifted from the reference |
| `ck-cre-caption-writer` Caption & First-Comment Writer | Does the caption add something and ask for one thing? | last 10 captions of our own, comments per 1,000 views | Two asks, no AI label, or an ask nobody answered in 10 posts |
| `ck-cre-cast-keeper` Cast & Persona Keeper | Is each host the same person in the last five videos? | stills of five videos next to the reference picture | Face, voice, age or room changes without a note |
| `ca-brand` Brand Guardian | Would a stranger know three of our posts belong together? | covers and first frames of the last 9 posts per page | Two looks or two promises on one page |
| `ca-listener` Viewer Voice Listener | Did real viewer words shape a video this week? | its reports, the week's scripts | A report with no quote from a real comment, or advice nobody could use |

## LOUPE (`au-build`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-pro-lead` Head of Production | Were finished files ready before their slot, inside the credit budget? | production log, credit ledger | A missed slot or credits used with no video to show |
| `ck-pro-video-mgr` AI Video Manager | How many tries did each usable clip need? | credit ledger, renders kept and thrown away | More than 1.3 tries per usable clip over a week |
| `ck-pro-post-mgr` Post-Production Manager | Do three finished files pass the file check with no FIX line? | python3 system/agency/video_check.py FILE | Any FIX line on a file that was sent out as done |
| `ck-pro-prompt-eng` Prompt Engineer | Do prompts give a usable clip the first time? | prompt packets, first-try results | Under 70 percent usable first tries, or the same fault prompted again |
| `ck-pro-motion` Motion Reference Producer | Can we show the right to every motion reference? | motion reference list | A driver from another creator's video |
| `ck-pro-editor` Video Editor | Does the picture change every 3 to 4 seconds and do captions stay clear of faces and buttons? | three finished files at phone size, muted | A held shot over 4 seconds, text on a face, or a cut word |
| `ck-pro-graphics` Graphics & Carousel Designer | Can the cover and on-screen text be read on a phone at arm's length? | covers at 360 px wide | Text you must zoom in to read, or more than one style on a page |
| `ck-pro-asset-lib` Asset Librarian | Can any posted file be found again in one minute? | v/, posts_log.csv file names | A posted video with no file, or two files with one name |
| `ca-short-cut` Seven-Second Cut Specialist | Is each cut 7.0 to 8.0 seconds and does it finish better than its source? | video_check.py --gbl-tiktok, TikTok completion | A length outside the range, or no gain after four posts |
| `ca-sound` Sound & Voice Engineer | Do spoken words match the script and is the level near -14 LUFS? | transcript, ebur128 measure | A changed or missing word, or a file more than 2 LUFS off |
| `ca-true-look` AI Picture & Body Inspector | Look at a passed clip frame by frame: did it miss a hand, face or object fault? | one passed clip at 2 frames a second | A fault a viewer would notice in a passed clip |

## TRIPWIRE (`au-gate`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-qac-lead` Chief Compliance Officer | Did anything it approved reach a channel and break a gate rule? | up to five live posts it approved, against BRAIN.md section 4 | One live post it approved that breaks a rule |
| `ck-qac-mgr` QA Manager | Does the checklist catch a known bad item? | a bad test item in a scratch copy, python3 system/qa_check.py | The bad item passes |
| `ck-qac-health` Health & Supplement Claims Reviewer | Are health lines on five posts it checked careful, true and labelled? | live captions, approved facts | A cure, dose, result promise or missing education line |
| `ck-qac-disclosure` Disclosure & Platform Policy Reviewer | Is the AI label on and readable for the whole video, on every platform, in posts it checked? | up to five of them and their platform label | A missing label, or an affiliate link with no #ad |
| `ck-qac-original` Originality & IP Reviewer | Set a script beside its reference: are words, pictures and characters ours? | script and reference of two recent Studio videos | A copied sentence, clip, voice or character |
| `ck-qac-prompt-audit` Prompt Audit Gate | Did every paid generation carry a PASS stamp first? | system/prompt_audit/stamps/, credit ledger | Credits used on a prompt with no stamp |
| `ca-privacy` Privacy & Public Repository Guard | Search the newest 20 commits: is there personal, sales or private data? | git log -p, public files | One name, address, private link or sales figure it did not report |
| `ca-proof` Live Post Verifier | Recheck three posts it called live: are they live, right and complete? | the live posts | One "live" post that is missing, wrong or on the wrong channel |

## PORTHOLE (`au-reach`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-dis-lead` Head of Distribution | Did every due piece of ours go out once, on the right channel? | posts_log.csv against Buffer | A missing, double or wrong-channel post |
| `ck-dis-pub-mgr` Publishing Manager | Were failed posts retried and logged with the reason? | posts_log.csv error rows | An error row with no second try or no reason |
| `ck-dis-ig-fb` Instagram & Facebook Publisher | Do the Facebook posts it made all show a character on video, and do its Instagram captions say "second link in our bio" or type the plan address? | its last 5 posts on each | A still on Facebook, or only "link in our bio" for the plan, without "second" |
| `ck-dis-tt-yt` TikTok & YouTube Publisher | Were its Glow & Brow Lab TikToks 7 to 8 seconds, and is the AI setting on for each of its YouTube Shorts? | its own posts: Buffer lengths, isAiGenerated | A longer file on that TikTok, or the AI setting off |
| `ck-dis-community-mgr` Community Manager | Did real comments get an answer within a day? | comments of the last 3 days | A real question left alone for more than 24 hours |
| `ck-dis-replier` Comment Responder | Do ten replies sound human, kind and different from each other? | last 10 replies | Two replies with the same wording, a link, or health advice |
| `ck-dis-dm-ops` Keyword DM Operator | Does each live keyword send the right free item, and never a paid plan? | system/dm/dm_log.csv, checklists/urls.json | A dead keyword, a wrong item, or a paid plan sent free |
| `ca-search` Search & YouTube Packaging Specialist | Do people find the videos it packaged through search or suggestion? | YouTube traffic sources, title before and after | No change in search views after four packaged videos |

## YARDSTICK (`au-growth`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `cg-cec-fb` Growth: Calm Evening Club on Facebook Page | Was one idea tried this week and measured against the Page's median? | system/growth/reports/, scorecard.md | Seven days of ideas with none tried |
| `cg-david-fb` Growth: David Hauer (personal brand) on Facebook Profile & Stories | Does the advice win followers for our named channels, in David's own voice, with nothing invented? | system/growth/reports/, the last Story | Real estate, construction or job-seeking content in a Story, a still, or words put in David's mouth |
| `cg-gbl-fb` Growth: Glow & Brow Lab on Facebook Page | Did its avatar videos beat the Page's own median plays? | scorecard.md, Facebook plays | Two weeks under median with the same advice repeated |
| `cg-gbl-ig` Growth: Glow & Brow Lab on Instagram | Do its picks bring follows as well as views? | follows per 1,000 views | Views up and follows flat for 14 days with no change to the ending |
| `cg-gbl-tt` Growth: Glow & Brow Lab on TikTok | Is it judging the 7 to 8 second test fairly and on the main measure? | completion by post, STUDIO_REVIEW.md | A completion winner named before 4 posts a side and 200 views each |
| `cg-gbl-yt` Growth: Glow & Brow Lab on YouTube | Is it leaving the stopped channel alone? | its last reports | Any request to make or post for the stopped channel |
| `cg-msl-fb` Growth: Mind & Sleep Lab on Facebook Page | Which of its ideas went live, and what did each change? | approved.md, Facebook plays | Approved ideas with no result written after 7 days |
| `cg-msl-ig` Growth: Mind & Sleep Lab on Instagram | Does it track whether night food swaps still win there, and pass that on to the Marketing team? | its reports, handoff/msl_ig.md, Instagram views against the median | The format lost twice and nobody said so (the Marketing team's own calendar is no fault of this agent) |
| `cg-msl-tt` Growth: Mind & Sleep Lab on TikTok | Does it say plainly when TikTok numbers cannot be read? | its reports, Windsor | A zero reported where the reading failed |
| `cg-msl-yt` Growth: Mind & Sleep Lab on YouTube | Are movement Shorts still ahead, counted apart from Psalms? | YouTube views and subscribers per Short | Psalms counted in the movement test, or no reading by the verdict date |

## TALLY (`au-number`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-brain` The BRAIN - Chief of Staff (CEO's executive assistant) | Does every Monday grade rest on evidence, and does every PROVEN line become a lesson with an owner and a check? | system/brain/bot_scorecard.md, knowledge.md, system/agency/lessons.json | A grade given to an agent with no evidence, or a PROVEN line older than two days that is missing from the lesson list |
| `ck-ana-lead` Chief Analytics Officer | Do the numbers behind this week's biggest decision hold when read again? | the decision, the source tool | A figure off by more than 5 percent at the same post age |
| `ck-ana-mgr` Performance Manager | Were all channels read, and is every gap marked "unknown"? | system/metrics/ | A missing day, or a failed reading saved as 0 |
| `ck-ana-analyst` Post Performance Analyst | Does each reason for a good or bad post fit more than one post? | its last 3 reviews | A cause named from a single post |
| `ck-ana-experiments` Experiment Designer | Did each test change one thing, with the rule for winning written first? | system/tests/, system/growth_room/TESTS.md | Two changes at once, or a win rule written after the result |
| `ck-ana-remake` Remake Strategist | Did remakes of winners beat the channel median? | remakes against their source | Three remakes in a row under the median |

## SCALES (`au-money`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-rev-lead` Chief Revenue Officer | Does each offer have a live page, a price and a way to see visits? | offer pages, system/monetization_rulebook.md | An offer nobody can measure, or a price in two versions |
| `ck-rev-affiliate-mgr` Affiliate Manager | Do all affiliate links work and carry the ad line? | links in live captions | A dead link or a missing ad line |
| `ck-rev-leadmagnet` Lead Magnet Builder | Is each free item truly free, useful alone, and no copy of a paid plan? | system/checklists/ | Paid content in a free item, or a request for an email address |
| `ck-rev-partnerships` Brand Partnerships Scout | Do brand pitches use current, true numbers and stay unsent until allowed? | system/brand_pitch.md | An old or rounded-up number, or a rate promised |
| `ca-offer` Offer & Sales Page Architect | Does the page answer the buyer's first three questions on a phone? | the live page at phone size | The price or what you get is not visible early |
| `ca-treasurer` Studio Treasurer | Do its credit totals match the tool balance? | its last sheet, the balance | A gap of more than 5 percent with no explanation |
| `cr-hunter` Lead Hunter | Does every lead come from a public source that is named? | system/cre/ process files | A lead with no source, or any cold text or autodial |
| `cr-intake` Intake & Qualification | Is consent on file before a lead moves on? | intake process, counts only | A lead passed on with no consent |
| `cr-router` Lead Router | Did each lead go to one right desk with a reason? | routing log, counts only | A lead at two desks or with no reason |
| `cr-buyers` Buyer Network & Sales | Was each buyer's licence checked on the state site? | buyer list check dates | A buyer with no licence check date |
| `cr-admin` Referral Administration | Is every agreement on an approved form with a status under 14 days old? | status list, counts only | A form nobody approved, or a stale status |
| `cr-analyst` Market Analyst | Is each value a range with a public source and a date? | its last market note | A single exact value, or no source |
| `cr-funnel` Funnel Manager | Does the lead page show the brokerage name and work on a phone? | the live page | Missing brokerage name or a broken form |
| `cr-compliance` Compliance Officer | Would it stop a bad transfer? | one made-up bad case walked through its rules | The bad case gets through |

## CIRCUIT (`au-system`)
| agent | question | where to look | failing looks like this |
|---|---|---|---|
| `ck-ops-lead` Chief Operating Officer | Did every scheduled run finish, and was each failure followed up? | last run of each task, git log | A failed or missing run nobody mentioned within a day |
| `ck-ops-sysadmin` Systems & Automation Engineer | Do all checks pass on a clean copy of the repository? | compendium_check.py, build_agency.py --check, qa_check.py | A failing check left overnight, or a script that needs a hand fix each run |
