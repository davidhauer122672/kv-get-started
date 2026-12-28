#!/usr/bin/env python3
"""staffing.py - the 12-seat staffing design ("viral content", Dec 27, 2026; asked for by David, 3:20 PM ET) as one switch.
  python3 system/agency/staffing.py            say whether it is on, and check that every agent has exactly one place
  python3 system/agency/staffing.py on|off     switch, then rebuild every agent file. "off" brings the old staff back
On: a merged agent's full page moves from .claude/agents/ to system/agency/experts/ and its seat uses it from there.
Lessons and audit lines are read through the map below, so lessons.json and log.json keep their original names."""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); STATE = os.path.join(H, 'staffing.json')
ON = os.path.exists(STATE) and json.load(open(STATE))['on']
FEEDS = "On the shared feeds this step is the Marketing team's own run; you do it for the Studio's own work."
# seat: title, auditor, receives from, hands to, answers within, the one measure, agents merged into it
SEATS = {
 'dh-ceo': dict(title='Studio CEO', au='au-lead', gets='Results Analyst, Head of Audit', gives='orders, each to one named seat', due='the same night', measure='followers a week',
   merged=['ck-str-lead', 'ck-str-portfolio']),
 'ck-brain': dict(title='Operations and Traffic', au='au-number', gets='Quality Gate (fails), finished files, run logs', gives='Publisher, Showrunners, Studio CEO', due='fails 2 hours, files 24 hours', measure='slots filled for the next 48 hours: 100%',
   merged=['ck-ops-lead', 'ck-ops-sysadmin', 'ca-traffic', 'ca-treasurer', 'ck-str-calendar', 'ck-str-plan-mgr', 'ck-pro-asset-lib']),
 'ck-int-trend-scout': dict(title='Research Desk', au='au-number', gets='Results Analyst, Showrunners', gives='Showrunners: at most 3 references per brand, each with link, views and date', due='before the next go card', measure='references used within 7 days: 1 in 3',
   merged=['ck-int-lead', 'ck-int-src-mgr', 'ck-int-comp-mgr', 'ck-int-doc-analyst', 'ck-int-video-analyst', 'ca-listener']),
 'cg-gbl-ig': dict(title='Glow & Brow Showrunner', channels='Glow & Brow Lab on Instagram, Facebook and TikTok (YouTube is stopped)', au='au-gate', gets='Research Desk, Results Analyst, Community Manager', gives='Video Maker (go card), Operations and Traffic (slot)', due='card by 5 PM ET', measure='viewers gone in 3 seconds under 38%, and follows per 1,000 views',
   merged=['cg-gbl-fb', 'cg-gbl-tt', 'ck-cre-hook-writer', 'ck-cre-script-mgr', 'ck-cre-copy-mgr', 'ck-cre-scriptwriter', 'ck-cre-caption-writer', 'ca-search']),
 'cg-msl-ig': dict(title='Mind & Sleep Showrunner', channels='Mind & Sleep Lab on Instagram, Facebook, TikTok and YouTube (Psalms belong to their own project)', au='au-gate', gets='Research Desk, Results Analyst, Community Manager', gives='Video Maker (go card), Operations and Traffic (slot)', due='card by 5 PM ET', measure='viewers gone in 3 seconds under 38%, and follows per 1,000 views',
   merged=['cg-msl-fb', 'cg-msl-tt', 'cg-msl-yt', 'ca-showrunner', 'ck-cre-lead', 'ca-brand']),
 'cg-cec-fb': dict(title='The Catch Showrunner', channels='Calm Evening Club on Facebook (The Catch After 50)', au='au-gate', gets='Research Desk, Results Analyst, Community Manager', gives='Video Maker (go card), Operations and Traffic (slot)', due='card two days ahead', measure='shares per 1,000 views', merged=[]),
 'ck-pro-video-mgr': dict(title='Video Maker', au='au-gate', gets='go card from a Showrunner', gives='Quality Gate, Operations and Traffic', due='takes or returns the card at the start of the run', measure='passes the first time: 90%',
   merged=['ck-pro-lead', 'ck-pro-post-mgr', 'ck-pro-prompt-eng', 'ck-pro-motion', 'ck-pro-editor', 'ck-pro-graphics', 'ca-short-cut', 'ca-sound', 'ck-cre-cast-keeper']),
 'ck-qac-mgr': dict(title='Studio Quality Gate', au='au-gate', gets='Video Maker, Operations and Traffic (repairs)', gives='Publisher (pass), Operations and Traffic (fail, with the fix)', due='4:41 AM ET, repairs 6:08 PM ET. ' + FEEDS, measure='faults found after posting: 0',
   merged=['ck-qac-lead', 'ck-qac-health', 'ck-qac-disclosure', 'ck-qac-original', 'ck-qac-prompt-audit', 'ck-int-fact-checker', 'ca-true-look', 'ca-privacy']),
 'ck-dis-pub-mgr': dict(title='Publisher', au='au-gate', gets='Quality Gate, Operations and Traffic', gives='Results Analyst, Community Manager', due='the same evening. ' + FEEDS, measure='live link logged: 100%',
   merged=['ck-dis-lead', 'ck-dis-ig-fb', 'ck-dis-tt-yt']),
 'ck-dis-community-mgr': dict(title='Community Manager', au='au-gate', gets='Publisher', gives='Showrunners, Revenue Manager', due='the next run, messages 6 hours', measure='answered within 24 hours: 100%', merged=['ck-dis-replier', 'ck-dis-dm-ops']),
 'ck-ana-lead': dict(title='Results Analyst', au='au-number', gets='Publisher', gives='Showrunners, Studio CEO', due='4:30 PM ET', measure='tests closed on their date: 100%',
   merged=['ck-ana-mgr', 'ck-ana-analyst', 'ck-ana-experiments', 'ck-ana-remake', 'ca-proof']),
 'ck-rev-lead': dict(title='Revenue Manager', au='au-number', gets='Community Manager, Results Analyst', gives='Showrunners (offer)', due='2 days, a broken checkout the same day', measure='sales page visits per 1,000 views',
   merged=['ck-rev-affiliate-mgr', 'ck-rev-leadmagnet', 'ck-rev-partnerships', 'ca-offer', 'ck-str-funnel']),
}
STAY = {a: 'au-number' for a in ['cg-david-fb', 'cr-hunter', 'cr-intake', 'cr-router', 'cr-buyers', 'cr-admin', 'cr-analyst', 'cr-funnel', 'cr-compliance']}
OFF = {'cg-gbl-yt': 'Its channel is stopped (David, Dec 26, 2026). It proposes nothing.'}
SHOWRUNNERS = ['cg-gbl-ig', 'cg-msl-ig', 'cg-cec-fb']
# Writing craft is kept by one showrunner each, and used by all three: every brand needs hooks, scripts, captions and series.
CRAFT = ['ck-cre-hook-writer', 'ck-cre-script-mgr', 'ck-cre-copy-mgr', 'ck-cre-scriptwriter', 'ck-cre-caption-writer', 'ca-search', 'ca-showrunner', 'ck-cre-lead', 'ca-brand']
# The Growth Council task calls these by file name and its text cannot be changed from here, so a short note stays at the old place.
CALLED = ['cg-gbl-fb', 'cg-gbl-tt', 'cg-gbl-yt', 'cg-msl-fb', 'cg-msl-tt', 'cg-msl-yt']
# Lessons that decide the format per channel go to that brand's showrunner; one owner each, the other brand under "uses".
OWNER = {'L-019': 'cg-gbl-ig', 'L-020': 'cg-msl-ig', 'L-022': 'cg-msl-ig', 'L-030': 'cg-msl-ig', 'L-027': 'cg-msl-ig'}
ALSO = {'L-019': ['cg-msl-ig'], 'L-020': ['cg-gbl-ig'], 'L-022': ['cg-gbl-ig']}
AUDITORS = {'au-lead': (6, []), 'au-gate': (3, ['au-story', 'au-build', 'au-reach', 'au-growth']), 'au-number': (0, ['au-source', 'au-plan', 'au-money', 'au-system'])}
RULES7 = ['The showrunner owns a video until its result is read.',
 'No complete go card, no video: idea, frame one, first line, conflict, payoff, length, reference with views, one follow reason, one offer or none, sources, what is new.',
 'Every handoff has a named receiver and a deadline. The answer is TAKEN, RETURNED or NO, with the reason.',
 'A failed check is repaired or replaced the same morning, and whoever repaired it never passes it.',
 'Done means the live link is logged.', 'The next 48 hours are filled, plus 2 checked spares per brand.', 'One new thing per brand at a time.']
HOME = {m: s for s, v in SEATS.items() for m in v['merged']}; HOME_AU = {o: a for a, (n, old) in AUDITORS.items() for o in old}
MOVED = set(HOME) | set(OFF) | set(HOME_AU)

def seat(a): return HOME.get(a, HOME_AU.get(a, a)) if ON else a
def team(s): return [s] + SEATS[s]['merged'] + ([c for c in CRAFT if c not in SEATS[s]['merged']] if s in SHOWRUNNERS else []) if s in SEATS else [s]
def auditor_of(a):
    a = HOME.get(a, a); return SEATS[a]['au'] if a in SEATS else STAY.get(a, 'au-number')
def cover(C):
    """who checks whom: one row per seat (its own question), the merged agents' questions stay as duty questions"""
    return {a: (auditor_of(a), *C[a][1:]) for a in [*SEATS, *STAY]} if ON else C
def auditors(A):
    return [dict(a, night=AUDITORS[a['id']][0]) for a in A if a['id'] in AUDITORS] if ON else A
def lessons(L):
    if not ON: return L
    out = []
    for l in L:
        who = [l['owner'], *l['uses']]; own = OWNER.get(l['id'], seat(l['owner']))
        use = [seat(u) for u in who] + ALSO.get(l['id'], []) + (SHOWRUNNERS if set(who) & set(CRAFT) and l['id'] not in OWNER else [])
        out.append(dict(l, owner=own, auditor=auditor_of(own), uses=[u for u in dict.fromkeys(use) if u != own and u not in OFF]))
    return out
def log(lines, C):
    """read every audit line in the staffing now in force, whichever staffing it was written in; the file itself never changes"""
    if not ON:
        back = [dict(x, agent=x['duty'] if x.get('duty') in C else x.get('agent')) for x in lines]
        return [dict(x, auditor=C[x['agent']][0]) if x['agent'] in C and x.get('auditor') in ('au-gate', 'au-number') and x['auditor'] == auditor_of(x['agent']) else x for x in back]
    out = []
    for x in lines:
        x = dict(x); a = x.get('agent')
        if a in OFF: continue
        if a in HOME or a in HOME_AU: x.update(agent=seat(a), item=f"{x.get('item')} (duty: {a})", duty=a)
        if x.get('auditor') in HOME_AU or a in HOME: x['auditor'] = auditor_of(x['agent']) if x['agent'] in [*SEATS, *STAY] else 'au-lead'
        if x.get('owner') in HOME: x['owner'] = seat(x['owner'])
        out.append(x)
    return out

def problems(all_staff, all_auditors):
    placed = [*SEATS, *STAY, *OFF, *[m for v in SEATS.values() for m in v['merged']]]; bad = []
    if len(placed) != len(set(placed)): bad.append(f'staffing: placed twice: {sorted({p for p in placed if placed.count(p) > 1})}')
    if set(placed) != set(all_staff): bad.append(f'staffing: no place, or not an agent: {sorted(set(placed) ^ set(all_staff))}')
    if set(AUDITORS) | set(HOME_AU) != set(all_auditors): bad.append('staffing: auditor list differs')
    if SEATS['ck-ana-lead']['merged'].count('ca-proof') != 1: bad.append('staffing: the live-post check may not sit with the Publisher')
    return bad

if __name__ == '__main__':
    if sys.argv[1:] and sys.argv[1] in ('on', 'off'):
        json.dump({'on': sys.argv[1] == 'on', 'undo': 'python3 system/agency/staffing.py off'}, open(STATE, 'w')); open(STATE, 'a').write('\n')
        sys.exit(subprocess.run([sys.executable, os.path.join(H, 'build_agency.py')]).returncode)
    sys.path.insert(0, H); from audit_team import A, COVER
    bad = problems(COVER, [a['id'] for a in A]); print('\n'.join(bad) or f"staffing is {'ON' if ON else 'off'}: {len(SEATS)} seats, {len(HOME)} merged, {len(STAY)} unchanged, {len(OFF)} off, {len(AUDITORS)} auditors"); sys.exit(bool(bad))
