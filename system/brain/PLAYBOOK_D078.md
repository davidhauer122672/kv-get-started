# Coastalkey Playbook v2: one channel, one character, two products (D-078)
Approved by David Hauer, Dec 14 2026 1:23 PM ET. Built from the Red Team audit of Dec 14 2026.
**This playbook overrides every other file where they disagree (Compendium Part 0.5).** No file was deleted: the old
9-channel program (D-017 and everything built on it) is PAUSED, not removed, and can be turned back on by David.

## 1. The model we copy (from the Red Team benchmarks)
- **One recognizable AI character on one channel** (the Aitana Lopez model): people follow a person, not a page.
- **Email + offers engine** (the Justin Welsh model): every post moves a viewer to follow, comment a keyword, get a DM,
  join the email list, then buy. Weekly email from Joan carries the offers.
- **Content to products** (the Dr. Axe model, without claiming credentials): education first, product second.
- Brand deals come later (rate card at 10,000 followers, D-049 kept).

## 2. The one channel
Instagram **@mindandsleep.lab** (account 17841446128423229). Niche: **Health and Wellness for adults 50+**
(energy, strength, sleep, healthy aging). Nothing else posts. Paused: all GBL and CEC channels, MSL Facebook, MSL
TikTok, MSL YouTube. Old posts stay up; DM auto-replies on all pages keep running (David, Dec 14).

## 3. The one character: Joan
- Locked look: silver bob, reading glasses on a chain, navy or oatmeal cardigan (cast.md). Same reference sheet in
  every render; any frame that drifts is redone.
- Settings: cozy kitchen, lamp-lit bedroom, living-room floor mat and a short neighborhood walk (strength posts).
- Voice (every spoken clip): "Her voice is the real voice of a fifty-eight-year-old American woman with a casual
  American accent: warm, steady and a little raspy, with small natural imperfections and a little vocal fry at the
  ends of phrases."
- Joan is labeled AI in every caption and on the platform. She never says she takes a product, never gives medical
  advice, never claims to be a health professional, never states her own age out loud (P-022).

## 4. The two products (the only things sold)
| Product | Keyword | US link (50% commission, ViralHunter x Amazon) | Outside the US |
|---|---|---|---|
| ArtNaturals NAD+ | ENERGY | https://www.amazon.com/dp/B0DM2N7RNF?maas=maas_adg_7D097DD9F8361541D384EC13648D8C5E_afap_abs&ref_=aa_maas&tag=maas | Worldwide NAD link (tryorigin, already in the NAD+ DM rule) |
| ArtNaturals Creatine Gummies | STRONG (new) | https://www.amazon.com/dp/B0G2T89NW8?maas=maas_adg_18CA2C806541A0C498F726C29D0D2A19_afap_abs&ref_=aa_maas&tag=maas&th=1 | none yet (US only) |

Free lead magnet kept (not a sale): WINDDOWN checklist + Kit "Week 2" email form. Magnesium, Solae, the $9 guide
and every other product are paused.

### Approved wording
- NAD+: the approved NAD+ facts in nad_upgrade.md only (NAD+ levels decline with age; cells use it to turn food into
  energy; research on NAD+ supplements is still early).
- Creatine (hedged, always tied to strength training): "Creatine is one of the most studied supplements." "In studies
  of adults over 50, creatine taken alongside strength training helped strength more than training alone." Never
  claim results without training, never promise muscle, weight, memory or energy outcomes, never give a dose.
- Every product post and DM: "#ad", "(affiliate link)", "Talk to your doctor before starting a supplement.", the FDA
  line, "AI-generated", and "General education, not medical advice."
- Wording review: no outside attorney (David, Dec 14). Every product post and DM passes the in-house claims check
  (ck-qac-health + qa_check.py) against this approved-wording list; anything new goes to David first.

## 5. Three posts a day (Instagram only)
| Slot (ET) | Funnel | What it is |
|---|---|---|
| 8:20 AM | Top | Relatable 50+ truth or a quick habit with Joan. No product. Ends with a follow promise on screen. |
| 12:20 PM | Middle | Education: why energy or strength changes after 50, one simple fix. Soft keyword (WINDDOWN checklist or ENERGY/STRONG "want the guide?"). |
| 7:20 PM | Bottom | Offer post, alternating NAD+ (ENERGY) and creatine (STRONG) days. One long form a week takes this slot. |

Series ("start here"): pin 3 posts that state Joan's promise: "Small daily habits to feel stronger and more rested
after 50. Follow for one a day."

## 6. Quality standard and daily credit limits (David, Dec 14 2026: use the credits in full for maximum quality)
Balances Dec 14: Higgsfield 1,960.25 (Ultra, 3,000 a month, resets Jan 1); Google Flow 640 (+50 unlocked each day by the
day's first generation, 1,000 monthly refill, resets Jan 9 7:01 AM). Credits left at a reset are lost, so they are spent.

| Budget | Daily limit | Reserve kept | Why |
|---|---|---|---|
| Higgsfield | **105 a day** (Dec 14-31) | 60 | (1,960 - 60) / 18 days |
| Google Flow | **70 a day** (Dec 14-Jan 8) | 100 | (640 - 100) / 26 days + the 50 daily unlock |
| Total | **about 175 a day = about 58 per post** | | was about 4 per post on the 27-post plan |

Recalculate both limits every Monday and after each reset: (balance - reserve) / days to reset (+50 for Flow).
On Jan 1 Higgsfield refills to 3,000 = **about 95 a day** (3,000 - 60) / 31.

### Where the credits go (per post, in this order)
1. **Hook shot (first 2-3 s), premium:** best-quality Higgsfield video model the shot needs (models_explore; Kling,
   Seedance or Veo tier), Joan's locked start frame, about 20-30 credits. The hook decides reach, so it gets the most.
2. **Body shots:** 2-3 Veo 3.1 shots in Google Flow (Lite 10 each; Fast where lip sync or hands matter), start frames
   made free with Nano Banana.
3. **Retake budget:** one retake for any shot that fails the look check (face drift, hands, text, lip sync).
4. **Finish:** Topaz/Higgsfield upscale to 1080p on every post (no longer only winners); clean voice on spoken lines.
5. **Hook variants:** the bottom (offer) post gets a second hook version so the evening review can A/B it.
Stills, scripts, captions and edits stay free. Never spend on a post that failed the script check.

### Daily use check (so nothing is left on the table)
- Flow morning run (8:07 AM, David's Mac) spends up to 70 Flow credits on the NEXT day's 3 posts: body shots + one
  hook variant, saved to v/flow/<date>/ with a manifest; it must make at least one generation daily to unlock the +50.
- Evening production (7:41 PM, cloud) spends up to 105 Higgsfield credits: premium hook shots, retakes, upscales, and
  builds the 3 posts with the Flow shots.
- If a day ends under 80% of either limit, the next run spends the difference on remakes of the best post or extra
  hook variants. Never above the limit, never below a reserve.

### Quality gates (unchanged)
Script first (one pain point, hook in the first second, end line, original words); prompt_audit.py before paid renders;
qa_check.py D-078 gate before queueing; 3 stills checked per video; a known flaw = remake. Winners (3x the account's
average interactions) get 3 remakes within 72 h.

## 7. The three numbers that matter (weekly)
1. Follows per 1,000 views (target 3).
2. Keyword DMs per 1,000 views (target 2).
3. Affiliate clicks and sales (ViralHunter health dashboard), commission earned.
A slot type that misses all three for 2 weeks changes format.

## 8. Systems
- Running: posting runner (MSL Instagram only), production (3 posts a day), evening review, CEO runs, lead desk,
  CRE desk, David's Facebook Story, DM auto-replies.
- Paused (files kept): Flow morning videos, morning plan, improvement shift, Growth Council, Spy, ViralHunter weekly
  refresh, TikTok growth run, MSL_LF01 long form.
- EverSell (MSL): ENERGY -> NAD+, new STRONG trigger -> creatine, WINDDOWN -> checklist then NAD+ on YES; CALM's
  magnesium offer switched to NAD+.

## 8b. Proof for creatine (SRC-013, D-079)
Course Creatine DFY library (Dec 7): 48 references read; 6 pass D-076 + TOP + fresh (formats_library section `creatine`).
Joan-only fits: C101 (expires Dec 14), C102 shake recipe STRONG (to Dec 23), C103 and C104 growth posts (to Jan 27 / Jan 18).
C105 (daughter) and C106 (couple) need a second character: held while D-078 is Joan only. The Sunday refresh must find
more creatine formats before Dec 23. Joan keeps the AI label and no credentials (lab coats and doctor styling not used).

## 9. Open questions for David
- GBL and CEC DM automations still send Solae and magnesium links on old posts. Switch those to NAD+/creatine, or let
  them run as they are?

## 10. Email engine (added Dec 14 2026, Red Team gap 6)
- Kit sequence "Joan welcome 5" (5 emails: day 0 checklist, day 1 NAD+, day 3 creatine + sit-to-stand, day 5 sleep
  swaps, day 7 recap + both offers), text in system/email/joan_welcome_series.md. Kit automation: any form ->
  Joan welcome 5, ACTIVE. Sequences are a paid Kit feature: they run during the free trial (ends about Dec 28 2026);
  keeping them after that needs David's decision on a Kit plan.
- Weekly "Joan's Sunday note" broadcast every Sunday 8:47 AM ET (scheduled task, David's Chrome; broadcasts are free).
- Instagram bio updated Dec 14: "Joan's daily habits to feel stronger & more rested after 50 / AI-generated host ·
  Not medical advice / Comment ENERGY or STRONG for free tips". Bio link = NAD+ (bio links can only be changed in
  the phone app).
- Money check: the Story run reads the ViralHunter health dashboard on Tuesdays and Fridays into revenue_log.csv;
  the evening review writes system/metrics/d078_scoreboard.csv daily. Amazon pages can't be opened by Claude's
  browsers, so David taps each product link once on his phone to confirm it opens.
