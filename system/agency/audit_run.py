#!/usr/bin/env python3
"""audit_run.py - the checks behind the audit team and the lesson list (D-131).
  python3 system/agency/audit_run.py             tonight's list, open faults, lessons that are due; exit 1 if a file is broken
  python3 system/agency/audit_run.py --write     also save the weekly page system/agency/audits/<date>.md
  python3 system/agency/audit_run.py --date YYYY-MM-DD   act as if it were that day
It proves that records are complete. It does not judge work; the auditors do that. Public repo: no personal or sales data."""
import datetime as dt, glob, json, os, re, sys
from zoneinfo import ZoneInfo
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..')); sys.path.insert(0, H)
from audit_team import A, COVER
import staffing as ST
ALL_COVER = COVER
A, COVER = ST.auditors(A), ST.cover(COVER)
arg = sys.argv[1:]
today = dt.date.fromisoformat(arg[arg.index('--date') + 1]) if '--date' in arg else dt.datetime.now(ZoneInfo('America/New_York')).date()
AUD = {a['id']: a for a in A}; KNOWN = set(COVER) | set(AUD)
VERDICTS = ('PASS', 'FAIL', 'NOT DUE', 'NOT CHECKED')
KEYS = ('id', 'date', 'state', 'rule', 'scope', 'owner', 'uses', 'check', 'auditor', 'evidence', 'strength', 'recheck', 'source')
read = lambda *p: open(os.path.join(ROOT, *p), encoding='utf-8').read()
def day(s):
    try: return dt.date.fromisoformat(s)
    except (TypeError, ValueError): return None

def lessons():
    bad, due, L = [], [], ST.lessons(json.loads(read('system', 'agency', 'lessons.json'))['lessons'])
    if len({l.get('id') for l in L}) != len(L): bad.append('lessons: the same id is used twice')
    for l in L:
        n = l.get('id', '?'); gone = [k for k in KEYS if not l.get(k) and k != 'uses']
        if gone: bad.append(f'{n}: missing {", ".join(gone)}'); continue
        if l['state'] not in ('idea', 'testing', 'rule', 'dropped'): bad.append(f'{n}: unknown state {l["state"]}')
        if l['state'] == 'testing' and not l.get('pass_mark'): bad.append(f'{n}: a test needs its pass mark written first')
        if l['state'] == 'dropped' and not l.get('dropped_why'): bad.append(f'{n}: say why it was dropped')
        lost = [a for a in [l['owner'], *l.get('uses', [])] if a not in COVER]
        if lost: bad.append(f'{n}: unknown agent {lost}')
        if l['auditor'] not in AUD: bad.append(f'{n}: unknown auditor {l["auditor"]}')
        s, r = day(l['date']), day(l['recheck'])
        if not s or not r: bad.append(f'{n}: bad date'); continue
        if l['state'] in ('rule', 'testing'):
            longest = 14 if l['strength'] in ('NONE', 'JUDGEMENT', 'TREND') else 30
            if (r - max(s, day(l.get('last_judged')) or s)).days > longest: bad.append(f'{n}: must be judged again within {longest} days')
            if r <= today: due.append(f'{n} is due to be judged again ({l["recheck"]}): {l["rule"]}')
    # the studio review keeps its own table: every ruling there needs a lesson here, and the other way round
    t = read('system', 'agency', 'STUDIO_REVIEW.md'); body = t.split('## Rulings in force')[1].split('\n## ')[0]
    rows = [r.split('|')[2].strip() for r in body.splitlines() if re.match(r'\| [A-Z][a-z]{2} \d', r)]
    drift = [f'studio ruling with no lesson: {r[:90]}' for r in rows if not any(l.get('match') and l['match'] in r for l in L)]
    drift += [f'{l["id"]}: its ruling is no longer in STUDIO_REVIEW.md' for l in L if l.get('match') and l['state'] in ('rule', 'testing') and not any(l['match'] in r for r in rows)]
    # proven lines the Brain wrote that never became a lesson: from Dec 26 on every new one needs an entry
    k, when = read('system', 'brain', 'knowledge.md'), None; proven = False
    for line in k.splitlines():
        m = re.match(r'## Evening review (\d{4}-\d\d-\d\d)', line)
        if m: when = m.group(1)
        if re.match(r'[A-Z]{4,}', line): proven = line.startswith('PROVEN')
        if proven and when and when >= '2026-12-26' and re.match(r'- 20', line):
            if (today - day(when)).days > 2 and not any(f'PROVEN {when}' in l['source'] for l in L): drift.append(f'PROVEN on {when} but not in the lesson list: {line[2:92]}')
    return L, bad, due, drift

def audits():
    bad, log = [], ST.log(json.loads(read('system', 'agency', 'audits', 'log.json'))['lines'], ALL_COVER)
    for i, x in enumerate(log, 1):
        n = f'audit line {i} ({x.get("agent")})'
        if x.get('agent') not in KNOWN: bad.append(f'{n}: unknown agent'); continue
        want = COVER[x['agent']][0] if x['agent'] in COVER else ('au-gate' if x['agent'] == 'au-lead' else 'au-lead')
        if x.get('auditor') not in (want, 'au-lead'): bad.append(f'{n}: should be checked by {want}')
        if x.get('auditor') == x['agent']: bad.append(f'{n}: nobody checks themselves')
        if x.get('verdict') not in VERDICTS: bad.append(f'{n}: verdict must be one of {VERDICTS}')
        if not day(x.get('date')) or not x.get('item') or not x.get('evidence'): bad.append(f'{n}: needs a date, an item and evidence')
        if x.get('verdict') == 'FAIL' and not (x.get('fix') and x.get('owner') and day(x.get('due')) and x.get('level') in ('minor', 'serious')): bad.append(f'{n}: a FAIL needs level, fix, owner and due date')
        if x.get('agent') == 'dh-ceo' and x.get('closed') and x.get('closed_by') != 'au-lead': bad.append(f'{n}: only au-lead closes a fault of the CEO (closed_by)')
    return log, bad

GOALS = ('Monetization', 'Viewer awareness', 'Brand recognition', 'Advertising and marketing goals', 'Value to the Studio')
def goals():
    G = json.loads(read('system', 'agency', 'audits', 'goals.json'))['goals']; bad = []
    if [g.get('goal') for g in G] != list(GOALS): bad.append(f'goals.json: needs exactly these goals in this order: {", ".join(GOALS)}')
    for g in G:
        if g.get('direction') not in ('up', 'flat', 'down', 'unknown'): bad.append(f'goal {g.get("goal")}: direction must be up, flat, down or unknown')
        if not day(g.get('read')) or not all(g.get(k) for k in ('measure', 'why', 'change')): bad.append(f'goal {g.get("goal")}: needs measure, read (date), why and change')
    return G, bad

def log_date(aid, one=False):
    if ST.ON and len(ST.SEATS.get(aid, {}).get('merged', [])) and not one: return max(filter(None, (log_date(m, True) for m in [aid, *ST.SEATS[aid]['merged']])), default=None)
    d = {'ca': 'agency', 'cg': 'growth', 'ck': 'brain'}.get(aid[:2])
    f = os.path.join(ROOT, 'system', d or '', 'learning', aid + '.md')
    if not d or not os.path.exists(f): return None
    ds = re.findall(r'^-?\s*[(*]*(20\d\d-\d\d-\d\d)', open(f, encoding='utf-8').read(), re.M); return max(ds) if ds else None

def main():
    L, bad, due, drift = lessons(); (log, b2), (G, b3) = audits(), goals(); bad += b2 + b3
    missing = [a for a in KNOWN if not os.path.exists(os.path.join(ROOT, '.claude', 'agents', a + '.md'))]
    bad += [f'no agent file: {a}' for a in missing]
    if bad: print('BROKEN RECORDS:\n- ' + '\n- '.join(bad)); sys.exit(1)
    last = {}
    week = (today - dt.timedelta(days=7)).isoformat(); rank = {'FAIL': 3, 'PASS': 2, 'NOT CHECKED': 1, 'NOT DUE': 0}
    for x in log:
        if x.get('agent') not in KNOWN or not day(x.get('date')): continue
        old = last.get(x['agent'], {'date': '', 'verdict': 'NOT DUE'})
        # a seat has several duties: within the week its worst real verdict counts, so an idle duty never hides a fault
        if ST.ON and x['date'] > week and old['date'] > week: new = rank.get(x['verdict'], 0) >= rank.get(old['verdict'], 0)
        else: new = x['date'] >= old['date']
        if new: last[x['agent']] = x
    openf = [x for x in log if x.get('verdict') == 'FAIL' and not x.get('closed')]
    late = [x for x in openf if x['due'] < today.isoformat()]
    tonight = [a for a in A if a['night'] == today.weekday()]
    unseen = [a for a in COVER if last.get(a, {'date': ''})['date'] <= week]
    quiet = [a for a in COVER if (log_date(a) or '') <= week]
    seen = [last[a]['verdict'] for a in COVER if a not in unseen]; n = {v: seen.count(v) for v in VERDICTS}
    keel = any(a['id'] == 'au-lead' for a in tonight) or any(x['agent'] == 'dh-ceo' and x['due'] <= today.isoformat() for x in openf)
    line = lambda x: f"- {'**LATE** ' if x in late else ''}`{x['agent']}` {x['item']}: {x['fix']} Owner {x['owner']}, due {x['due']} ({x['level']})."
    O = [f'# Studio audit, {today}', '', f"Tonight: {', '.join(a['name'] + ' (' + a['id'] + ')' for a in tonight)}.", '',
         f'- Agents judged in the last 7 days: {n["PASS"] + n["FAIL"]} of {len(COVER)} (PASS {n["PASS"]}, FAIL {n["FAIL"]})',
         f'- Not judged: NOT DUE {n["NOT DUE"]}, NOT CHECKED {n["NOT CHECKED"]}, no line yet {len(unseen)}. Only a PASS or FAIL gets a Monday grade', f'- Open faults: {len(openf)}, late: {len(late)}',
         f"- Lessons: {sum(l['state'] == 'rule' for l in L)} rules, {sum(l['state'] == 'testing' for l in L)} in test, {len(due)} due to be judged again",
         f'- Agents with no dated entry in their own learning log for 7 days: {len(quiet)} (a sign to look, not a fault)', '']
    O += ['## The goals David set', '| goal | what we measure | direction | why | change the CEO made | read |', '|---|---|---|---|---|---|',
          *[f"| {g['goal']} | {g['measure']} | {g['direction'] if g['read'] > week else 'NOT READ THIS WEEK'} | {g['why']} | {g['change']} | {g['read']} |" for g in G], '']
    if openf: O += ['## Open faults', *[line(x) for x in sorted(openf, key=lambda x: (x['level'] != 'serious', x['due']))], '']
    if due or drift: O += ['## Lessons that need attention', *[f'- {x}' for x in due + drift], '']
    O += ['## Verdicts of the last 7 days', '| agent | verdict | date | auditor | item | evidence |', '|---|---|---|---|---|---|',
          *[f"| `{a}` | {x['verdict']}{' (closed)' if x.get('closed') else ''} | {x['date']} | {x['auditor']} | {x['item']} | {x['evidence']} |" for a, x in sorted(last.items()) if x['date'] > week], '']
    if unseen: O += ['## No audit line in the last 7 days', ', '.join(f'`{a}`' for a in unseen), '']
    O += ['## Nothing in their learning log for 7 days', ', '.join(f'`{a}`' for a in quiet) or 'none', '']
    out = '\n'.join(O)
    if '--write' in arg: open(os.path.join(H, 'audits', f'{today}.md'), 'w', encoding='utf-8').write(out)
    if keel: print('FIRST: KEEL (au-lead) checks dh-ceo as a separate, fresh agent, before the Desk decides anything. See DECISION_DESK.md.\n')
    print(out)
    print('Audit list for tonight:\n' + '\n'.join(f"- {a['id']}: " + ', '.join(k for k, v in COVER.items() if v[0] == a['id']) for a in tonight))
if __name__ == '__main__': main()
