# How work moves through the agency
Names and jobs: `ROSTER.md`. David's rules: `STANDING_RULES.md`. The Compendium stays the rulebook.

With the 12 seats on (`python3 system/agency/staffing.py` says so), a name below means the seat that took over that job (`ROSTER.md`, "Old name, new seat"). The three judges of the studio
review are then the Research Desk, the Results Analyst and the showrunner of the OTHER brand, never of the brand being judged.

## The five habits
1. **One owner.** A task belongs to one agent. Others help; one name answers for it.
2. **Send the whole thing.** Every handoff uses the form below. A missing line goes back.
3. **Prove it.** "Done" needs a file, a live link or a number. "NOT CHECKED" is an honest answer.
4. **Three tries.** After three failed rounds the piece goes to the division lead with the reason, and the slot gets a finished reserve piece.
5. **Show your choices.** Every finished job ends with the choices list: what you chose, and what else you considered. It goes to the Coastalkey Studio review, not to David.

## Handoff form
```
From / to:      <agent> -> <agent>
Piece:          <name, channel, slot in ET>
Goal:           <one line: follow, share, visit or sale>
Files:          <paths>
Must keep:      <what may not change>
Rules in play:  <ids from STANDING_RULES.md>
Checked:        <what, how>
NOT CHECKED:    <what, why>
Done when:      <proof>
My choices:     <choice> | instead of: <other options> | why: <one line>
```
## Check result form
```
Piece: <name>   Round: <1 to 3>
PASS / FIX / BLOCK
Seen: <time or place, exact words>
Rule: <id>
Fix: <one step>   Owner: <agent>
```

## Six standard jobs
**1. Glow & Brow Lab TikTok, 7 to 8 seconds.**
LOGBOOK or ENCORE names our best source video -> SNAP cuts two versions -> RESONANCE checks sound -> CHECKMATE measures length and labels -> Marketing team books it -> RECEIPTS confirms it live -> MICROSCOPE reads it on day 1 and day 3.

**2. Facebook avatar video.**
CADENCE writes -> PLUMB checks facts -> CIPHER writes the prompt -> GATEKEEPER stamps it -> CONDUCTOR makes the takes -> MIRROR checks the body and face -> RESONANCE checks every spoken word -> RAZOR edits -> GAVEL passes -> Marketing team books it.

**3. A show that gets views but no follows.**
MICROSCOPE finds where people leave -> EARSHOT brings the viewers' words -> MARQUEE repairs the endings and plans six episodes -> BEAKER sets the test and its date -> TRAILHEAD decides keep or stop.

**4. Visits but no sales.**
RECEIPTS follows the path from post to page -> KEEPSAKE finds the weakest step -> SIGNET checks look and wording -> NIGHTINGALE and PLAINLABEL check claims and labels -> CORNERSTONE files the page change with the Decision Desk.

**5. Something broke overnight.**
RECEIPTS says what is really live -> SWITCHYARD finds the clash or BOILERROOM the failed run -> WRENCH fixes repository scripts -> the project that owns the task fixes the rest -> KEYSTONE writes the one line that stops it happening again.

**6. Studio review of taste and design decisions (every Sunday evening).**
Every task's list goes in -> LOGBOOK or MICROSCOPE brings the best viral videos and our own numbers -> three judges vote alone (video analyst, hook writer, BEAKER; MIRROR for faces, hands and colors) -> the owner of each video gets exact changes -> rulings go into STUDIO_REVIEW.md. Read its rulings before making a video.

## How to call an agent
In a Claude Code session with this repository on branch `media`: ask for it by file name, for example
"Use ca-short-cut on v/<file>.mp4". In a scheduled task, name the file to read:
".claude/agents/ca-proof.md". An agent file starts nothing by itself.
