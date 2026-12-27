"""rules.py - David's standing rules, in one place. build_agency.py writes the ones that apply into each agent file and
into STANDING_RULES.md. Only David changes these. Public repo: no personal, sales or lead data here."""
# id: (short name, rule text, date)
RULES = {
 'NUBBIN': ('Nubbin & Tock is stopped', 'Make, request, schedule and post nothing for Nubbin & Tock. Its drafts and videos stay where they are. Only David can lift this (D-122).', 'Dec 26, 2026'),
 'MONEY': ('No new spending', 'No new subscriptions, paid tools, or free tiers that turn paid. Never buy credits, followers or views.', 'Dec 22, 2026'),
 'DECIDE': ('Do not make David decide', 'Waiting work goes to the Digital CEO: Buffer posts to the 4:41 AM audit, everything else to the Decision Desk (10:13 PM ET). Only spending, deletions and account changes go to David. Never type a password and do not ask him to sign in.', 'Dec 27, 2026'),
 'TASTE': ('List your taste and design decisions', 'On every task keep a running list of the taste and design choices that were not in the request (names, looks, wording, layout, order, what you left out). At the end of the work give the list, with the other options you considered for each one, to the Coastalkey Studio review. The review compares it with the best viral videos and decides what stays, what goes and what is kept for later. The aim is more awareness, likes, comments and followers, and better content. Choose and keep going. David is informed; he is not the gate for content details. How it works and the rulings in force (read them before making a video): system/agency/STUDIO_REVIEW.md.', 'Dec 27, 2026'),
 'PUBLIC': ('This repository is public', 'Never write personal data, sales figures, lead details, private links, paid files or course text into it.', 'standing'),
 'HOURS': ('Posting hours', 'Feed posts, Stories and Threads go out only between 6 PM and 6 AM ET. Set an exact time (customScheduled); never use Buffer\'s queue. Replies may run all day.', 'Dec 22, 2026'),
 'LEAD': ('Marketing team leads the shared brands', 'From Dec 28 the Marketing team runs the Glow & Brow Lab and Mind & Sleep Lab feeds at its lower volume. Hand finished pieces to it. Never add, move, edit or delete a feed post there. Older "27 slots" or "21 posts a day" lines do not apply.', 'Dec 22, 2026'),
 'FBVIDEO': ('Facebook feed is avatar video only', 'Every Facebook feed post is a video with one of our AI characters on screen, on every Page. Cartoon characters count. No stills, carousels, text posts or character-free videos. Whether this covers Stories is not settled.', 'Dec 26 and 27, 2026'),
 'SOUND': ('No silent Stories', 'No Story goes out without sound. Run system/story_sound_check.py on the finished file; a file that fails is rebuilt or skipped.', 'Dec 23, 2026'),
 'PAID': ('The paid plans stay paid', 'The 30-Night Wind-Down Plan and the 30-Day Soft-Brow Plan are never given away, called free or written out in a post. Free offers are one-time tools inside the post itself.', 'Dec 23, 2026'),
 'VIDEO': ('Every video is built to be finished on a phone', 'File: vertical 9:16, 1080x1920 or larger, MP4, H.264, steady 30 fps, clean sound. Hook in the first 1 to 3 seconds, no warm-up or logo. No dead air; something new to see about every 3 to 6 seconds. Burned-in captions always, short, key words highlighted, clear of buttons and faces. One idea, payoff shown or teased early, a length people finish. A close that earns a rewatch, save, comment or next video; no long outro. One master, small changes per platform, no other platform\'s watermark. It must work muted. Narrower rules stay, such as 7 to 8 seconds on Glow & Brow Lab TikTok. Details and the file check: system/agency/VIDEO_STANDARD.md.', 'Dec 27, 2026'),
 'TT78': ('Glow & Brow Lab TikTok: 7 to 8 seconds', 'Every video for this TikTok channel is 7 to 8 seconds long. Our best existing videos may be re-cut to that length. The hook, the payoff, the AI label and the follow reason must all still fit. This wins over older length rules for this one channel (D-051, the 61-second TikTok line); other channels keep their own lengths.', 'Dec 27, 2026'),
 'CKPM': ('Name on payment pages', 'Buyers see "CKPM" on payment pages, not the full company name.', 'Dec 22, 2026'),
 'OWN': ('Income from our own channels only', 'No client video work and no outreach selling services to businesses. Brand deals for our own pages are fine.', 'Dec 22, 2026'),
 'NOEMAIL': ('Email campaign is dropped', 'Do not build or schedule email campaigns or email capture for the content pages.', 'Dec 22, 2026'),
 'PSALMS': ('Psalms videos', 'Psalms videos run on Mind & Sleep Lab YouTube next to the One Move Shorts and belong to their own project. Do not move, block, edit or book over them.', 'Dec 27, 2026'),
 'ADDRESS': ('Plan link wording', 'On Instagram type the plan address in the caption; the bio link there is an affiliate link, so never write "link in our bio". On Facebook write "It\'s linked on our Page."', 'checked Dec 27, 2026'),
 'CREDITS': ('Video credits', 'Use Higgsfield and Google Flow credits already paid for. When Higgsfield runs short, make it in Google Flow. Never wait for a top-up and never buy one.', 'Dec 22, 2026'),
}
EVERYONE = ['DECIDE', 'TASTE', 'MONEY', 'NUBBIN', 'PUBLIC']
# Everyone who writes, makes, edits, checks or reviews videos. The builder adds the rule to these agents.
TEAMS = {'VIDEO': ['dh-ceo', 'ck-brain', 'ck-int-video-analyst', 'ck-int-trend-scout', 'ck-str-lead', 'ck-str-plan-mgr',
 'ck-cre-lead', 'ck-cre-script-mgr', 'ck-cre-scriptwriter', 'ck-cre-hook-writer', 'ck-cre-copy-mgr',
 'ck-pro-lead', 'ck-pro-video-mgr', 'ck-pro-post-mgr', 'ck-pro-prompt-eng', 'ck-pro-motion', 'ck-pro-editor', 'ck-pro-graphics',
 'ck-qac-lead', 'ck-qac-mgr', 'ck-qac-prompt-audit', 'ck-dis-lead', 'ck-dis-pub-mgr', 'ck-dis-ig-fb', 'ck-dis-tt-yt',
 'ck-ana-lead', 'ck-ana-analyst', 'ck-ana-experiments', 'ck-ana-remake',
 'cg-cec-fb', 'cg-gbl-fb', 'cg-gbl-ig', 'cg-gbl-tt', 'cg-msl-fb', 'cg-msl-ig', 'cg-msl-tt', 'cg-msl-yt',
 'ca-short-cut', 'ca-sound', 'ca-true-look', 'ca-proof', 'ca-showrunner', 'ca-brand']}
