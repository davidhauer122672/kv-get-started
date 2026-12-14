---
name: ck-longform-production
description: Coastalkey long-form production craft from the course's Health Long Form Skill 3.0 (SRC-011, D-074) - voice sentence, mic and room lines, the 6-pass clip QA, the delivery gate, the credit guard, the edit rules (pause-cutting, punch-ins, silent close-ups under speech, per-beat loudness, 10 ms joins) and the word-by-word serif-italic caption look. Use on every MSL/GBL/CEC long-form video together with ck-longform-scripts and ck-longform-nad-formats.
---

# Long-form production craft (SRC-011, D-074)
Our formats and claims come from the Compendium, ck-longform-scripts and ck-longform-nad-formats. This skill is HOW we
make, check and edit the clips. Where the course skill disagrees with the Compendium, the Compendium wins:
- **Model:** the course mandates Omni 1.2 Flash. We keep Veo 3.1 Lite (D-050), with Omni only for a riser's hook.
- **Stores and labels:** the course shows real stores and real labels. We use generic stores and unbranded finds
  (Part 14).
- **Products:** the course has the cast take or use the product. Ours never does.

## 1. Voice (every talking prompt)
- **The voice sentence.** Write one per cast member, saved in cast.md, and **paste it identically into every prompt**
  of a video.
  - Pattern: "Her voice is the real voice of a [age in words]-year-old [nationality] woman with [a light ... accent,
    never exaggerated]: [2-3 plain tone words], with small natural imperfections and a little vocal fry at the ends of
    phrases."
  - Never use "clear, professional, confident, smooth, crisp, studio, announcer": they pull toward a narrator.
- **No Flow "Character" preset voices.** The face holds from the start still alone, and preset voices were judged
  "extremely AI".
- **Mic + room sentence:**
  - Phone mic: "The sound is her phone's own built-in microphone about an arm's length from her mouth."
  - Room: "...and you can hear the kitchen around her: slight echo off the tile and cabinets, a fridge humming, faint
    birds outside."
- **Voice approval:** on a new cast voice, the first talking clip is sent to David once ("does the voice sound
  right?") before the rest are made. After that the voice sentence never changes within a video.
- **Pitch check:** `python3 system/longform/voice_check.py clips/*.mp4` flags any take more than ~22% off the median
  pitch (a yelled hook is excepted). A flagged take gets regenerated.

## 2. Credit guard (never pay for the same clip twice)
- `python3 system/prompt_audit.py --submit <ID> <shot> "<prompt>"` runs before EVERY paid submit.
- **It refuses:**
  - an unstamped prompt;
  - the identical prompt again for the same shot (it would fail the same way);
  - a 4th take of one shot.
  It also logs each take to `system/prompt_audit/spend/<ID>.json`.
- **After it refuses:** a redo needs a CHANGED prompt that names the cause. After 3 failures of one shot, simplify the
  shot (one action, a new framing) and re-audit. One course student paid 450 credits for one clip made 4 times.

## 3. Clip QA: 6 passes on every clip, then again on the final cut
1. **Words.** The line is said exactly, with no stumbles and no repeated or extra words.
   - Numbers are said exactly as written, and initials keep every letter ("N-A-D plus").
   - A repeated ending is only OK if it starts 0.3 s or more after the full line.
   - Speech starts within ~1.5 s and ends with at least 0.25 s of clip left.
   - (Automatic word and stumble check: blocked until huggingface.co is allowed. Until then, use frames, speech-span
     and David's listen.)
2. **Body and hands.**
   - Two arms, two hands, five fingers each.
   - For every held object, ask "which hand holds it now?".
   - Hands toward the lens get a dense 0.15 s sheet.
   - One face through turns and shouts.
3. **Objects.**
   - Nothing pops in or out.
   - **No generated text anywhere.**
   - Labels match the photo in every frame.
   - Body models keep one shape and size.
   - Pours land inside.
   - Recipe food only moves forward, and the closing bite is a real bite.
4. **The cast.**
   - Same age, face and hair; the outfit matches cast.md.
   - No ring, watch or mic that isn't in the identity still.
   - Marks on the correct side.
   - Mouth visible on talking lines.
5. **Voice.** Pitch check, as in section 1.
6. **Across shots.**
   - One room, one outfit.
   - The product stays in the same hand on the same side.
   - A prop never leaves and comes back (except its destructive payoff).
- **Delivery gate:** a flaw you can name is a flaw you fix. Never post a video with a "known issues" list. Use a clean
  stretch only if the defect lies wholly outside it, with 0.2 s of margin.

## 4. Edit rules (system/longform/render_longform.py --plan)
- **Speed:** 1.15x on the whole cut only. Never speed or stretch single pieces.
- **Cut points:**
  - Start each line 0.08 s before speech and end 0.10 s after it.
  - Never cut right on a word's end ("dollars" becomes "dollar").
  - Split takes at pauses of 0.25 s or more and drop the pause.
- **Punch-ins:** neighbouring pieces of one take change scale by 0.1-0.2. A take over ~4 s on one framing gets a
  punch-in at a phrase boundary. No zoom on the hook or on first-person shots.
- **Silent close-ups:** they never get their own beat. They sit UNDER the words that name them, using the action
  part, not the wind-up.
- **Loudness:** level each beat toward one talking level (at most ±6 dB). The hook may stay up to 7 dB louder, and is
  only ever turned down. Joins get a 10 ms fade so cuts never click.
- **Ending:** end on the last word + 0.1 s.

## 5. Captions (the reference look; replaces all-caps chunks for long form, D-074)
- Words appear **one at a time as spoken** and stay until the phrase completes, then clear.
- At most 2 short lines, **fixed position** (line 1 at y≈1165 of 1920, line 2 one step below), centred, never drifting.
- Ordinary words: white tight sans (MLF Caption Sans). The **1-2 words that carry each phrase are set larger in
  Instrument Serif Italic**, with a soft dark halo, no box and no outline. Both are OFL fonts, in system/longform/fonts.
- Emphasis on roughly 1 word in 5-8: the body part, the feeling, the ingredient, "NAD+", the comment word. Never a
  filler word, and never the same word in neighbouring phrases.
- The text is the SCRIPT's words; the voice only supplies the timing.
- Never cover a face or the main words of a label.
- Keep the "AI-generated" and "#ad" labels in their own top band.

## 6. Notebook
After each video, append to `system/brain/learning/ck-pro-editor.md` and `ck-pro-prompt-eng.md`:
- the prompt fixes that worked;
- David's feedback, as a rule for the next video;
- the redo rate. From 5 videos on, use our own redo rate instead of 30%, never below 25%.
