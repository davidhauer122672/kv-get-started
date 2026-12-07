# Glow & Brow Lab (page 2, Beauty niche) - created Dec 7

Handle everywhere: glowandbrow.lab (YouTube: @glowandbrowlab)
Audience: women 50+. Host: AI-generated woman, mid-50s look, dark brown bob with silver at temples
(Higgsfield image history, GPT Image 2.6 Flare, white background base). Never give her an age, spouse, story,
or claim she uses the products. AI label on every post.

Accounts
- Facebook Page: https://www.facebook.com/profile.php?id=61597490393092 (done: logo, cover, bio, email, website)
- YouTube: https://www.youtube.com/@glowandbrowlab (brand account under david.rtcommercial@gmail.com; done)
- Instagram: David creates in the app (Add account > Create new account) as glowandbrow.lab
- TikTok: David creates in the app with dhauer968@gmail.com as glowandbrow.lab

Affiliate (ViralHunter Beauty dashboard, Worldwide Shopify, 50% commission, ships outside the US too)
- Eyebrow Stamp Kit: https://solaecosmetics.com/products/stamp?sca_ref=12913817.EbBSHOpNql  (course tutorial + prompt doc exist)
- Peptide Ageless AM/PM Cream: https://solaecosmetics.com/products/cream?sca_ref=12913817.EbBSHOpNql
- Hairline Powder: https://solaecosmetics.com/products/powder?sca_ref=12913817.EbBSHOpNql
- Nail Pen Bundle: https://solaecosmetics.com/products/pen?sca_ref=12913817.EbBSHOpNql
Start with the Eyebrow Stamp (course: proven, has a Higgsfield tutorial and prompt doc).

Course steps for Beauty (Beauty Niche Training doc): competitor feed = ViralHunter bucket "Beauty";
avatar via Higgsfield; profile optimized for conversions; 3-day account warm-up before posting
(day 1 create only, days 2-3: 10 min/day scrolling and liking beauty videos, follow 5-8 US beauty accounts);
link in bio only after a few posts; post 1/day, up to 3/day by week 4; EverSell automation after traction.
Content rules: #ad on product posts, show the product honestly, no before/after claims we can't support,
"Results vary" on any demo.

## Accounts (Dec 7)
- Instagram @glowandbrowlab (creator, Health/beauty, AI-generated profile label ON), email dhauer968@gmail.com. Linked to FB Page "Glow & Brow Lab" (messages allowed in Page inbox) and added to ViralHunter beauty dashboard as primary. (@glowandbrow.lab is a suspended cloud-made duplicate; ignore it.)
- TikTok @glowandbrowlab (name "Glow & Brow Lab"), email dhauer968@gmail.com.
- YouTube channel "Glow & Brow Lab" (UCeiqvfMd9CC57sWjc-DbAzQ) under david.rtcommercial@gmail.com.
- Bio: "AI-generated beauty page ✨ Easy brow & glow tips | Affiliate links" (IG has a longer version).

## Post log
- Dec 7 GBL_C01 "5 Easy Swaps for Softer-Looking Brows" (compare23, blush theme, gb_c01.json, image prompt gb_c01_prompt.txt, 1.75 credits). Posted IG, FB, TikTok (AI label on; under review at first), YT Short https://youtube.com/shorts/p2yqZqCESGs (AI use: Yes).

## Making a comparison video
1. Higgsfield GPT Image 2.6 Flare, 9:16, Medium, 2K. Left column happy (good), right column grumpy (bad). Open the image, then download the full-size file.
2. python3 ../MindSleepLab/system/cut_tiles.py grid.png tiles good1,good2,... bad1,bad2,...
3. python3 ../MindSleepLab/system/compare23.py gb_cXX.json  (theme blush; hook_sub sets the line under the hook).
- Dec 7 GBL_P01 "No steady hand needed?" brow stamp promo (product18.py, gb_p01.json, Solae photos 0/3/4 only). #ad + AI label everywhere. IG (Comment BROWS), FB (affiliate link in caption), TikTok (Branded content + AI label, points to IG keyword), YT Short https://youtube.com/shorts/VmK9iqtq0E (paid promotion + AI use: Yes; link in description).

## EverSell (Glow & Brow Lab workspace)
- @glowandbrowlab connected. Keyword BROWS -> Eyebrow Stamp Kit (affiliate link). Public reply "just sent you a DM".
- Agent "About" rewritten: AI-generated page, not a person; always says affiliate link; only Solae claims; never quotes price (was $30 on Dec 7, changes with sales); allergies -> ingredient list + dermatologist.

## Brand photo rules (Solae)
- Solae's own photos are AI-made (file names "ChatGPTImage..."). Use only plain product shots. Never use their BEFORE/AFTER image or model-face images (would be AI-made results).
- Approved claims: all-day wear, 5-second look, waterproof, sweatproof, smudge-resistant, 3 shades (light brown, dark brown, soft black), 2 stencils.
- Product video: python3 ../MindSleepLab/system/product18.py config.json (keys: hook, hook_sub, scenes[img,title,sub,dur], cta_title, keyword, cta_line, credit, ad_tag).
