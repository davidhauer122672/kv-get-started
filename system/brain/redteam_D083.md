# D-083 Red team integration: 10 questions after the Dec 14 rollback

Sources: the red team audit of the faceless pages (Dec 14, 12 findings), the D-078 to D-082 changes and their rollback
(commit 0ca5438), the follower check at 4:10 PM on Dec 14. David's instruction (Dec 14, 4:18 PM): keep the 27-post /
9-channel schedule static and unchanged, and build the most valuable red-team findings into it, with the focus on
monetization.

Baseline on Dec 14: 228 followers across 9 channels (MSL IG 91, GBL IG 37, MSL FB 65, CEC FB 1, GBL FB 0, MSL TT 2,
GBL TT 0, MSL YT 2, GBL YT 0). Views in the Dec 14 snapshot: GBL IG 11,682 / MSL IG 4,581 / MSL YT 2,373 /
GBL TT 1,333 / MSL FB 1,286 / MSL TT 1,190 / CEC FB 909 / GBL FB 876 / GBL YT 65. Revenue $0, tracked clicks 0.

## 10 questions

1. **What did the rollback teach about how change is made here?**
   Five pivots in one day (D-078 to D-082) changed rules, cast, page names, DMs and scheduled tasks, then all had to be
   undone. Several old states had never been saved, so parts of the rollback were rebuilt from memory, and one
   follower left during the name changes. Lesson: change one variable at a time on top of a stable grid, and save the
   old state (prompt, bio, DM text) in the repo before editing it.
   **Action:** a 14-day rule freeze (no new keywords, cast, page names, agents or decisions except compliance fixes and
   what D-083 lists), and a "save before edit" rule for bios, DM texts and scheduled-task prompts.

2. **Can the 27-post grid survive red-team finding 5, "spread too thin"?**
   Yes, if "thin" is fixed with credits, not slots. The grid stays at 27, but effort follows results. Channels are
   ranked every Monday by follows and keyword DMs per 1,000 views: tier A gets new renders and G5 remakes; tier B gets a
   mix; tier C fills its 3 slots with zero- or low-credit posts (re-cuts of our own winners, carousels, text builds)
   that still meet D-017's "completely different" rule.
   **Action:** channel tiers in Compendium Part 2. Starting tiers: A = GBL IG, MSL IG; B = MSL YT, GBL TT, MSL FB,
   MSL TT; C = CEC FB, GBL FB, GBL YT.

3. **What is the single biggest blocker to revenue?**
   Finding 1: no money path has ever been tested end to end (0 clicks, 0 sales). Volume can't fix that.
   **Action:** every live keyword is tested every Sunday. The Sunday ViralHunter run in David's Chrome checks the
   trigger is on and sent at least one DM in 7 days (EverSell, Meta); the evening review opens every link the DM sends
   and checks the product page loads and the affiliate tag is present. A failed test pauses that keyword's bottom posts and
   swaps in a working keyword the same day. Results go in `system/metrics/money_path.csv`.

4. **Why do views not turn into followers, and what fixes it inside the same 27 posts?**
   Finding 2: GBL IG had about 250,000 views for 37 followers (0.15 per 1,000; target 3). Posts give no reason to
   follow. **Action:** every top and middle post ends on a page-specific follow reason on screen and in the caption
   (a series promise, e.g. MSL "a new bedtime swap every night", GBL "one 30-second brow fix a day", CEC "a calm
   evening idea every night"). Each Instagram page keeps 3 pinned "start here" posts (its 3 best by follows), checked
   every Monday. No extra posts.

5. **Which channel deserves the most attention right now?**
   GBL IG has the reach (the 199,000-view reel) and MSL IG has the only steady follower growth (+1 on Dec 14). Both are
   tier A and both carry the daily bottom post. **Action:** G5 remakes of the 199,000-view reel go to GBL IG first,
   each ending on the follow reason; MSL IG gets the first follow-reason A/B test.

6. **How do we measure without drowning in data?**
   Finding 9: the machine is bigger than the business. **Action:** three numbers per channel, logged every evening in
   `system/metrics/followers.csv`: followers (net change), follows per 1,000 views, keyword DMs or link clicks per
   1,000 views. Revenue and cost per new follower (credits / net follows) are added in the Monday scorecard. A drop of
   one or more followers on any channel is flagged in that night's report.

7. **How does the grid stay safe on platform policy (finding 3)?**
   YouTube won't monetize template-made AI health videos, and Meta cuts reach for unoriginal posts. **Action:** each of
   a channel's 3 daily posts must differ in hook, visual and script (not only text swaps); YouTube Shorts count as reach
   and follow channels, with no YouTube monetization goal; no close copy of another creator's words or footage (Part 6
   already). The innovation-layer log (D-037) is required on every brief.

8. **How do we sell supplements without the AI-persona risk (finding 4)?**
   **Action:** MSL bottom posts lead with the free WINDDOWN habit checklist; the NAD+ line comes second, in the DM, using
   only the approved-facts list, with #ad and the doctor line. No supplement claim leaves that list. The synthetic
   performer tags and AI labels stay on every post. Product mentions never appear in the hook.

9. **What can be built for an owned audience and product without changing the schedule?**
   Findings 6 and 7 need two sign-ins only David can do: Stripe (checkout for the $9 Wind-Down Plan) and per-page
   tracking IDs in Amazon Associates. **Action:** both stay on David's list; once ready, the $9 plan becomes the
   second step in the WINDDOWN DM and tracked links replace untracked ones. Until then nothing new is built.

10. **What would make this plan fail, and what stops it?**
    Rule churn (another same-day pivot), untested links, and spending credits evenly on channels that don't respond.
    **Action:** the freeze (Q1), the weekly money-path test (Q3) and the credit tiers (Q2). The 30-day check on
    Jan 13, 2027: if a channel is still under 1 follow per 1,000 views, its posts become zero-credit re-cuts only. Its
    3 slots stay filled.

## What does not change
27 posts a day, 3 per channel, one channel per post, the slot hours, the funnel mix, the cast, the keywords, page
names and the credit budget (D-010).

## D-092 DM engine (Dec 14, 8:05 PM)
- EverSell triggers "1" and "2" added on Mind & Sleep Lab and Glow & Brow Lab: every duel vote gets a public reply ("Team 1/2 ... Sent you a free gift in your DMs!") and a DM with the free checklist (MSL 7-Night Wind-Down, GBL 7-Day Soft-Brow), a follow ask and "reply ENERGY / BROWS" for the featured product (AI agent then sends the #ad pick). No product link in the opener.
- WINDDOWN and BROWS DMs now end with a follow ask.
- Before this, keyword triggers had 0 comments in 30 days; duel reels collect the "1"/"2" comments.
- Dec 14, 8:20 PM: Meta Business Suite "Comment to message" automations (free) named "Duel vote gift (D-092)", Messenger only (Instagram stays on EverSell): MSL Facebook page on 1 / 2 / WINDDOWN (checklist + follow ask + NAD+ pick marked #ad + doctor line); GBL Facebook page on 1 / 2 / BROWS (checklist + follow ask + Solae brow stamp marked #ad, results vary). Public reply: "Sent you a free gift in Messenger!".
