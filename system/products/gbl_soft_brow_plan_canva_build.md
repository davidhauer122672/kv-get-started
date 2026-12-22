# GBL "30-Day Soft-Brow Plan" - Canva build sheet and fit check (T-10, CEO, 2026-12-21)
Status: the last prep step before the Canva PDF. Not a product yet: price, store and payout stay with David (blocked.md). Nothing
is posted, priced or linked. The finished PDF stays out of this public repo (gbl_soft_brow_plan_qa.md note 3).

## Fit check (body text from gbl_soft_brow_plan_days.md, wrapped at 60 characters = the layout spec's line length)
| page | section | days | wrapped lines | longest day (chars) | fits at 13 pt on US Letter? |
|---|---|---|---|---|---|
| 3 | Week 1 - Stop the damage | 7 | 14 | 114 | yes (about 38 body lines fit with 1 in margins; 14 lines + tracker strip + heading) |
| 4 | Week 2 - Shape without plucking | 7 | 14 | 130 | yes, with the three-points diagram at 1/3 page |
| 5 | Week 3 - Easy fill | 7 | 15 | 127 | yes, with the one-stroke mini diagram |
| 6 | Week 4 - Make it yours | 9 | 15 | 109 | yes; days 22-30 in one column |
Result: no copy cuts needed; every page keeps body at 13 pt (no shrinking to fit).
Note: the layout spec names week 3 "Color that looks soft" and week 4 "Keep it easy"; the copy file says "Easy fill" and "Make it yours".
Use the copy file's headings (they are the QA-checked text) and update the layout spec when the PDF is built.

## Canva steps (0 credits, Canva connector or David's Chrome)
1. New design, US Letter portrait (8.5 x 11 in), 9 pages; brand colors blush #F4C7C3, gold #C9A227, ivory background #FFFDF7.
2. Fonts: one serif for headings (28 pt page titles, 18 pt day numbers), one clean sans for body (13 pt, 1.35 line height).
3. Page by page, paste text only from gbl_soft_brow_plan_days.md (pages 3-6) and gbl_soft_brow_plan_draft.md (pages 1-2, 7-9).
4. Each day = a tick box (0.25 in square, gold outline) + day number + the line. Week pages end with a 7-box (week 4: 9-box) tracker strip.
5. Drawings: line art only (brow, spoolie, mirror, the three points); no faces, no before/after, no product photos (layout spec).
6. Back page text exactly: "Made by Glow & Brow Lab. Our videos use AI-generated characters." No links, prices or product names.
7. Export PDF (standard), run `pdftotext` and the Part 6 word scan from gbl_soft_brow_plan_qa.md on the export, fix any hit, re-export.
8. Save the Canva design id (not the PDF) in this file; David sets the price and the Payment Link, then the DM line in
   gbl_soft_brow_plan_qa.md note 4 goes into system/dm/DM_AGENT.md.

Next T-10 step: run steps 1-7 in a run that has Canva access and log the design id here.
