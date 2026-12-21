# Blocked steps (D-110): things no automation may do
One line per blocker, deduped. The run that hits it adds the line and pushes once; every other run skips that step and
carries on. Clear a line by writing "CLEARED <date>" at its end once the run sees it working.

| first seen | task | step | why automation can't | what fixes it once |
|---|---|---|---|---|
| 2026-12-19 | Flow morning videos | Flow signed out (0 generated Dec 19) | sign-in needs David's saved login | save the Google login (davidhauer122672@gmail.com) in Claude's sign-in card as "Always allow"; the run signs in itself | CLEARED 2026-12-19 (signed in, PRO, 630 credits; use https://flow.google.com/ not /u/1/)
| 2026-12-19 | CEO evening T-09 | Gmail connector is dhauer968@gmail.com, not davidhauer122672@gmail.com | connecting an account is an OAuth sign-in | reconnect the Gmail connector to davidhauer122672@gmail.com once |
| 2026-12-19 | DM agent | Windsor Instagram messaging permission | OAuth reconnect | reconnect Instagram in Windsor with messaging allowed once |
| 2026-12-19 | CRE lead desk | E18 package to Alex proposes referral fees/splits | agreeing fees is a hard limit | David sends or edits the E18 draft in RT Gmail drafts |
| 2026-12-19 | Posting runs + evening review (kids) | Windsor YouTube account 166686 (Nubbin & Tock) is sign_in_again: NT_E06 not uploaded (3 runs), kids scoreboard unreadable since Dec 17 | reconnecting a Windsor account is an OAuth sign-in | reconnect the Nubbin & Tock YouTube channel in Windsor once (youtube connector); never request comment fields for it (Made for Kids) |
| 2026-12-20 | All Mac-bound tasks | Mac offline ~21 h (Dec 19 11:30 -> Dec 20 09:10 ET): runs suspended device_absent; CEO re-fires of Mac tasks run cloud-only (no_signed_approval, no Chrome) | waking the Mac and approving runs on it needs David at the computer | keep the MacBook plugged in, sleep off, Claude app and Chrome open (D-110) (Dec 20 evening: still recurring: Story Day 7 missed 4 runs 11:41-21:00 ET with no browser; Mac tasks resumed ~21:15 ET) |
| 2026-12-20 | CEO evening T-18 | Threads/LinkedIn posting: Windsor threads is the Mind & Sleep Lab account, not David's; no linkedin_organic account connected | connecting an account is an OAuth sign-in | connect David's Threads and the Coastal Key Company Page in Windsor (threads, linkedin_organic) once |
