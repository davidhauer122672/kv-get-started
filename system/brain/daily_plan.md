# Daily plan template + credit ledger (the morning run fills this; the evening review closes it)
Mix (D-005): 24/day = 12 top / 9 middle / 3 bottom. Split (D-006): MSL 10, GBL 10, CEC 4; until Dec 28 CEC 1,
MSL 11, GBL 12. Caps are enforced by qa_check.py and the posting runner (D-015).

## Slot grid (D-015: 12 hourly slots, America/New_York; posting runner fires at :22; dead zone 15:00-18:00 unused)
| slot | MSL | GBL | CEC (from Dec 28) | CEC (until Dec 28) |
|---|---|---|---|---|
| 07:20 | top | top | | |
| 08:20 | top | top | top | |
| 09:20 | middle | middle | | |
| 10:20 | top | top | | |
| 11:20 | middle | middle | | |
| 12:20 | top | top | middle | |
| 13:20 | middle | middle | | |
| 14:20 | top | top | | |
| 18:20 | bottom | bottom | | |
| 19:20 | middle | middle | top | top |
| 20:20 | middle (until Dec 28) | top + bottom (until Dec 28: GLOW and BROWS both run) | bottom | |
| 21:20 | | | | |
Totals: MSL 10 (11 until Dec 28), GBL 10 (12), CEC 4 (1). Mix 12 top / 9 middle / 3 bottom.

## Credit ledger (budget D-010: 3,000 a month, flexible by day)
| date | planned posts | credits used | month to date | pace (vs 100/day) | note |
|---|---|---|---|---|---|
| 2026-12-08 | n/a | n/a | n/a | n/a | Brain v1 installed; ledger starts Dec 9 |
| 2026-12-08 | 6 posted (MSL 3, GBL 2, CEC 1) vs 24 in the mix | not reported by the production run | not reported | unknown | Higgsfield balance 2,722.25 credits (ultra) read 02:15 UTC Dec 9 = baseline; production run must log credits per render from Dec 9 |

## Evening review 2026-12-08: G5 remake briefs for the next production run
Queue check: GBL_A01 riser already has 4 remakes queued (GBL_R01, R02 Dec 9; GBL_R03, GBL_K01 Dec 10). MSL_C01 remake
MSL_R01 queued Dec 9. **MSL_A02 and GBL_A02 have no remakes queued.**
- **MSL_RM_A02a** (remake_of MSL_A02, format A01, top, 19:20 slot): "Your brain at bedtime: <late heavy snack> vs
  <light approved option>" cartoon split, 20 s, same layout, colours, pacing and narrator as MSL_A02; new food pair
  taken ONLY from the approved facts list (fact check before render). Add a closing question card in the last 2 s
  (like rate is 0.27%). Cover = both brains side by side.
- **MSL_RM_A02b** (remake_of MSL_A02, format A01, top): same reason it worked (bedtime food duel, 65% watch, 10%
  skip) with a new setting and a 12 s cut to test watch % on a shorter version.
- **GBL_RM_A02a** (remake_of GBL_A02, format A01, top): hold until the 24 h check (Dec 9 ~19:25 ET) confirms RISING
  (needs 4x GBL median or like rate >= 1.8% with 1,000+ views; now 1,827 views, 0.71% likes). If confirmed: new brow
  habit pair from approved facts, same look, closing question card.
- Do NOT queue more M05 host lists (MSL_B01 flop, see knowledge.md). Hold further T01-style transplants until the
  Dec 9 T02/T03 24 h read.

