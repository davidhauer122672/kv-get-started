# Video standard (David's two messages of Dec 27, 2026: D-128 and D-130)
For every video on every channel. Aim: people stay, finish, watch again and act, on a phone.
Biggest levers: the first three seconds and readable captions.

## The file
- Vertical 9:16, 1080x1920 or larger. MP4, H.264, steady 30 frames a second, a solid bitrate. Do not squeeze it before upload.
- Clear speech, balanced levels, about -14 LUFS.
- Faces, words, products and the key action in the safe center. On TikTok: x 60 to 915, y 140 to 1590 (working numbers, see ca-short-cut). One file for every platform: keep words between y 288 and y 1536, which also fits the Marketing team's check.

## The edit
1. **Hook, 0 to 3 s.** Open with a bold true claim, a clear outcome, a question, the middle of a problem, or a picture that stops the thumb. The first frame and the first line work muted. No warm-up, logo, hello or set-up. Words on frame 1.
2. **Pace.** The picture changes about every 3 to 4 s: new shot, angle, zoom or object. Talking heads change framing every 2 to 3 s and videos under 10 s change faster (studio review). New text alone does not count in videos over 10 s. No pauses, no filler, no still image held.
3. **Captions carry the story, always burned in.** Large, high contrast, moving with the speech, 2 to 3 words at a time, one key word in color, clear of buttons and faces. The hook title and object labels may be longer: 7 words or fewer. A video without speech tells its story in on-screen text.
4. **One idea and a feeling.** Curiosity, surprise, relief or a small tension, with the payoff shown or teased early.
5. **Length people finish.** Often 13 to 45 s. See the length table.
6. **Sound with a purpose.** Quiet effects on cuts if they fit. Put a popular sound in only when it fits and we may use it: from the platform's own library, added while posting there, or music we own.
7. **Close.** A satisfying end or an open loop into the next video. One ask. No long outro.

## Series and original work
- One clear subject per page. Keep look, voice and caption style locked, and build numbered series.
- Study videos with 3 times a page's usual views. Take the hook type, format and pacing. Write our own words, make our own pictures and add something useful. A light edit of someone else's video gets held back by the platforms.
- Realistic AI people, scenes and voices are labeled on every platform. No 2-D cartoons; 3-D brain and eyebrow characters only as in LIVE_ANIMATION.md (David, D-134 to D-137).
- More posts are not the goal here: the posting schedule David chose on Dec 22 stays.

## Videos that sell
1. Her problem, in her words.
2. Proof or a demonstration: something we can show or cite. Never an invented result, review or before-and-after.
3. The product as a calm solution.
4. The same single ask twice: softly near 30 percent of the video, clearly at the end. In a 30 s video that is about second 9 and the last 4 s. Under 10 s, ask once, at the end.

The early ask is a mention, not a pitch. The full answer still comes before the final ask. Where a selling video may run, ad labels,
claims and the paid-plan rule are unchanged.

## What we measure
First-3-second hold, average share watched, completion. Then follows, visits and sales. Views alone decide nothing.

## One master, small changes
Make one strong vertical master. Per platform change only what helps: a small length cut or another hook. Never carry another
platform's watermark. Keep each series in the same style. Watch it muted: does the story still work?

## Length: which rule wins
| video | length |
|---|---|
| Glow & Brow Lab TikTok | 7 to 8 s only (David, Dec 27) |
| Copy of a measured winner | the winner's length, 1 s either way (D-051) |
| One-idea comparison with realistic people or real objects, no measured winner | 7 to 10 s; on Instagram 16 to 23 s is being tested against it until Jan 17 (L-025) |
| Tip, avatar or movement video, no measured winner | 13 to 45 s, up to 60 s when people stay |
| One Move Shorts, Mind & Sleep Lab YouTube | 8 to 10 s while the test runs (to Jan 10); do not fail them for length |
| Long form | 1:00 to 2:40, only while people stay |

Still in force: the AI label, no silent Stories, paid plans stay paid, posting hours, avatar videos on Facebook, facts and claims.

## Check before handing over
`python3 system/agency/video_check.py FILE.mp4` (add `--gbl-tiktok` for that channel). For finished videos, not raw clips.
FIX lines are corrected first. LOOK lines need eyes: the script cannot read captions or see buttons.
