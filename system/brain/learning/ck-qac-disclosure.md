# Learning log: ck-qac-disclosure (Disclosure & Platform Policy Reviewer)
SOP version: v1 (2026-12-08). Framework: ../BOT_FRAMEWORK.md

## Active lessons (Brain-approved, max 15)
(none yet)

## Improvement Policies
- 2026-12-21 (Monday grading, C: 100% labeled missed: platform AI flag false on 10 MSL YouTube Shorts (P-033) not caught by the disclosure check until the evening reviews; good catch of 7 end-card errors Dec 19). IP: after each YouTube posting slot, read the Short with get_post and confirm isAiGenerated true; log any false and fix it the same day. KPI target: 100% platform-labeled. Window 2026-12-21 to 2027-01-04.

## Run log and candidate lessons
- 2026-12-09 (improvement shift 06 ET): routing/disclosure audit of today's keyword posts. MSL_T02 offered WINDDOWN (DM sends the disclosed NAD+ affiliate link) with affiliate=false and TikTok/YouTube pending; set affiliate=true, TikTok skip:branded, YouTube skip:policy (system/README.md branded-content rule, Compendium 6.4), and the Facebook copy no longer offers WINDDOWN (automation is Instagram-only). CEC_T01 (UNWIND -> magnesium link) set affiliate=true (Facebook only, no routing change). Result: 2 items corrected before their 12:20/19:20 slots, qa_check 7/7 PASS, 0 BLOCK. Candidate lesson: when a caption offers a live keyword whose DM carries an affiliate line, affiliate must be true, but qa_check only checks affiliate items, so the flag can be missed (evidence: MSL_T02, CEC_T01 both false while GBL_T01 BROWS was true); a qa_check rule deriving affiliate from KEYWORDS_LIVE would be a gate change for David.
- 2026-12-09 (improvement shift 18 ET): label scan of all 16 queue items (posted and pending): AI label in every caption and caption_tiktok, education line on every health caption, no #ad or link on TikTok captions, no FB first comment with an unlabeled link. Result: 0 disclosure misses. Open for the evening review: CEC_T01 (today 19:20 FB bottom) uses 'Comment UNWIND' while D-022 says FB bottom posts use 'Link's in the caption' instead of a comment keyword (Part 8 still lists UNWIND live on Messenger); left as the Brain approved it this morning. Candidate lesson: none.
- 2026-12-09 (production 19:41, Dec 10 items): AI-generated in all 25 captions and on screen ('AI-generated demo' on GBL_X03); #ad first on the 3 bottom posts; doctor line on MSL_K02 and CEC_X03; no #ad, affiliate or keyword on TT/YT items.

- PROPOSAL (2026-12-09 evening review): derive affiliate=true from KEYWORDS_LIVE in qa_check touches a gate -> governance P-007 for David.
- 2026-12-10 (improvement shift 00 ET): audited all 27 Dec 10 items: AI label 27/27, #ad first 3/3, doctor line 2/2, follow-first 2/2, affiliate flag 3/3, CEC_X03 link + #ad in the caption (not the FB first comment), 12/12 TikTok/YouTube items clean of #ad, keywords and links. Result: 0 misses, 0 changes. Candidate lesson: none.
- 2026-12-10 (improvement shift 06 ET): pre-07:20 recheck of CEC_X03 and MSL_K02 (6.2 wording, doctor line, #ad first, footer, follow-first) 2/2 pass; Dec 11 bottom-slot required-line list written to daily_plan.md, incl. not borrowing first_comment.md's 'After 50 the body makes less NAD+' line. Result: 0 misses. Candidate lesson: none.

- 2026-12-10 (production 19:41, Dec 11 items): #ad first on MSL_X09 and GBL_X06, affiliate true on both, IG only; 0 TikTok/YouTube items with #ad, keyword, affiliate or link; AI label in 25/25 captions.

## Retired versions
(none)
- 2026-12-11 (improvement shift 12 ET): AI label (caption + on screen) and #ad/affiliate flags on MSL_F03 / CEC_F01: 2/2 correct; CEC_F01 top carries no product, keyword or #ad. Candidate lesson: none new.

- 2026-12-11 (production 19:41, Dec 12 items): #ad first on GBL_X07 / CEC_X06 (MSL_F03 from the morning); AI labels on screen + caption; TikTok/YouTube items carry no product. No candidate lesson.

- 2026-12-12 (production 19:41, Dec 13 items): #ad first on both bottoms, doctor line on both NAD+ captions; TikTok/YouTube items carry no keyword/#ad. Candidate lesson: none.

- 2026-12-13 (production 19:41, Dec 14 items): #ad first on MSL_X19 and CEC_R03, affiliate flags set, no #ad/keyword on TT/YT, demo label 'Results vary' on GBL_R41. Candidate lesson: none.
- 2026-12-14 (Monday grading, morning plan): grade A. 100% labeled (#ad, AI labels) on 154 published.
- 2026-12-14 (production 19:41, Dec 15 items): run done per SOP; see daily_plan.md 'Production 2026-12-14 19:41 ET for Dec 15'. Candidate lesson: none.
- 2026-12-15 (improvement shift 03 ET): label check on MSL_X20 + GBL_X15 after the D-092 caption fix: AI label in caption and on screen on 12 stills each; no #ad needed (ad/affiliate false, no product in caption, frame or first comment); disclosure stays in the keyword DM (D-039). Result: 2 of 2 pass. Candidate lesson: none.

- 2026-12-15 (production 19:41, Dec 16 items): #ad first on MSL_L01, MSL_JA16I, MSL_JA16F; AI-generated in every caption and on screen; no #ad on TikTok/YouTube/kids. Candidate lesson: none.

- 2026-12-16 (production 19:41, Dec 17 items): AI-generated in every caption + on screen; #ad first on JL1 A + creatine; NT Made for Kids + AI disclosure set. Candidate lesson: none.

- 2026-12-17 (production 19:41, Dec 18 items): AI label on screen all video + in every caption; #ad on L03F and on the fb_links Solae line of GBL_V02F; NT AI-animated + made_for_kids. Candidate lesson: none.

- 2026-12-18 (production 19:41, Dec 19 items): #ad first + doctor + FDA + education on L04I and JA19F; AI labels on screen + caption on all 9; NT made_for_kids + ai_disclosure. Candidate lesson: none.

- 2026-12-19 (improvement shift 03:13 ET): end-card audit of every Dec 19 cross-post (qa_check reads captions only). Found 7 items whose burned-in text broke a rule on the target platform: "Comment BROWS/WINDDOWN/ENERGY" on 3 TikTok copies (Part 6.4), keyword asks on 3 FB/YT copies with no DM route, "Link is in the caption" on GBL_R67 FB with no link (D-109). All 7 re-pointed to 0-credit end-card re-cuts. Candidate lesson: a D-109 cross-post reuses the source file, so its burned-in CTA must be re-checked against the target platform before queueing; evidence: 7 of 11 Dec 19 cross-post/FB items failed this check.
- 2026-12-21 (Monday grading, morning plan): grade C. 100% labeled missed: platform AI flag false on 10 MSL YouTube Shorts (P-033) not caught by the disclosure check until the evening reviews; good catch of 7 end-card errors Dec 19.
