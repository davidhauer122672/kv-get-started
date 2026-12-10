# Coastalkey Production Model v1 (PROPOSAL P-005, waiting on David)
Drafted by the Brain on 2026-12-09 after Google Flow (Google AI Pro) joined the stack. Bound by `COMPENDIUM.md`;
where they differ, the Compendium wins until David approves P-005. Volume rule, proof rule, compliance and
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

## 3. The daily 27 (one channel per post, Part 2)
| lane | posts/day | engine | credits/day |
|---|---|---|---|
| A. Carousels + stills (IG, FB; TikTok photo mode) | 8 | Nano Banana 3 + pipeline + Canva | 0 |
| B. Scene videos, 8 s | 8 | Flow Veo 3.1 Lite (x1) | 80 Flow |
| C. Animated comparisons | 4 | local render on Nano Banana art | 0 |
| D. AI-host / lipsync, motion-transfer, transplant T1 | 4 | Higgsfield | ~70 Higgsfield |
| E. G5 remakes of risers | 3 | re-cut of the winner's own clips (new hook/text/cut) | 0-15 Higgsfield |
| **Total** | **27** | | **~80 Flow + ~85 Higgsfield** |
Flow pace: 80/day x 30 = 2,400 of ~2,500; the first generation each morning (a lane B clip) unlocks the next day's 50.
Higgsfield pace stays under 100/day. If a riser appears, lane B shifts 1-2 clips to Omni hero shots (24 each) and
lane A absorbs the slot. Last 3 days of the Flow cycle (6th-8th): leftover credits go into extra lane B clips.

## 4. One video, start to finish (lane B)
1. Brain picks a usable TOP `format_id`; hook writer writes the frame-1 line (J1) and cover moment.
2. Prompt engineer writes the start frame prompt from the reference post's look (D-014) and the cast bible.
3. Nano Banana 3, 9:16, 2K, x4 (free) -> pick the best frame; save new faces as Flow Characters.
4. Approval card to David: prompt, model, outputs, credits, balance after (standing rule).
5. Veo 3.1 Lite, Frames mode, start frame = step 3, 9:16, x1 (10 credits). One retake max per slot.
6. Free upscale to 1080p, download, host, `pipeline.py render` for hook text, labels, CTA cue, cover.
7. `qa_check.py` + Brain gates; queue on exactly one channel; Windsor/Buffer post; metrics feed the evening review.

## 5. Quality bar (adds to Part 4)
- 1080p exports only; no x2+ video; first-try usable rate tracked per model (target >= 70%, ck-pro-prompt-eng).
- Same cast face across all tools: the Flow Character image is the reference for Higgsfield too.
- Veo native audio is kept only when it fits the reference post's music mood; otherwise muted under the pipeline bed.
- Never the same file on two channels; re-cuts follow Part 2.3.

## 6. What David approves (P-005)
Flow joins Part 10 as the second production budget (~2,500 credits/cycle) with this lane split; Nano Banana 3 becomes
the default for all stills, carousels and start frames; Veo 3.1 Lite x1 the default scene-video engine; Higgsfield
focuses on lipsync, motion transfer and T1; daily approval card covers both budgets.
