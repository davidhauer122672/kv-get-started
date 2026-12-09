#!/usr/bin/env python3
"""formats_check.py - normalise and freshness-check system/formats_library.json (3x rule: <= 3 weeks old).
Usage: python3 system/formats_check.py [--date YYYY-MM-DD] [--write]
Every entry gets: id, category, page, format, recipe, est_posted (captured - age), expires (est_posted + 21 d),
tier: top (>= 50x, >= 1M views or own riser) | standard; only TOP is produced (format_recipes.md TOP FORMATS ONLY).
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
def num(v):
    m = re.search(r'([\d.]+)\s*([KM]?)', str(v or ''))
    if not m: return 0
    return float(m.group(1)) * {'': 1, 'K': 1e3, 'M': 1e6}[m.group(2)]
def tier(e):
    """TOP = >= 50x outlier, or >= 1M views, or our own RISING/WINNER (own_proof). Only TOP formats are produced."""
    if e.get('own_proof') or e.get('tier_override') == 'top': return 'top'
    x = num(str(e.get('outlier', '')).split('x')[0]) if 'x' in str(e.get('outlier', '')) else 0
    v = num(e.get('views'))
    if 'median' in str(e.get('views', '')) or 'median' in str(e.get('outlier', '')): v = max(v, num(str(e.get('views', '')).replace('median', '')))
    if x >= 50 or v >= 1e6: return 'top'
    # D-012 (David, Dec 8): comment magnet = >= 1,000 comments and comments >= 50% of likes -> TOP for BOTTOM-funnel slots only
    c, l = num(e.get('comments')), num(e.get('likes'))
    if c >= 1000 and (not l or c >= 0.5 * l): return 'top_bottom_only'
    return 'standard'
def window(e):
    """D-011 (David, Dec 8): formats with >= 1M views stay usable 60 days after posting; others 21 days (3x rule)."""
    return 60 if num(e.get('views')) >= 1e6 else 21
usable = {}
for sec, items in lib['sections'].items():
    usable[sec] = 0
    for e in items:
        cap = dt.date.fromisoformat(e.get('captured', lib['captured']))
        d = days(e.get('age'))
        if e.get('status') == 'reference': pass
        elif d is None: e['status'] = 'unverified'; e.pop('est_posted', None); e.pop('expires', None)
        else:
            post = cap - dt.timedelta(days=d); exp = post + dt.timedelta(days=window(e))
            e['est_posted'], e['expires'] = post.isoformat(), exp.isoformat()
            left = (exp - today).days
            e['status'] = 'expired' if left < 0 else 'expiring' if left <= 7 else 'fresh'
        e['tier'] = tier(e)
        approved = e.get('approved_until') and today.isoformat() <= e['approved_until']
        e['bottom_only'] = e['tier'] == 'top_bottom_only'
        e['usable'] = e['tier'] in ('top', 'top_bottom_only') and (e['status'] in ('fresh', 'expiring') or bool(e.get('own_proof')) or bool(approved))
        if 'cold' in str(e.get('vh_check', '')) and not e.get('own_proof'): e['usable'] = False  # D-026: ViralHunter shows the family cold
        if e['usable']: usable[sec] += 1
        print(f"{sec:22} {e['id']:8} {e['tier']:8} {e['status']:10} {'USE' if e['usable'] else '-':4} {e.get('expires','-'):10} {e['account'][:24]:24} {e['format'][:40]}")
print('usable TOP-tier formats per section:', json.dumps(usable))
lib['checked'] = today.isoformat(); lib['usable_counts'] = usable
if '--write' in args: json.dump(lib, open(P, 'w'), indent=1, ensure_ascii=False); print('saved', P)
