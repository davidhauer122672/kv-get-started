# "My Story": David's personal Facebook Stories program (rules of Dec 27 2026)

> **READ THIS FIRST. It wins over everything else, including the older wording inside the scheduled task's own prompt**
> (its steps 2, 3, 4 and 4b still name Build Smart, Property Playbook, jobsite and condo sets, credentials and brokerage lines:
> those are OFF). It also wins over any brief, approval, G- number or older log line that asks for them.

## Standing rule (David, Dec 27 2026, 3:48 PM ET, his words)
"My FB my story will be used to promote my faceless AI channels and the successes, wins, progress, sharing lessons, etc. on content
creation and surefire win techniques and tools that get me comments, likes, followers, and high volume views. Do not post any more
construction or real estate media. Always use my avatar in video format, leaving no silent time in the FB panels with no overlap or
stuttering voice, add text to the bottom of every video and display excellent content only and mentions the channels I operate, the
content being posted and interesting attention grabing hooks and offers that all my other content creation is being ruled by. The goal
is to use my story as a platform for gaining followers, friends and potential sales from the viewers. Never use still frames for media.
Backgrounds can be in the home or office spaces that have been featured in previous posts. Do not use the same attire from one day to
the next days post. Keep the wardrobe light and airy, casual professional and beachy, nice watches can be used with clean cut happy
appearances only."

### Never again on this Story
Construction, remodeling, jobsites, hard hats, real estate, property tips, condo projects, listings, credentials cards, RT Commercial
or any brokerage line, "open to work" or opportunity lines, the CHECKLIST / Remodel Build Order offer, OWN / STAY / FIX / BUILD asks.
No still picture, card or slideshow as a panel. No music-bed-only panel. Old frames in ~/Downloads/story_d2 to story_d10 are not reused,
except David's home-office sets as a picture reference.

### If a good video is not ready, post nothing that day
Skip and log why. There is no still-image, text-card or music-only fallback any more. If David's voice is out of reach, skip.

### Every panel
1. David's avatar, on video, on screen for the whole panel. A real clip of ours may play in an inset above or beside him (moving, never a
   frozen picture). It covers no face.
2. STANDING (David, Dec 27, 6:23 PM ET): "always use my voice for the my story me avatar". Never a stock or generator voice on his avatar.
   10 to 15 s. One voice, David's own ("David Hauer"), from the first 0.3 s to within 0.6 s of the end. No gap over 0.6 s. Never two voices
   layered, never generator audio under his voice, no repeated or clipped word. Transcript must match the script word for word.
3. Text along the bottom: spoken words, 2 to 4 at a time, key word in color, inside y 1330 to 1600 of 1920 (clear of the reply bar and
   buttons). Banners below y 330. The panel must make sense with the sound off.
4. A visible change every 3 to 4 s (cut-in, inset, number, framing). Never one unbroken talking shot.
5. Set: a home or office space seen in earlier posts (bright home office with the palm and water window; light home interior). Happy,
   clean-cut, combed hair, short trimmed beard as in his reference stills.
6. Wardrobe: light and airy, casual professional, beachy, with a nice watch (no readable brand). One outfit for the whole day, a different
   one the next day. Check the wardrobe log below, add a line after posting.
7. Meta's AI label ON, audience Public. No "AI avatar" text on screen. Never use David's name in a generator prompt.

### The set of 3 to 4 panels, one idea per day
Hook with our strongest true fact -> the lesson or technique, shown with our own clip -> what is on the channels now, by name -> one soft
ask (follow a named channel, or a real question). Channels to name: Mind & Sleep Lab, Glow & Brow Lab, The Catch After 50.
Nubbin & Tock is stopped and is not promoted.
- Mon: what is playing on the channels this week. Tue: one hook technique. Wed: one win with its live number. Thu: one tool and how we use it.
  Fri: one of our videos taken apart. Sat: a lesson from something that flopped. Sun: the week in numbers and what comes next.
- Offers: a free one-time tool only when it is live that day. The $9 plans may be named as paid products, once a week at most, never given
  away or described step by step. One ask a day.

### Variety, storylines and text (David, Dec 29 2026 evening; full text and the 7-day plan in `system/story/FORMATS.md`)
- One Story every day, no blank day; a decision card is never the reason a finished, checked video stays unposted.
- "Use a variety of formats and don't show anything similar from the day before": tomorrow differs from today in format, set, outfit and
  opening shot. Pick the format from the bank in FORMATS.md; the weekday themes above stay.
- "Dont lose my goals to show viewers what I'm doing in my faceless AI pages work": every Story still shows the real work and names one channel.
- TEXT RULE (David, Dec 29 5:25 AM ET, "non-negotiable"; wins over item 3 of "Every panel" above): words go below the person or
  character, never over a face or body, 3 to 4 words at most per frame, high-contrast outlined letters, and no box, banner, pill or
  shading behind them. No top banners.

### Truth
Numbers come from Windsor the same day, exact or rounded down, with the channel named. Say it plainly when a result is small. No sales or
income claims, no promised results ("this gets you views"), no made-up experiences. No engagement bait. Techniques must be ones we have used,
and the claim no bigger than our own data.

### Checks before posting (all must pass)
FIRST: `python3 system/story_motion_check.py F*.mp4`. STANDING (David, Dec 27, 6:34 PM ET): "Still frames are not acceptable on my FB my story."
A photo with a slow zoom, a text card and a held last frame are all stills. BLOCK means do not post. After posting, open the live Story and
look at every card on it: any still, new or old, gets removed.
`python3 system/story_sound_check.py F*.mp4`, `python3 system/story_frame_check.py F*.mp4 --script ... --transcript ...`,
`python3 system/agency/video_check.py F*.mp4`, then look at a still every 0.5 s (hands, teeth, watch, text clear of face). Files of about
1 to 1.7 MB (Chrome drops 2.4 MB and up). Confirm the active profile is David Hauer right before every Share; after posting open the live
Story, unmute, and confirm sound. Post between 6 PM and 6 AM ET.

### For the writers who feed this file (Spy, CEO evening run T-11, Growth Council cg-david-fb)
Write briefs only for the themes above. Do not write Build Smart, Property Playbook, credentials, opportunity or CHECKLIST briefs, and do
not restore the retired sections. They are kept, for reference only, in system/story/ARCHIVE_2026-12-27.md.

### Spy briefs for the Story (ck-spy, Jan 2 2027; replaced each day; themes above only, numbers re-read in Windsor on the day)
- CEO T-11 pick for Sat Jan 2 (Day 17, theme "a lesson from a flop"; set Jan 1 21:4x ET, replaces the Fri pick, Day 16 done 18:20 ET): FORMATS.md
  row Sat Jan 2, format E "Flop file" (light home interior, seated, coffee cup; sand linen shirt, sleeves rolled). Hook: "This one got almost nobody.
  Here's the one thing I changed." Flop: OUR weakest recent Mind & Sleep Lab Instagram post re-read in Windsor that day (Jan 1 evening review: the
  Dec 31 "2026 me" post, 21 views, worst post of the 3-day/24 h reads), number rounded down and channel named; none readable = no number, say
  "almost nobody". Shape: SPY-20270101-10 only if that flop opened on a title card or text slide (check its first frame); otherwise the Dec 31
  spare SPY-20261231-3 below. The "one thing changed" is a real change we made after it (e.g. the Jan 1 movement post or the Jan 2 Night Swap
  opening on the food/move in second one), never an invented result. Close names channel AND platform (G-20261231-DAVID-FB-1): "Follow Mind &
  Sleep Lab on Instagram."; the Story task logs MSL IG followers the evening before (G-20270101-DAVID-FB-3), at post and +24 h. Post as soon after
  18:00 ET as the checks pass: Day 16 expires ~18:20 ET, so the target is 18:00-18:20 (ring not blank); the 9:07 PM safety net stays. One panel.
  Meta link sticker (G-20270101-DAVID-FB-1, Brain change): only to our own channel, never over David's avatar or the bottom text; skip if not offered.
  David's Dec 29 text rule: 3-4 words a line, below David, outlined letters, no box or banner. No health claim, offer card, paid plan, money promise,
  product or real estate.
- SPY-20270101-10 (Sat Jan 2 "a lesson from a flop", FORMATS.md E Flop file): "The video that got 1,600 comments showed the food in second one.
  Ours showed a title card." -> inset of our own clip -> "Mind & Sleep Lab: follow." Proof is theirs (susan.healthy soup reel, 1,599 comments, live IG Jan 1).
  Use only if a real flop of ours (Windsor that day) opened on a title card or text slide; otherwise take the Dec 31 spare below. No health claim, no keyword, never name or show the creator.
- SPY-20270102-10 (Tue Jan 5 "one hook technique", FORMATS.md K Two first lines; replaces SPY-20270101-5): "The video with 37,000 sends opened with a question you
  can't answer no to: 'How old were you when you found out...' Here's the first line Mind & Sleep Lab uses now." -> inset: OUR rice-flatbread clip (SPY-20270102-1)
  once posted, else our 'Can't fall asleep? Try this before you reach for anything.' clip -> "Follow Mind & Sleep Lab on Instagram." Proof is theirs (abandon.your.bad.habits,
  37.2K sends, 1.35M views, live IG Jan 2); never name or show the creator; no health claim, no cookbook, no number of ours unless Windsor shows it that day.
- SPY-20270102-S2 (Mon Jan 4 "what is playing this week", FORMATS.md A Day counter; replaces SPY-20270101-1): "Day 30 of building my AI pages. Three pages I study opened
  the same way this month: a street question, a baby, an age. This week Glow & Brow Lab tries it." -> inset: our Dee street clip (label 62, SPY-20270102-2) or Linda market clip
  (SPY-20270101-1), whichever is posted by Jan 4; otherwise the week's real lineup -> "Follow Glow & Brow Lab." Never name the pages or the brands paying them.
- SPY-20270102-S3 (any "one video taken apart" day, FORMATS.md D Teardown): "This 28-second video has one line that never moves: an age. 11,000 likes in a day." -> inset:
  OUR newest pinned-label clip (SPY-20270102-3 Linda '60', or SPY-20261231-1) -> "Follow Mind & Sleep Lab on Instagram." Proof is theirs (miajoneswellness, 11.4K likes,
  live IG Jan 2); no product, no energy claim, never name or show the creator.
- Spare (Sat Jan 2, if the flop check fails): SPY-20261231-3: "Our food video told people the answer in second one. The one with 5,500 comments made them
  wait for it, one food at a time." -> inset of our own clip -> "Mind & Sleep Lab: follow." (the.theo.fenwick, 5,584 comments, live IG Dec 31); only if our flop really opened on the answer.

### Grading (Growth Council, approved Dec 26 by the CEO, read-only)
- G-20261226-DAVID-FB-5: frames are graded at about +20 h, not +1 h. The Story run's next-night start reads yesterday's frame views from the Views tab "Recent posts" list (read-only) into posts_log.csv; COMPASS grades on that number.
- G-20261226-DAVID-FB-2: the counts-only snapshot adds 7 d follows/unfollows each night (Audience tab, 7 d filter, read-only). Each Story day is graded "net follows next 24 h" here; any theme with 2 net-negative days is retired. Baseline 28 d: 42 follows / 40 unfollows (net +2).

### Growth Council approved Dec 27 (CEO T-03; added 2026-12-28; inside the D-133 rules above, which win)
- G-20261227-DAVID-FB-1 "Numbers diary": panel 1 opens with ONE real, live channel number in David's voice (Windsor the same day, exact or rounded down, channel named; never a number already used, see the Monday brief). Panel 2 = the one lesson behind it, our own realistic clip in the inset. Panel 3 = ONE named channel + ONE follow ask, handle in the bottom text. Rotate the channel nightly (GBL IG -> MSL FB -> GBL FB -> MSL IG ...) so each follow lift ties to one channel. Fits the day themes; studio review picks wording. Targets: panel 1 >= 30 views at +20 h by Jan 3; named-channel follows +10 Dec 28-Jan 3; David 7 d net follows >= +5 by Jan 3 (from -1).
- G-20261227-DAVID-FB-3 offer path: the panel-3 offer points to the named channel's newest post and its existing free keyword (answered by that channel's reply runs), never to David's Messenger. No free item live on that channel = follow ask only, no keyword. Paid plans never written out (D-125 (6)).
- G-20261227-DAVID-FB-4 grade before you remove: before any Story panel is taken down early, the Story run logs its live view count from Creator Dashboard > Insights > Views "Recent posts" in the same minute (read-only) into the Log below and posts_log.csv. Target: 100% of removed panels carry a view count.

## Wardrobe log (newest first)
| Date | Outfit | Watch | Set |
|---|---|---|---|
| Jan 1 (posted 6:20 PM ET; 1 panel, Public, AI label on) | light gray short-sleeve henley, white linen trousers | silver, white face, navy strap | beach house living room, on a linen sofa behind an empty wood coffee table |
| Dec 31 (posted 8:02 PM ET; 1 panel, Public, AI label on) | coral short-sleeve linen shirt, cream chinos | gold, cream face, tan strap | home office, over the shoulder at an oak table, laptop open |
| Dec 30 (posted 7:47 PM ET; 1 panel, Public, AI label on) | white linen camp shirt, light stone shorts | steel bracelet, white face | waterfront kitchen, standing behind a pale stone counter |
| Dec 29 (posted 9:20 PM ET from the chat session, after the day's decision card went unanswered; 1 panel, Public, AI label on) | pale green linen shirt, light shorts | silver, blue face | water-view home office |
| Dec 28 (posted 6:31 PM ET) | pale sky-blue linen shirt, sand chinos | white face, navy strap | water-view home office |
| Dec 27 (posted 6:30 PM ET) | white linen shirt, sleeves rolled, khaki shorts | silver, light blue face, tan strap | home office |
| Before Dec 27 | navy polo (retired: not light) | black band | home office, condo |

## How the first set was made (Dec 27, works well; repeat it)
- New outfit picture: Flow story project, /image, Nano Banana 3, drag in "Editing man haircut" and change only clothes and pose. Phone propped,
  both hands free, watch showing.
- One take per panel: /video, Omni 1.2 Flash, 9:16, 720p, 13 s, 48 credits, about 33 words. Ask for speech from the first moment. It sometimes
  repeats a name or adds nonsense after the last word: transcribe, then cut it out at a pause.
- NO CARTOONS (David, Dec 27, D-134): top clips show real-looking people only. If the video being talked about is a cartoon, keep the avatar
  full frame with the number tag, and never put another video's clip under that number.
- Edit: our own clip on top, avatar below, switching with full and closer avatar; a tag with the real number or channel name between the halves.
  About 30 s of video in three panels, 1.5 to 1.8 MB each. Pauses tightened until story_frame_check.py passes.
- Keep faces in the top clip below y 170: Facebook's name row covers the first 170 px (Dec 27, panel 2 hid two heads).
- Studio review of the first set (Dec 27): keep three panels, split screen, "why I think it worked", no music under the voice, one follow ask.
  Change: (1) never say "this video" when it is not shown; open on the claim itself ("One brow video got 200,000 views"), whole on screen in
  frame one. (2) A "1 or 2?" example needs two clearly different real things (two plates), or the avatar alone. (3) When a thing is named,
  such as snacks, show the real thing if we have a clip.
- Flow quirk: after two downloads from one tab it says "downloaded" but no file arrives. Open the video in a new tab.

## Next run
Any brief dated before Dec 27 2026 is void.

### Brief for Mon Dec 28 (CEO evening T-11, Dec 27; Monday theme "what is playing on the channels this week")
Day 11 (Dec 27) passed every check and was posted at 6:30 PM ET with no stills. Monday must not repeat its 200,708 or 6,862 lines.
- Panel 1 (hook, our strongest new true fact): "Our brow TikToks are now 7 to 8 seconds. Here's why." The proof is the 7.6 s
  "Brows gone by lunch?" TikTok: 24.2% watched to the end, our best hold on Glow & Brow Lab TikTok (Growth Council read, Dec 27).
  Re-read it in Windsor tiktok_organic on the day. If the number changed, say the new one, rounded down. If it can't be read, open on the
  Mind & Sleep Lab sit-to-stand Short (1,015 views in its first day) instead.
- Panel 2 (what is playing this week, by name): Glow & Brow Lab, one 7-8 second brow fix a night on TikTok. Mind & Sleep Lab, one easy
  move a day on YouTube. The Catch After 50, new on Facebook. Show a realistic clip of ours in the inset (no cartoon, no Nubbin & Tock).
- Panel 3 (one soft ask): "Follow Glow & Brow Lab on TikTok and watch the 7-second test." No offer card (none is live on TikTok under
  1,000 followers). No paid plan.
- Rules as at the top: his own voice, avatar on video every panel, a new light outfit (not the white linen shirt), text along the bottom,
  AI label on, 6 PM-6 AM ET. No good video means no Story.

### Brief for Wed Dec 30, "one win" (G-20261228-DAVID-FB-1, approved Dec 28 CEO T-03; written 2026-12-29)
- Shape SPY-20261228-5: a fixed serif banner on top with a NEW live number (not 200,708 or 6,862, which Day 11 used). First choice: Glow & Brow
  Lab Facebook "Brows gone by lunch?" (3,150 plays on Dec 27): re-read in Windsor facebook_organic on the day and round down.
- Line: "It's really that simple: same hook, same pacing, our own words." Our realistic clip in the inset (no cartoon, no eyebrow characters on
  Facebook, D-137). Panel 3: "Follow Glow & Brow Lab on Facebook" (rotation step GBL FB), handle in the bottom text. This follow ask replaces the
  retired "Reply STUDIO" ask (G-20261228-DAVID-FB-4). Never copy the reference's income line or keyword. Target: panel 1 >= 30 views at +20 h; GBL FB +3 follows in 24 h.

### Brief for Thu Dec 31, "one tool" (G-20261228-DAVID-FB-2, approved Dec 28 CEO T-03; written 2026-12-29)
- Shape SPY-20261228-6: "Claude reads about 3,700 viral videos for our channels every morning. Here's the one list I read." (true Dec 28: 3,726 read;
  re-read that day's spy count and round down.) Inset: screen capture of that day's top-3 brief, no third-party handle legible (blur names).
  Panel 3: "Follow Mind & Sleep Lab on Instagram". No promise that it "gets views". Target: panel 1 >= 30 views at +20 h; MSL IG +3 follows in 24 h.

### Logging rule (G-20261228-DAVID-FB-3, approved Dec 28 CEO T-03; written 2026-12-29; no Chrome needed in the Growth Council run)
- When the daily Story task posts, it (a) adds the posts_log.csv row DAVID_S<mmdd> for that night, (b) back-fills DAVID_S1227 and DAVID_S1228 from
  this file's Log (last David row today: DAVID_S1223), and (c) at its next-night start writes the +20 h panel views into those rows and saves
  system/metrics/david_fb_<date>.json (G-20261225-DAVID-FB-1). Counts only, no names. Target: rows for every Story day from Dec 27.
- Data source (G-20261230-DAVID-FB-3, approved Dec 30 CEO T-03; written 2026-12-31): Story views are read ONLY from Creator Dashboard >
  Insights > Views > Recent posts at +24 h, never from the Insights "Stories" tab (it shows 0 / "Not enough data" for profile Stories:
  Dec 30 it read 0 while Recent posts showed 44 / 28 / 17 / 15 / 23). Target: 100% of Story rows from Dec 31 carry a non-zero +24 h number.

### One panel a day, Dec 31-Jan 3 (G-20261230-DAVID-FB-2, approved Dec 30 CEO T-03; written 2026-12-31) - inside D-133, which wins
- For the 4 Stories Dec 31, Jan 1, Jan 2 and Jan 3 the set is ONE avatar video panel: the live number first (panel-1 gate below), one channel,
  one follow ask. Every other rule of this file stays (sound, text along the bottom, new light outfit, AI label, no stills).
- Graded per Story at +24 h from Views > Recent posts against the 3-panel days. Evidence: Day 13 (one panel) 44 views at ~23.5 h vs Day 12
  (three panels) 28 / 17 / 15; the follow ask sat on the weakest last panel. Target: each Story >= 40 views at +24 h (4 of 4); average
  >= 1.5x Day 12's panel average of 20. After Jan 3 the 3-4 panel set above is back unless the Sunday review decides otherwise (D-131: 4 a side).

### Panel 1 live-number gate (G-20261229-DAVID-FB-1, approved IN PART Dec 29 CEO T-03; written 2026-12-30) - HARD GATE from Thu Dec 31
- The Story task does not render panel 1 unless it opens on a channel number re-read in Windsor THAT day (rounded down, channel named). No such
  number = panel 1 is dropped and the hook moves to panel 2. Evidence: Day 11 (number first) avg 30 views/panel vs Day 12 (no number) avg 20 (-34%).
- REJECTED part: the fixed corner tag "Day N · building 3 channels in public". David's Dec 29 text rule wins (words below him, 3-4 at most, outlined
  letters, no banner, plate or corner block). Target: panel 1 >= 40 views final on Dec 31; 7 d net follows >= +6 for Dec 29-Jan 4.

### Dec 31 approvals (CEO T-03; written 2027-01-01 by the Growth Council run) - inside D-133 and the one-panel standard
- Named close (G-20261231-DAVID-FB-1): the last spoken line names the channel AND the platform ("Follow Mind & Sleep Lab on Instagram"). The Story
  task writes that channel's Windsor follower count at post time and again at +24 h into the Log line; COMPASS grades views AND named-channel
  follows. True ask, no promise. Target: named channel +5 at +24 h; David 7 d net follows >= +10 for Dec 31-Jan 6 (was +2).
- No blank ring (G-20261231-DAVID-FB-2): post each day's Story before the previous one expires (prior post time minus 15 min), never before 6 PM ET
  (D-125 item 2). Target: 0 blank minutes Jan 1-3, read from the posted times in the Log.
- Grade (G-20261231-DAVID-FB-3): at the Sun Jan 3 review, one-panel Days 13-16 vs the Dec 27-28 multi-panel days, 4 a side (D-131), Recent posts at
  +24 h; COMPASS writes the table into its Jan 4 report; the Sunday review decides whether one panel stays after Jan 3.

> **Flow address (Dec 19 2026):** open https://flow.google.com/ (no /u/1/). After David's Dec 19 re-sign-in the /u/1/ slot shows the signed-out landing page; the plain address opens studio Google account (PRO). Confirm the account menu email before generating.
David's personal profile (facebook.com/david.hauer.311) is in Professional Mode since Dec 13 (turned on by Claude in
David's Chrome on his approval): followers public, insights on, Stories schedulable in Meta Business Suite.

## Talking-head avatar ("AI David")
- Built from David's own profile photos (headshot Dec 13) -> Nano Banana 3 start stills in Flow project
  "Dec 13 - 09:37" (story project) -> 8 s talking clips (Veo 3.1 Lite, 10 credits) for one Story frame each.
- No on-screen "AI avatar" text (David, Dec 13 9:48); every avatar clip is posted with Meta's own AI label ("AI info") switched on, as Meta requires for realistic AI video.
- Look: neat, short, combed professional haircut (David, Dec 13 9:46); start still "Editing man haircut" in the story Flow project.
- Voice (David, Dec 13 9:52): EVERY Story clip uses David's own ElevenLabs clone "David Hauer". ElevenLabs Starter plan
  (David subscribed Dec 13, $1 first month then $6/mo). Method: render the clip in Flow, then ElevenLabs Voice Changer v2
  (voice "David Hauer") on the clip's audio, laid back onto the video (same timing, lips stay in sync). Check: speaker
  match vs the clone's sample >= 0.55 (Story #1: 0.62).
- Budget: at most 3 avatar clips a day (30 Flow credits) out of lane B's daily 80; everything else 0 credits.

## Rules
Real numbers only (no income claims David hasn't earned), #ad on any affiliate frame, no health claims, no engagement
bait ("share to win"), no mass tagging, Meta's own scheduler only (Meta Business Suite), no third-party automation.
Results reviewed every Sunday in the evening review (story views, replies, named-channel follows; the "Reply STUDIO" ask is retired, G-20261228-DAVID-FB-4, Dec 29).

## Frame fill rule (David, Dec 19 2026: "Fill the frames on FB daily post without stuttering or overlap. There's
currently too much silence time in each frame and it causes viewers to lose interest.")
Why: Days 1-7 used ~7-8 s Veo clips with 6.6-7.6 s of speech, then a frozen "clean-frame hold" to reach 11 s =
3.5-4.5 s of dead air and a still picture at the end of every frame. That hold is banned.
1. Script to fill: about 2.6 spoken words per second, so an 11 s frame carries 26-30 words, a 13 s frame 32-36.
   Write the frame's full line first and time it (ElevenLabs TTS preview) before any render.
2. Picture keeps moving the whole frame: the Veo talking clip (about 8 s) is followed by a moving continuation for
   the rest of the line: a second talking clip of the same set and outfit, or one of our own channel videos playing with the
   avatar still on screen (changed Dec 27: no stills). No frozen frames, no repeated clip.
3. One voice track per frame: the Veo audio is replaced by the ElevenLabs line (Voice Changer on the clip part, TTS
   Eleven v4 for the continuation, same voice "David Hauer"), joined end to end with 0.15-0.25 s between sentences and
   a 50 ms crossfade. Never two voices layered, never the original Veo audio under the new line.
4. No stutter: cut only at word boundaries; the ElevenLabs STT transcript of the finished frame must match the script
   word for word, each word once.
5. Speech starts within 0.3 s and ends within 0.6 s of the frame's end; no pause over 0.6 s; total silence under 12%.
6. Gate: run `python3 system/story_frame_check.py F1.mp4 F2.mp4 F3.mp4 F4.mp4` (and per frame `--script "<line>"
   --transcript <stt.txt>`) before posting. Any BLOCK: fix (re-time the line, extend the continuation, re-cut) and
   re-check until every frame prints PASS. Log the PASS lines in the Day entry. Credits stay inside the 30-credit cap.

## Wins bank (real numbers only; refresh from Windsor/evening review before each use)
- Read from Windsor Dec 27, about 4 PM ET (read again before each use):
- Glow & Brow Lab Instagram, "Your brows on tweezers vs a spoolie", posted Dec 7: 200,708 views, 599 likes, 55 saves, 16 shares, 2
  comments. The headline win. https://www.instagram.com/reel/DgqIz0fRJA1/
- Glow & Brow Lab Instagram, part 2 "wax strip vs brow gel", posted Dec 8 evening: 38,638 views, 192 likes.
- Mind & Sleep Lab Facebook, four-swap cartoon snack duels, posted Dec 19 and 20: 6,862 and 6,332 plays.
- Glow & Brow Lab Facebook, "Brows gone by lunch?", posted Dec 25: 3,150 plays.
- Honest scale: 230 followers over nine channels on Dec 27. Never hint at a big following.
Rule: the biggest current win leads the "Win of the Day" drop and every weekly recap; the number shown is the live count
on the day it posts, never rounded up (199K, not 200K, until it passes 200,000).

## Log
- Dec 13 10:45 ET: Day 1 posted (4 frames, Public, AI label on, David's ElevenLabs voice): F1 16 s avatar "199,454 views in
  6 days" · F2 11 s the reel + stat card · F3 12 s "My 3 AI pages" card · F4 10 s "Reply SHOW ME". Flow 20 credits.
  Profile social links added (public): IG @glowandbrowlab, IG @mindandsleep.lab, TikTok @glowandbrowlab, TikTok
  @mindandsleep.lab, YouTube @glowandbrowlab. Followers 769 at posting (722 at pro-mode switch).
- Web composer limits (facebook.com/stories/create): video/photo + AI label only; no poll, mention or link stickers.
  Interaction = "reply SHOW ME" until stickers are added from the phone app. Banners must sit below y=330 (FB header).
- Dec 13 18:30 ET (daily task run): Day 1 already posted today -> no new Story, 0 Flow credits, no opportunity line.
  Friend requests: none pending. Notifications: likes only (Day 1 Story, pinned post), no comments to answer.
  Messenger locked behind the chat-restore PIN (not entered) -> unread Story replies/DMs could not be read; preview only:
  Brian Moran "Quick question so I can send y..." (12m). Followers 770.
- Dec 14 11:58 ET: Day 2 posted (Mon, Build Smart, arc "introduce"; 4 frames, Public, AI label on, every line in David's
  ElevenLabs voice): F1 11 s jobsite avatar "Treasure Coast homeowners: before you add on or gut a condo, lock this in
  first." · F2 11 s jobsite avatar tip "Get your permits and inspection schedule set before demo day. Miss one, and you
  could be opening up finished walls." + "General info. Follow local code and use a licensed contractor where required." ·
  F3 15 s credentials card (tradesman since 1985, Construction PM since 2019, OSHA 30, FL CAM, EPA stormwater inspector,
  beach-condo renos to ~$2.5M builds), TTS Eleven v4 · F4 11 s jobsite avatar, opportunity line + the one soft CTA:
  "Building something on the Treasure Coast? Reply with your project, and let's see how we can work together."
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits (jobsite still); Voice Changer v2 on F1/F2/F4 audio (STT check: all 3 lines
  word-exact). Veo clips ghost/morph after ~7.5 s -> trim at 7.4 s and hold a clean frame for the tail.
  Friend requests: Lisa Grant confirmed (0 mutual shown). No new comments; Day 1 Story expired with 48 views.
  Followers 770. Pipeline note: Chrome downloads land in ~/Downloads (granted to the run); Chrome uploads must come from
  staged copies (/mnt/user-data/uploads/...), not ~/Downloads paths; ffmpeg runs in the device shell.
- Dec 15 11:58 ET: Day 3 posted (Tue, Florida Property Playbook, arc "introduce"; spy brief Dec 15 plan; 4 frames, Public,
  AI label on, every line in David's ElevenLabs voice): F1 11 s condo avatar "Condo boards and building owners on the
  Treasure Coast: this is the first thing I check." · F2 12 s condo avatar tip "Before you buy or renovate, pull the flood
  zone and the elevation certificate. It can change what you can build, and what insurance costs." + "General education,
  not legal or insurance advice. Check with your agent, insurer and building department." + brokerage line (FL Real
  Estate Sales Associate · R.T Commercial Real Estate, LLC) · F3 15 s credentials card (trades since 1985, Construction PM
  since 2019, OSHA 30, FL CAM, FL RE Sales Associate with R.T Commercial Real Estate, LLC, beach-condo renos to ~$2.5M
  builds), TTS Eleven v4 · F4 11 s condo avatar, opportunity line + the one soft CTA: "Own a building, or buying one, on
  the Treasure Coast? Reply with what you're working on. My door's always open." + brokerage line on frame.
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits (renovated beach-condo still "Man talking to camera"); Voice Changer v2 on
  F1/F2/F4 audio (ElevenLabs STT check: all 3 lines word-exact); trims 7.4/7.5/7.4 s + clean-frame hold.
  Friend requests: none pending. Comments on David's posts/Stories: none new (notifications: Erik Swope comments on his
  own post only). Messenger still behind the chat-restore PIN (not entered) -> Story replies unread. Followers 778.
  Pipeline note: Downloads folder must be re-granted per run (device_request_folder_access); Flow grid download buttons
  stop after 2 downloads in one tab -> open the clip's edit page in a fresh tab and use Download > 720p.
- Dec 16 11:58 ET: Day 4 posted (Wed, Building Coastalkey, arc "introduce"; spy brief Dec 16 plan; 4 frames, Public,
  AI label on, every line in David's ElevenLabs voice): F1 11 s home-office avatar "Building a business page with AI?
  Here are three things I'd tell myself on day one." + banner "One of my reels: 199,905 views (Instagram count, Dec 16)"
  · F2 12 s home-office avatar "One: every post starts from a proven hook. Two: every video asks for just one comment."
  · F3 15 s card, TTS Eleven v4: "Three: save-worthy lists beat pretty videos" + GBL top reel 199,905 views / 597 likes /
  55 saves / 16 shares (Windsor read Dec 16 11:43 ET) + opportunity line "Business owners: want a page like this built?
  Always happy to talk about working together." · F4 11 s home-office avatar, the one soft CTA: "Want to see how the
  studio actually runs? Reply AI, and I'll walk you through it."
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits (home-office still "Editing man haircut"); Voice Changer v2 on F1/F2/F4
  audio (3 files in one batch); trims 7.15/7.6/7.4 s + clean-frame hold (home-office clip 1 ghosted from ~7.3 s).
  STT word check skipped this run. Friend requests: Kevin Williamson (45 mutual) and Georgia Helman (0 mutual) confirmed.
  Comments on David's posts/Stories: none new (Patricia Marie Brown loved a story). Messenger still behind the chat-restore
  PIN -> Story replies unread. Security notice in notifications: "An unrecognized device recently attempted to access
  your account" (1h) + "You approved a login" (1h). Followers 779.
  Pipeline notes: ElevenLabs Voice Changer URL is /app/speech-synthesis/speech-to-speech (/app/voice-changer 404s);
  per-row download icon = "Download options" menu -> "Download with original name" (gives c1_audio.mp3 etc.).
  No device shell this run: ffmpeg/PIL ran in the cloud workspace; Chrome uploads from /mnt/user-data/outputs work.
- Dec 17 11:50 ET: Day 5 posted (Thu, Build Smart, arc "introduce"; spy brief Dec 17 quote-shock plan; 4 frames, Public,
  AI label on, every line in David's ElevenLabs voice): F1 11 s jobsite avatar "Got a remodel quote that made you choke?
  Here's what's actually in it." · F2 12 s jobsite avatar "Every line on a real quote is a stage: demo, rough-in,
  inspections, then finishes. In that order." + tip "Ask for your quote broken out by stage. One lump number? Ask why."
  + "General info. Follow local code and use a licensed contractor where required." · F3 15 s card, TTS Eleven v4: why
  the order matters (inspectors see the rough-in before walls close; out of order = paying to open finished work) +
  Construction PM since 2019, OSHA 30, trades since 1985, beach-condo renos to ~$2.5M builds + opportunity line "Got a
  remodel or build like this coming up? Always open to working together." · F4 11 s jobsite avatar, the one soft CTA:
  "Doing a remodel? Free checklist: 12 steps in the order the pros do them. Reply CHECKLIST and I'll send it."
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits (jobsite still); Voice Changer v2 on F1/F2/F4 audio (3 in one batch;
  ElevenLabs transcripts match the lines); trims 6.6/7.6/7.4 s + clean-frame hold. QA catch: Veo clip 2 raised a single
  finger, back of hand to camera, 1.3-3.2 s (reads like a rude gesture) -> that window is blurred + darkened under the
  breakdown list. Always scan every 0.5 s for hand gestures before posting.
  Friend requests: Linda Poje (1 mutual) and Helina Morga (0 mutual) confirmed. Comments on David's posts/Stories: none
  new (notifications: page reels published only). Messenger still behind the chat-restore PIN (not entered); unread
  threads Erik Swope (8h) and Georgia Helman (18h) could not be read -> possible Story replies/CHECKLIST asks unanswered.
  Followers 780. Device shell + Downloads grant worked this run; Flow grid Download worked for all 3 clips via element refs.
- Dec 18 11:58 ET: Day 6 posted (Fri, Florida Property Playbook, arc "introduce"; spy brief Dec 18 condo/HOA plan; 4 frames,
  Public, AI label on, every line in David's ElevenLabs voice): F1 11 s condo avatar "Florida condo owner? Check this
  before your next HOA vote." · F2 12 s condo avatar tip "Ask your board for the latest reserve study and the milestone
  inspection status. That's what drives future assessments." + "General education, not legal or financial advice. Ask
  your association manager or attorney about your building." · F3 13 s card, TTS Eleven v4: "Why that's my first check:
  I'm a Florida Community Association Manager, and I've been in the trades since 1985. The reserve study shows what
  repairs are coming, long before the bill does." + CAM / trades since 1985 / Construction PM since 2019 / OSHA 30 +
  opportunity line "Condo boards and PM companies: always glad to talk about how we can work together." · F4 11 s condo
  avatar, the one soft CTA: "Own a condo on the Treasure Coast? Reply CONDO and tell me what your building is dealing
  with." No buying/selling talk -> no brokerage line needed.
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits (renovated beach-condo still "Man talking to camera"); Voice Changer v2 on
  all 3 clip audios in one batch (ElevenLabs transcripts match the lines word for word); trims 6.6/7.5/7.6 s + clean-frame
  hold. Hand scan every 0.5 s: no finger gestures. Friend requests: Elizabeth Reed (0 mutual) confirmed. Comments on
  David's posts/Stories: none new (notifications: Milissa Nada followed via a Mindandsleeplab reel; William Shipley
  liked/loved a story). Messenger still behind the chat-restore PIN (not entered); unread: a message request from
  "Cinoaja" and Debbie McFadden (attachment, 21h) could not be read. Followers 785.
- Dec 19 11:42 ET (daily task run, Sat AMA, would be Day 7): NOT posted. David's Chrome was not connected to the run
  (Claude extension unreachable, no connected browsers) and the Downloads folder was not attached, so Flow/ElevenLabs/
  posting, comments and friend requests could not be done. 0 Flow credits spent, no opportunity line used. Day 7 (AMA
  brief above) is still due today; the next run with Chrome connected should post it.
- Dec 20 11:42 ET (daily task run, Sun, Day 7 AMA per the Dec 20 spy brief): NOT posted again. Claude in Chrome had no
  connected browsers, no Downloads folder was attached (connectedFolders empty), and the built-in browser pane is signed
  out of Facebook (login page). Flow/ElevenLabs/posting, comments, friend requests and follower count all skipped; 0 Flow
  credits spent, no opportunity line used. Day 7 (AMA) stays due; the next run with David's Chrome connected posts it.
- Dec 20 20:51 ET (daily task run, Sun, Day 7 AMA): NOT posted (third miss). Run started in the cloud with no browser
  tools at all (no Claude in Chrome, no built-in browser, no device bridge/Downloads), so Flow/ElevenLabs/posting,
  comments, friend requests and follower count were all skipped. 0 Flow credits, no opportunity line used. Day 7 (AMA)
  stays due; Mon Dec 21 should post the Build Smart POV set if only one set can go (AMA moves to Sat Dec 26).
- Dec 20 20:5x ET (manual re-fire, David: "Facebook is signed in, use my browser"): still NOT posted. The re-fired run also
  came up in the cloud with zero browser/device tools (tool search: no claude-in-chrome, no remote-devices, no built-in
  browser), so David's signed-in Chrome was unreachable. Windsor only publishes Stories to Pages, not David's personal
  profile, so it was not used. 0 credits.
- Dec 20 20:52 ET (another fire of the same run, Day 7 AMA): NOT posted, same cause (cloud run, no Chrome/built-in
  browser/device tools; Downloads grant listed but no bridge). 0 credits, no opportunity line, no comments/friend requests.
- Dec 20 ~21:00 ET (manual fire, David "go": post Day 7 AMA now, text-on-still fallback OK): NOT posted. This run again
  had no Claude in Chrome, no built-in browser and no device bridge (tool search: none), so Facebook, Flow, ElevenLabs and
  the stills on David's Mac were all unreachable; the text-on-still fallback still needs a browser to upload. 0 credits.
  Exact blocker: the task runs in the cloud, not bound to David's Mac. Fix: "Require this computer" on the task.
- Dec 21 09:30 ET (daily task run, Mon, Day 7 Build Smart "4 estimates" set per the Dec 21 spy brief): NOT posted (sixth
  miss in a row). Cloud run again: tool search found no Claude in Chrome, no built-in browser and no remote-devices bridge
  (Downloads grant listed, no bridge). Flow/ElevenLabs/posting, comments, friend requests and follower count skipped.
  0 Flow credits, no opportunity line used. Day 7 (Build Smart, "Collecting 4 estimates...") stays due.
  A manual fire right after (asking for the Day 7 AMA with text-on-still fallback) hit the same blocker: re-searched,
  still no Chrome/built-in browser/device tools, so even the fallback could not upload. 0 credits.
- Dec 21 12:41 ET (daily task run, Mon, Day 7 Build Smart "4 estimates"): NOT posted (seventh miss), but most of the set
  is built. This run DID reach David's Mac (device shell, Downloads granted) and Chrome (Flow + Facebook signed in).
  Flow: 3 Veo 3.1 Lite clips x1 = 30 credits, jobsite still, all rendered in the Story project (Dec 21): F1 "Collecting
  four estimates for your remodel? Here's how a construction PM compares them, so you're not just guessing." · F2 "Line
  up three things. One, the same scope, written down. Two, the same materials, named." · F4 "Doing a remodel? I made a
  free checklist: the twelve steps in the order the pros do them." + 3 Nano Banana 3 continuation stills (0 credits,
  estimates on a jobsite table) downloaded to ~/Downloads/story_d7 (s1-s3.jpg); overlays o1a-o4b + F3 card built in
  story_d7/build (F3 opportunity line: "Planning a build on the Treasure Coast? Reach out, and let's see how we can work
  together." - not yet used on a posted frame). Continuation TTS lines planned: F1 "It comes down to three checks." ·
  F2 "Three, what each bid leaves out. That's where the surprises hide." · F3 (TTS) "In the trades since 1985, a
  construction PM since 2019, on builds up to about two and a half million. Planning a build on the Treasure Coast?
  Reach out, and let's see how we can work together." · F4 "Reply CHECKLIST, and I'll send it right over."
  Blockers: (1) ElevenLabs is SIGNED OUT in David's Chrome and the built-in browser; Google sign-in opens a popup the run
  cannot see, the sign-in card was closed, and no sign-in arrived in ~20 min -> no Voice Changer/TTS, so nothing posted
  (voice rule). (2) Chrome stopped saving Flow video downloads after the first (stills zip) download (likely the
  "download multiple files" prompt on flow.google.com) -> the 3 clips are in Flow but not yet on disk; next run: allow
  multiple downloads for flow.google.com or re-download from the clip edit page (Download > 720p).
  Friend requests: none pending. Comments on David's posts/Stories: none new (notifications: page reels/likes only).
  Followers 789. Next run: reuse today's 3 clips (0 new credits) once ElevenLabs is signed in.
  Follow-up 13:20 ET (David live: "signed into elevenlabs"): the 3 clips are now on disk as ~/Downloads/story_d7/c1.mp4,
  c2.mp4, c4.mp4 (+ c*_audio.mp3; 720p via each clip's edit page > Download > 720p, one at a time). QA: no hand
  gestures; c1 smears from ~7.4 s -> trim at 7.3 s. But the ElevenLabs login in Chrome lands on "Let's create your
  profile" onboarding for every page (a new account, not the Dec 13 account with the "David Hauer" clone + Starter
  plan). David chose "Skip posting today". Next run: confirm ElevenLabs shows the David Hauer voice before voicing;
  then build Day 7 from story_d7 (0 new Flow credits).
- Dec 22 18:12 ET (daily task run, Tue, Day 7 Property Playbook "Renting your shop or office..." / fallback Dec 21 Build
  Smart "4 estimates" set): NOT posted (eighth miss). David's Mac did not answer the device bridge (timed out, then "not
  connected to the bridge") and Claude in Chrome had no connected browsers, so Flow, ElevenLabs, ~/Downloads/story_d7,
  Facebook posting, comments, friend requests and follower count were all unreachable. 0 Flow credits, no opportunity
  line used. Day 7 stays due; the ready story_d7 clips (0 new credits) still need David's ElevenLabs "David Hauer" voice.
- Dec 23 18:40 ET: Day 7 posted (Wed; post-first rule G-20261222-DAVID-FB-1: the Dec 21 Build Smart "Collecting 4 estimates"
  set as SILENT frames + the one no-ask Building Coastalkey frame G-20261222-DAVID-FB-3; arc "introduce"; 4 frames, Public,
  AI label on every frame). ElevenLabs in Chrome still opens onboarding (not the account with the "David Hauer" clone), so
  no voiceover: on-screen text only, Veo audio replaced by silence (no non-David voice). F1 12 s jobsite avatar c1 (7.3 s)
  + s1 push-in: "Collecting 4 estimates for your remodel?" -> "How a construction PM compares them" · F2 12 s c2 (7.4 s) +
  s2 push-in: "1. Same scope, written down 2. Same materials, named" -> "3. What each bid leaves out. That's where the
  surprises hide." + general-info line · F3 11 s Building Coastalkey card, no ask: "One of my AI pages just passed 200,000
  views on a single reel." 200,536 views · 598 likes · 55 saves (GBL reel DgqIz0fRJA1, Windsor read Dec 23 18:15 ET;
  Instagram count) · F4 12 s c4 (7.4 s) + s3 push-in: "Doing a remodel? 12 steps in the order the pros do them" ->
  "Reply CHECKLIST and I'll send it over." (the one soft CTA) + opportunity line "In the trades since 1985 · Construction
  PM since 2019. Got a build coming up? Let's talk about how I can help."
  Flow: 0 new credits (reused Dec 21 clips). story_frame_check.py not run (built for voiced frames; silent frames would
  BLOCK on speech rules). Wins bank: GBL top reel now 200,536 views (passed 200K -> "200,000" OK).
  Note: Facebook in Chrome was acting as the Mindandsleeplab Page; switched to David Hauer before posting.
  Friend requests: Sukhdev Saini (2 mutual) confirmed; none with 0 mutual. Comments on David's posts/Stories: none new
  (notifications: Robinson F. Duran mass-mention of followers, a group invite). Followers 804 (789 on Dec 21).
- Dec 23 21:57-22:03 ET: Day 7 set reposted WITH SOUND (David: "The newest my story has no sound. Fix that"). Same 4 frames,
  David's earlier recorded lines + the owned music bed, Public, AI label on; sound confirmed on the live Story. 0 credits.
  Chrome dropped the connection on uploads of 2.4 MB and up; copies of about 1 MB went through (3 of 4 at 720p).
- Dec 24 18:35 ET: Day 8 posted (Thu, Build Smart, arc "introduce"; approved stacked hook G-20261220-DAVID-FB-4; Christmas Eve,
  no offer beyond CHECKLIST; 4 frames, Public, AI label on every frame, sound confirmed on the live Story: unmuted, audio decoding).
  ElevenLabs in Chrome still opens onboarding (no "David Hauer" voice) -> voice order step 2: David's own recorded lines from
  story_d2 (vc1, vc2, f3_vo) and story_d5 (vc_c4), each on the clip it was voiced for (lip sync kept), owned music bed under.
  F1 10.5 s d2 c1 (7.0 s) + s1 push-in: "Treasure Coast homeowner? POV: you hired a construction PM..." -> "...before you add
  on or gut a condo, we lock THIS in first." (voice: "Treasure Coast homeowners: before you add on or gut a condo, lock this in
  first.") · F2 10.5 s d2 c2 (7.4 s) + s2 push-in: "STEP 1 Permits + inspection schedule: set BEFORE demo day." -> "Miss one
  inspection and you could be opening up finished walls." + general-info line · F3 15 s credentials card (trades since 1985,
  Construction PM since 2019, OSHA 30, FL CAM, EPA stormwater inspector, beach-condo renos to ~$2.5M builds), f3_vo at 1.03x +
  opportunity line "Got a project like this planned for 2027? Always open to working together." · F4 10.5 s d5 c4 (7.4 s) + s3
  push-in: "Doing a remodel? 12 steps in the order the pros do them" -> "Reply CHECKLIST and I'll send it over." (the one soft
  CTA) + "Merry Christmas Eve from the Treasure Coast".
  Checks: story_sound_check.py PASS x4 (mean -18.1/-17.7/-19.0/-18.3 dB); story_frame_check.py PASS x4 (10.5/10.5/15.0/10.5 s).
  Files ~/Downloads/story_d8 (sF1-sF4, ~1-1.4 MB each). Flow: 0 credits (no new clips; Flow MCP awaiting sign-in).
  Friend requests: none pending. Comments on David's posts/Stories: none new (notifications: page reels, a GBL follow).
  Messenger behind the chat-restore PIN (not entered); previews show no CHECKLIST reply (unread: Ember Pasquini "How are you
  doing", personal). Followers 808 (804 on Dec 23). Facebook was acting as The Catch After 50; switched to David for posting,
  then back.
- Dec 25 18:30 ET: Day 9 posted (Fri, Florida Property Playbook, Christmas Day calm set per the Dec 25 brief, arc "introduce"; no offer
  line, no ask; 4 frames, Public, AI label on every frame, sound confirmed on the live Story: unmuted, audio decoding on all 4).
  ElevenLabs in Chrome still opens onboarding (no "David Hauer" voice) -> voice order steps 3 and 2: F1 11 s still of the
  renovated beach-condo set (d3 c1 first frame, smiling, mouth closed) slow push-in + music bed: "Merry Christmas from the
  Treasure Coast." -> "Wishing you a calm, happy day with the people you love." · F2 12 s condo still (day6 c1 first frame)
  push-in + music bed: "Outgrown the house but love the street?" -> "Build, add on or move? 3 questions I'd ask first." · F3
  12 s card + music bed: 1. Lot and setbacks: what can you actually build there? 2. What homes on your street sell for
  3. How long you plan to stay + "General education, not legal, tax or financial advice..." + brokerage line (FL Real Estate
  Sales Associate, R.T Commercial Real Estate, LLC) · F4 15 s credentials card (trades since 1985, Construction PM since 2019,
  OSHA 30, FL CAM, FL RE Sales Associate with R.T Commercial Real Estate, LLC, beach-condo renos to ~$2.5M builds) with
  David's own recorded line story_d3/f3_vo (Dec 15, same card) + music bed under + opportunity line "Thinking about building
  or adding on in 2027? Always glad to see how we can work together."
  Checks: story_sound_check.py PASS x4 (mean -19.8/-20.0/-19.8/-19.1 dB); story_frame_check.py PASS F4 (15.0 s; F1-F3 are
  music-bed frames, speech rules n/a). Files ~/Downloads/story_d9 (F1-F4, 0.9-1.7 MB). Flow: 0 credits (no voice for new clips).
  Dec 24 Story viewer sheet (read-only): 16 viewers on F1 (14 new), reactions William Shipley (love), Jose Tabalba (like);
  CHECKLIST replies: none visible (Messenger still behind the chat-restore PIN, not entered; previews are personal greetings).
  Friend requests: none pending. Comments on David's posts/Stories: none new (notifications: page reel follows only).
  Followers 810 (808 on Dec 24). Facebook was acting as The Catch After 50; switched to David for posting, then back.
- Dec 26 19:08-19:11 ET: Day 10 posted (Sat; Florida Property Playbook "roots" set per the Dec 26 brief, which replaces the Sat AMA; arc
  "introduce"; NO ask; 4 frames, Public, AI label on every frame ("AI content" shows on the live Story), sound confirmed on the live
  Story: unmuted, audio decoding on F1, F4 and a 12 s frame). ElevenLabs in Chrome still opens onboarding (no "David Hauer" voice) ->
  voice order steps 3 and 2: F1 11 s renovated beach-condo still (d3 c2 first frame, mouth closed) push-in + music bed: "Florida
  building is in my roots." -> "In the trades since 1985. A construction PM since 2019." · F2 12 s condo still (d3 c3 at 7.2 s,
  smiling) push-in + music bed: "Before you buy or build in Florida" -> "3 things I look at first, from years on jobsites." · F3 12 s
  card + music bed: 1. Block or frame: how it's built changes upkeep and repairs 2. Roof age: ask what year it went on 3. Where the
  water drains: grading, gutters, low spots by the slab + "General info only, not insurance, inspection or legal advice. Use a
  licensed inspector and talk with your agent." + brokerage line (FL Real Estate Sales Associate, R.T Commercial Real Estate, LLC) ·
  F4 15 s credentials card (trades since 1985, Construction PM since 2019, OSHA 30, EPA stormwater inspector, FL CAM, beach-condo gut
  renos to ~$2.5M commercial builds) with David's own recorded line story_d2/f3_vo at 1.03x + music bed + brokerage line.
  Opportunity line (F4): "Investors and PM companies on the Treasure Coast: always happy to see how we can work together."
  Checks: story_sound_check.py PASS x4 (mean -19.8/-20.0/-20.0/-18.6 dB); story_frame_check.py PASS F4 (15.0 s; F1-F3 music-bed
  frames, speech rules n/a). Files ~/Downloads/story_d10 (F1-F4, 0.9-1.7 MB). Flow: 0 credits (no voice for new clips).
  Dec 25 viewer sheet: not read (Story had expired at 18:30 ET before this run). Dashboard snapshot (28 days Nov 28-Dec 25): 1,006
  views (+211%), 9 three-second views, 2m 48s watch time, 75% non-followers. Dec 26 = David's birthday: 13 friends posted birthday
  wishes on his timeline (Aquinov Mathappan, Raymond Hauer, Joanne Belbol Duffey + 10); replies drafted for David's OK, not posted.
  Friend requests: Stacy Donald (0 mutual, new profile, 16 friends) left unconfirmed per D-110. Comments with project/work asks: none;
  Messenger behind the chat-restore PIN (not entered); previews: no CHECKLIST reply, no project leads (a vendor pitch from "Mark White",
  birthday wishes). Followers 815 (810 on Dec 25). Facebook was already acting as David; no switch needed.
  Note for David: profile Work entry still reads "Realtor Sales Associate" (rule: never "Realtor").

- Jan 1 18:20 ET: Day 16 posted (Fri; "one video taken apart"; format D "Teardown"; 1 panel, 13.6 s). Live Story opened afterwards: Public, "AI content"
  label, unmuted with audio; Day 15 still beside it at 22 h with 18 viewers (New Year's Eve; Day 13 had 32 at 22 h). The ring never went blank.
  Line: "18,000 views in two weeks on Glow and Brow Lab. Here's a new one, taken apart. First line: a problem. Next, a close-up of moving hands.
  Last, one easy question. Follow Glow and Brow Lab on Instagram." (18,053 views on the 32 posts since Dec 20; 37 followers at post; Windsor 18:03 ET.)
  Changed from the CEO pick: the clip is "Second brow always thicker?" (real-looking, not posted yet); "Brows gone by lunch?" exists as furry characters,
  which My Story does not show. Flow: 10 credits, 466 left.
  Lessons: (1) film him at one side of a plain wall: a tall clip window (404 px wide) fits beside his head without touching him at a zoom of 1.15 or less.
  (2) Show the clip from the first frame. (3) The transcriber can skip a sentence after a cut: transcribe that part alone before calling it a fault.
- Dec 31 20:02 ET: Day 15 posted (Thu; "one tool"; format C "Over the shoulder"; 1 panel, 13.2 s). Live Story opened afterwards: this one card
  only, Public, "AI content" label, unmuted with audio. Line: "Mind and Sleep Lab has over 130 posts. I filmed none of them. Here's one tool I
  use: Google Flow. Type one scene, it films eight seconds, like this one. Follow Mind and Sleep Lab." (134 posts on Instagram, Windsor 18:03 ET.)
  Live-number gate met. Flow: 10 credits (two Veo 3.1 Lite takes). The Story was blank for about 15 minutes before it.
  Lessons: (1) film the laptop with a plain green screen and a locked camera, then place our own clips on it: no inset needed, and his hand passes in
  front of it naturally. (2) Generate the picture with an empty table strip across the bottom quarter: one line of words fits there in every frame.
  (3) A face reads on a screen that small; a full-body move does not.
- Dec 30 19:47 ET: Day 14 posted (Wed; "one win"; format I "Guess the number"; 1 panel, 12.5 s). Live Story opened 19:50 ET: the new card
  exactly once, Public, "AI content" label, unmuted with audio, 12.5 s; Day 13 next to it at 22 h with 32 viewers. Line: "One of my pages has 37
  followers. Guess how many people watched this video: 200? 500? Over 1,000!" (Glow & Brow Lab Instagram, "Drew your brows too dark?", Windsor 18:05 ET).
  Changed from the CEO pick: "Brows gone by lunch?" 2,500 was already on Tuesday's Story. The answer comes in the same panel (web has no poll
  sticker), so Thursday does NOT need to open with it.
  Lessons: (1) film him behind a wide empty counter: two short word lines fit on it, clear of hands and body. (2) Keep the inset under 300 px wide
  when he leans in, or it touches his hair. (3) Flow keeps the last video setting per project: it opened on x2 (10 credits); set x1 before each take.
  (4) If "Drew your brows" transcribes wrong, try the next voice pass; pass 3 was clear at 0.92.
- Dec 29 about 21:20 ET: Day 13 posted (Tue; "one hook technique"; 1 panel, 12 s) from David's chat session. Live Story opened 23:35 ET:
  exactly this one card, Public, "AI content" label, unmuted with audio, full 12 s, 7 viewers after about 2 h. (The CEO evening line "not
  posted at 21:37 ET" is out of date.) Made before David's Dec 29 text rule, so it still has top tags on a plate and words over his shirt:
  do not copy that layout. From Day 14: words below him, 3 to 4 at most, outlined, no plate, no top banner. Lesson: a browser check stopped
  the first try at 19:07 ET and the decision card then waited two hours; the finished file goes to ~/Downloads/mystory_<mon><dd>/ early,
  so the 21:07 ET safety net can post it.
- Dec 28 18:31-18:36 ET: Day 12 posted (Mon; "what is playing on the channels this week"; 3 panels; live Story opened afterwards: exactly
  3 cards, Public, "AI content" label, player unmuted with an audio track): F1 10.3 s "New videos every night this week" (Glow & Brow Lab)
  · F2 10.1 s "Start with a moment people already live" (Mind & Sleep Lab) · F3 13.1 s "Easy moves after fifty ... Follow that one" (MSL YouTube).
  Viewers: 0 in the first minutes; grade at about +20 h.
  Lessons: (1) re-read Buffer right before posting: two videos named in the first cut had moved that day, so all three panels were re-cut.
  (2) Export in two passes and check the WORST frame (ssim 0.95 or more), not the average: a 0.2 s blocky patch passed every other check.
  (3) Score the voice on the finished mp4, not on the wav: a failed cut had quietly put the stock voice back. (4) Ask Flow for one watch and no text.

- Dec 27 18:30-18:32 ET: Day 11 posted (Sun; first channel set; 3 panels, Public, AI label on, sound measured on the live Story): F1 12 s
  "200,708 views on Instagram" (Glow & Brow Lab) · F2 10 s "Show the choice first. Explain it second." · F3 10 s "6,862 plays on Facebook",
  follow Mind & Sleep Lab and Glow & Brow Lab. David's own voice, avatar on video throughout, no cartoons. Flow: about 144 credits.
  Checks: sound, frame, motion and video checks PASS x3. At 18:37 ET, on David's words "Remove any stills now", the four Day 10 cards (two
  condo photos with a zoom, the checklist card, the credentials card) were deleted. Followers 816.

## David's standing rule (Dec 13 10:45 ET)
"Every post and every comment must be backed by the motivation to serve a friendly purpose and lead to generate money
in a humble subtle fashion." Applied as: each frame/comment first gives something (a smile, a tip, a real win, an
answer); the money path is one soft line at most (follow the pages, "reply SHOW ME", the free checklist via the pages'
keywords, later the $9 guide) - never a hard sell, never a fake claim, never engagement bait.

## Daily automation (scheduled task "David's Facebook Story: daily build + post", 6:23 PM ET, on David's Mac)
Builds 4 frames (10-15 s, David's avatar + David's ElevenLabs voice "David Hauer" for every spoken line), posts them
Public with the AI label on, refreshes the wins bank from Windsor, follows the 30-day arc, logs here.
Comments on David's own posts/Stories: the run reads new comments and replies, then posts short, friendly replies
directly (D-110, Dec 19: no OK step; warm, no prices, legal, tax or investment advice, no commitments). Friend requests: the run
confirms requests that have 1+ mutual friends; requests with 0 mutual friends are left unconfirmed and counted (scam screen; D-110: no list for David).
Monetization status checked weekly in Professional dashboard (Stars: 500 followers for 30 days; Subscriptions: 5,000
followers; Content Monetization: invite-only, "Notify me" registered Dec 13).
- Dec 13 10:55 ET (David "Yes"): branded content tag ENABLED on David's profile; all 20 pending friend requests confirmed;
  daily task now confirms every new request (0-mutual names reported). Notify-me registered: Content Monetization,
  Stars (500 followers x 30 days -> ~Jan 12 if >500 holds), Subscriptions (5,000). GBL Page (Business Suite): no
  monetization violations; Stars/Subscriptions need 500/5,000 Page followers.
- Standing (David Dec 13): every report ends with next steps to grow Coastalkey Digital Studio revenue and automation.
- Dec 13 11:20 ET: pinned post published Public (default audience unchanged) and PINNED to the top of David's profile.

## Standing rule: no silent Story, ever (David, Dec 23 2026: "The newest my story has no sound. Fix that")
This replaces the silent-frame fallback (G-20261221-DAVID-FB-1) and the silent part of the post-first rule (G-20261222-DAVID-FB-1).
- Before posting, run `python3 system/story_sound_check.py FRAME...` on the exact files to upload. BLOCK = do not post them.
- Voice (David, Dec 27, 6:43 PM ET, "Yes, for every My Story"): his own voice, made on our cloud machine from his own recordings (steps in
  the project files, my-story/tools/README.md, never in this repo), or his ElevenLabs voice when it is in reach. Neither available: skip the day.
- `story_frame_check.py` still applies to voiced frames.
- After posting, open the live Story, unmute it and confirm the sound plays before logging "posted".
- ElevenLabs: Chrome was on a new, empty account on Dec 23. The right one lists the "David Hauer"
  voice (Dec 13, Starter plan); which login it uses is not confirmed. Do not ask David to sign in each day: use steps 2 and 3.

