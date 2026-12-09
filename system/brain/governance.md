# Coastalkey governance ledger
Rule (D-007): the Brain approves posts. **David approves every governance, SOP, protocol or system change** to
content creation. Each decision gets an ID, a date, who approved it, and its status. The Brain never edits an
APPROVED line. To change one, it proposes a new decision that supersedes it.

## Approved by David (2026-12-08, in chat)
| ID | Decision | Status |
|----|----------|--------|
| D-001 | Revenue: affiliate first, built on the DFY doc's top/middle/bottom funnel posting criteria | APPROVED |
| D-002 | NAD+ placement: MSL = ENERGY; GBL adds NAD+ GLOW next to Solae BROWS | APPROVED |
| D-003 | Fixed, labeled AI cast per page (never claims to use or take a product) | APPROVED (cast members themselves: see D-013) |
| D-004 | Motion references: own or licensed stock only; never competitor clips as motion drivers | APPROVED |
| D-005 | Volume: 24 posts/day in total = 12 top / 9 middle / 3 bottom until new channels exist; Brain asks for a new split then | APPROVED |
| D-007 | Approvals: Brain may approve posts; David approves all governance/SOP/protocol/system changes | APPROVED |
| D-008 | Look and feel: per-page identity (each page has its own style guide) | APPROVED (guides themselves: see D-014) |
| D-009 | Brain rhythm: morning plan + evening review as scheduled tasks | APPROVED |
| D-010 | Production budget: 3,000 Higgsfield credits a month; daily use may vary for the best credit efficiency | APPROVED (replaces "<= 100 credits/day") |
| D-000 | Build the Brain + 50-bot staff; ingest SRC-001 for the NAD+ upgrade; Brain asks 10 questions per source | APPROVED |
| D-006 | Mix 12 top / 9 middle / 3 bottom per day confirmed; per-page split MSL 10 / GBL 10 / CEC 4 (until Dec 28: MSL 11 / GBL 12 / CEC 1) is the working split | APPROVED (mix) · split = Brain's working default; David can change it any time |
| D-011 | Evergreen window: formats with >= 1M views stay usable 60 days after posting (others 21) | APPROVED (formats_check.py) |
| D-012 | Comment-magnet tier: >= 1,000 comments and comments >= 50% of likes = usable for BOTTOM-funnel slots only | APPROVED (formats_check.py tier `top_bottom_only`, qa_check enforces) |
| D-013 | Cast roster in `cast.md` | APPROVED |
| D-014 | Style follows each referenced post: every post copies its reference post's look (setting, light, colours, text style, music, pacing); pages keep only cast, keywords and labels constant | APPROVED as modified by David |
| D-015 | Posting runner + daily production run updated to the 24/day split, 12 hourly slots, 3,000 credits a month, funnel tags; qa_check caps updated | APPROVED |
| D-016 | NAD+ GLOW facts (`nad_upgrade.md` §2) + GLOW keyword DM on GBL Instagram (EverSell, set up by David; GLOW goes live in qa_check once David confirms it works) | APPROVED |
| D-017 | Volume rule: 3 posts per day per channel, each post on one channel only; 9 channels = 27/day; mix 15 top / 9 middle / 3 bottom (bottom on MSL IG, GBL IG, CEC FB); replaces the D-005/D-006 page split from Dec 10 | APPROVED (David, Dec 8 9:20 PM; the funnel placement is the Brain's assumption and David may change it) |
| D-018 | Coastalkey Content Creation Governance Compendium v1.0 (`COMPENDIUM.md`) is the single criteria for all content; it wins over every other file. Mix adjusted so CEC sells on even dates only (1-in-5 #ad cap) and each account's posts are 2 h apart | APPROVED (David, Dec 8 9:23 PM: "All content creation criteria is based on Coastalkey content creation governance compendium") |
| D-019 | The Compendium is a living document: every new or changed rule, skill or content SOP updates it in the same commit (version + changelog); `compendium_check.py` enforces it | APPROVED (David, Dec 8 9:25 PM) |

Note Dec 8: David renamed the D-016 keyword from GLOW to RADIANT and set it up in EverSell; RADIANT added to qa_check KEYWORDS_LIVE.

## Waiting on David
| ID | Proposal | Why | Brain's recommendation |
|----|----------|-----|------------------------|
| D-020 | Comment-reason hooks: every on-screen hook names a pain point first, then the keyword (SRC-003) | Source: "Read caption" alone doesn't earn comments; we have 0 comments on most posts | Approve |
| D-021 | No two near-identical captions on any page in the same 7 days (SRC-003 caption-collision rule) | Protects reach and originality | Approve |
| D-022 | Facebook bottom posts use "Link's in the caption 👇" with the disclosed affiliate link instead of a comment keyword (SRC-003) | Facebook has no keyword DM on MSL/GBL | Approve as a 14-day test |
| D-023 | Centered safe-zone text (hook dead center, captions at the bottom of the safe zone, nothing at edges) vs our upper-third hook (SRC-003) | Conflicts with current craft rule | A/B test 7 days |
| D-024 | Long-form test: 1 post of 1-2:40 min per page per week on IG/FB, skill ck-longform-scripts, inside the 3,000 credits | Course claims higher buying intent; costs more credits | Approve test |
| D-025 | Add Hairline Powder (keyword HAIR) and/or Nail Pen (keyword PEN) to Glow & Brow Lab with EverSell DMs and checklists (SRC-004; skill ck-beauty-product-styles) | Course says they win this month; GBL is our profit page | Decide per product; recommend Hairline Powder first (fits 50+ audience), Nail Pen later |
| P-001 (2026-12-08) | Add a required `funnel` field (top/middle/bottom) to every queue item and make qa_check.py reject items without it | Gate 2 requires a funnel tag, but none of the 13 Dec 8-10 queue items carries one; the evening review has to infer stages (today: 0 bottom posts ran vs 3 in the mix) | Approve: stage results can't be scored reliably without it |
| P-002 (2026-12-08) | Block format M05 (AI-host talking list) in formats_check/qa_check, not just in knowledge.md | MSL_B01 still posted Dec 8 after the Dec 7 retirement: 4 IG views, 12% watch, 75% skip; D01 12v, N01 7v | Approve: hard block stops retired formats re-entering via re-queues |
| P-003 (2026-12-08) | Production run must write credits used per render to the queue item and the ledger | Dec 8 credits were not reported; ledger pace can't be checked (balance 2,722.25 used as baseline) | Approve |
