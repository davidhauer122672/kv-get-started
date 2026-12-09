# Free checklists sent by the keyword DM (G4)
Each checklist = 1 portrait image (1080x1350, brand colors, AI label) + short text. The last line is the
disclosed affiliate line. Files hosted with `pipeline.py host`; URLs go in the DM automation.
- GBL  BROWS -> "7-day soft brow checklist" ... last line: "#ad Want a quick stamp shortcut? Solae brow stamp (affiliate link): <link>"
- MSL  WINDDOWN -> "7-night wind-down list" ... last line: "#ad Curious about NAD+? (affiliate link): <link> Talk to your doctor before starting a supplement."
- CEC  UNWIND -> "Calm evening checklist" ... last line: "#ad Magnesium glycinate (affiliate link): <link> Talk to your doctor before starting a supplement."
Health checklists end "General education, not medical advice." Never claim treats/cures/reverses/prevents.

## DM automation status (production and posting MUST check this before offering a keyword)
- GBL BROWS: LIVE (EverSell, Instagram) — currently sends the Solae link. Checklist image is ready: https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_BROWS_7day.jpg (Dec 7). David: add it to the BROWS DM (checklist first, then the disclosed affiliate line).
- MSL WINDDOWN: LIVE (EverSell, Instagram, Dec 7). Sends the 7-night wind-down list + disclosed NAD+ link.
  (SLEEP was rejected: it is inside the @mindandsleep.lab handle, so every tag would trigger it. NIGHT fires on "tonight".)
- CEC UNWIND: LIVE (Meta Business Suite "Comment to message", Messenger, Facebook Page, Dec 7). Sends the calm evening
  checklist + disclosed magnesium glycinate link. (CALM was rejected: it is inside the page name and everyday comments.)
- Older keyword triggers still on in EverSell MSL: ENERGY (NAD+), CALM (magnesium) — keep, but new posts use WINDDOWN.

- GBL GLOW: NOT LIVE YET (D-016 approved Dec 8; David sets it up in EverSell). Checklist:
  https://raw.githubusercontent.com/davidhauer122672/kv-get-started/media/v/GBL_checklist_GLOW_7day.jpg
  EverSell setup (Instagram @glowandbrowlab): trigger = comment contains GLOW (any post); public reply
  "Sent! Check your DMs 💌"; DM 1: "Here's your 7-day glow checklist ✨ <checklist link>"; DM 2: "#ad Curious about
  NAD+? Here's the liposomal NAD+ we feature (affiliate link): <NAD+ link from first_comment.md> Talk to your doctor
  before starting a supplement. General education, not medical advice." Require follow first: on.
  When it works, tell Claude "GLOW is live" and GLOW is added to qa_check KEYWORDS_LIVE.
