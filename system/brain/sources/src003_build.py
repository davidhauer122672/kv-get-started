#!/usr/bin/env python3
"""SRC-003 build: Faceless AI Pages "Content Innovation" channel (13 posts, 24 linked docs; scraped Dec 8 2026).
Reads SRC-003.json (all 195 reference reels with decoded post dates, dedupe flags, tiers) and adds ONLY the new,
usable (TOP or comment-magnet, fresh) reels to formats_library.json. Duplicates of SRC-001/SRC-002 and stale reels
stay in SRC-003.json as reference only (never re-uploaded). Idempotent."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(H, '..', '..', 'formats_library.json')
SEC = {  # ig -> (section, page, recipe note)
 'DeXfCObS11-': ('health_msl', 'MSL', 'mobility routine, labelled moves, multi-clip'),
 'DgNlYHPIUna': ('health_msl', 'MSL', 'mobility, one shot, floor mat + counter'),
 'DezQMYCO9S5': ('health_msl', 'MSL', 'walk-then-add strength moves, labelled'),
 'Df2ych-zaXa': ('health_msl', 'MSL', 'one move, many muscles, muscle graphic'),
 'DfP0gH6SkEl': ('health_msl', 'MSL', '"7 habits I never stop" list, one shot'),
 'DfxEL_BRVq2': ('health_msl', 'MSL', '"act your age? nah" male energy (Ray)'),
 'Df_UxzvttyD': ('health_msl', 'MSL', 'walk every day + add this (161x outlier)'),
 'DgAnHG3gTkd': ('beauty', 'GBL', '"give me 30 days" skincare challenge, multi-clip'),
 'DgNzBwOsWbM': ('beauty', 'GBL', 'hands-only face massage, one shot'),
 'DfHl5mGNLER': ('beauty', 'GBL', 'skin then/now close-ups: NO product credit, demo label (comment magnet)'),
 'Df8Yo93zMQA': ('beauty', 'GBL', '"going to bed like this / waking like this" 2 clips (comment magnet)'),
 'DgGYaX3qHWP': ('beauty', 'GBL', 'small habits text list, one shot (comment magnet)'),
 'DgGAHOFRvGU': ('beauty', 'GBL', '"5 things to start now" car text block (comment magnet)'),
}
def fmt(n): return f"{n/1e6:.1f}M" if n >= 1e6 else (f"{n/1e3:.1f}K" if n >= 1e3 else str(int(n)))
def main():
    rows = json.load(open(os.path.join(H, 'SRC-003.json')))['reels']
    lib = json.load(open(LIB)); n = 0
    for r in rows:
        if r['ig'] not in SEC or r['known']: continue
        sec, page, note = SEC[r['ig']]; eid = 'S3-' + r['ig'][:6]
        lib['sections'][sec] = [e for e in lib['sections'][sec] if e['id'] != eid]
        lib['sections'][sec].append(dict(id=eid, account=r['acct'] or 'SRC-003', age=f"{r['age']}d", outlier=(f"{r['out']}x" if r['out'] else ''),
            views=fmt(r['views']) if r['views'] else ('' if r['likes'] < 1e5 else 'est>=1M (likes>=100K)'), likes=fmt(r['likes']), comments=fmt(r['com']),
            url=f"https://www.instagram.com/p/{r['ig']}/", hook='(structure only; see skill ck-health-shortform-formats)', cta='page keyword',
            category='health' if sec.startswith('health') else 'beauty', page=page, format=note, recipe='skill ck-health-shortform-formats',
            bucket='SRC-003', captured='2026-12-08', funnel_hint={'T':'top','M':'middle','B':'bottom'}.get(r['f'], ''),
            **({'tier_override': 'top'} if (r['likes'] >= 1e5 and not r['views']) else {})))
        n += 1
    json.dump(lib, open(LIB, 'w'), indent=1, ensure_ascii=False); print('added', n)
if __name__ == '__main__': main()
