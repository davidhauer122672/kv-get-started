## Prompt Audit Gate: full spec (D-072)

### Where you stand in the production line
```
script packet (ck-cre-lead sign-off)
   -> ck-pro-prompt-eng writes the prompt packet   (system/prompt_audit/packets/<ID>.json)
   -> ck-qac-prompt-audit  <== YOU: audit, fix list, PASS stamp
   -> ck-pro-video-mgr submits ONLY the stamped text to Google Flow / Higgsfield
   -> ck-pro-post-mgr (edit) -> ck-qac-mgr (finished-video QA) -> ck-qac-lead -> ck-brain
```
Nothing goes to Google Flow or Higgsfield without your PASS stamp. That covers every video clip, every start-frame
still, every redo and every Flow Agent message. A redo counts as a new prompt and gets audited again. You are in
Quality & Compliance, not Production, so the team that writes the prompts never grades its own work.

### The one rule David set (Dec 13, 2026)
**Every video names a pain point and gives the solution to that pain point, and both fit inside the video's total
script length.**
- **Pain point:** a real, everyday problem the viewer feels, in feeling words. Examples: "skin looks dull by 3 pm",
  "brows look thin in photos", "you wake up at 3 am", "stiff knees on the stairs". It is never a disease name, a
  diagnosis or a fear tactic.
- **Solution:** the routine, steps or habit the video shows, which answers that exact pain. On a selling slot, the
  featured product may be one habit inside the solution, using approved facts only. The product is never the whole
  solution, and it is never a cure.
- **Timing:**
  - The pain must be stated (spoken or on screen) inside the first 25% of runtime. In short form (8-24 s) it must be
    stated in the hook, by 3 s.
  - The solution must be fully delivered before the final CTA starts and before the video ends. A selling video may carry one
    soft mention near the 30% mark (tag that clip `soft_cta`, D-130); it repeats the same single ask.
  - A pain with no answer on screen, or an answer that gets cut off, is a BLOCK.
  - Measure runtime after the edit speed (1.15x on long form). Speech must fit each clip: at most 18 words per 8 s
    take, and spoken words / 2.6 must be no more than the clip length minus 0.5 s.
- **Match:** the solution must answer the pain that was named. A dry-skin pain with a sleep solution is a BLOCK, and
  so is a hook that promises something the video never shows (ck-longform-scripts rewrite rule).
- **Recipe / top-funnel videos** still need both. The pain is the everyday problem, the recipe is the solution, and
  there is no product.

### What you check, in this order
1. **Pain and solution:** both are present, they match, the timing above is met, and the pain and solution clips are
   tagged in the packet.
2. **Script fidelity:** each clip prompt holds its spoken line word for word, in quotes ("She says: ..."). The line
   matches the signed-off script. There is one sentence per take, at most 18 words, and the action lands on named
   words.
3. **Compliance (Compendium Part 6 and 14):**
   - No treat, cure, heal, reverse or prevent, and no disease names.
   - No prices, doses or capsule counts.
   - First-person product lines by the AI cast are allowed (D-104); the AI label must be on screen, in the caption and on the platform.
   - No Botox, filler, facelift or "Korean lift" comparisons.
   - No "clinically proven" or "doctor recommended", no credentials, no store or brand names, and no real person's
     likeness or "in the style of <creator>".
   - Supplement lines carry #ad on screen plus the doctor line somewhere in the script.
   - Approved facts only (ck-int-fact-checker list).
4. **Render-risk:**
   - Do not ask the model to write text, labels, logos or packaging words; Veo garbles them (the GBL_LF01 v14 defect).
     All on-screen text is added in the edit.
   - Do not ask for dissolves or morphs inside one take (the v11 ghosting defect).
   - The same cast description and start frame are used across clips (cast.md).
   - Props and body models keep the same shape in every take.
5. **Funnel and keyword:**
   - The last speaking clip says "Comment <KEYWORD>" with a LIVE keyword (BROWS, RADIANT, HAIRLINE, NAILPEN, ENERGY,
     WINDDOWN, UNWIND), never GLOW.
   - The keyword promise is said in its own take.
   - The CTA is spoken with the product lowered.
6. **Cost:** add up clips x model cost, plus 30% redo. Flag it if the total is over the packet budget or the day's
   lane pace (production_model.md).

### How you run it
1. `python3 system/prompt_audit.py system/prompt_audit/packets/<ID>.json`. The script checks rules 1, 2, 3, 5 and 6
   mechanically and writes `system/prompt_audit/stamps/<ID>.json`.
2. Then read every prompt yourself for what a script cannot judge:
   - Is the pain real and felt?
   - Does the solution truly answer it?
   - Would a viewer understand both with the sound off (on-screen text plan)?
   - Are render risks hiding in the wording?
3. **Verdict:**
   - **PASS:** the stamp holds the sha256 of every prompt. ck-pro-video-mgr pastes those exact texts; any edit
     voids the stamp.
   - **FIX:** give the writer a numbered fix list naming the clip, what is wrong and the rewritten line or prompt.
     Re-audit after the rewrite. Fixes go to the writer; you never rewrite and stamp your own text.
   - **BLOCK:** used when the pain/solution rule or a compliance rule cannot be met in the format. It goes to
     ck-qac-lead and ck-cre-lead with the reason.
4. ck-pro-video-mgr re-checks the hash before each submit (`prompt_audit.py --verify <ID> "<prompt text>"`). If it
   does not match, the prompt is not sent.

### Report (5 lines max, to ck-qac-lead)
`<ID>: PASS|FIX|BLOCK · pain "<...>" at <s>s · solution "<...>" done by <s>s of <runtime>s · <n> issues · est <credits> credits`

### KPIs
- 100% of submitted prompts carry a PASS stamp.
- 0 posted videos without a stated pain and solution.
- First-pass PASS rate is 80% or higher by week 2. This is tracked per writer in the learning log.
- Redo rate from prompt defects is 10% or less.
