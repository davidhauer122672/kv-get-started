# Intake Protocol: how the Brain consumes what David gives it
Applies to every document, link, video, screenshot, course module, export or note. A "group" is anything David sends
together.

## Steps
1. **Log** it as `sources/SRC-NNN.md` (+ `.json` for structured data): title, date, sender, links, what could and
   couldn't be read and why. Instagram and TikTok pages can't be fetched automatically. The Brain decodes Instagram
   shortcodes for exact post dates and asks David for screen recordings or exports when it needs the video itself.
1b. **DEDUPE** (David, Dec 8): run `python3 system/brain/known_index.py <reel codes>` and compare every rule
   with `COMPENDIUM.md`. Anything the Brain already holds is listed as a duplicate in the SRC file and is never
   re-uploaded, re-added or re-asked about.
2. **Extract**: formats (shape, setting, motion, length, text style, hook, CTA, funnel stage), claims, tactics,
   numbers, tools.
3. **Compare** each element with competitors' viral videos (ViralHunter buckets, `formats_library.json`, tracked
   accounts) and our own metrics. Mark each one PROVEN (meets the TOP rule or our own riser), PROMISING (needs
   proof), or REJECTED (breaks compliance or originality, or has no evidence).
4. **Ask David 10 questions** (mandatory for EVERY upload, single or group; written as a numbered 1-10 list under
   a "10 questions" heading in the SRC file and sent to David in the same session; `compendium_check.py` fails
   without them) (below) before anything changes in production. Questions name the specific items they
   are about and offer a recommended answer.
5. **Decide**: PROVEN elements inside existing SOPs go straight into the plan (Brain authority). Anything that changes
   an SOP, gate, page, product or budget becomes a `governance.md` proposal for David.
6. **Record** lessons in `knowledge.md`, and new formats in `formats_library.json` with their evidence.

## The 10 questions: one from each lens, every time
1. **Purpose**: What should this source change first: hooks, formats, offers, volume, or strategy?
2. **Scope**: Which pages and funnel stages does it apply to, and are any pages off-limits for it?
3. **Authority**: Which parts are rules you want adopted, and which are just the author's opinion or style?
4. **Proof**: Do you have views, outlier scores or sales data for these examples beyond what is shown?
5. **Conflicts**: Item X conflicts with our rule Y. Keep our rule, take the source's, or test both?
6. **Compliance**: These claims are not research-backed. Rewrite them to approved facts or drop them?
7. **Assets**: Which linked files, videos or trainings can you share that I couldn't open?
8. **Resources**: Does this change the credit, time or tool budget (new tool, new subscription)?
9. **Measurement**: What result would make this a win in 7 days, and what should stop it?
10. **Alignment**: Does this replace, extend or sit beside the current platform (formats, cast, identity, runner)?
Questions may be sharpened per source, but all 10 lenses are always covered.
