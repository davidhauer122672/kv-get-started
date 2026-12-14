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

## 6. Quality standard (credits permitting)
Credits on Dec 14: Higgsfield 1,960 (Ultra plan) + Google AI Pro (Flow, resets on the 9th, keep a 300 reserve).
Budget: up to 90 credits a day (about 30 per post) instead of spreading ~100 over 27 posts.
Per post:
1. Script first: one pain point, one idea, hook in the first second, follow or keyword line at the end; original words
   (formats modeled for shape only, D-004).
2. Joan locked start frame (free Nano Banana stills), 2-3 video shots (Veo 3.1 Lite in Flow or Higgsfield), at most one
   retake per shot, 1080p, on-screen captions, cover frame chosen first.
3. Prompt audit (prompt_audit.py) before every paid render; qa_check.py (D-078 gate) before queueing.
4. A post that fails the look check is remade, never posted with a known flaw.
5. Winners (3x the account's average interactions) get 3 remakes within 72 h; losers' topics retire after 2 fails.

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

## 9. Open questions for David
- GBL and CEC DM automations still send Solae and magnesium links on old posts. Switch those to NAD+/creatine, or let
  them run as they are?
