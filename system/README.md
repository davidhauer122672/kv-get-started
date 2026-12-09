> Governed by system/brain/COMPENDIUM.md (Coastalkey Content Creation Governance Compendium). Where this file disagrees, the Compendium wins.

# Mind & Sleep Lab production system
> **Coastalkey BRAIN (Dec 8):** every content decision now runs through `system/brain/BRAIN.md` (50-bot org in
> `system/brain/org_chart.md`, governance ledger `system/brain/governance.md`, intake + 10 questions per source).


- render23.py: builds a 23-second 1080x1920 video from a host clip + JSON config. Usage: python3 render23.py config.json
- Config keys: clip, out, hook_text (exact words spoken), items (list of {emoji, title, fact}), cta_title, cta_line, cta_follow, footer (optional).
- Luna (sleep/wellness): 5 s Higgsfield clip, 7 items. Claire (NAD+): 10 s clip, 4 items, footer "#ad · Not medical advice", cta_line "Link in bio  #ad".
- Higgsfield: Lipsync Studio, model Wan 2.5 Speak Fast, 720p. 5 s = 9 credits, 10 s = 18 credits.
- Daily target: 8 videos (6 Luna + 2 Claire) = 90 credits/day, about 2,700 of 3,000 a month.
- Finished videos: ~/Movies/MindSleepLab/ ; host clips arrive in ~/Downloads.
- NAD+ captions: add "Comment ENERGY and we'll DM you the link." (EverSell auto-DM is live on Instagram for the keyword ENERGY; it labels the link as an affiliate link and says not medical advice).
- NAD+ end card: cta_line "Comment ENERGY for the link  #ad".
- Worldwide NAD+ link (non-US buyers) is issued in health.viralhunter.app (Worldwide tab); geo-routing via LinkTwin is not set up.

## Posting notes (learned Dec 7)
- Browser upload limit is 3.8 MB per file: make an upload copy with 2-pass x264 at 1150k video + 96k AAC (SSIM about 0.98-0.99, still 1080x1920).
- AI label: Instagram "Add AI label", Facebook "Add AI label", YouTube "AI use: Yes", TikTok "AI-generated content". Turn it on for every post.
- NAD+ posts: YouTube "Paid promotion: Yes" with the affiliate link in the description; TikTok "Disclose post content > Branded content".
- ENERGY auto-DM works only on Instagram. Facebook caption: "The link is in our Page's About section (affiliate link)." TikTok caption: "For the link (affiliate), comment ENERGY on our Instagram @mindandsleep.lab."
- Instagram bio links can only be edited in the mobile app.

## Faceless AI Pages + ViralHunter alignment (Dec 7)
Source: facelessaipages.com course (Health Niche Training: Step by Step, First Video Checklist, Viral Content SOP, Health FAQ, 30-day roadmap) and ViralHunter tools.

Daily production loop (every video):
1. ViralHunter > Videos, bucket "Health Short Form" or "Mind & Sleep Lab", last 7 days, sort Outlier Score.
   Pick only videos with 3x+ the account's usual views AND posted in the last 3 weeks (course "3x rule").
2. Save winners to Swipe File (auto-transcribes). Then "Create Script": canvas = video + Voice Profile
   ("Luna - Mind & Sleep Lab" or "Claire - NAD+ explainer"). Ask for an ORIGINAL 23 s script that keeps the
   hook/structure, no host age/spouse/product-use claims. Save to My Scripts. (150 script credits/month.)
3. Also check Circle "Content Innovation" channel weekly for new DFY health scripts.
4. Recreate the format (setting, camera angle, motion, pacing, on-screen text style). Never copy another
   creator's footage, face, voice or exact words. Original audio or platform library music only.
5. Render 23 s, AI label ON everywhere, post to Instagram + Facebook (always both), plus TikTok and YouTube.
6. Facebook caption: include the affiliate link directly (course rule). Instagram: "Link in bio" + keyword CTA.

Hooks/formats winning in Health Short Form this week (Tapa AI + feed, Dec 7):
- Relatable "life after 50" humor hooks (8 PM pajamas, 3 AM wake-ups) WITHOUT claiming the host's age.
- Numbered lists (@diet.xperts 20.5M views). Luna's core format.
- NAD+ explainer + "Comment ENERGY" (@agelessella.nad). Claire's angle: "what the research says so far".

Keywords (EverSell, Instagram only): ENERGY -> NAD+ link. CALM -> Magnesium Glycinate link (pending David's OK).
Magnesium approved facts: a mineral used in hundreds of body processes incl. muscle and nerve function; many adults
don't get enough from food; research on magnesium and sleep is limited and mixed. Ask your doctor first if on
medication or with kidney problems. Same #ad / doctor line rules as NAD+.
Magnesium link (ViralHunter): https://www.amazon.com/dp/B0F1ZFFQC3?maas=maas_adg_247256F4B89FCE06D2F7F1B920B9AE97_afap_abs&ref_=aa_maas&tag=maas

Volume: course roadmap = 1/day week 1-3, up to 3/day per account in week 4. Posting more than ~3/day on one
account can limit reach. Keep producing 8/day but schedule max 3/day per account; bank the rest (or a 2nd page).

Metrics to review weekly (course): avg watch time >= 50% (100%+ for <10 s), skip rate < 25% (fix the hook if
higher), shares + comments, link clicks (Viral Hunter dashboard; sales show with up to 72 h delay; payouts on
the 3rd of each month, $100 minimum rolls over).

Tracked accounts (ViralHunter bucket "Mind & Sleep Lab", 16): diet.xperts, ageless_with_ava, agelessella.nad,
lena.livewell.longevity, fit_grandma_rose_, age_with_karen, patricia_morgan52, live_longer_lab, ageless.ari,
hormone.yoga, wellness.deborah.hayes, vivianzhoulongevity, katie_wellness_tips, thrivingwithdiane, agelessnora,
wellnesswithyoli.

Voices (ElevenLabs, account david.rtcommercial@gmail.com, Free plan, ~61.8k credits):
Luna = "Amy - Warm, Mature, Audiobook Narrator" (library, American). Claire = "Sarah" (ElevenLabs default voice,
mature/confident). Pending David's approval. Use a Flash/Turbo model to save credits.

## Format upgrade (Dec 7, from 5,000-post ViralHunter export)
Top format by far: animated "healthy vs unhealthy / swap this for this" cartoon food comparisons
(nutri_balance_zone median 7.1M views, diet.xperts median 4.7M). No host, cartoon style = no AI label needed
on Instagram, and only 1.75 credits per video.
How to make one:
1. Higgsfield GPT Image 2.6 Flare, 9:16, Medium, 2K. Prompt: "A clean grid illustration on a pure white
   background: 5 rows and 2 columns ... each cell one cute glossy 3D cartoon food character ... no text, no logos.
   Left column (happy): ... Right column (grumpy): ..." (see c01.json for the sleep example).
2. Download the image to ~/Downloads, cut it into 10 tiles (equal 2x5 grid + white-background flood fill).
3. python3 system/compare23.py config.json  (keys: title, hook, pairs[bad,bad_label,good,good_label,fact],
   end_title, end_line, end_cta, handle, disclaimer, theme night|blush, tiles_dir).
4. No emoji in on-screen text (font has none); facts must be mild and accurate ("linked to... in a small study").
Daily mix at 3 posts per account:
- Mind & Sleep Lab: 1 animated comparison, 1 Luna list (+CALM once approved), 1 Claire NAD+ (+ENERGY).
- Glow & Brow Lab: 1 brow hook + Comment BROWS (brand product images only, no AI-faked results),
  1 animated comparison (blush theme), 1 humor hook about beauty after 50 (no age claim).
Budget: about 70 credits/day for 9 posts (about 2,100/month); rest for retakes and December holiday pushes.

## Analytics automation (Dec 7)
- Daily scheduled task "Faceless pages: daily analytics review + new posts" runs 7:41 PM ET for BOTH pages: Windsor.ai data -> 24-hour failing check (posts 24-48 h) -> 3-day review (posts 72 h+) -> ViralHunter competitor scan -> makes and schedules up to 3 posts per page for next day (9:30 AM, 1:30 PM, 6:30 PM ET) -> 10-line report to David.
- Rules: analytics_playbook.md (benchmarks from 4,983 trending health Reels). Post history: posts_log.csv (keep it updated).
- Old rule "8 videos/day, 90 credits" is retired: max 3 posts per account per day, 70 credits/day across both pages.

## Posting routing (Dec 7, final — overrides anything above)
- All posting is done by the cloud task "Faceless pages: posting slots (Buffer TikTok)" at 8:47 AM, 1:47 PM, 6:47 PM ET from queue.json in the `media` branch. The daily 7:41 PM run only renders, hosts and queues; it does NOT post anything in the browser.
- Instagram + Facebook Pages + YouTube: Windsor. TikTok: Buffer (public, AI label on). 
- YouTube: videos with ai_host=true or ad=true are NOT uploaded to YouTube at all (David's choice, Dec 7) — they go to Instagram, TikTok and Facebook only. All other Shorts go to YouTube via Windsor.
- TikTok branded-content rule (Dec 7): TikTok requires a branded-content toggle that Buffer can't set, and its Branded Content Policy restricts supplement promotion. So: every queue item that promotes a product for commission (NAD+ #ad, Solae/EverSell product, any "comment WORD" offer whose DM sends an affiliate link, or "link in bio") gets "affiliate": true and is NOT posted to TikTok or YouTube (Instagram + Facebook only, where the comment-keyword auto-DM funnel lives).
- For non-affiliate items whose caption has a "comment WORD" CTA, also write "caption_tiktok": the same caption without that CTA (TikTok has no auto-DM). TikTok then posts caption_tiktok.
- TikTok content mix should lean on pure education/comparison posts (no product, no link) so TikTok still gets ~2 of 3 daily posts per page.

## Cloud production (Dec 7 — overrides the Mac paths above)
- Everything now runs in the cloud. This `system/` folder (media branch of davidhauer122672/kv-get-started) is the source of truth; ~/Movies on the Mac is only an archive.
- Video generation: Higgsfield connector (generate_image / generate_video / lipsync), no browser. Rendering: `python3 system/pipeline.py render PLAN.json` (Poppins fonts and ffmpeg are in the cloud workspace). Hosting: `python3 system/pipeline.py host FILE`. Queue: root `queue.json`. Post log: root `posts_log.csv`. Glow & Brow assets: `glow/`.
- The old CLAUDE_mac_old.md rules "8 videos/day" and "nothing is posted without David's approval" are retired: David set full automation on Dec 7 (max 3 posts per account per day).
- No double production: before producing, pull `media` and read queue.json. If a page already has 3 items dated tomorrow, produce nothing more for that page (two daily tasks exist: the Mac one at 7:41 PM and the cloud one at 8:21 PM as backup).
- Cloud downloads of Higgsfield results need the domain d8j0ntlcm91z4.cloudfront.net allowed in claude.ai Settings → Capabilities. If a download fails with a network/proxy error, stop, queue nothing for that item, and report it.

## Third page: Calm Evening Club (Dec 7)
- Page key "CEC". FACEBOOK ONLY via Buffer channel 6b1718d05ead0a865d4b6234. Full rules, assets, approved magnesium facts and affiliate link: calm/README.md. Same posting/compliance rules as MSL and GBL.
- Ramp: new accounts post 1/day (19:20 slot) for the first 3 weeks, then up to 3/day.
- Page keys in queue.json: "sleep" or "MSL" = Mind & Sleep Lab; "glow" or "GBL" = Glow & Brow Lab; "CEC" = Calm Evening Club (Facebook only). New items use MSL / GBL / CEC.

## Course alignment (Dec 7, latest)
- Read system/course_alignment.md before planning: 3x rule (<= 3 weeks old), recreate don't reinvent, SOP "B-roll + text" format in every page's rotation, Facebook + Instagram for every MSL/GBL video, Content Innovation / DFY scripts.

## Categories: HEALTH vs BEAUTY (David, Dec 7 — overrides anything above)
- Every task, plan item and queue item is tagged "category": "health" or "beauty".
  MSL (Mind & Sleep Lab) and CEC (Calm Evening Club) = health -> system/guidelines/health.md.
  GBL (Glow & Brow Lab) = beauty -> system/guidelines/beauty.md.
- Content format MUST come from ViralHunter: system/formats_library.json (refreshed weekly from the ViralHunter buckets
  "Beauty", "Mind & Sleep Lab", "Calm Evening Club") or a fresher ViralHunter pick. Queue items carry "format_source".
  If no ViralHunter source fits, produce nothing for that slot and say so in the report.

- EXACT FORMATS (David, Dec 7): every video follows system/format_recipes.md (or a new recipe written the same way from a ViralHunter winner): same length, scenes, shot order, text style/timing, music type and CTA. Only guardrails G1 (AI label) and G2 (no personal product-use claims) differ.

## Automatic first comment + Facebook via Buffer (David, Dec 7)
- Every post gets the page's own first comment right after publishing: system/first_comment.md. Queue fields first_comment (IG) and first_comment_fb (FB). Production writes them for every item.
- Facebook for ALL pages now posts through Buffer (so the first comment can be attached); Windsor facebook_organic is the backup.

## Jake Tran plan (approved Dec 7)
- J1-J4 (packaging first + cover_offset_ms, hook->tension->payoff->CTA, 10-post pivot, quality-gated ramp) and the
  J5 TRANSPLANT TEST (1 post/page/day from another niche, Dec 7-21, queue field test_arm) are in system/format_recipes.md.
- Monetization streams and unlock tracking: system/monetization.md; sponsorship pitch: system/brand_pitch.md.

## Growth plan (approved Dec 7 evening)
G1-G5 in system/format_recipes.md; comment replies in system/first_comment.md; DM checklists in system/checklists/.
## Dec 7 night additions
- Renderer `t1` (system/transplant_t1.py): TRANSPLANT T1 "old way vs 2026 way". Plan item kind "t1", config {out, handle, ai_label, y, scenes:[{file, text, dur}]}; text may include emoji (Noto Color Emoji). Higgsfield: gpt_image_2_6 stills (0.75 cr) -> grok_video_v15_lite 5 s clips (5 cr) = about 17 credits per video.
- formats_library.json is now {"sections": {beauty, health_msl, health_cec, animated_comparison, transplant}} with ids (B01, M05, A01, T01...), format, recipe, est_posted, expires and status. Run `python3 system/formats_check.py --write` before planning; use only fresh/expiring entries; animated_comparison and transplant entries are "unverified" (age not recorded) until someone re-picks them in ViralHunter.
- J4 in practice: a page with no RISING post or <50% avg watch gets 2 posts/day (1 copy + 1 transplant); David can override (Dec 7: MSL_B01 added at 08:20 on Dec 8 at his request).
- Renderers added Dec 7 night: `c1` (system/comparison_c1.py, G1 "A vs B" 8-12 s with team line, send line and frozen split-screen end frame; config hook, left_label, right_label, send_line, send_at, clips[{file,dur,speed}], hold, theme) and system/carousel5.py (G2 5-slide 1080x1350 carousel from a winner's frames; config out_prefix, video, frame_times, crop_top, slides[{title, body, small}]).
- Checklist images: system/checklists/urls.json (GBL BROWS made Dec 7).

## Monetization rulebook (David, Dec 7 late — overrides earlier volume/spend notes where they conflict)
Read system/monetization_rulebook.md before planning: stage gates per page, spend/kill rules, Monday scorecard
(append to system/revenue_log.csv), GBL first as the profit engine, 30-day plan.

## Scale BMPs (David, Dec 7 late: "top producing viral formats only", same stack, same budget)
1. TOP FORMATS ONLY: run `python3 system/formats_check.py --write` first; produce only "usable" top-tier entries
   (format_recipes.md TOP FORMATS ONLY table, TF1-TF6). Every queue item carries "format_id".
2. QA GATE: `pipeline.py queue add` runs system/qa_check.py and refuses items with ERRORs (compliance, routing, caps,
   live keywords, format tier, dead-zone slots). Check the whole queue: `python3 system/qa_check.py --queue`.
3. METRICS STORE: the nightly run saves one snapshot per day to system/metrics/<date>.json (row schema in scorecard.py)
   and runs `python3 system/scorecard.py` (Mondays: `--append` to revenue_log.csv). Stage and J4 ramp come from it.
4. GIT SAFETY: pipeline syncs with fetch + rebase and retries pushes (two scheduled runs can overlap).
5. FUNNEL ASSETS: checklist images for BROWS, SLEEP, CALM in system/checklists/urls.json (system/checklist_card.py).
6. BUDGET: <= 100 Higgsfield credits/day, no paid ads, no new tools; remakes reuse winner clips first.
7. MAP: the system map is in the Claude Doc "Faceless Pages: Gaps, Growth Reality & Monetization Rulebook".
