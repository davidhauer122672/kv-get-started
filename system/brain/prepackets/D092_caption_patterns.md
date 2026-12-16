# D-092 caption patterns (ck-cre-caption-writer; improvement shift 2026-12-15 03 ET)
Reusable structure for captions and first comments under D-092 (David, Dec 14 7:54 PM): no #ad/product reels on the main grid;
the caption only offers the free checklist; the product pick goes inside the keyword DM, labelled #ad with the affiliate link there
(D-039). Bound by COMPENDIUM.md (Parts 6, 8, 9). **Structure only: every caption gets new wording (D-021, D-056).**
Exceptions D-092 keeps: the D-085 creatine post (#ad first, its own lines) and the JL1 test posts (D-087).

## IG bottom duel (keyword live in qa_check KEYWORDS_LIVE)
1. Hook echo = the frame-1 pain question (+ 1 emoji)
2. One tip or the duel's swaps, plain everyday words, no product, no fact about a supplement
3. `Comment <KEYWORD> for the free list and we'll DM you <MAGIC checklist name from system/checklists/README.md>.`
4. Follow-first line + the page's follow reason (MSL "a new bedtime swap every night", GBL "one 30-second brow fix a day")
5. A question back to the viewer
6. `AI-generated video.` (beauty demos: `AI-generated demo.`; name the AI character when one appears)
7. 3-5 hashtags
8. Health pages end: `General education, not medical advice.`
Item fields: `ad: false`, `affiliate: false`, `keyword: <KEYWORD>`, `funnel: bottom` (qa_check then warns "bottom item has no offer": expected).

Never in the caption or first comment under D-092: `#ad`, "our NAD+ pick", "(affiliate link)", the NAD+/magnesium fact lines,
"Talk to your doctor before starting a supplement". All of these stay in the DM (D-039).

Worked example (MSL_X20, Dec 15): "Kitchen raid at 10 PM again? 🍿 / Step 1 of our wind-down checklist is the late snack: ... /
Comment WINDDOWN for the free list and we'll DM you The 7-Night Wind-Down Checklist for Women Over 50. Follow first so the message
reaches you, and for a new bedtime swap every night. / Which of the four is in your cupboard right now? / AI-generated video. /
#latenightsnacks ... / General education, not medical advice."

## First comment (IG bottom)
Superseded from Dec 16 by D-096-PIN-1 (every bottom here is a duel reel): use the duel pinned comment below.

## Duel pinned comment (D-096-PIN-1, from Dec 16; added improvement shift 2026-12-16 03 ET)
Source: `system/first_comment.md` "Duel reels". Every A01-family duel reel on IG and FB, any funnel stage:
1. The caption's first line, same words and emoji (copy it; do not reword)
2. IG: `Comment <WORD> for the free list` + what arrives in one short clause (checklist name or step 1)
   FB: `Comment <WORD> on our Instagram @mindandsleep.lab / @glowandbrowlab for the free list` (the keywords are EverSell on Instagram
   only, so a keyword commented on Facebook sends nothing; same route as the approved MSL-FB-4 caption line)
3. A follow reason in fresh words (rotate the verb: follow first / hit follow / tap follow / following here / a follow here)
4. Optional on MSL IG duels: a vote seed ("tell us 1 or 2 on the <round> round", MSL-IG-2)
Words (first_comment.md): MSL WINDDOWN or ENERGY, GBL BROWS or RADIANT; on a bottom use that item's own keyword so the pin and
the caption ask for the same word (Dec 16 used WINDDOWN and BROWS throughout). One emoji (from line 1). No product, no #ad, no link, no NAD+ or magnesium fact. Field: `first_comment` (IG) or
`first_comment_fb` (FB). Not on TikTok/YouTube (no comment route) or JL1/creatine items (not duels; their own lines stay).
Pinning is by hand (evening review, Chrome or the app); log "pinned" in the item's history.
Worked example (GBL_R49, Dec 16 IG): "Brows looking patchy in every holiday photo? 📸 Comment BROWS for the free list and The 7-Day
Soft-Brow Checklist lands in your DMs. Follow us first so the DM can find you, plus a 30-second brow fix every day."

## TikTok duel (D-093, pending a qa_check change)
Ends `Team 1 or Team 2? Comment 1 or 2 👇` + follow line. The D-093 pointer ("free checklist: comment BROWS/WINDDOWN on our Instagram")
is **not used yet**: qa_check's D-077 rule blocks any TikTok caption that names Instagram. Use it only after David approves the
qa_check proposal from the Dec 15 evening review.
