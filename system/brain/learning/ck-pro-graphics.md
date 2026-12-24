# Learning log: ck-pro-graphics (Graphics & Carousel Designer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
- (2026-12-16) The MSL follow line "Follow: a new bedtime swap every night" needs a manual line break on end cards at 48 px, or "night" orphans (8 MSL end cards on Dec 17 items).

## Improvement Policies
(none)

## Run log and candidate lessons
- 2026-12-09 (improvement shift 06 ET): carousel5.py now centers the text block by default (D-023; v_align 'top' keeps the legacy layout; per-slide center_y), and GBL_K01 (Dec 10 12:20 FB) was re-rendered locally: pain-point-first hook below the centered faces, no emoji in on-screen text (Part 9), crop 240 hides the source video's title and label bars. Config saved as system/carousels/GBL_K01.json for reuse. Result: 5 slides replaced in v/, 0 credits. Candidate lesson: none yet (needs K01 results vs GBL_A01-family video posts).
- 2026-12-09 (improvement shift 18 ET): GBL_K01 (Dec 10 FB carousel) slide 2 body re-rendered with carousel5.py from system/carousels/GBL_K01.json: outcome clause 'Plucking a little more every week can leave brows looking thinner' replaced by a habit-only line; centered (D-023), AI label and handle intact, slides 1 and 3-5 unchanged. Result: 1 slide re-rendered, 0 credits. Candidate lesson: none.
- 2026-12-09 (production 19:41, Dec 10 items): 3 carousels (MSL_K01, GBL_K02, MSL_K02) 1080x1350; frames moved off the old end-card text (15.6 s, 13.8 s).

- 2026-12-10 (production 19:41, Dec 11 items): 8 carousels x 5 slides (1080x1350), carousel5.py, centered text (D-023), AI label on every slide.

## Retired versions
(none)

- 2026-12-11 (production 19:41, Dec 12 items): no carousels made (lane A paused pending P-014). No candidate lesson.

- 2026-12-12 (production 19:41, Dec 13 items): GBL_K06 5-slide carousel (1080x1350, AI label slide 1); slide 2 softened from an outcome-sounding line. Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): 2 G5 carousels (MSL_K06 lungs, MSL_K07 legs), 10 slides 1080x1350, AI label + @mindandsleep.lab. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade A. on-brand 100% (carousel reach is a format issue, D-063).
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): NT title card + AI-animated label; end cards carry the follow reason. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): End cards: "Follow: a new bedtime swap every night" wrapped an orphan "night" at 48 px on 8 MSL videos; split into 2 lines. Candidate lesson: MSL follow line needs a manual line break on end cards.

- 2026-12-16 (evening review 21:13 ET, Brain): MSL follow-line manual break lesson PROMOTED (8 end cards).

- 2026-12-17 (production 19:41, Dec 18 items): Muscle-map inset reused from the Dec 17 MSL_V01 render (same take, same framing). Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): Muscle-map band reused from our own MSL_V01 edit via pixel-aligned overlay (same take). Candidate lesson: none.
- 2026-12-21 (Monday grading, morning plan): grade A. on-brand 100%.
- 2026-12-24 (improvement shift 03:13 ET): end_card_swap.py now takes 2 or more card lines (band must be lines x 65 + 36 px), so a keyword line and the follow promise fit one card; 2-line calls work as before. Used on 3 GBL IG duel files (4 lines) and MSL_R09D22 (3 lines). Candidate lesson: none.
