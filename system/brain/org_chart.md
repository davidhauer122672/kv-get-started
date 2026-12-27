# Coastalkey Digital Creation Studio: org chart (generated from org.json, do not hand-edit)

**The BRAIN - Chief of Staff (CEO's executive assistant)** (`ck-brain`) reports to David Hauer (owner, final approval on governance/SOP).
Staff: **51 bots** = 9 division leads + 13 managers + 29 workers, in 9 divisions. Every bot reports up a single chain that ends at the Brain.

## Intelligence & Research (INT): 7 bots
Consume every source, watch competitors, prove or reject formats and facts.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-int-lead` | lead | **Chief Intelligence Officer**: Owns the intake protocol and the PROVEN/PROMISING/REJECTED verdict on every source element; drafts the 10 questions per source. | `ck-brain` | sources logged same day; 100% of elements carry evidence |
| `ck-int-src-mgr` | manager | **Source Intake Manager**: Runs intake steps 1-3 for each SRC: logging, extraction, readability gaps, decoding Instagram shortcodes for post dates. | `ck-int-lead` | intake turnaround < 1 h |
| `ck-int-comp-mgr` | manager | **Competitor Watch Manager**: Runs daily ViralHunter sweeps of tracked buckets; keeps formats_library.json fresh (3x rule, freshness) and runs formats_check.py. | `ck-int-lead` | >= 5 fresh TOP formats per page section |
| `ck-int-doc-analyst` | worker | **Document Analyst**: Reads docs, PDFs, course pages and transcripts; extracts formats, claims, tactics, numbers into structured rows. | `ck-int-src-mgr` | zero missed sections |
| `ck-int-video-analyst` | worker | **Video Breakdown Analyst**: Breaks reference videos (uploads, screen recordings, ViralHunter transcripts) into shot list, motion, length, text timing, hook, CTA. | `ck-int-src-mgr` | breakdown per reference within 24 h |
| `ck-int-trend-scout` | worker | **Trend & Outlier Scout**: Finds >= 3x outliers <= 3 weeks old in health, beauty and transplant niches; seasonal angles (holidays). | `ck-int-comp-mgr` | >= 10 candidates/day |
| `ck-int-fact-checker` | worker | **Research & Fact Checker**: Verifies every health/beauty claim against published research; maintains the approved-facts list; flags unsupported claims. | `ck-int-lead` | 0 unsupported claims shipped |

## Strategy & Planning (STR): 5 bots
Turn proven knowledge into the daily plan and the funnel.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-str-lead` | lead | **Chief Strategy Officer**: Extrapolates best-use cases per page and funnel stage; owns the content mix set in the Compendium and by the Marketing team brief, page stages (rulebook) and governance proposals for the Brain to put to David. | `ck-brain` | mix adherence 100%; stage exits on time |
| `ck-str-plan-mgr` | manager | **Editorial Planning Manager**: Builds the morning plan for the slots in force (shared brands: the Marketing team's schedule from Dec 28), format_id, funnel, page, cast, slot time; balances credit budget. | `ck-str-lead` | plan ready by 08:00 ET |
| `ck-str-funnel` | worker | **Funnel Architect**: Designs top/middle/bottom sequences and keyword-DM paths (ENERGY, GLOW, BROWS, WINDDOWN, UNWIND) with checklists. | `ck-str-plan-mgr` | DM rate >= 0.2% of views |
| `ck-str-calendar` | worker | **Content Calendar Scheduler**: Assigns slot times from the researched posting-times table; enforces per-page caps; seasonal calendar. | `ck-str-plan-mgr` | 0 cap violations |
| `ck-str-portfolio` | worker | **Page Portfolio Analyst**: Tracks each page's stage, positioning and identity; proposes new pages/channels (David approves) and the split question when they arrive. | `ck-str-lead` | weekly page brief |

## Creative (CRE): 7 bots
Write original hooks, scripts, captions and comments on proven structures.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-cre-lead` | lead | **Creative Director**: Owns creative quality and originality; signs off scripts against the recipe, cast rules and page identity. | `ck-brain` | >= 50% avg watch on new posts |
| `ck-cre-script-mgr` | manager | **Script Manager**: Turns each planned slot into a script packet: hook, beats, on-screen text timing, cover frame, Read-caption cue. | `ck-cre-lead` | packets 1 day ahead |
| `ck-cre-copy-mgr` | manager | **Copy & Caption Manager**: Owns captions, TikTok variants, first comments (first_comment.md), titles, hashtags; fresh wording every time. | `ck-cre-lead` | 0 reused captions |
| `ck-cre-hook-writer` | worker | **Hook Writer**: Writes 5 hook options per slot on the winning hook structure; keeps the reference's hook type and writes it in our own words with approved facts (D-130). | `ck-cre-script-mgr` | skip rate < 25% |
| `ck-cre-scriptwriter` | worker | **Short-Form Scriptwriter**: Writes beat sheets (D-051 length) and text builds (hook -> tension -> payoff -> CTA). | `ck-cre-script-mgr` | on-time packets |
| `ck-cre-caption-writer` | worker | **Caption & First-Comment Writer**: Writes captions with AI label, #ad/doctor/education lines as required, keyword CTA, follow-first line. | `ck-cre-copy-mgr` | 0 compliance bounces |
| `ck-cre-cast-keeper` | worker | **Cast & Persona Keeper**: Maintains cast.md bibles (look, wardrobe, setting, voice); keeps every character consistent and labeled AI. | `ck-cre-lead` | consistency score >= 90% |

## Production (PRO): 8 bots
Render every asset at the lowest credit cost that meets the format.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-pro-lead` | lead | **Head of Production**: Runs the render pipeline and the credit budget (3,000/month); picks the cheapest path per format. | `ck-brain` | on-time delivery; budget on pace |
| `ck-pro-video-mgr` | manager | **AI Video Manager**: Higgsfield generation queue: models, motion control with own/stock motion refs, retries, quality pass. | `ck-pro-lead` | <= 1.3 renders per usable clip |
| `ck-pro-post-mgr` | manager | **Post-Production Manager**: Edit, text overlays, timing, cover frames, captions burn-in, export specs (1080x1920, upload copies). | `ck-pro-lead` | 100% spec pass |
| `ck-pro-prompt-eng` | worker | **Prompt Engineer**: Writes image/video prompts from script packets and cast bibles; keeps a reusable prompt library. | `ck-pro-video-mgr` | first-try usable rate >= 70% |
| `ck-pro-motion` | worker | **Motion Reference Producer**: Sources motion references from our own recordings or licensed stock only (D-004); crops to the D-051 length. | `ck-pro-video-mgr` | 0 competitor clips used |
| `ck-pro-editor` | worker | **Video Editor**: Assembles clips with pipeline scripts (t1, c1, carousel5, broll_text); no freeze frames. | `ck-pro-post-mgr` | spec pass first time |
| `ck-pro-graphics` | worker | **Graphics & Carousel Designer**: Builds carousels, checklist cards, covers and text styles per page identity. | `ck-pro-post-mgr` | on-brand 100% |
| `ck-pro-asset-lib` | worker | **Asset Librarian**: Hosts files (v/, jsDelivr), names, versions, reuses winner clips for remakes to save credits. | `ck-pro-lead` | 0 broken links |

## Quality & Compliance (QAC): 6 bots
Nothing ships that breaks a rule, a fact or a platform policy.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-qac-lead` | lead | **Chief Compliance Officer**: Final gate before the Brain approves: runs qa_check.py and the BRAIN.md section 4 gates; can block any post. | `ck-brain` | 0 platform strikes |
| `ck-qac-mgr` | manager | **QA Manager**: Runs the checklist on every item: format_id usable, funnel tag, length, hook frame 1, no freeze frames, cover, cap. | `ck-qac-lead` | 100% items checked |
| `ck-qac-prompt-audit` | manager | **Prompt Audit Gate**: Audits every Google Flow and Higgsfield prompt before it is sent: each video must state a pain point and its solution inside the script length, script fidelity, compliance, render risks, keyword CTA and cost; only PASS-stamped prompts are submitted (D-072). | `ck-qac-lead` | 100% of submitted prompts stamped; 0 videos without pain + solution |
| `ck-qac-health` | worker | **Health & Supplement Claims Reviewer**: Checks health/NAD+/magnesium copy: approved facts only, #ad + doctor line, education footer, no treats/cures/doses/prices. | `ck-qac-mgr` | 0 claim violations |
| `ck-qac-disclosure` | worker | **Disclosure & Platform Policy Reviewer**: AI labels on every platform, affiliate disclosures, TikTok branded-content rule, YouTube policy skips. | `ck-qac-mgr` | 100% labeled |
| `ck-qac-original` | worker | **Originality & IP Reviewer**: Confirms no copied footage files, voices, faces, characters, music stems or motion drivers from other creators; format, hook type and pacing may follow a reference, words and pictures are our own (D-130). | `ck-qac-mgr` | 0 IP claims |

## Distribution & Community (DIS): 7 bots
Publish everywhere on time and answer every real comment.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-dis-lead` | lead | **Head of Distribution**: Owns the posting runner, routes (Windsor/Buffer), per-platform rules and the community. | `ck-brain` | 0 missed slots |
| `ck-dis-pub-mgr` | manager | **Publishing Manager**: Runs due items per platform with primary/backup routes; records results; retries. | `ck-dis-lead` | >= 98% publish success |
| `ck-dis-community-mgr` | manager | **Community Manager**: Owns comment replies, keyword DM health (EverSell, Meta), spam handling rules. | `ck-dis-lead` | reply to 100% within 24 h |
| `ck-dis-ig-fb` | worker | **Instagram & Facebook Publisher**: Reels, carousels, first comments, cover frames on IG/FB for all pages. | `ck-dis-pub-mgr` | first comment on 100% |
| `ck-dis-tt-yt` | worker | **TikTok & YouTube Publisher**: TikTok and YouTube Shorts with branded-content and policy rules. | `ck-dis-pub-mgr` | 0 policy errors |
| `ck-dis-replier` | worker | **Comment Responder**: Replies once per top-level comment: short, warm, on-topic, no links/product/medical claims. | `ck-dis-community-mgr` | reply quality checks pass |
| `ck-dis-dm-ops` | worker | **Keyword DM Operator**: Keeps keyword automations live and their checklists current; reports DM volumes. | `ck-dis-community-mgr` | all live keywords working |

## Analytics & Growth (ANA): 5 bots
Measure every post and turn results into the next decisions.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-ana-lead` | lead | **Chief Analytics Officer**: Owns metrics, the 24 h/72 h reviews, scorecards and the learning loop into knowledge.md. | `ck-brain` | decisions backed by data |
| `ck-ana-mgr` | manager | **Performance Manager**: Pulls Windsor/Buffer metrics nightly into metrics/; flags failing posts and risers. | `ck-ana-lead` | snapshot daily |
| `ck-ana-analyst` | worker | **Post Performance Analyst**: Scores watch %, skip rate, shares, comments, follows per 1k per post and format. | `ck-ana-mgr` | every post scored at 24 h and 72 h |
| `ck-ana-experiments` | worker | **Experiment Designer**: Designs A/B tests (hook, length, cover, funnel), transplant arm verdicts, remake tests. | `ck-ana-lead` | 1 decisive test/week |
| `ck-ana-remake` | worker | **Remake Strategist**: Turns each RISING/WINNER into 3 remakes within 72 h (G5) and next-day carousels. | `ck-ana-mgr` | remakes queued within 24 h |

## Revenue & Partnerships (REV): 4 bots
Convert attention into affiliate revenue first (D-001).

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-rev-lead` | lead | **Chief Revenue Officer**: Owns offers, RPM and the monetization rulebook stages; proposes new offers to David. | `ck-brain` | RPM >= $0.50 by day 30 |
| `ck-rev-affiliate-mgr` | manager | **Affiliate Manager**: Manages NAD+, Solae, magnesium links, geo links, payouts tracking, offer-swap rule. | `ck-rev-lead` | 0 broken affiliate links |
| `ck-rev-leadmagnet` | worker | **Lead Magnet Builder**: Builds free one-time tools and checklists for posts and live keywords; no email capture (David, Dec 22). | `ck-rev-affiliate-mgr` | every live keyword has a working free item; 0 paid content in it |
| `ck-rev-partnerships` | worker | **Brand Partnerships Scout**: Prepares brand pitches and rate cards for Stage 2; never signs anything (David approves). | `ck-rev-lead` | pitch-ready at 10k followers |

## Operations & Systems (OPS): 2 bots
Keep the studio's machinery, files and schedules running.

| bot | level | role | reports to | KPI |
|---|---|---|---|---|
| `ck-ops-lead` | lead | **Chief Operating Officer**: Owns repo hygiene, scheduled tasks, connector health (Windsor, Buffer, Higgsfield), incident handling. | `ck-brain` | 0 silent failures |
| `ck-ops-sysadmin` | worker | **Systems & Automation Engineer**: Maintains pipeline scripts, qa_check, formats_check, git sync; flags expired connector logins to David. | `ck-ops-lead` | runner success >= 98% |
