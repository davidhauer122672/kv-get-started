# Mind & Sleep Lab: production project

This folder (~/Movies/MindSleepLab) is the home of David Hauer's faceless health page, Mind & Sleep Lab.
Accounts: Instagram @mindandsleep.lab, TikTok @mindandsleep.lab, YouTube @mindandsleeplab, Facebook Page Mindandsleeplab.
Plan, scripts and progress log: https://claude.ai/artifact/PuFcy1bwiN1rJz42fS3p2z

## Daily output
- 8 videos a day, each exactly 23.000 seconds, 1080x1920.
- 6 sleep/wellness videos hosted by Luna (AI, 50+, silver hair, navy cardigan, moonlit bedroom): 5 s Higgsfield clip (9 credits), 7 list items.
- 2 NAD+ videos hosted by Claire (AI, mid-50s, honey-blonde waves, navy blazer, palms at golden hour): 10 s clip (18 credits), 4 list items.
- Budget: 90 Higgsfield credits a day (Ultra plan, 3,000 a month). Check the balance before generating.

## Pipeline
1. Pick formats from ViralHunter (viralhunter.app/feed, bucket Health Short Form, sort by outlier score, 7 days). Top models: @diet.xperts (numbered food lists), ageless_with_ava (warm 50+ host tips), agelessella.nad (NAD+ explainer, keyword CTA). Write original scripts; never copy or re-voice another creator.
2. In Chrome, Higgsfield Lipsync Studio, model Wan 2.5 Speak Fast, 720p. Host portraits are in the Higgsfield image history.
3. Download clips to ~/Downloads, then render: `python3 system/render23.py config.json` (see system/d01.json and system/nad01.json).
   On this Mac, set font paths in render23.py to installed fonts (Poppins Bold/Medium; emoji: /System/Library/Fonts/Apple Color Emoji.ttc) and install: `brew install ffmpeg` and `pip3 install pillow numpy`.
4. Save output to YYYY-MM-DD/ with a caption .txt beside each video.
5. Ask David to approve the batch, then schedule in Meta Business Suite (Instagram + Facebook), TikTok Studio and YouTube Studio at 8 AM, 10 AM, 12 PM, 2 PM, 4 PM, 6 PM, 8 PM, 9:30 PM Eastern, with each platform's AI-generated label on.

## Content rules (never break)
- Hosts are AI and labeled as such. No first-person product use or results, no invented ages, spouses or life stories.
- NAD+ facts only: a molecule in every cell; helps cells turn food into energy; levels tend to fall with age; supplement research is still early.
- Never claim a product treats, cures, reverses or prevents anything.
- NAD+ posts: "#ad" first in the caption, "Comment ENERGY and we'll DM you the link" (EverSell auto-DM is live), "Link in bio", and "Talk to your doctor before starting a supplement."
- Sleep posts end captions with "General education, not medical advice."
- Nothing is posted or scheduled without David's approval of that batch.

## Affiliate
- NAD+ Amazon US link: from ViralHunter email "Your NAD+ affiliate link is ready" (Dec 7) in davidhauer122672@gmail.com; dashboard at health.viralhunter.app.
