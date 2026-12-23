# SOUND1: Instagram original-sound test (D-095, SRC-015 N1)

**Dates:** Dec 16-22 2026. **Verdict:** Dec 23 2026.

## Why
Our reels go out through Buffer/Windsor, which cannot attach an in-app sound. The course posts in the Instagram app with
the reference reel's sound ("Use audio"). This test checks whether that sound lifts views.

## Design
- Each day, 1 of the 3 Instagram slots on EACH Instagram channel (Mind & Sleep Lab @mindandsleep.lab; Glow & Brow Lab
  @glowandbrowlab) is posted in Instagram itself WITH a sound (reference reel's audio, or a fitting trending sound:
  calm for sleep, upbeat for strength/beauty duels).
- The other 2 slots stay on Buffer/Windsor as the control.
- Same 27/9 grid, same videos, same captions, AI label on.
- Queue marker while a test item is being posted: platforms.instagram = "hold: D-095 sound test, posting in-app";
  after posting: "ok_sound:<shortcode or link>|<audio name>".

## Verdict rule (Dec 23)
Pull views, reach, average watch time, skip rate, likes, comments, shares, saves and follows (Windsor, connector
instagram) for every SOUND1 post and every control post (same channel, same days, other 2 IG slots), judged at the same
age. **Win = sound posts average at least 2x the control's views per post.** Verdict goes below, plus a governance.md
"Waiting on David" proposal (keep / extend / stop).

## Log
| date | channel | queue id | slot (ET) | audio name | link | status |
|---|---|---|---|---|---|---|
| 2026-12-16 | MSL | MSL_JA16I | 12:20 | - | - | not tested: slot 6 min away at run start (12:13 ET), left on Windsor |
| 2026-12-16 | GBL | GBL_R50 | 13:20 | - | - | web_no_audio: held 12:15, restored to pending (Windsor posts it as control-style) |
| 2026-12-17 | MSL, GBL | - | - | - | - | not tested: web route has no sound picker (Dec 16) and David has not chosen the Drive/phone option; all IG slots left on Buffer/Windsor |
| 2026-12-18 | MSL, GBL | - | - | - | - | not tested: web route has no sound picker (Dec 16) and David has not chosen the Drive/phone option; all IG slots left on Buffer/Windsor |
| 2026-12-19 | MSL, GBL | - | - | - | - | no run: the Dec 19 firing was delayed to Dec 20 14:11 UTC; all IG slots left on Buffer/Windsor |
| 2026-12-20 | MSL, GBL | - | - | - | - | not tested: web route has no sound picker (Dec 16) and David has not chosen the Drive/phone option; all IG slots left on Buffer/Windsor |
| 2026-12-21 | MSL, GBL | - | - | - | - | not tested (D-110): Buffer IG audio still needs Facebook Login reconnect (rechecked 12:41 ET, both channels); no holds, all IG slots left on Buffer/Windsor |
| 2026-12-22 | MSL, GBL | - | - | - | - | not tested (D-110): Buffer IG audio still needs Facebook Login reconnect (rechecked 18:26 ET, both channels; run fired late at 18:22 ET); no holds, all IG slots left on Buffer/Windsor |

## Notes
- 2026-12-16 web_no_audio. instagram.com Create > Post editor (checked 12:25 ET with GBL_R50's file, draft discarded,
  nothing posted) shows only Cover photo, Trim and "Sound on"; no music/audio picker. Same finding as the Dec 16 11:48
  GTA 6 clipping check: Meta Business Suite can add music to reels but only on Facebook; the Instagram API (Windsor)
  has no licensed-music field. Only the Instagram phone app adds a sound.
- 2026-12-16 sign-in: Chrome Instagram is on @gta_6_moments_ck. Switching to @glowandbrowlab asked for a passkey
  ("Use face scan, fingerprint or screen lock to confirm it's you"); Claude does not do sign-ins, so the switch was
  cancelled. Switching to @mindandsleep.lab will likely ask the same.
- David pushed once (first web_no_audio day) with the Drive option. Later runs stop retrying the web route unless this
  file records that David chose the Drive option.
- 2026-12-18 possible new route (no action taken): Buffer's API now has an Instagram audio search that attaches music or an
  original sound to a reel (metadata.instagram.audio). A read-only check on @mindandsleep.lab (12:15 ET) returned "Connect this
  Instagram channel through Facebook Login to search and attach music". If David reconnects the two IG channels in Buffer via
  Facebook Login, the sound arm could run from Buffer without the phone app. Reconnecting is a sign-in, so it is David's call.

- 2026-12-20 09:12 ET recheck: Buffer Instagram audio search still returns "Connect this Instagram channel through Facebook Login"
  on both @mindandsleep.lab and @glowandbrowlab (read-only, nothing changed).

## David's choice
CEO decision 2026-12-20 (Decision Desk, D-110; replaces David's choice): the Drive/phone option is NOT used (D-110: David does
nothing by hand). The web route stays off (no sound picker). The only hands-free route, Buffer Instagram audio, needs the two IG
channels reconnected in Buffer through Facebook Login: a sign-in, logged once in system/ceo/blocked.md. Until then the sound task
changes nothing (no holds, all IG slots stay on Buffer/Windsor). Dec 23 verdict = "not run: 0 sound posts" (no win, no loss); the
verdict run writes no Waiting-on-David row. If the reconnect happens before Dec 23, the sound task may run the Buffer audio arm on
1 IG slot per page per day as designed.

## Verdict (2026-12-23)
**Not run: 0 sound posts (no win, no loss).** Over Dec 16-22, no Instagram reel on either channel went out with an in-app
sound. instagram.com has no sound picker (Dec 16). Under D-110 the Drive/phone option was not used. Buffer's Instagram
audio needs @mindandsleep.lab and @glowandbrowlab reconnected through Facebook Login (system/ceo/blocked.md, Dec 20 row),
and that never happened. All 3 daily IG slots per page stayed on Buffer/Windsor, so there is no sound arm to compare with
the control and no Windsor pull was made. Per the Dec 20 CEO decision (D-110) this verdict adds no Waiting-on-David row.
The sound question stays open: if the two channels are reconnected in Buffer, a new test can run the Buffer audio arm
(1 IG slot per page per day, same 2x-views win line) under a new decision.
