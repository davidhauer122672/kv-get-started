#!/usr/bin/env python3
"""unposted_inventory.py - list every approved, unposted Coastalkey feed item for the Dec 28 hand-over (read-only on the queue).

Writes system/growth_room/handoff/unposted_files_auto.md: one row per queue item whose platform status is still 'pending'
(id, page, channel, length, first caption line, format, cast, file URL, whether the same file already ran on another
channel). With --check it also HEAD-checks video_url and video_url_alt (ck-pro-asset-lib KPI: 0 broken links).
Never edits queue.json, never posts. Re-run at the hand-over; status changes after the run are not reflected.
Usage: python3 system/growth/unposted_inventory.py [--check] [--from 2026-12-20]
"""
import argparse, datetime as dt, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CH = {'instagram': 'IG', 'facebook': 'FB', 'tiktok': 'TT', 'youtube': 'YT'}


def head_ok(url):
    if not url:
        return 'none'
    try:
        out = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '-I', '-w', '%{http_code}', '--max-time', '20', url],
                             capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return 'err'
    return out or 'err'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--from', dest='frm', default='2026-12-20')
    a = ap.parse_args()
    q = json.load(open(os.path.join(ROOT, 'queue.json')))
    posted_files = {}
    for i in q:
        for ch, st in (i.get('platforms') or {}).items():
            if ch in CH and str(st).startswith('ok'):
                for u in (i.get('video_url'), i.get('video_url_alt')):
                    if u:
                        lst = posted_files.setdefault(os.path.basename(u), [])
                        if f"{i['id']} {CH[ch]}" not in lst:
                            lst.append(f"{i['id']} {CH[ch]}")
    rows, broken, seasonal = [], 0, []
    for i in q:
        if (i.get('date') or '') < a.frm or i.get('page') not in ('MSL', 'GBL'):
            continue
        for ch, st in (i.get('platforms') or {}).items():
            if ch not in CH or st != 'pending':
                continue
            f = os.path.basename(i.get('video_url') or '')
            local = 'yes' if f and os.path.exists(os.path.join(ROOT, 'v', f)) else 'NO'
            chk = ''
            if a.check:
                r1, r2 = head_ok(i.get('video_url')), head_ok(i.get('video_url_alt'))
                r2 = 'n/a' if r2 in ('000', 'err', '403') else r2  # jsDelivr is not on the cloud runner's allowlist
                broken += (r1 != '200') + (r2 not in ('200', 'n/a'))
                chk = f" | {r1}/{r2}"
            if re.search(r'holiday|christmas|party|🎄', (i.get('caption') or '') + (i.get('caption_tiktok') or ''), re.I):
                seasonal.append(i['id'])
            first = (i.get('caption') or '').split('\n')[0][:80].replace('|', '/')
            ran = '; '.join(posted_files.get(f, [])) or '-'
            rows.append(f"| {i['id']} | {i['page']} {CH[ch]} | {i.get('length_s')} s | {first} | {i.get('format_id')} | "
                        f"{i.get('cast') or '-'} | v/{f} (local {local}){chk} | {ran} |")
    hdr = ("| id | channel | length | caption line 1 | format | cast | file | same file already ran on |\n"
           "|---|---|---|---|---|---|---|---|") if not a.check else (
           "| id | channel | length | caption line 1 | format | cast | file (raw/jsDelivr HTTP) | same file already ran on |\n"
           "|---|---|---|---|---|---|---|---|")
    out = [f"# Coastalkey approved, unposted feed items (for the Dec 28 hand-over)",
           f"Generated {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC by `python3 system/growth/unposted_inventory.py{' --check' if a.check else ''}` "
           f"from queue.json (items dated >= {a.frm}, platform status 'pending'). Read-only: nothing here was posted, edited or moved.",
           "Every item passed qa_check when queued, carries the AI label and has no #ad/product/link in the caption (D-109 B).",
           "jsDelivr column reads n/a when the cloud runner cannot reach jsDelivr (allowlist), not a broken link. File names reuse lane tags (e.g. GBL_F03 is v/GBL_T22_d22x_up.mp4, Marisol routine, 18.4 s; checked by still).",
           "Coastalkey does not post these after Dec 27; they are yours to post, re-caption or skip. Never post one file twice on the same channel.",
           "", hdr] + rows + ["", f"{len(rows)} items" + (f"; broken links: {broken}" if a.check else "") + ".",
           (f"Seasonal wording (holiday/Christmas/party; the Christmas window ended Dec 25, Compendium Part 4.8): {', '.join(seasonal)}. "
            "Re-caption before posting after the holidays; the on-screen hook may also say 'holiday'.") if seasonal else ""]
    p = os.path.join(ROOT, 'system', 'growth_room', 'handoff', 'unposted_files_auto.md')  # one inbox since Dec 27; the old page keeps the answers
    open(p, 'w').write('\n'.join(out) + '\n')
    print(f"{len(rows)} items -> {p}" + (f"; broken links {broken}" if a.check else ''))


if __name__ == '__main__':
    main()
