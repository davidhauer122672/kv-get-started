#!/usr/bin/env python3
"""viral_scoreboard.py - D-108 viral capture engine: which of OUR formats actually win, per page and platform.

Usage: python3 system/viral_scoreboard.py --ig IG.json [--fb FB.json] [--tt TT.json] [--days 14] [--write]
  IG.json = Windsor instagram get_data output (fields: account_name, media_caption, media_views, media_like_count,
            media_comments_count, media_shares, media_saved, media_reel_avg_watch_time, timestamp)
  FB.json = Windsor facebook_organic (account_name, post_message_oneline, post_created_time, post_impressions_unique,
            post_video_views, post_reactions_total, post_comments_total)
  TT.json = Windsor tiktok_organic (account_name, video_caption, video_create_datetime, video_views, video_likes,
            video_comments, video_full_watched_rate)
--write saves system/metrics/scoreboard.json + scoreboard.md and system/viral/own_risers.json (production reads both).

Each post is matched to its queue item by caption (first line) to get format_id; otherwise it is classed by caption.
Family = what the post IS (duel series, host talking, product, list...), because that is what the evidence decides.
A family is PROVEN on a page/platform when its median views >= the page/platform median and n >= 3.
An own RISER is any post >= 3x the page/platform median in the last 21 days (D-101 own-riser reference, D-106 double-down).
"""
import json, os, re, sys, statistics as st, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOSTS = ('Linda', 'Joan', 'Ray', 'Dee', 'Marisol', 'Kayla', 'Luna', 'Claire', 'Evie')

def first_line(s): return (s or '').strip().split('\n')[0][:60].lower()

def family(cap, fid):
    c = cap or ''
    if fid.startswith('NT'): return 'kids'
    if re.match(r'A0\d', fid): return 'duel_series'            # our A01 duel engine (D-092), incl. its 200K/38K winners
    if re.match(r'(SPY-|SRC0|M-VH|S3C?-|VH-)', fid): return 'd100_recreate'  # close copies of outside references (D-100)
    if re.search(r'Team 1 or Team 2|[Cc]omment 1 or 2|\bduel\b|Choices, part|\b1 = ', c): return 'duel_series'
    if '#ad' in c and any(h in c for h in HOSTS): return 'host_product'
    if '#ad' in c: return 'product'
    if any(h in c for h in HOSTS): return 'host_story'
    if re.search(r'[Ss]wipe|\b\d+ (foods|habits|swaps|things|moves)\b', c): return 'list'
    return 'other'

def load(path):
    if not path: return []
    d = json.load(open(path)); return d.get('data', d) if isinstance(d, dict) else d

def rows(args):
    q = json.load(open(os.path.join(ROOT, 'queue.json')))
    qmap = {}
    for i in q:
        for k in ('caption', 'caption_tiktok'):
            if i.get(k): qmap.setdefault(first_line(i[k]), i)
    out = []
    page = lambda n: 'GBL' if 'glow' in (n or '').lower() else 'MSL' if ('mind' in (n or '').lower() or 'sleep' in (n or '').lower()) else (n or '?')
    for r in load(args.get('--ig')):
        out.append(dict(platform='instagram', page=page(r.get('account_name')), ts=r.get('timestamp'), cap=r.get('media_caption'),
                        views=r.get('media_views') or 0, likes=r.get('media_like_count') or 0, comments=r.get('media_comments_count') or 0,
                        shares=r.get('media_shares') or 0, saves=r.get('media_saved') or 0, watch_s=(r.get('media_reel_avg_watch_time') or 0) / 1000))
    for r in load(args.get('--fb')):
        out.append(dict(platform='facebook', page=page(r.get('account_name')), ts=r.get('post_created_time'), cap=r.get('post_message_oneline'),
                        views=max(r.get('post_video_views') or 0, r.get('post_impressions_unique') or 0), likes=r.get('post_reactions_total') or 0,
                        comments=r.get('post_comments_total') or 0, shares=0, saves=0, watch_s=None, post_id=r.get('post_id')))
    for r in load(args.get('--tt')):
        if not r.get('video_create_datetime'): continue
        out.append(dict(platform='tiktok', page=page(r.get('account_name')), ts=r.get('video_create_datetime'), cap=r.get('video_caption'),
                        views=r.get('video_views') or 0, likes=r.get('video_likes') or 0, comments=r.get('video_comments') or 0,
                        shares=0, saves=0, watch_s=None, full_watch=r.get('video_full_watched_rate')))
    fbmap = {}  # G-20261221-MSL-FB-5: FB rows resolve by FB post id -> posts_log post_code (queue id) + format_id
    try:
        import csv
        for row in csv.DictReader(open(os.path.join(ROOT, 'posts_log.csv'))):
            for pid in re.findall(r'post (\d+_\d+)', row.get('notes') or ''):
                fbmap[pid] = row
    except Exception:
        pass
    qid = {i.get('id'): i for i in q}
    for r in out:
        it = qmap.get(first_line(r['cap']), {})
        r['queue_id'] = it.get('id'); r['format_id'] = it.get('format_id') or ''
        if r['platform'] == 'facebook' and r.get('post_id') in fbmap:
            row = fbmap[r['post_id']]; src = qid.get(row.get('post_code'), {})
            r['queue_id'] = row.get('post_code') or r['queue_id']
            r['format_id'] = row.get('format_id') or src.get('format_id') or qid.get(src.get('crosspost_of'), {}).get('format_id') or r['format_id']
        r['family'] = family(r['cap'], r['format_id'])
        r['hook'] = first_line(r['cap'])
    return out

def score(rs, days):
    cut = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
    rs = [r for r in rs if (r['ts'] or '') >= cut[:10]]
    board, risers = {}, []
    for key in sorted({(r['page'], r['platform']) for r in rs}):
        grp = [r for r in rs if (r['page'], r['platform']) == key]
        vals = [r['views'] for r in grp if r['views']]
        if not vals: continue
        med = st.median(vals)
        fams = {}
        for f in sorted({r['family'] for r in grp}):
            g = [r for r in grp if r['family'] == f]
            v = [r['views'] for r in g]
            w = [r['watch_s'] for r in g if r.get('watch_s')]
            fm = st.median(v) if v else 0
            fams[f] = dict(n=len(g), median_views=round(fm), best=max(v) if v else 0,
                           avg_watch_s=round(st.mean(w), 1) if w else None,
                           comments_per_1k=round(1000 * sum(r['comments'] for r in g) / max(1, sum(v)), 2),
                           verdict='PROVEN' if (len(g) >= 3 and fm >= med) else ('LOSING' if len(g) >= 3 and fm < med / 2 else 'TEST'))
        board[f'{key[0]} {key[1]}'] = dict(page_median=round(med), posts=len(grp), families=fams)
        r21 = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=21)).isoformat()[:10]
        for r in grp:
            if r['views'] >= 3 * med and r['views'] >= 1000 and (r['ts'] or '') >= r21:
                risers.append(dict(page=r['page'], platform=r['platform'], queue_id=r['queue_id'], format_id=r['format_id'],
                                   family=r['family'], hook=r['hook'], posted=r['ts'][:10], views=int(r['views']),
                                   x_median=round(r['views'] / med, 1), comments=int(r['comments']),
                                   double_down='one change only: outfit colour, background or pairing (D-106); keep motion, text and concept'))
    risers.sort(key=lambda x: -x['x_median'])
    return board, risers

def md(board, risers, days):
    L = [f'# Viral scoreboard (D-108), last {days} days, built {dt.date.today()}', '',
         'PROVEN = family median >= page median (n >= 3): fill slots from these first. LOSING = under half the page median: test lane only.', '']
    for k, b in board.items():
        L += [f'## {k}: page median {b["page_median"]} views, {b["posts"]} posts', '', '| family | n | median | best | avg watch s | comments/1k | verdict |', '|---|---|---|---|---|---|---|']
        for f, x in sorted(b['families'].items(), key=lambda kv: -kv[1]['median_views']):
            L.append(f'| {f} | {x["n"]} | {x["median_views"]} | {x["best"]} | {x["avg_watch_s"] or "-"} | {x["comments_per_1k"]} | {x["verdict"]} |')
        L.append('')
    L += ['## Own risers (>= 3x page median, last 21 days): each gets a one-change double down', '']
    for r in risers: L.append(f'- {r["page"]} {r["platform"]} {r["posted"]} {r["views"]} views ({r["x_median"]}x) [{r["family"]}] {r["queue_id"] or "-"} {r["format_id"]}: "{r["hook"]}"')
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    a = sys.argv[1:]; args = {k: a[i + 1] for i, k in enumerate(a) if k.startswith('--') and i + 1 < len(a) and not a[i + 1].startswith('--')}
    days = int(args.get('--days', 14))
    board, risers = score(rows(args), days)
    text = md(board, risers, days); print(text)
    if '--write' in a:
        json.dump(dict(built=str(dt.date.today()), days=days, board=board), open(os.path.join(ROOT, 'system/metrics/scoreboard.json'), 'w'), indent=1)
        open(os.path.join(ROOT, 'system/metrics/scoreboard.md'), 'w').write(text)
        try:  # keep approved manual entries (role 'G-...', e.g. G-20261221-GBL-TT-4) across rebuilds
            keep = [r for r in json.load(open(os.path.join(ROOT, 'system/viral/own_risers.json'))).get('risers', []) if str(r.get('role', '')).startswith('G-')]
        except Exception:
            keep = []
        json.dump(dict(built=str(dt.date.today()), risers=risers + keep), open(os.path.join(ROOT, 'system/viral/own_risers.json'), 'w'), indent=1)
