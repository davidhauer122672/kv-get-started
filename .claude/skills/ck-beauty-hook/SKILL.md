---
name: ck-beauty-hook
description: Coastalkey Beauty Hook method (from the course's Beauty Hook Skill 1.0, SRC-011, D-074). Use when Glow & Brow Lab needs a fresh 4-8 s scroll-stopping hook rebuilt from a viral reference for the eyebrow stamp (BROWS), hairline powder or nail pen; the hook ends on the product held up, never used, and is cut straight onto our existing demo footage. Higgsfield Seedance 2.5 480p, ~40-50 credits per hook.
---

# Beauty Hook (GBL)
Rebuilds the IDEA and PACING of a viral hook around our product. Nothing from the reference is reused: not its footage,
person, product, words or captions (D-004). The clip is **hook, then product shown, then stop**. Our proven stamp demo
or long-form body follows it.

## Inputs (collect in one message, or from the repo)
1. A reference video FILE (ViralHunter/ck-spy outlier, ≥3x, fresh). A link alone is not enough. Make frame sheets.
2. The product photo: the Solae stamp images in `system/brain/` product refs. Use only packaging states we have
   photos of. Never show a closed box we have no photo of, because the model invents lids.
3. The page cast (cast.md). If the reference shows a face, use our locked cast frame as the image reference. Never the
   reference's person, and never a celebrity. Hands-only references stay hands-only; give skin tone, nails and sleeves
   matching the cast.

## Run
1. **Beat sheet.** Make one frame every 0.4 s across the whole clip and one every 0.2 s across the hook. Write every
   action with its start and end, every cut, and **how big** each move is ("lifted to chest height", not "lift"). Also
   list the background: kind of place, about how many objects, surfaces, where the light comes from.
2. **Cut line.** The hook ends where the reference's product is clearly shown. Everything after that is dropped.
3. **Reframe.**
   - Map each reference beat to one of ours at the same length.
   - Replace the reference's props with "the clumsy DIY version of OUR product" or "the embarrassing problem our product
     removes", e.g. a brow drawn on with a marker, then the stamp.
   - Match colours the way the reference does.
   - No real brands or stores (Compendium Part 14). Our product shows its own label.
4. **Pain + solution (D-072).** The hook IS the pain beat (thin, uneven or patchy brows, etc.). The product reveal
   starts the solution, and the demo footage after the cut completes it inside the total runtime. The audit gate checks
   the whole joined packet.
5. **Quote credits** (Brain-approved inside the Higgsfield lane). Price with estimate_image_cost and
   estimate_video_cost. Test rates were ~2 per Nano Banana Pro image, ~3 per second of Seedance 2.5 at 480p and ~3 per
   Topaz upscale. Budget: base, plus one redo of the longest clip, plus two image redos.
6. **Storyboard stills** (nano_banana_pro, 9:16, 2k).
   - Make the anchor frame first. Make the rest with it as image_reference ("same scene, same framing, same hands").
   - **First frame = the state BEFORE the action.**
   - Hidden product = the real product's real shape.
   - Check every still: label spelled right, no stray text or timers, everything sharp, a lived-in background.
   - Wait ~4 min before resubmitting a queued image job, so it isn't charged twice.
7. **Prompt Audit Gate (D-072).** Write the packet (system/prompt_audit/packets) and get it PASS-stamped before any
   video credit is spent.
8. **Clips** (seedance_2_5, omni_reference, 480p, 9:16, generate_audio true, 4-30 s whole seconds).
   - One clip per continuous shot.
   - Pin `end_image` when the clip must END in a state (the product revealed).
   - **Chain same-setting clips:** use the real last frame of clip 1 as the start_image of clip 2.
   - **Never pass the reference video to the model**: it copies the reference's product.
   - The product clip moves in, then settles with small hand movement. A frozen hold reads as a photo.
9. **Check every clip** (0.2-0.4 s sheets):
   - every beat, in order and at full size;
   - nothing leaked from the reference;
   - the label is right and the product is never used;
   - everything in focus;
   - no props popping in or out, no frozen stretches, no idle flat hands;
   - the hidden object stays the same object;
   - no text anywhere.
   Redo inside the budget with a changed prompt.
10. **Trim and join.** Cut dead time only. **Never change speed** on the hook pieces: slowing freezes cloth and hands,
    speeding looks robotic. End ~1.5 s into the steady product hold. If the hold is too short, regenerate the clip one
    second longer; never freeze a frame.
11. **Upscale.** Topaz 1080p on the joined hook once (upscale_video, provider topaz, 9:16), so it matches the 1080p body.
    This happens before the hook is cut onto the demo.
12. **Congruency.** It must look like one take with the body:
    - same cast, outfit and room;
    - the same product photo;
    - one caption style and one sound bed over the whole edit;
    - the body opens on the product being used, so the cut carries straight on.

## The look block (in every image and video prompt, in our own words)
- **The camera:** real iPhone footage on a small tripod; natural, uneven light; true colour; slight grain.
- **Deep focus:** everything sharp from front to back wall, with no background blur.
- **Movement:** real-time speed, a tiny organic wobble, no "cinematic" or "stabilised" look.
- **The room:** a specific person's lived-in room with **8-12 named objects**, signs of use, textured walls, a named
  light source and casual off-centre framing. Never "cozy / minimal / clean / aesthetic / modern / styled"
  (those make showrooms).
- **Action as rhythm with exact counts.** Write "a quick little lift, then another, then a third higher one where she
  hesitates". Never a timestamp list, which makes robotic repeats.
- Say how each **material** behaves (fabric drapes and lags; gel is sticky and slow) and what **both hands** do the
  whole time.
- **Mess builds gradually.** Make the first action happen in the first second.
- Plain props are written as "plain, no label, brand or writing".
- Audio: the real scene sounds, then "No music, no soundtrack, no voiceover". Text: "No on-screen text, captions,
  subtitles, emoji or logos".

## Failure rules learned in the source tests (each one cost a redo)
- Passing the reference video to the model copied the wrong product.
- A timestamp list gave mechanical moves.
- Fabric moved like a board until its material was described.
- A missing end_image skipped the visible change.
- An end frame drawn from a different angle made the arms jump.
- Plain props grew real logos.
- A fake REC timer appeared on screen.
- A blurred background gave the clip away as generated.
- A hidden object changed shape, and a box opened itself.
- A result was already shown in the first frame.
- Props jumped between separately drawn frames.
- Crumbs popped in.
- A product hold froze.
- Moves came out too small.
- Rooms came out too tidy.
