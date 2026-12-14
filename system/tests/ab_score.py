#!/usr/bin/env python3
"""ab_score.py - JL1 Joan vs Linda host test (D-087). Pairs every queue item tagged ab_test=JL1 with its partner
(same ab_pair, other host), reads the latest metrics for each post from system/metrics/*.json, and scores both arms.
Usage: python3 system/tests/ab_score.py [--write]   (--write saves system/tests/JL1_results.csv and JL1_summary.json)

Metrics per post, all per 1,000 views (views = plays; Facebook = impressions):
  capture  = follows + profile-visit proxy (follows only where the platform reports them)
  engage   = (likes + comments + shares + saves)
  comments, shares, saves separately, keyword comments (kw_comments) and link clicks (clicks) where logged
  watch    = avg_watch_s / video length (watch share)
Decision rule (set before the test, Dec 14): a host wins a metric when it wins at least 9 of 14 pairs AND the mean
paired difference is above zero with a 90% bootstrap interval that excludes zero. Otherwise: no clear winner."""
import json, glob, os, sys, random, csv
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
q = json.load(open(os.path.join(ROOT, 'queue.json'))); q = q if isinstance(q, list) else q.get('items', [])
items = [i for i in q if i.get('ab_test') == 'JL1']
latest = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'system', 'metrics', '2026-*.json'))):
    try: rows = json.load(open(f))
    except Exception: continue
    for r in rows if isinstance(rows, list) else []:
        if r.get('code'): latest[(r['code'], r.get('platform'))] = r  # newest file wins
def rate(r, k):
    v = r.get('views') or 0
    x = r.get(k)
    return None if not v or x is None else 1000.0 * x / v
METRICS = ['capture', 'engage', 'comments', 'shares', 'saves', 'kw_comments', 'clicks', 'watch']
def score(it):
    ch = [k for k in it.get('platforms', {}) if k != 'first_comment'][0]
    r = latest.get((it['id'], ch), {})
    out = {'id': it['id'], 'host': it.get('ab_arm'), 'pair': it.get('ab_pair'), 'channel': ch, 'views': r.get('views') or 0}
    out['capture'] = rate(r, 'follows')
    v = r.get('views') or 0
    out['engage'] = None if not v else 1000.0 * sum((r.get(k) or 0) for k in ('likes', 'comments', 'shares', 'saves')) / v
    for k in ('comments', 'shares', 'saves', 'kw_comments', 'clicks'): out[k] = rate(r, k)
    L = it.get('length_s') or 0
    out['watch'] = (r.get('avg_watch_s') or 0) / L if L else None
    return out
scored = [score(i) for i in items]
pairs = {}
for s in scored: pairs.setdefault(s['pair'], {})[s['host']] = s
summary = {}
for m in METRICS:
    diffs = [p['Linda'][m] - p['Joan'][m] for p in pairs.values()
             if 'Linda' in p and 'Joan' in p and p['Linda'][m] is not None and p['Joan'][m] is not None
             and p['Linda']['views'] >= 100 and p['Joan']['views'] >= 100]
    if not diffs: summary[m] = {'pairs': 0}; continue
    wins_l = sum(d > 0 for d in diffs); wins_j = sum(d < 0 for d in diffs)
    random.seed(87); boots = sorted(sum(random.choice(diffs) for _ in diffs) / len(diffs) for _ in range(5000))
    lo, hi = boots[int(0.05 * 5000)], boots[int(0.95 * 5000)]
    mean = sum(diffs) / len(diffs)
    verdict = 'Linda' if wins_l >= 9 and lo > 0 else 'Joan' if wins_j >= 9 and hi < 0 else 'no clear winner'
    summary[m] = {'pairs': len(diffs), 'linda_wins': wins_l, 'joan_wins': wins_j, 'mean_diff_linda_minus_joan': round(mean, 3),
                  'ci90': [round(lo, 3), round(hi, 3)], 'verdict': verdict}
print(json.dumps(summary, indent=1))
if '--write' in sys.argv:
    with open(os.path.join(ROOT, 'system', 'tests', 'JL1_results.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['id', 'host', 'pair', 'channel', 'views'] + METRICS); w.writeheader(); w.writerows(scored)
    json.dump(summary, open(os.path.join(ROOT, 'system', 'tests', 'JL1_summary.json'), 'w'), indent=1)
