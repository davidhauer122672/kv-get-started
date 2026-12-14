# Lead offer playbook: keyword DMs and affiliate clicks (v1, 2026-12-14)
Owner: ck-rev-lead (offers), ck-dis-dm-ops (triggers), ck-rev-leadmagnet (capture), ck-ana-analyst (tracking).
Bound by COMPENDIUM Parts 6-8 and D-039 (#ad in every keyword DM). Keywords, products, links, paid tools, prices and the
email tool stay with David (Part 0.3). No personal data in this public repo: counts only.

## Where we stand (Dec 14)
- Capture points live: IG keyword DMs via EverSell (BROWS, RADIANT on GBL; WINDDOWN, ENERGY on MSL), CEC UNWIND via Meta
  comment-to-message, bio links (GBL Solae stamp; MSL NAD+), FB posts pointing to TikTok.
- Results, last 14 days: 0 keyword comments from real viewers (the only BROWS/RADIANT comments were trigger tests);
  0 Amazon clicks and 0 sales (ViralHunter read Dec 12). The constraint is lead volume, not follow-up.
- Gaps: one-shot DM (no follow-up), no email capture, no per-post click tracking, own product not on sale.

## 1. The DM sequence (Meta rule: we may message only within 24 h of the person's last message)
Every keyword runs the same 4-step shape. Each step that asks for a tap or a reply re-opens the 24 h window.
| Step | When | Message shape | Goal |
|---|---|---|---|
| M1 | instant | Checklist name + button "Send my checklist 📋" (tap = reply) | open the conversation |
| M2 | on tap | Checklist image/link + day-1 step + "Want the shortcut we feature? Reply YES" | qualify intent |
| M3 | on YES | "#ad" + product line + affiliate link (+ doctor line for supplements) + follow line | the offer |
| M4 | ~20 h after their last message, once | "How did day 1 go? Reply 1 = easy, 2 = still tricky" -> tip; one soft re-offer only if they said 2 and never clicked | second chance |
Stop at once on STOP / no / unsubscribe. Never more than one re-offer. No prices, no claims, no first-person use.

### Scripts (rotate wording; variants live in EverSell)
GBL BROWS
- M1: "Here's your 7-Day Soft-Brow Checklist for Women Over 50 💌 Tap below and it's yours." [Send my checklist 📋]
- M2: "<checklist link> Day 1 is the easy one: brush brows up before anything else. Want the 5-second shortcut we feature for filling gaps? Reply YES"
- M3: "#ad Here's the Solae brow stamp we feature (affiliate link): <link> Our videos are AI-generated demos; results vary. Follow @glowandbrowlab for week 2 💌"
- M4: "How did day 1 go? Reply 1 if it was easy, 2 if your brows still look uneven, and we'll send a tip for that."
GBL RADIANT
- M1: "Your 7-Day Glow Checklist for Skin Over 50 is ready ✨" [Send my checklist 📋]
- M2: "<checklist link> Tonight: makeup off before the sofa, moisturizer on damp skin. Curious about the NAD+ we feature? Reply YES"
- M3: "#ad Here's the liposomal NAD+ we feature (affiliate link): <link> Talk to your doctor before starting a supplement. General education, not medical advice."
MSL WINDDOWN
- M1: "Your 7-Night Wind-Down Checklist for Women Over 50 is ready 🌙" [Send my checklist 📋]
- M2: "<checklist link> Night 1: phone on the kitchen counter, lamps only after dinner. Want to see the NAD+ we feature? Reply YES"
- M3: "#ad Here's the NAD+ we feature (affiliate link): <link> Talk to your doctor before starting a supplement. General education, not medical advice."
- M4 (when David's store is live): "Liked the 7 nights? The full 30-Night Wind-Down Plan adds one small step a night, plus a tracker: <store link> General education, not medical advice."
CEC UNWIND (Messenger, Meta Business Suite): same 4 steps; M3 = "#ad Magnesium glycinate we feature (affiliate link): <link> Talk to your doctor before starting a supplement."

## 2. Affiliate clicks (anonymous until captured)
A click on an Amazon/Solae link cannot be followed up; we can only (a) measure it and (b) put a capture step before it.
- Measure: one tracking ID per page + keyword where the program allows (Amazon tracking IDs in Associates/ViralHunter;
  Solae sca_ref per page). Log weekly in revenue_log.csv (link_clicks, sales, commission).
- Capture (phase 2, David's email tool): bio link -> a one-page checklist hub (free checklist + "get week 2 by email" ->
  disclosed product button). Emails live only in the email tool, never in this repo.

## 3. Daily lead desk (scheduled run, 8:51 PM ET)
Counts keyword comments per page/keyword/post (Windsor), checks each got the public "Sent!" reply (trigger health),
flags question-comments ("where?", "link?", "what brand?") for a keyword-invite reply, logs counts to lead_log.csv and
revenue_log.csv, and alerts David only when a trigger failed or a page passes 10 leads/day.

## 4. Volume levers (the real bottleneck)
- Every bottom/middle IG/FB post carries ONE keyword CTA in the first caption line and in the pinned first comment.
- Reply to every product question with the keyword invite ("Comment BROWS and we'll send it 💌").
- Story-free nudges: bio line "Comment BROWS on any post for the free checklist".
- Valentine's push Jan 15-Feb 14 (D-049): keyword posts rise to 1 per channel per day on GBL.
- Own product ($9 MSL 30-night plan) goes into M4 the day David's store link exists.

## 5. Scorecard (Monday)
keyword comments -> DMs sent -> YES replies -> link clicks -> sales -> commission, per page and keyword.
Starting guesses to beat (replace with our own numbers after 100 DMs): 30% YES rate, 40% click rate on M3, 3% purchase rate on clicks.
