#!/usr/bin/env python3
"""formats_check.py - normalise and freshness-check system/formats_library.json (3x rule: <= 3 weeks old).
Usage: python3 system/formats_check.py [--date YYYY-MM-DD] [--write]
Every entry gets: id, category, page, format, recipe, est_posted (captured - age), expires (est_posted + 21 d),
status: fresh (>7 d left) | expiring (<=7 d left) | expired | unverified (age unknown) | reference (too old by design).
Prints a table and a per-section count of usable (fresh/expiring) entries; --write saves the computed fields back.
"""
import json, os, re, sys, datetime as dt
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'formats_library.json')
args = sys.argv[1:]
today = dt.date.fromisoformat(args[args.index('--date') + 1]) if '--date' in args else dt.date.today()
lib = json.load(open(P))
def days(age):
    m = re.match(r'(\d+)\s*(d|w|mo)', str(age or ''))
    if not m: return None
    n, u = int(m.group(1)), m.group(2)
    return n * {'d': 1, 'w': 7, 'mo': 30}[u]
usable = {}
for sec, items in lib['sections'].items():
    usable[sec] = 0
    for e in items:
        cap = dt.date.fromisoformat(e.get('captured', lib['captured']))
        d = days(e.get('age'))
        if e.get('status') == 'reference': pass
        elif d is None: e['status'] = 'unverified'; e.pop('est_posted', None); e.pop('expires', None)
        else:
            post = cap - dt.timedelta(days=d); exp = post + dt.timedelta(days=21)
            e['est_posted'], e['expires'] = post.isoformat(), exp.isoformat()
            left = (exp - today).days
            e['status'] = 'expired' if left < 0 else 'expiring' if left <= 7 else 'fresh'
        if e['status'] in ('fresh', 'expiring'): usable[sec] += 1
        print(f"{sec:22} {e['id']:8} {e['status']:10} {e.get('expires','-'):10} {e['account'][:24]:24} {e['format'][:40]}")
print('usable per section:', json.dumps(usable))
lib['checked'] = today.isoformat(); lib['usable_counts'] = usable
if '--write' in args: json.dump(lib, open(P, 'w'), indent=1, ensure_ascii=False); print('saved', P)
