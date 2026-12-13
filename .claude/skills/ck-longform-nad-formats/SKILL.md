---
name: ck-longform-nad-formats
description: Coastalkey long-form NAD+ formats from SRC-010 (top student videos, Dec 2026). Use when scripting, prompting or editing any Glow & Brow Lab or Mind & Sleep Lab long-form video (1:20-2:30) that sells the featured NAD+ or the brow stamp. Six proven architectures rebuilt to the Compendium, plus the pain-first rule and credit-saving production.
---

# Long-form NAD+ formats (SRC-010, D-073)
Use these with `ck-longform-scripts` (beat spine, clip rows, 1.15x edit). Every packet passes the Prompt Audit Gate
(`system/prompt_audit.py`, D-072) before any credit is spent.

## Rules for all six
- **Pain point first:**
  - State a visible, everyday ageing pain plus the cast age in the first clip, spoken and as on-screen text.
  - Examples: "tired-looking jawline", "skin looks dull by 3 pm", "makeup settles into lines".
  - Use feeling words only. Never use a disease name.
- **Solution:**
  - A cheap or simple routine, 3-5 steps, fully shown.
  - Then the bridge: "the outside only does so much; tired-looking skin starts on the inside".
  - Then the approved NAD fact, "the one we feature", #ad, the doctor line and the FDA line in the caption.
  - Then CTA RADIANT (or BROWS when the eyebrow stamp is the product) and the follow line in its own take.
- **Length:** the reference's length ±10 s, measured after 1.15x.
  - V2 reference is 81 s. GBL_LF01 ran 123 s, so its remake must cut to ~80 s.
  - Never pad.
- **Captions:**
  - Word-by-word burned captions: a mixed serif-italic accent word plus sans, 2-3 words a chunk, centred safe zone.
  - The edit adds split tags (e.g. "FANCY JAR vs SIMPLE JAR"). Veo never renders text.
- **Banned:** celebrity photos, "Botox/facelift/Korean lift... or is it?", real brands and labels, price cards, store
  names, "I take/I use", doses, the GLOW keyword and profanity.
- **Cast:** our labeled AI cast (cast.md). "Then/now" pairs use OUR cast at two ages made in Nano Banana, labeled
  AI-generated.

## The six architectures
| id | model | page / keyword | set | beats (clips) |
|---|---|---|---|---|
| LF-A "Is it... or is it?" reveal | V3, V4 (1.7K / 893 comments) | GBL RADIANT | our cast then/now split, then store aisle | 1 split reveal + pain line · 2 "it's cheaper than you think" · 3-7 four simple swaps (unbranded jar in hand, one why each) · 8 "saved the best for last" bridge · 9-10 NAD fact · 11 product #ad + doctor · 12 CTA · 13 follow (13 clips ≈ 90 s) |
| LF-B Fancy vs Simple podcast | V5 (886 / 383) | GBL RADIANT | seated podcast mic inside a beauty-store set | 1 pain + age to camera · 2-9 four pairs: "fancy jar does X / simple jar does the same", tags in the edit · 10 bridge · 11-12 NAD fact ("every cell uses NAD+ for energy and everyday repair") · 13 product · 14 CTA · 15 follow (≈ 2:00) |
| LF-C Pain-hook selfie + reaction inset | V1 | GBL RADIANT (MSL ENERGY variant) | bed/vanity selfie; a second cast member reacts in a corner inset (edit) | 1 "If you're over 50 and (pain)..." · 2 "here's what I changed" · 3-8 five habits (upward massage, cold spoon, SPF, sleep position, water) · 9 bridge · 10-11 fact · 12 product · 13 CTA (≈ 1:45) |
| LF-D Kitchen recipe | V2 (1,638 / 789) | GBL RADIANT | kitchen | GBL_LF01 rebuilt pain-first: clip 1 pain, then the street hook as cutaway · 4 steps · bridge · fact · product · CTA (≈ 80 s, 11 clips) |
| LF-E Salon "right order" | V6 | GBL BROWS (stamp) or RADIANT | salon chair: artist (Marisol) + seated client (Dee) | 1 "Never ever do your makeup in the wrong order after 50" + pain (settles into lines) · 2-9 order steps in close-ups (skin prep, light base, cream blush, **brows with the stamp**, mascara) · 10 bridge · 11 fact/product · 12 CTA (≈ 1:50) |
| LF-F Drugstore walk-and-talk | V3, V4 | GBL RADIANT | generic pharmacy aisle, no readable signs | 1 pain + age, walking · 2-6 picks off the shelf (unbranded, plain packs) with one reason each · 7 bridge in the vitamin aisle · 8-9 fact · 10 product · 11 CTA (≈ 1:30) |

## Production (credit-smart, no gray-market accounts)
1. **Start frames:** one Nano Banana 3 still per set (free). Reuse the same set still for every clip in that location.
   Reuse cast "Characters".
2. **Clips:** Veo 3.1 Lite, 8 s, 10 credits each. An ~11-15 clip video costs 110-150 credits, plus a 30% redo allowance.
3. **Saving credits on cutaways:**
   - Hand and product close-ups and the split-tag pops: render once and reuse across the series.
   - Non-speaking cutaways can be Higgsfield grok_video_v15_lite 5 s (5 credits).
4. **Captions, tags, #ad and labels:** all added in the edit (render.py ASS captions). They cost 0 credits and carry no
   garbled-text risk.
5. **Remakes:** a winner gets 3 hook variants (ck-dcb-hook-variants). Only clip 1 is re-rendered (10 credits each).
6. **Budget:** long form runs on Flow lane F of the existing AI Pro plan. More capacity comes from legitimate routes
   only:
   - Google AI Ultra on David's own account.
   - Flow's monthly reset plus the daily 50 bonus.
   - Higgsfield for cutaways.

## Hook-swap testing (Loom 633f81c2, AJ)
- When a body proves itself (it beats page median views or keyword DMs), test 2-3 new hooks on the SAME body.
  Re-render only the hook clips and mark the body clips `REUSE vNN` in the packet. That costs ~20-30 credits instead of
  ~170.
- Every hook still states the pain in clip 1 (D-072) and passes the gate. "Korean lift", "needles", "$300 cream" and
  "Target" lines never pass.
- Interview hooks: use a family pair (mother/daughter, father/daughter) so the line "how long have you been dating?"
  lands as a joke. Never imply a partner the page doesn't have.

## Prompt template (one clip)
`<Cast description from cast.md>, <set>, 9:16, eye-level, soft natural light. She says: "<line, <=18 words>" While she says it: <action landing on named words>. No text, no logos, no labels anywhere in frame.`
