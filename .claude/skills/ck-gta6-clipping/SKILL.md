---
name: ck-gta6-clipping
description: STOPPED by David Dec 27 2026 (D-135, GTA 6 Moments is no longer a channel), do not use. Coastalkey GTA 6 clipping method (Jamie Hudson reel, SRC-013, Dec 14 2026) rebuilt for paid clipping campaigns. Use when finding GTA 6 campaigns, cutting clips in Ssemble, posting them, or reporting clip earnings for the Calm Evening Club changeover.
---
# GTA 6 clipping: STOPPED (D-135, David, Dec 27 2026: "GTA 6 Moments is no longer a channel.")
Kept as a record. Find, cut, post and report nothing from this file.

## Source (SRC-013)
Jamie Hudson reel facebook.com/reel/1546172844229425 (59 s, Dec 2026; 208 likes, 110 comments). His 7 steps:
1 go to YouTube -> 2 search "GTA 6 gameplay" -> 3 copy a video link -> 4 open app.ssemble.com -> 5 paste the link ->
6 click "Get Shorts" (AI cuts and scores clips, e.g. "#1 Remote Detonation Car Explosion 92/100") -> 7 schedule to
connected accounts. Ends with a Ssemble discount code (he is an affiliate). His screen also shows Ssemble's
"Get paid to clip" board.

## Our version (David, Dec 14: GTA 6 clips, footage from PAID CLIPPING CAMPAIGNS only)
We do NOT clip random creators' YouTube gameplay (step 2-3 as Jamie shows it): that is other people's footage, it draws
copyright claims, and Rockstar's video policy only covers non-commercial fan use. Instead the source is always a live
campaign whose owner pays clippers and grants the footage:
- Ssemble Clip Rewards (ssemble.com/clip-rewards; joined inside the Ssemble app, paid via Ssemble/Stripe or Content Rewards).
- Content Rewards / Whop (contentrewards.com): GTA 6 streamer, marathon, music and logo campaigns; median about
  $1.00 per 1,000 views, $0.18-$2.00, caps per clip (often $35-$200).

## Accounts (Dec 14)
- Facebook: page "GTA 6 Moments" (ex-Calm Evening Club, renamed Dec 14; locked 60 days), category Gaming video creator; art in system/clipping/avatar.png, cover.png (original, no Rockstar logos).
- TikTok: @gta6moments_ck (ex-@davidhauer06, renamed Dec 16; name GTA 6 Moments, G6M sunset photo, bio set; username locked to
  Jan 15 2027). gta6moments, thegta6moments, gta6.moments.clips, gta6momentsclips were taken. Old talking-head videos still on it.
- Instagram: @gta_6_moments_ck (ex-silent_stack_lab, IG id 17841446076660343), bio + G6M photo set Dec 16; display name still
  'David Hauer' (David changes it in the app).
- Dec 16: all 68 old @gta6moments_ck TikTok posts set to Only me. Both accounts connected to Windsor (posting) and to Content
  Rewards (account davidhauer122672@gmail.com, username davidh-ujgj). Payout (Whop bank) connected by David Dec 16.
- Joined: GTA 6 Music Clipping Campaign (Placements, song Tokyo Girl by Passive; $0.50/1k, $2 min, $36 max per clip;
  TikTok + IG Reels). Brief: official in-app Tokyo Girl sound as main audio, trailer music muted, no voice/dialogue, no AI
  Profile label, no reused thumbnails, 60% Tier 1 views, >= 1% engagement. In-app sound: TikTok Studio web (Sounds editor, search 'Tokyo Girl Passive', the 01:00 Passive track) has it, so Claude posts from Chrome.

## Daily loop
1. Find: list open GTA 6 campaigns (rate, cap, budget left, platforms, rules). Pick the 2-3 best by rate x budget left.
2. Source: use only the footage each campaign supplies (stream VOD, edit pack, song). Follow its rules (logo, sound,
   tag, caption, length, countries).
3. Cut: paste the campaign source into Ssemble AI Clipping -> Get Shorts -> keep clips scoring 85+; 9:16, captions on,
   hook on screen in the first second, 15-45 s.
4. Post: on the campaign's allowed platforms (TikTok, Instagram Reels, YouTube Shorts, X). Facebook is NOT a paid
   platform on these boards; the Calm Evening Club Facebook page carries the same clips for reach and for Facebook's
   own monetization only.
5. Submit each posted link to its campaign the same day; log it in system/clipping/clips.csv
   (date, campaign, platform, url, views, earned).
6. Report nightly in the evening review: clips posted, views, money earned, budget left per campaign.

## Daily GTA 6 clip run (started Dec 16; David: "Start the daily GTA 6 clips")
- Footage: Rockstar's official GTA VI media packs (screenshots zip, 138 shots; video zip) - existing official footage is
  allowed by the campaign brief. Never reuse a shot sequence: each clip gets a new spec in system/clipping/specs/.
- Build: python3 system/clipping/render_gta.py spec.json out.mp4 (1080x1920, 6 shots x 2-2.2 s, slow pan, hook text top,
  label bottom, silent track). No emoji in on-screen text (font shows boxes). Themes rotate: places, Jason & Lucia,
  characters, Vice City nightlife, vehicles/beach, "what we know" facts from the official site.
- TikTok @gta6moments_ck: TikTok Studio upload -> Sounds -> add Tokyo Girl (Passive) -> Save -> caption (question hook,
  no song or band name, 5 hashtags; clear the file-name text TikTok pre-fills) -> Post. 3 clips a day.
- SUBMIT WITHIN 30 MINUTES OF POSTING: Content Rewards only accepts clips posted in the last 30 min (campaign page ->
  Submit clip -> pick the new clips -> tick requirements -> Submit).
- Facebook Page GTA 6 Moments: same clips as Reels via Windsor facebook_organic_create_reel (account 1513627585163365),
  hosted at raw.githubusercontent.com/.../media/v/. Facebook is reach only (not a paid platform here); the Windsor route
  has no music, so FB reels are silent for now.
- Instagram @gta_6_moments_ck: needs the in-app Tokyo Girl sound. Tested Dec 16: instagram.com Create has no music (only
  cover, trim, sound on/off); Meta Business Suite reel composer HAS Tokyo Girl (Passive) in its library, but Meta says
  "edits made to your reels will only be shown on Facebook; publishing edited reels on Instagram is not supported";
  the Instagram API (Windsor) has no licensed-music field. Only the Instagram phone app adds the sound. Held until
  David picks a phone route (he posts from the app, or Claude drives the app through iPhone Mirroring on his Mac).
- Facebook bonus: the MBS reel composer (business.facebook.com/latest/reels_composer?asset_id=1513627585163365) can put
  Tokyo Girl on the Facebook reels instead of silence (Facebook is reach only, not paid).
- Dec 17 read of the first 3 TikTok clips (13 s, 6 stills x 2.2 s): 202-310 views, viewers left at 2.6-5.2 s, full-watch
  1-12%, 0 follows. Fix from Dec 17 on: 8-9 s clips (5 shots x 1.6-1.8 s, "sec": 1.7), the most striking shot FIRST
  (action, helicopter, boats, Vice City neon - never a calm portrait), hook as a question or a bold claim on frame 1,
  and at least 1 of 3 clips a day uses the official GTAVI_Videos.zip motion footage (cover-art animation) instead of stills.
- Log every post in system/clipping/clips.csv.

## Rules
- No buying views, no bots, no engagement pods (campaigns reject them and stop payouts).
- No spoilers (endings, story reveals), no isolated cutscenes, no cheats or mods (Rockstar takedown list).
- Graphic violence not in the first 7 s on YouTube (ad rules); keep thumbnails clean.
- Page name and art must not use Rockstar or GTA logos, or the words "Rockstar" or "Official".
- A clip earns only after 1,000 views (Ssemble); payouts after 5-day review; minimum $10.
- Spending (Ssemble plan, any paid tool) and new accounts or OAuth connections need David's yes.
