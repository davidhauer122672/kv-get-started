#!/usr/bin/env python3
"""bot_eval.py - drafts the weekly bot scorecard (BOT_FRAMEWORK.md section 3) from repo data.
Usage: python3 system/brain/bot_eval.py [--days 7] [--write]
Measures it can compute: publish success per channel (distribution bots), QA first-pass rate (creative/production/QA),
slots queued vs the 27/day grid (planning/production), metrics snapshots present (analytics), sync checks (ops),
learning-log activity (every bot). Everything else is marked 'Brain to grade'. --write saves bot_scorecard.md."""
import json, os, glob, subprocess, sys, datetime as dt
B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(B))
sys.path.insert(0, B); from sops import SOPS
args = sys.argv[1:]; days = int(args[args.index('--days') + 1]) if '--days' in args else 7
today = dt.date.today(); since = (today - dt.timedelta(days=days)).isoformat()
q = json.load(open(os.path.join(ROOT, 'queue.json')))
items = [i for i in q if i.get('date', '') >= since]
res = [str(v) for i in items for k, v in (i.get('platforms') or {}).items() if k != 'first_comment']
ok = sum(r.startswith('ok') for r in res); err = sum(r.startswith('err') for r in res)
pub = f"{ok}/{ok + err} published ok" if ok + err else 'no posts yet'
def run(cmd):
    try: return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
    except Exception as e: return None
qa = run(['python3', 'system/qa_check.py', '--queue', '--from', since]); blocks = qa.stdout.count('BLOCK') if qa else -1
passes = qa.stdout.count(': PASS') if qa else -1
dates = sorted({i.get('date') for i in items if i.get('date')})
per_day = {d: sum(1 for i in items if i.get('date') == d) for d in dates}
snaps = len([f for f in glob.glob(os.path.join(ROOT, 'system', 'metrics', '*.json')) if os.path.basename(f)[:10] >= since])
cc = run(['python3', 'system/brain/compendium_check.py']); sync = 'in sync' if cc and cc.returncode == 0 else 'OUT OF SYNC'
def logact(bid):
    f = os.path.join(B, 'learning', bid + '.md')
    if not os.path.exists(f): return 0
    return sum(1 for l in open(f) if l.startswith('- 20') and l[2:12] >= since)
div_signal = {'dis': f'publish {pub}', 'qac': f'QA {passes} pass / {blocks} block', 'cre': f'QA {passes} pass / {blocks} block',
              'pro': 'queued per day ' + (', '.join(f'{d[5:]}:{n}/27' for d, n in per_day.items()) or 'none'),
              'str': 'queued per day ' + (', '.join(f'{d[5:]}:{n}/27' for d, n in per_day.items()) or 'none'),
              'ana': f'{snaps} metrics snapshots in {days} d', 'ops': f'compendium {sync}', 'int': 'see sources/ and library counts',
              'rev': 'see revenue_log.csv', 'brain': f'compendium {sync}'}
L = [f'# Bot scorecard draft, week ending {today} (bot_eval.py; the Brain assigns grades A/B/C/F)', '',
     f'Window: {since} to {today}. Publish: {pub}. QA: {passes} pass, {blocks} block. Compendium: {sync}.', '',
     '| bot | data signal | learning entries | KPI (SOP) | grade |', '|---|---|---|---|---|']
sys.path.insert(0, os.path.join(ROOT, 'system', 'agency')); import staffing as ST
for bid, sop in SOPS.items():
    if ST.ON and bid not in ST.SEATS: continue  # merged into a seat: the seat is graded
    div = 'brain' if bid == 'ck-brain' else bid.split('-')[1]
    L.append(f"| `{bid}` | {div_signal.get(div, '-')} | {logact(bid)} | {', '.join(sop['checks'])} | {'Brain to grade' if logact(bid) else 'NOT CHECKED unless other evidence is named'} |")
out = '\n'.join(L) + '\n'; print(out[:1500])
if '--write' in args: open(os.path.join(B, 'bot_scorecard.md'), 'w').write(out); print('wrote bot_scorecard.md')
