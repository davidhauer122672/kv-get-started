# Free checklists sent by the keyword DM (G4)
Each checklist = 1 portrait image (1080x1350, brand colors, AI label) + short text. The last line is the
disclosed affiliate line. Files hosted with `pipeline.py host`; URLs go in the DM automation.
- GBL  BROWS -> "7-day soft brow checklist" ... last line: "#ad Want a quick stamp shortcut? Solae brow stamp (affiliate link): <link>"
- MSL  WINDDOWN -> "7-night wind-down list" ... last line: "#ad Curious about NAD+? (affiliate link): <link> Talk to your doctor before starting a supplement."
- CEC  UNWIND -> "Calm evening checklist" ... last line: "#ad Magnesium glycinate (affiliate link): <link> Talk to your doctor before starting a supplement."
MAGIC names (D-031, SRC-006). APPLIED Dec 12 2026: all 6 images rebuilt at the same URLs with these titles and the
"Follow @<page> for week 2" ending (configs in system/checklists/configs/); DM opening lines updated to match:
- BROWS: "The 7-Day Soft-Brow Checklist for Women Over 50"
- RADIANT: "The 7-Day Glow Checklist for Skin Over 50"
- HAIRLINE: "The 7-Day Hairline Checklist for a Fuller-Looking Part" (look only, no growth claims)
- NAILPEN: "The 7-Day Easy Nails Checklist for Women Over 50"
- WINDDOWN: "The 7-Night Wind-Down Checklist for Women Over 50"
- UNWIND: "The 7-Night Calm Evening Checklist"
Ending: one easy ask for more. Until a "week 2" DM trigger passes a test, the line is "Follow @<page> for week 2 💌".
Health checklists end "General education, not medical advice." Never claim treats/cures/reverses/prevents.

## DM automation status (production and posting MUST check this before offering a keyword)
- GBL BROWS: LIVE (EverSell, Instagram) — currently sends the Solae link. Checklist image is ready: https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_BROWS_7day.jpg (Dec 7). David: add it to the BROWS DM (checklist first, then the disclosed affiliate line).
- MSL WINDDOWN: LIVE (EverSell, Instagram, Dec 7). Sends the 7-night wind-down list + disclosed NAD+ link.
  (SLEEP was rejected: it is inside the @mindandsleep.lab handle, so every tag would trigger it. NIGHT fires on "tonight".)
- CEC UNWIND: LIVE (Meta Business Suite "Comment to message", Messenger, Facebook Page, Dec 7). Sends the calm evening
  checklist + disclosed magnesium glycinate link. (CALM was rejected: it is inside the page name and everyday comments.)
- Older keyword triggers still on in EverSell MSL: ENERGY (NAD+), CALM (magnesium) — keep, but new posts use WINDDOWN.

- GBL RADIANT (NAD+ GLOW angle): LIVE (EverSell, Instagram @glowandbrowlab, Dec 8). David renamed the keyword from GLOW to
  RADIANT (GLOW stays the name of the NAD+ skin angle; captions offer "comment RADIANT"). Trigger on, any post; public reply
  "Sent! Check your DMs 💌"; opening DM = 7-day glow checklist
  https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_GLOW_7day.jpg + "#ad Curious about
  NAD+? Here's the liposomal NAD+ we feature (affiliate link): <link> Talk to your doctor before starting a supplement.
  General education, not medical advice." EverSell has no "require follow first" setting, so that is not on.
  Tested Dec 8 9:02 PM: comment "radiant" got the public reply in 14 s and EverSell sent the opening DM (1 sent).
  Note: the first test (8:56 PM, "RADIANT") got nothing; the second worked. Test from an account that has not commented before.

- GBL HAIRLINE (Hairline Powder, D-025): EverSell trigger ON Dec 8 (public reply "Sent! Check your DMs 💌"); LIVE Dec 14: DM test passed (comment on a GBL IG post -> checklist + #ad link DM within ~1 min). Checklist:
  https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_HAIR_7day.jpg
  Link: https://solaecosmetics.com/products/powder?sca_ref=12913817.EbBSHOpNql
- GBL NAILPEN (Nail Pen Bundle, D-025): EverSell trigger ON Dec 8 (public reply "Sent! Check your DMs 💅"); LIVE Dec 14: DM test passed (comment on a GBL IG post -> checklist + #ad link DM within ~1 min). Checklist:
  https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_PEN_7day.jpg
  Link: https://solaecosmetics.com/products/pen?sca_ref=12913817.EbBSHOpNql

## Dec 14 2026 ask-first update (ck-dis-dm-ops, D-039 kept)
WINDDOWN, ENERGY (MSL) and BROWS (GBL, all 3 versions) now send the checklist + one step + "Reply YES" first; the EverSell
"When they reply, send" step sends the product with "#ad" and the affiliate disclosure (agent rules). CALM unchanged
(already ask-first). RADIANT unchanged (link in first DM). Details: system/leads/OFFER_PLAYBOOK.md section 1b.

## Dec 14 2026 HAIRLINE + NAILPEN DM tests (passed)
Test comments from the MSL Instagram account on two GBL posts. Both opening DMs arrived within about a minute (checklist
image link + "#ad" Solae affiliate link + "Results vary"). Both keywords are now in qa_check KEYWORDS_LIVE.
Found during the test: MSL's EverSell AI Agent auto-replied to GBL's DM (page-to-page). The agent is paused on that one
chat in BOTH workspaces. Never test with one of our pages on another without pausing those chats after.
Note: HAIRLINE and NAILPEN still send the link in the first DM (not ask-first yet).

## Dec 14 2026 CEC UNWIND switched to ask-first (Meta Business Suite)
"Comment to message - UNWIND checklist DM" now sends: checklist link + Night 1 step + "Reply YES and I'll send it" +
AI/education line (no product link). New Custom keywords automation "UNWIND YES - magnesium offer" (keyword YES, ON)
sends "#ad" + magnesium glycinate affiliate link + doctor line + AI/education line. Meta note: keyword replies fire only
when the chat has been inactive 15+ minutes, so a very fast YES may need a manual reply.

## Dec 14 2026 D-078 EverSell (MSL)
- STRONG (new, creatine): ask-first opener (sit-to-stand move + hedged creatine fact + "Reply YES"), public reply
  "Sent! Check your DMs 💪", reply step sends "ArtNaturals Creatine Gummies (Amazon)" offer (ViralHunter maas link,
  50% commission) with #ad + FDA + doctor disclosure.
- CALM: magnesium removed; opener now gives a calm step + NAD+ ask-first; reply step sends NAD+.
- ENERGY and WINDDOWN unchanged (NAD+). Magnesium offer left in the agent's offer list but no trigger sends it.

## Dec 14 2026 2:20 PM: ENERGY and STRONG lead with a free routine (David approved "go forward", from the viral niche scan)
- ENERGY opener: free 5-Minute Energy Routine (5 moves, no link) + "Want to see the NAD+ we feature too? (#ad, affiliate
  link) Reply YES" + AI/education line. Reply step unchanged: ArtNaturals NAD+ (Amazon). The old sleep-checklist link is gone
  from ENERGY (WINDDOWN still sends the checklist).
- STRONG opener: free 5-Minute Strength Routine (5 moves) + approved creatine wording + "Reply YES" + AI/education line.
  Reply step unchanged: ArtNaturals Creatine Gummies (Amazon). Both openers are now link-free (true ask-first).
- Captions should promise "the free 5-minute routine" first, the product second, plus "Follow so my message reaches you".
