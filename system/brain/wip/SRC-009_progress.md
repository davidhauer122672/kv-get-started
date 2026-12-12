# SRC-009 (in progress): Digital Creator Bundle course, facelessaipages.com (Circle space 2419055)
Started 2026-12-12 13:43 ET on David's request ("watch every video"). PAUSED 16:20 ET by David: finish the current lesson,
note for continuation, propose skills for approval. Not yet an intake: the 10 questions come when all 54 lessons are done.

## Status
- 54 lessons (10 sections, 13 h 26 min). 48 have video (Circle-hosted HLS, no captions), 6 are text only.
- DONE (transcribed in the workspace with Whisper base.en via sherpa-onnx, read, noted): lessons 0-51 (all text lessons,
  all videos through "How Chaso Makes $30,000 A Month").
- REMAINING: L52 "How Mary Makes $20,000 A Month" (45:10) and L53 "How Teep Made $157,000 In 1 Month" (28:54), both case-study
  interviews. Their audio is already extracted (workspace a9.aac second half, a10.aac).

## How to continue (when David says "continue SRC-009")
1. Workspace /home/claude/dcb: `python3 txb.py a9.aac t9.jsonl` (or only the part after 2,664 s) and `python3 txb.py a10.aac t10.jsonl`,
   then `python3 split.py` -> per_lesson.json -> read L52, L53 -> append notes.
   If the workspace was reset: in David's Chrome, open the course, rebuild only lessons 3281005 and 3281006 (section 864281) with
   the same in-page method (internal_api lesson JSON -> lowest HLS rendition -> TS -> AAC demux), and download each file from a
   NEW facelessaipages.com tab (Chrome allows one automatic download per tab). Whisper model: GitHub k2-fsa sherpa-onnx
   release `sherpa-onnx-whisper-base.en` (pip `sherpa-onnx`, approved by David Dec 12).
2. Write `sources/SRC-009.md` (dedupe, verdicts, exactly 10 questions), delete the dc_* files from David's Downloads
   (dc_batch_1.bin, dc_audio_1..9.aac, dc_audio_10_with_index.bin; needs delete permission or a _to_delete/ move).

## Verdicts so far (our words; course IP is not republished)
REJECTED (conflict with the Compendium): one-to-one recreation of competitors' viral videos "change only 5%" (D-004 structure only);
fake TikTok comment overlays (fabricated proof); "out of stock" $2,000/$12,000 price anchors and "offer ends in 24 h"
without a real date (Part 6 urgency); Motion-Sync copying other creators' motion with watermark removal (D-004);
selling the course's own MMO product AICA (off-niche); first-person use claims by AI cast (Part 5).
PROMISING (see proposed skills in the SRC-009 approval message): avatar archetype + authority packaging + theme consistency;
retention editing (2-second rule, chunked text, cut dead air after the CTA inside our 23 s); hook variants (swap the first 2 s);
outlier + trending-audio pairing and a typed swipe file; posting rules (1-2 h apart, ratios); buyer purchasing power over raw
views (supports D-040); new-account sequence (no selling in first 10 posts); product ladder with our OWN low-ticket digital
guide behind the free checklist (needs David: new product, Beacons/Stripe, D-031 one-addition-at-a-time).
DUPLICATES of what the Brain has: keyword CTA -> DM (EverSell live), one keyword per product (live), link buttons (live), bio
structure (SRC-007 page audit), daily posting volume (D-017), Stories (D-041 off), 3x outliers (formats_check).
