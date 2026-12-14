#!/usr/bin/env python3
"""tiktok_tracker.py - D-077 TikTok follower program: follows per 1,000 views.

Input: a JSON file holding Windsor tiktok_organic video rows (fields: username, video_id, date,
video_views_count, video_likes, video_comments, video_shares, video_new_followers,
video_full_watched_rate) plus optional account rows (username, total_followers_count).
Usage: python3 system/tiktok_tracker.py rows.json
Writes system/metrics/tiktok_follow_rate.csv (one line per account per run) and prints the
per-account summary and the 5 best videos by follows per 1k (ties broken by full-watch rate).
Goal: 1,000 followers per account (TikTok Shop affiliate and bio link threshold).
"""
import csv, json, os, sys, datetime as dt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'system', 'metrics', 'tiktok_follow_rate.csv')
GOAL = 1000


def main(path):
    data = json.load(open(path))
    rows = data.get('data', data) if isinstance(data, dict) else data
    vids = [r for r in rows if r.get('video_id')]
    totals = {r['username']: r.get('total_followers_count') for r in rows if r.get('total_followers_count') is not None}
    today = dt.date.today().isoformat()
    new = not os.path.exists(OUT)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'a', newline='') as f:
        w = csv.writer(f)
        if new:
            w.writerow(['date', 'account', 'videos', 'views', 'new_followers', 'follows_per_1k', 'comments_per_1k', 'total_followers', 'to_goal'])
        for acct in sorted({v['username'] for v in vids}):
            vs = [v for v in vids if v['username'] == acct]
            views = sum(v.get('video_views_count') or 0 for v in vs)
            fol = sum(v.get('video_new_followers') or 0 for v in vs)
            com = sum(v.get('video_comments') or 0 for v in vs)
            f1k = round(1000 * fol / views, 2) if views else 0
            c1k = round(1000 * com / views, 2) if views else 0
            tot = totals.get(acct)
            w.writerow([today, acct, len(vs), int(views), int(fol), f1k, c1k, tot, (GOAL - tot) if tot is not None else ''])
            print(f'{acct}: {len(vs)} videos, {int(views)} views, {int(fol)} new followers, {f1k} follows/1k, {c1k} comments/1k, total {tot}')
    best = sorted(vids, key=lambda v: ((v.get('video_new_followers') or 0) / max(v.get('video_views_count') or 1, 1), v.get('video_full_watched_rate') or 0), reverse=True)[:5]
    print('Top 5 by follows/1k then full-watch rate:')
    for v in best:
        print(f"  {v['username']} {v['video_id']} {v.get('date')} views {v.get('video_views_count')} follows {v.get('video_new_followers')} full-watch {v.get('video_full_watched_rate')}")


if __name__ == '__main__':
    main(sys.argv[1])
