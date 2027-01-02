#!/usr/bin/env python3
"""Read-only preflight of the posts already booked in Buffer (Quality Gate helper; changes nothing anywhere).

Usage: python3 system/ops/buffer_preflight.py PAGE1.json [PAGE2.json ...] [--from 2026-12-28T12:00]
Each file is a saved result of Buffer list_posts (dueAt window, first=100). Pages are merged by post id.
Prints one line per scheduled/draft post from --from on (default: now), with the faults found:
  AI label, banned word / price / spoken age (qa_check lists), Mind & Sleep / CEC closing line, TikTok follow line and
  no off-platform pointer (D-077), paid plan called free, link or #ad in a feed post (D-109 B), Glow & Brow TikTok
  7 to 8 s only (D-125.4), Facebook feed = video (D-125.3), feed posts only 6 PM to 6 AM ET (D-125.2), more scheduled feed
  posts on a channel in one ET night than the cap (1 to Dec 27 under D-117, then 3 under D-109 C/D), TikTok #ad / affiliate /
  comment-WORD offers (Part 6.4), any Buffer error on the post, and the same first line as a post sent on that channel in 7 days (D-021).
  A channel that is not one of our 9 is listed and not judged. Ends with the count per channel per ET night ("3+1d" = 3 scheduled, 1 draft).
A flag is a lead for a human or seat to read, not a verdict: e.g. "reverse" in a bank-refund line is not a health claim.
Marketing team posts are never edited, moved or deleted by Coastalkey (D-116 (2)); findings go to growth_room/handoff/.
"""
import json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import qa_check as q

CH = {'6b1718d05ead0a865d4b6234': ('CEC', 'FB'), '6b1718315ead0a865d4b5ba3': ('MSL', 'FB'), '6b1718315ead0a865d4b5ba1': ('GBL', 'FB'),
      '6b1718025ead0a865d4b59c4': ('MSL', 'IG'), '6b1717b15ead0a865d4b5662': ('GBL', 'IG'), '6b1713bb5ead0a865d4b22cd': ('MSL', 'YT'),
      '6b1712765ead0a865d4b0e11': ('NT', 'YT'), '6b16f7165ead0a865d48e80b': ('GBL', 'TT'), '6b16f51f5ead0a865d48bc96': ('MSL', 'TT')}
ET = timezone(timedelta(hours=-5))  # EST, valid Nov to early March
END_LINE = 'General education, not medical advice.'
D117_END = datetime(2026, 12, 27).date()

def ts(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))
def first(t): return re.sub(r'[^a-z0-9 ]', '', (t or '').strip().split('\n')[0].lower()).strip()
def night(d):  # the ET evening a 6 PM-6 AM post belongs to
    e = d.astimezone(ET); return (e - timedelta(hours=12)).date()

def faults(n, sent, booked):
    page, c = CH.get(n['channelId'], ('?', '?')); t = n.get('text') or ''; due = ts(n['dueAt']); out = []
    if 'AI-generated' not in t and 'AI character' not in t and 'AI avatar' not in t: out.append('no AI label')
    clean = q.FDA_LINE.sub('', t)
    # gel-nail sense of "cure" (the lamp sets the gel) is not a health claim: 3 false flags on the Dec 31 nail-pen posts
    clean = re.sub(r'\bcure[sd]?\b(?=[^.\n]{0,25}\b(light|lamp|gel)\b)', '', clean, flags=re.I)
    for name, rx in (('banned word', q.BANNED), ('price', q.PRICE), ('spoken age', q.SPOKEN_AGE)):
        m = rx.search(clean)
        if m: out.append(f'{name} "{m.group(0)}"')
    if page in ('MSL', 'CEC') and END_LINE not in t and 'not legal advice' not in t: out.append('no closing education line')
    if c == 'TT':
        if re.search(r'instagram|\bIG\b|facebook', t, re.I): out.append('TikTok points off TikTok (D-077)')
        if not re.search('follow', t, re.I): out.append('TikTok has no follow line (D-077)')
        hits = sorted({m.group(0) for m in re.finditer(r'#ad\b|affiliate|commission|link in bio|[Cc]omment\s+["\u201c]?[A-Z]{2,}\b', t)})
        if hits: out.append(f'TikTok {" / ".join(hits)} (Part 6.4: no #ad, affiliate, link in bio or comment-WORD offer)')
    if q.paid_plan_free(t): out.append('paid plan called free')
    # D-123: the Tyndale NLT credit line on the Psalm Shorts carries an amzn.to link and needs no #ad (that exact line only)
    feed = re.sub(r'To purchase an NLT Bible, please visit https://amzn\.to/\S+', '', t)
    if page in ('MSL', 'GBL') and re.search(r'#ad\b|affiliate|https?://|amzn\.', feed, re.I): out.append('link/#ad in feed (D-109 B)')
    if n.get('error'): out.append(f"Buffer error: {str(n['error'])[:120]}")  # GR10: the One Move posting-limit error was invisible to caption checks
    assets = n.get('assets') or []
    vids = [a for a in assets if a.get('type') == 'video']
    if page == 'GBL' and c == 'TT':
        if not vids: out.append('GBL TikTok is not a video (D-125.4: 7-8 s videos only)')
        for a in vids:
            s = (a.get('video') or {}).get('durationMs', 0) / 1000
            if not 7.0 <= s < 9.0: out.append(f'GBL TikTok {s:.1f} s (D-125.4: 7-8 s only)')
    if c == 'FB' and not vids: out.append('Facebook feed post is not a video (D-125.3)')
    h = due.astimezone(ET).hour
    if 6 <= h < 18: out.append(f'due {due.astimezone(ET):%H:%M} ET, outside 6 PM-6 AM (D-125.2)')
    cap = 1 if night(due) <= D117_END else 3  # D-117: 1 a night to Dec 27; then D-109 C/D: 3 a day per channel
    if n['status'] == 'scheduled' and booked.get((n['channelId'], night(due)), 0) > cap: out.append(f'{cap + 1}+ scheduled feed posts on this channel tonight')
    # D-021: one flag per post, newest match named (Jan 1 2027: 8 matches printed 8 near-identical flags per GBL FB post)
    same = sorted((s for s in sent if s['channelId'] == n['channelId'] and first(s.get('text')) == first(t)
                   and timedelta(0) < due - ts(s['dueAt']) <= timedelta(days=7)), key=lambda s: s['dueAt'])
    if same:
        more = f' (+{len(same) - 1} more)' if len(same) > 1 else ''
        out.append(f'same first line as sent {same[-1]["id"]}{more} within 7 days (D-021)')
    return page, c, out

def main(argv):
    frm = None
    if '--from' in argv:
        i = argv.index('--from'); frm = datetime.fromisoformat(argv[i + 1]).replace(tzinfo=timezone.utc); argv = argv[:i] + argv[i + 2:]
    frm = frm or datetime.now(timezone.utc)
    nodes = {}
    for f in argv:
        d = json.load(open(f))
        for blk in (d if isinstance(d, list) else [d]):
            for e in blk.get('edges', []): nodes[e['node']['id']] = e['node']
    sent = [n for n in nodes.values() if n['status'] == 'sent']
    booked = {}
    for n in nodes.values():
        if n['status'] == 'scheduled': k = (n['channelId'], night(ts(n['dueAt']))); booked[k] = booked.get(k, 0) + 1
    bad = 0
    for n in sorted(nodes.values(), key=lambda n: n['dueAt']):
        if n['status'] not in ('scheduled', 'draft') or ts(n['dueAt']) < frm: continue
        page, c, out = faults(n, sent, booked)
        if page == 'NT': continue  # D-122: stopped channel, nothing to check
        if page == '?':  # not one of our 9 channels: list it, judge nothing
            print(f"{n['status']:<9} {ts(n['dueAt']).astimezone(ET):%b %d %H:%M} ET channel {n['channelId']} ({n.get('channelService')}) not in CH: not checked"); continue
        bad += bool(out)
        print(f"{n['status']:<9} {ts(n['dueAt']).astimezone(ET):%b %d %H:%M} ET {page} {c} {n['id']} | {first(n.get('text'))[:50]} | {'; '.join(out) or 'ok'}")
    print(f'{bad} post(s) with a flag')
    # Jan 2 2027: every GR preflight note counted the night cap by hand; print it (scheduled + drafts per channel per ET night)
    tally = {}
    for n in nodes.values():
        if n['status'] not in ('scheduled', 'draft') or ts(n['dueAt']) < frm: continue
        page, c = CH.get(n['channelId'], ('?', '?'))
        if page in ('NT', '?'): continue
        k = (night(ts(n['dueAt'])), f'{page} {c}'); s, dr = tally.get(k, (0, 0))
        tally[k] = (s + (n['status'] == 'scheduled'), dr + (n['status'] == 'draft'))
    for nt in sorted({k[0] for k in tally}):
        print(f'night {nt:%b %d}: ' + ' · '.join(f'{ch} {s}+{dr}d' for (x, ch), (s, dr) in sorted(tally.items()) if x == nt))

if __name__ == '__main__':
    main(sys.argv[1:])
