# Video standard (David's rule, Dec 27, 2026)
For every video on every channel. Aim: people stay, finish, watch again and act, on a phone.
Biggest levers: the first three seconds and readable captions.

## The file
- Vertical 9:16, 1080x1920 or larger. MP4, H.264, steady 30 frames a second, a solid bitrate. Do not squeeze it before upload.
- Clear speech, balanced levels, about -14 LUFS.
- Faces, words, products and the key action in the safe center. On TikTok: x 60 to 915, y 140 to 1590 (working numbers, see ca-short-cut).

## The edit
1. **Hook, 0 to 3 s.** Open on the strongest picture, claim, result or line. No warm-up, logo, hello or set-up. Our own hook rule stays: words on frame 1.
2. **Pace.** Cut pauses, filler and dead air. Jump cuts. Something new to see about every 3 to 6 s: new shot, angle, zoom, text or object. Never more than 6 s without one. Videos under 10 s change faster, and there a text change counts; in longer videos the picture itself must change (studio review, D-129).
3. **Burned-in captions, always.** Short phrases or word by word, key words highlighted, clear of buttons and faces. A video without speech carries its story in on-screen text.
4. **One main idea.** Show or tease the payoff early, then support it.
5. **Length people finish.** Often 15 to 60 s; longer only when people stay. See the length table.
6. **Sound with a purpose.** Quiet effects on cuts if they fit. A trending sound only from the platform's own library and only when it fits.
7. **Close.** A reason to watch again, save, comment or see the next one. No long outro. End so it can loop.

## One master, small changes
Make one strong vertical master. Per platform change only what helps: a small length cut or another hook. Never carry another
platform's watermark. Keep each series in the same style. Watch it muted: does the story still work?

## Length: which rule wins
| video | length |
|---|---|
| Glow & Brow Lab TikTok | 7 to 8 s only (David, Dec 27) |
| Copy of a measured winner | the winner's length, 1 s either way (D-051) |
| One-idea duel, no measured winner | 7 to 10 s |
| Tip, avatar or movement video, no measured winner | 15 to 60 s, as short as the idea allows |
| Long form | 1:00 to 2:40, only while people stay |

Still in force: the AI label, no silent Stories, paid plans stay paid, posting hours, avatar videos on Facebook, facts and claims.

## Check before handing over
`python3 system/agency/video_check.py FILE.mp4` (add `--gbl-tiktok` for that channel). For finished videos, not raw clips.
FIX lines are corrected first. LOOK lines need eyes: the script cannot read captions or see buttons.
