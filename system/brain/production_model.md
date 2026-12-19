# Coastalkey Production Model v1 (APPROVED D-033, David Dec 9 8:23 PM)

> **Flow address (Dec 19 2026):** open https://flow.google.com/ (no /u/1/). After David's Dec 19 re-sign-in the /u/1/ slot shows the signed-out landing page; the plain address opens davidhauer122672@gmail.com (PRO). Confirm the account menu email before generating.
Drafted by the Brain on 2026-12-09 after Google Flow (Google AI Pro) joined the stack. Bound by `COMPENDIUM.md`;
where they differ, the Compendium wins. Volume rule, proof rule, compliance and
approval gates do not change. This file decides **which tool makes which part of each post.**

## 1. Live inputs (read Dec 9, 8:15 PM)
| tool | account / plan | budget | cost that matters |
|---|---|---|---|
| Google Flow | davidhauer122672@gmail.com, **AI Pro** | 1,050 credits now; 1,000/month (resets the 9th, 7:01 AM) + 50/day unlocked by the first generation of each day = ~2,500/cycle | **Nano Banana 3 images: 0 credits** (2K, x1-x4); **Veo 3.1 Lite 8 s 720p 9:16: 10 credits per output** (native audio); Omni 1.2 Flash 8 s 720p: 24 per output; upscale to 1080p (<=10 s): 0 |
| Higgsfield | Ultra | 2,601 credits left of 3,000/month (pace ~100/day) | gpt_image_2_6 still 0.75; grok_video_v15_lite 5 s: 5; Wan 2.5 Speak lipsync 5 s: 9; Genjutsu motion transfer 8 s 480p: ~30; 3 free Isekai cameo gens |
| ElevenLabs | david.rtcommercial, Free | ~61.8k characters | voiceovers (Luna = Amy, Claire = Sarah) |
| Cloud pipeline | repo `system/*.py` + ffmpeg | free | assembly, text overlays, covers, carousels, animated comparisons, QA |
| Canva | connector | plan as is | brand-kit polish of carousels, covers, checklist cards |
| ViralHunter | subscription | as is | formats (proof rule), transcripts, outlier scores |
| Windsor / Buffer | connectors | as is | publishing + metrics (unchanged routes) |
| EverSell / Meta | as is | as is | keyword DMs + checklists (unchanged) |

Flow defaults set in the project "Coastalkey Content": Video, 9:16, Veo 3.1 Lite, **x1**. Never leave x2-x4 on for
video (it multiplies the cost); images may use x2-x4 because they are free.

## 2. Best tool per job (quality first, then cost)
| job | primary | why | fallback |
|---|---|---|---|
| Format + hook choice | ViralHunter + `formats_library.json` | proof rule (Part 3) | own risers |
| Script, hook, caption | Brain bots + skills | Compendium craft rules | none |
| Cast reference + first frames | **Flow Nano Banana 3** (free, 2K) saved as Flow **Characters** per `cast.md` | consistent faces at no cost | Higgsfield gpt_image_2_6 |
| Scene / B-roll video (no speech) | **Flow Veo 3.1 Lite, Frames mode** (start frame from Nano Banana) | best realism per credit, native ambient audio, 8 s = one full post | Higgsfield grok_video_v15_lite |
| Hero shot (riser remake, long form opener) | Flow Omni 1.2 Flash 720p | highest quality we have | Veo 3.1 Lite |
| Talking AI host / lipsync | Higgsfield Wan 2.5 Speak + ElevenLabs voice | only tool with lipsync | none |
| Motion copied from own/stock reference (D-004) | Higgsfield Genjutsu motion control | only tool with motion transfer | Veo Frames |
| Carousels, stills, checklist cards | **Flow Nano Banana 3** art + `carousel5.py` / `checklist_card.py` text, Canva brand polish | free 2K art, exact on-brand text | gpt_image_2_6 |
| Animated comparisons (G1) | `animated_compare.py` / `comparison_c1.py` with Nano Banana art | 0 credits, proven riser format (A01) | none |
| Voiceover | ElevenLabs | approved cast voices | Veo native audio for ambience |
| Assembly, text, covers, 1080p export | cloud pipeline (`pipeline.py render`) after Flow free 1080p upscale | Part 4 specs, centered safe zone | Flow Type Overlays tool |
| Pre-post QA | `qa_check.py` + Brain gates | Part 11 | none |
| Publish / measure / DMs | Windsor, Buffer, EverSell, Meta | unchanged | Windsor ⇄ Buffer |

## 3. The daily 27 (one channel per post, Part 2; length per D-051)
Length per D-051: 7-10 s (no measured reference) = one 8 s shot (Flow 10 credits); a modeled winner's length = 1 shot up to
8 s, 2 shots up to 16 s, 3 up to 24 s, and so on. (Under D-032 every video was 23 s = 3 shots = 30 Flow credits.)
| lane | posts/day | engine | credits/day |
|---|---|---|---|
| A. Carousels + stills (IG, FB; TikTok photo mode) | 10 | Nano Banana 3 + pipeline + Canva | 0 |
| B. Scene videos, D-051 length (1-3 x Veo 3.1 Lite 8 s, x1) | 2 | Flow | 60 + 20 retake reserve = 80 Flow |
| C. Local motion renders, D-051 length (animated comparisons, text-motion on Nano Banana art) | 6 | pipeline | 0 |
| D. AI-host lipsync, motion transfer, transplant T1, D-051 length | 3 | Higgsfield (+ ElevenLabs) | ~90 Higgsfield |
| E. G5 remakes + re-cuts of our own clips, D-051 length (new hook, text, cut) | 6 | pipeline on existing footage | 0-10 |
| **Total** | **27** | | **~80 Flow + ~95 Higgsfield** |
Flow pace: 80/day x 30 = 2,400 of ~2,500; the first shot each morning unlocks the next day's 50. Higgsfield stays at
~100/day. Every new Flow or Higgsfield shot is banked in the asset library so lanes C and E can re-cut it later (Part
2.3: never the same file twice). If a riser appears, its remakes take lane E first; Omni 1.2 Flash hero shots (24 per
8 s) replace one lane B Veo shot when the reference needs it. Last 3 days of the Flow cycle (6th-8th): leftover
credits become extra lane B videos.
Higgsfield out of credits (D-036): lane D moves to Flow at 2-3 videos a day (60-90 Flow credits), the rest of lane D's
slots become lane C/E posts at 0 credits; never take the Flow balance below 300 before the Flow reset.

## 4. One video, start to finish (lane B)
1. Brain picks a usable TOP `format_id`; hook writer writes the frame-1 line (J1), the beat sheet at the D-051 length and cover moment.
2. Prompt engineer writes 3 start-frame prompts from the reference post's look (D-014) and the cast bible.
3. Nano Banana 3, 9:16, 2K, x4 (free) per shot -> pick the best frames; save new faces as Flow Characters.
4. Brain approves inside the lane and credit pace (D-034); the prompts, model, outputs, credits (30) and balance after go in the ledger.
5. Veo 3.1 Lite, Frames mode, 9:16, x1, as many 8 s shots as the D-051 length needs, trimmed to it. One retake max per video.
6. Free upscale to 1080p, download, host, `pipeline.py render` joins the shots and adds hook text, labels, CTA cue, cover.
7. `qa_check.py` + Brain gates; queue on exactly one channel; Windsor/Buffer post; metrics feed the evening review.

## 5. Quality bar (adds to Part 4)
- 1080p exports only; no x2+ video; first-try usable rate tracked per model (target >= 70%, ck-pro-prompt-eng).
- Same cast face across all tools: the Flow Character image is the reference for Higgsfield too.
- Veo native audio is kept only when it fits the reference post's music mood; otherwise muted under the pipeline bed.
- Never the same file on two channels; re-cuts follow Part 2.3.

## 6. What David approved (D-033)
Flow joins Part 10 as the second production budget (~2,500 credits/cycle) with this lane split (D-051 lengths); Nano Banana 3 becomes
the default for all stills, carousels and start frames; Veo 3.1 Lite x1 the default scene-video engine; Higgsfield
focuses on lipsync, motion transfer and T1; Brain approves generations within both budgets (D-034, no approval card).

## Lane F: weekly long form (D-024, D-050, from Dec 13)
One long-form video per page per week (MSL first this week, GBL next, then CEC), skill `ck-longform-scripts` (SRC-005).
Clip rows: one sentence (<= 18 words) per 8 s clip; start stills in Nano Banana 3 (0 credits), one empty-room still per
location; clips in Flow Veo 3.1 Lite, Frames mode, 9:16, x1 (10 credits each); ~20 clips + 30% redo = ~260 credits.
On a long-form day lane B makes one fewer short video (frees ~80). Edit: whole cut 1.15x, 1080x1920, no music, punch-ins,
word check against the script; delivery gate: no known defect is posted. Logged in the ledger with "lane F".
