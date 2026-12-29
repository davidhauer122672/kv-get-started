#!/usr/bin/env python3
"""Growth Room KPI calculator. Real numbers only: a value that cannot be read is written as unknown, never 0.
Usage: kpi.py --ig IG.json --fb FB.json [--visits N --checkouts N --sales N] [--write]
IG.json: Windsor instagram last_14dT (account_name,timestamp,media_type,media_caption,media_views,media_reel_skip_rate,media_saved,media_shares)
FB.json: Windsor facebook_organic last_14dT (account_name,date,reels_description,fb_reels_total_plays,post_video_followers)
Follower totals come from system/metrics/followers.csv (written by the Brain's evening review)."""
import argparse, csv, json, os, re, statistics as st
from datetime import datetime, timedelta, timezone
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
SWAP = re.compile(r'team 1|1 or 2|instead of|left or right|swapp|over (salty|greasy|ice)|duel|\bvs\b', re.I)
def rows(p):
    d = json.load(open(p)); return d['data'] if isinstance(d, dict) else d
def med(v): return round(st.median(v), 2) if v else 'unknown'
def followers(today):
    last, base, cut = {}, {}, (today - timedelta(days=7)).strftime('%Y-%m-%d')
    for r in csv.reader(open(os.path.join(ROOT, 'system/metrics/followers.csv'))):
        if len(r) < 4 or not re.match(r'\d{4}-', r[0]) or r[1] == 'NT' or not r[3].strip().isdigit(): continue
        k = (r[1], r[2]); v = int(r[3])
        if v == 0 and last.get(k, 0) > 0: continue            # data gap, not a loss
        last[k] = v
        if r[0] <= cut: base[k] = v
    # a channel first counted inside the 7 days has no start value: leave it out of the change (still in the total)
    return sum(last.values()), sum(last[k] - base[k] for k in base) if base else 'unknown', last
def main():
    a = argparse.ArgumentParser(); a.add_argument('--ig'); a.add_argument('--fb')
    for x in ('visits', 'checkouts', 'sales'): a.add_argument('--' + x, default='unknown')
    a.add_argument('--write', action='store_true'); a = a.parse_args()
    now = datetime.now(timezone.utc); out = {'date': (now - timedelta(hours=5)).strftime('%Y-%m-%d')}
    tot, net, by = followers(now); out['followers_total'] = tot; out['net_followers_7d'] = net
    if a.ig:
        R = []
        for x in rows(a.ig):
            if not x.get('timestamp') or x.get('media_views') is None or x['account_name'] not in ('mindandsleep.lab', 'glowandbrowlab'): continue
            age = (now - datetime.strptime(x['timestamp'][:19], '%Y-%m-%dT%H:%M:%S').replace(tzinfo=timezone.utc)).total_seconds() / 3600
            if age <= 168: R.append((x, age, x['media_type'] == 'REELS' and bool(SWAP.search(x.get('media_caption') or ''))))
        v = sum(x['media_views'] for x, _, _ in R); out['ig_posts_7d'] = len(R); out['ig_views_7d'] = int(v)
        out['ig_saves_shares_per_1k'] = round(1000 * sum((x['media_saved'] or 0) + (x['media_shares'] or 0) for x, _, _ in R) / v, 2) if v else 'unknown'
        reels = [(x, g, s) for x, g, s in R if x['media_type'] == 'REELS' and (g >= 24 or x['media_views'] >= 1000)]
        out['ig_hits_1000_7d'] = sum(x['media_views'] >= 1000 for x, _, _ in reels); out['ig_reels_judged_7d'] = len(reels)
        out['ig_swap_median_views'] = med([x['media_views'] for x, _, s in reels if s]); out['ig_other_median_views'] = med([x['media_views'] for x, _, s in reels if not s])
        out['ig_median_skip_pct'] = med([100 * x['media_reel_skip_rate'] for x, _, _ in reels if x.get('media_reel_skip_rate')])
    if a.fb:
        cut = (now - timedelta(days=7)).strftime('%Y-%m-%d')
        F = [x for x in rows(a.fb) if x.get('reels_description') and x.get('fb_reels_total_plays') is not None and x['date'] >= cut and x['account_name'] in ('Mindandsleeplab', 'Glow & Brow Lab')]
        p = sum(x['fb_reels_total_plays'] for x in F); fo = sum(x.get('post_video_followers') or 0 for x in F)
        out['fb_plays_7d'] = int(p); out['fb_follows_per_1k'] = round(1000 * fo / p, 2) if p else 'unknown'
    out.update(sales_page_visits_7d=a.visits, checkouts_7d=a.checkouts, sales_7d=a.sales)
    out['msl_fb_to_stars_500'] = 500 - by.get(('MSL', 'facebook'), 0)
    w = max(map(len, out)); [print(k.ljust(w), v) for k, v in out.items()]
    if a.write:
        f = os.path.join(H, 'kpi.csv'); old = list(csv.DictReader(open(f))) if os.path.exists(f) else []
        old = [r for r in old if r['date'] != out['date']] + [out]
        with open(f, 'w', newline='') as h:
            c = csv.DictWriter(h, fieldnames=list(out), extrasaction='ignore', restval='unknown'); c.writeheader(); c.writerows(old)
main()
