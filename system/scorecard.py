#!/usr/bin/env python3
"""scorecard.py - BMP: one structured metrics store + automatic page scoring (rulebook stages, J4 ramp, RISING).
Usage: python3 system/scorecard.py [--date YYYY-MM-DD] [--append]
Reads every system/metrics/*.json snapshot (list of rows: {page, platform, code, posted, views, likes, comments,
shares, saves, follows, avg_watch_s, duration_s, keyword_comments}) and keeps the LATEST snapshot per (code, platform).
Optional system/metrics/sales.json: {"GBL": {"week_start": "...", "sales": n, "commission_usd": x, "link_clicks": n, "email_signups": n}}.
Prints per page (last 7 days): views, engagement %, avg watch %, follows per 1k, keyword DM rate, RISING posts,
J4 (3/day allowed?), rulebook stage. --append writes one row per page to system/revenue_log.csv.
The nightly run writes a snapshot every day: system/metrics/<date>.json.
"""
import json, glob, os, sys, statistics, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
today = dt.date.fromisoformat(args[args.index('--date') + 1]) if '--date' in args else dt.date.today()
latest = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'system', 'metrics', '20*.json'))):
    for r in json.load(open(f)): latest[(r['code'], r['platform'])] = r
sales = {}
sp = os.path.join(ROOT, 'system', 'metrics', 'sales.json')
if os.path.exists(sp): sales = json.load(open(sp))
rows = [r for r in latest.values() if (today - dt.date.fromisoformat(r['posted'][:10])).days < 7]
out = []
for page in sorted({r['page'] for r in rows}):
    R = [r for r in rows if r['page'] == page]
    views = sum(r.get('views', 0) for r in R)
    eng = sum(r.get(k, 0) or 0 for r in R for k in ('likes', 'comments', 'shares', 'saves'))
    fol = sum(r.get('follows', 0) or 0 for r in R)
    kw = sum(r.get('keyword_comments', 0) or 0 for r in R)
    watch = [r['avg_watch_s'] / r['duration_s'] for r in R if r.get('avg_watch_s') and r.get('duration_s') and r.get('views', 0) >= 50]
    per_post = {}
    for r in R: per_post[r['code']] = per_post.get(r['code'], 0) + r.get('views', 0)
    med = statistics.median(per_post.values()) if per_post else 0
    likes = {c: sum(r.get('likes', 0) for r in R if r['code'] == c) for c in per_post}
    rising = [c for c, v in per_post.items() if (med and v >= 4 * med and v >= 1000) or (v >= 1000 and likes[c] / v >= 0.018)]
    avg_watch = statistics.mean(watch) if watch else 0
    s = sales.get(page, {})
    rpm = (s.get('commission_usd', 0) / views * 1000) if views and 'commission_usd' in s else None
    stage = 0
    if len(rising) >= 3 and avg_watch >= 0.5: stage = 1
    out.append(dict(page=page, views=views, eng_pct=round(100 * eng / views, 2) if views else 0, avg_watch_pct=round(100 * avg_watch),
                    follows_per_1k=round(1000 * fol / views, 1) if views else 0, dm_rate_pct=round(100 * kw / views, 3) if views else 0,
                    rising=rising, j4_three_per_day=bool(rising) and avg_watch >= 0.5, stage=stage, sales=s.get('sales'),
                    commission_usd=s.get('commission_usd'), rpm_usd=round(rpm, 2) if rpm is not None else None,
                    clicks=s.get('link_clicks'), signups=s.get('email_signups')))
for o in out: print(json.dumps(o))
if '--append' in args:
    p = os.path.join(ROOT, 'system', 'revenue_log.csv')
    with open(p, 'a') as f:
        for o in out:
            na = lambda v: 'n/a' if v is None else v
            f.write(f"{today},{o['page']},{o['stage']},{o['views']},{o['follows_per_1k']},{o['eng_pct']},{na(None)},{o['dm_rate_pct']},{na(o['clicks'])},n/a,{na(o['signups'])},{na(o['sales'])},{na(o['commission_usd'])},{na(o['rpm_usd'])},auto scorecard; rising={'|'.join(o['rising']) or 'none'}; avg_watch={o['avg_watch_pct']}%\n")
    print('appended', len(out), 'rows to', p)
