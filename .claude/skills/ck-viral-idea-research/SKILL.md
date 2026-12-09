---
name: ck-viral-idea-research
description: Coastalkey method for finding new winning formats and sub-niches (SRC-003 Viral Content Idea SOP + Microtrend workshop), rebuilt to our proof and originality rules. Use when scouting formats, refreshing the library or proposing a new page.
---
# Finding winners (Trend Scout, Competitor Watch, Page Portfolio)
Bound by `system/brain/COMPENDIUM.md` Parts 3 (proof) and 6.5 (originality).

## Weekly format hunt (goal: 5 new candidates per page per week)
1. Watch list (one-time setup, kept in `system/brain/watchlist.md` when David approves the accounts): 15 real
   creators the page's audience would watch (posted in the last 30 days) and 5 AI pages in the niche. Read-only;
   never follow, like or comment from a page account.
2. Find a winner: in each creator's last 20-30 posts, a post with 3x or more their usual views. TOP tier still needs
   >= 1M views, >= 50x, or our own riser before production (Compendium Part 3); others are PROMISING.
3. Fit test, two questions: does it fit the niche or a format that's trending now (dancing, workouts, walking,
   stretching), and could our AI cast do it believably? Two yeses = log it.
4. Record structure only: the first 6-7 s (setting, camera, action), the text pattern, the CTA type. Motion is
   rebuilt by AI generation or our own/stock footage, never driven by the creator's clip (D-004).
5. Pair a winning opening with an on-screen text STRUCTURE that already works on an AI page in the niche. Write the
   words fresh.
6. Add the entry to `formats_library.json` with url, views, outlier, age and captured date; run formats_check.py.

## Audience archetypes to search (our wording; the source's "REVERSE IT" label is banned)
Menopause energy · blood-sugar habits (never "reverse") · burnout and evening calm · women after 60 "never too
late" · retired men "second half" · starting over after 50 · glow after 50 (skin aging, collagen habits) ·
trending formats: dancing, duo dancing, home workout, stretching, walking.

## Sub-niche (microtrend) scouting: for page proposals only
Phase 1 keyword ideas (high search, low competition) → Phase 2 validate on Google Trends (5-year view) → Phase 3
check products that sell → Phase 4 pick a proven content style. Output is a proposal in governance.md for David;
the Brain never opens a page or account on its own.

## Dedupe before logging
Run `python3 system/brain/known_index.py CODE [CODE...]`; skip any reel already known.
