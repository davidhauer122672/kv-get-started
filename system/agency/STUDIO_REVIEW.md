# Studio review of taste and design decisions (D-127, steps D-129, Dec 27, 2026)
Every task leaves a list of choices David did not specify. This review compares them with the best viral videos and our own
results and decides what stays, what goes and what waits. David gets the outcome; he approves nothing here.
**Before making a video, read "Rulings in force" below.**

## How it runs
1. **Collect.** Sunday evening, after the week's lists are in. One line per choice, with the other options really considered. Never invent options.
2. **Set aside what is not up for review:** anything David decided himself.
3. **Find evidence.** For each topic, three or more outside videos with the most views, some from the last 90 days, plus our own numbers, flops included: pull the full list of posts from Windsor, never a remembered one. Take apart outside videos that got three times their channel's usual views or more: hook, format, pacing. Take the pattern, never the footage, words or characters. Note link, views, date read, length, and whether it was seen as stills or without sound.
4. **Judge.** Three agents vote alone. Standard bench: ck-int-video-analyst (what the viewer sees), ck-cre-hook-writer (words, endings), ck-ana-experiments (is the evidence fair). Swap in ca-true-look for faces, hands, colors and demonstrations, ca-sound for sound, ca-offer for pages. The maker is never the only judge.
5. **First yardstick:** David's video standard (VIDEO_STANDARD.md) and his viral reference of Dec 27, 12:19 PM ET: a visible change every 3 to 4 s, captions of 2 to 3 words, first frame and first line understood muted. A choice that breaks it is dropped or changed.
6. **Rule.** Two of three decide; a tie keeps the current choice. No evidence means keep, marked "judgement". One viral video with a detail is not proof.
7. **Look at the finished video, not only the list.** On Dec 27 that found a crop that looked like a rude gesture and a demonstration that contradicted its own words. Neither was on a list.
8. **Send** exact changes to whoever owns the video, before its posting date. Running tests change for all versions or not at all.
9. **Record** new rulings below, newest first, and move any that later results disprove to "Reversed".
   Then add or change the matching lesson in lessons.json (its "match" text must appear in the ruling), run build_agency.py and audit_run.py (it names any ruling without a lesson), and compendium_check.py. Steps: LEARNING_LOOP.md.

Vote line: `item | KEEP, DROP or LATER | STRONG, SOME or NONE | reason naming the video or our number | exact change`.
STRONG: our own test, or several winners and a comparable flop agree. SOME: several winners share it. NONE: judgement.
KEEP: carry on. DROP: stop using it from the next piece; delete no files. LATER: one named side test; the current choice stays.

## Rulings in force
| Date | Ruling | Evidence |
|---|---|---|
| Dec 27 | DROP one unbroken talking-head shot. Change the framing every 2 to 3 s at sentence starts; better, cut to the thing being named | STRONG: our hosts lose 60 to 85% in 3 s; sleep Shorts at 8.6M and 3.3M change shot every 1 to 2 s |
| Dec 27 | CHANGE: in videos over 10 s a text change alone does not count as something new; the picture must change every 3 to 4 s | SOME |
| Dec 27 | DROP captions without a key word in color. One per phrase, chosen by meaning (action, product, number), never by word length | David's standard; movement Shorts at 2.1M and 931K |
| Dec 27 | DROP silent endings. Stop about half a second after the last word, or when the question can be read | SOME |
| Dec 27 | DROP "Are you 1 or 2?" as the comment ask. Ask for a memory or a story | SOME: 2 comments on 200,700 views |
| Dec 27 | End a duel on the good result, not the bad one | judgement |
| Dec 27 | CHANGE: AI label readable (about 44 px at 1080 wide, on a dark strip) and on screen the full length, off glasses, products and captions | David's label rule |
| Dec 27 | DROP colored bands on brow duels; the full scene fills the screen and shows both characters | David's standard |
| Dec 27 | DROP mirrored or reversed clips where lettering, a logo or hands show | judgement |
| Dec 27 | DROP holds of 8 to 9 s in story videos. Something changes every 3 to 4 s; the trouble is visible in frame one and said by 3 s | David's standard; faith Shorts at 107M and 83M |
| Dec 27 | CHANGE: gadget Shorts 25 to 40 s, not 55. Product working in the first 2 s, number and name on screen | SOME: 77.8M at 26 s; one exception at 120 s |
| Dec 27 | CHANGE: movement Shorts open with a challenge, not the move's name | NONE, worth trying: two got 1,935 and 1,143 views, but Shorts with question titles also got 350, 96 and 70 |
| Dec 27 | CHANGE: one ask per ending | judgement |
| Dec 27 | CHANGE: one night's gap is a lead. A winner needs 4 posts a side. For watch time, completion, comments or follows per view, a post under 200 views is unclear. For views there is no minimum: count every post, flops included, and compare medians at the same age | judgement |
| Dec 27 | KEEP side view for movement, slow movement, music only | SOME: own results |

## Saved for later (one side test each)
Full-screen movement Short. Payoff first. A voice on duels.
Everyday annoyance against seasonal gadget opening. A split for 2 s, then each side full screen.

## Watch
Platforms push reused material with small edits less. The seven recut TikToks use our own videos, so compare their views with fresh ones on Jan 5.

## Reversed
- Dec 27, by David ("I also don't like the cartoons that are being created"; no new cartoons, D-134): "KEEP cartoons for Facebook", "KEEP recutting our two best duels" (both are cartoons) and the saved test "cartoon host against realistic host". This is his standing rule, not up for review.
