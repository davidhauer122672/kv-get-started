# Lead record + scoring spec (CRE Leads, D-071)
Fields: lead_id (CRE-YYYYMMDD-####), created_at, source (funnel page / mail / social / partner), contact name,
company/entity, role (owner, tenant, buyer, investor, broker), email, phone, best time, property address/parcel,
county, asset type (retail, office, industrial, flex, land, hotel, self-storage, business, multifamily 5+),
size (SF/acres/units), intent (sell, lease out, buy, lease space, refinance, valuation), timeline, price/rent range,
motivation notes, decision-maker (y/n), consent_contact (y/n + exact text + timestamp + page), consent_share
(y/n), DNC status, score, tier (COLD/WARM/HOT), route (DAVID / RT / REFERRAL / BULK), assigned_to (broker, license
#, state), agreement_id, transfer_date, status (new, qualifying, routed, accepted, active, under contract, closed,
lost), expected commission, fee due to RT, fee received date.
Scoring (0-100): timeline <90d +30, 90d-6mo +20, 6-12mo +10; decision maker +15; property/need specifics +15;
price/size in range of active buyers +10; reachable (verified phone/email) +10; motivation stated +10;
repeat engagement +10. HOT >= 70, WARM 40-69, COLD < 40. No consent_contact => cannot be called/texted;
no consent_share => cannot be transferred (David/RT only).
