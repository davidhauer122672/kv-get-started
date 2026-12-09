#!/usr/bin/env python3
"""qa_check.py - QA gate for queue items (BMP: nothing reaches the posting runs without passing).
Usage: python3 system/qa_check.py ITEM.json [...]      check item files (exit 1 on any ERROR)
       python3 system/qa_check.py --queue [--from DATE]  check queue.json items dated >= DATE (default today)
ERROR = blocks queueing (pipeline.py queue add runs this). WARN = report only.
Rules: system/README.md, guidelines, first_comment.md, format_recipes.md (TOP FORMATS ONLY), monetization_rulebook.md.
"""
import json, os, re, sys, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = json.load(open(os.path.join(ROOT, 'system', 'formats_library.json')))
USABLE = {e['id']: e for sec in LIB['sections'].values() for e in sec if e.get('usable')}
BANNED = re.compile(r'\b(cure[sd]?|curing|treat(s|ed|ing)?|reverse[sd]?|reversing|prevent(s|ed|ing)?|heal(s|ed)?|guarantee[sd]?)\b', re.I)
FIRST_PERSON = re.compile(r"\b(I use|I take|what we take|we use|my favorite)\b", re.I)
PRICE = re.compile(r'[$€£]\s?\d')
KEYWORDS_LIVE = {'BROWS', 'ENERGY', 'WINDDOWN', 'UNWIND', 'RADIANT'}  # system/checklists/README.md DM automation status (WINDDOWN EverSell IG, UNWIND Meta FB: LIVE Dec 7); SLEEP and CALM-for-CEC not live; RADIANT (GBL NAD+ GLOW angle) LIVE Dec 8; GLOW itself is never offered

def check(it):
    E, W = [], []
    cap = it.get('caption', '') or ''
    txt = ' '.join(str(it.get(k) or '') for k in ('caption', 'caption_tiktok', 'first_comment', 'first_comment_fb'))
    page, cat = it.get('page'), it.get('category')
    for k in ('id', 'page', 'category', 'date', 'slot', 'caption', 'platforms'):
        if not it.get(k): E.append(f'missing {k}')
    if page not in ('MSL', 'GBL', 'CEC', 'sleep', 'glow'): E.append(f'unknown page {page}')
    if cat and page in ('MSL', 'CEC') and cat != 'health': E.append('MSL/CEC must be category health')
    if cat and page == 'GBL' and cat != 'beauty': E.append('GBL must be category beauty')
    if 'AI-generated' not in cap and 'AI-generated' not in cap.replace('AI-generated', 'AI-generated'): E.append('caption lacks "AI-generated" label')
    if not it.get('is_ai_generated', True): E.append('is_ai_generated must be true')
    if BANNED.search(txt): E.append(f'banned claim word: {BANNED.search(txt).group(0)}')
    if FIRST_PERSON.search(txt): E.append(f'AI character product-use claim: {FIRST_PERSON.search(txt).group(0)}')
    if PRICE.search(txt): E.append('price in text')
    if cat == 'health' and not cap.rstrip().endswith('General education, not medical advice.'): E.append('health caption must end "General education, not medical advice."')
    supp = re.search(r'NAD\+|magnesium', cap, re.I) and it.get('ad')
    if supp and not cap.lstrip().startswith('#ad'): E.append('supplement ad caption must start with #ad')
    if supp and 'Talk to your doctor before starting a supplement' not in cap: E.append('supplement ad needs the doctor line')
    if it.get('ad') and '#ad' not in cap: E.append('ad item without #ad')
    pl = it.get('platforms', {})
    if (it.get('ad') or it.get('affiliate')) and any(p in pl and not str(pl[p]).startswith('skip') for p in ('tiktok', 'youtube')):
        E.append('ad/affiliate item routed to TikTok/YouTube')
    if page == 'CEC' and set(pl) - {'facebook', 'first_comment'}: E.append('CEC is Facebook only')
    if it.get('ai_host') and 'youtube' in pl and not str(pl['youtube']).startswith('skip'): E.append('ai_host item routed to YouTube')
    m = re.search(r'[Cc]omment ([A-Z]{3,})', cap)
    if m and m.group(1) not in KEYWORDS_LIVE: E.append(f'keyword {m.group(1)} offered but its DM automation is not live')
    if m and not it.get('affiliate') and 'tiktok' in pl and not it.get('caption_tiktok'): E.append('comment-keyword caption needs caption_tiktok')
    if not it.get('first_comment') and page != 'CEC': W.append('no first_comment (posting run will write one)')
    if not it.get('first_comment_fb'): W.append('no first_comment_fb')
    if it.get('format') != 'carousel' and not it.get('video_url'): E.append('missing video_url')
    if it.get('format') == 'carousel' and len(it.get('images') or []) != 5: E.append('carousel needs 5 images')
    if it.get('cover_offset_ms') is None and it.get('format') != 'carousel': W.append('no cover_offset_ms (J1)')
    if it.get('test_arm') not in ('copy', 'transplant'): W.append('test_arm missing')
    fun = it.get('funnel')  # Brain D-001/D-005: every item is tagged top / middle / bottom
    if fun not in ('top', 'middle', 'bottom'): W.append('funnel tag missing (top/middle/bottom, brain/BRAIN.md)')
    elif fun == 'top' and (it.get('ad') or it.get('affiliate')): E.append('top-funnel item carries a product/affiliate offer')
    elif fun == 'bottom' and not it.get('ad') and not it.get('affiliate'): W.append('bottom-funnel item has no offer (ad/affiliate)')
    fid = it.get('format_id')
    if fid is None: W.append('no format_id (TOP FORMATS ONLY: required for new items)')
    elif fid not in USABLE and not it.get('legacy_format'): E.append(f'format_id {fid} is not a usable top-tier format')
    elif it.get('legacy_format'): W.append(f'legacy format {fid} (queued before TOP FORMATS ONLY)')
    elif USABLE[fid].get('bottom_only') and it.get('funnel') != 'bottom': E.append(f'format_id {fid} is a comment-magnet format: bottom-funnel slots only (D-012)')
    if it.get('slot') and '15:00' <= it['slot'] < '18:00': E.append('slot in the 3-6 PM dead zone')
    return E, W

def PAGE_CAP(p, d):
    """D-005/D-006/D-015 (David, Dec 8): 24 posts/day = MSL 10, GBL 10, CEC 4; until 2026-12-28 CEC 1, MSL 11, GBL 12."""
    early = d < '2026-12-28'
    return {'MSL': 11 if early else 10, 'GBL': 12 if early else 10, 'CEC': 1 if early else 4}.get(p, 3)

def daily_caps(items):
    E = []; cnt = {}
    for i in items:
        k = (i.get('page'), i.get('date')); cnt[k] = cnt.get(k, 0) + 1
    for (p, d), n in cnt.items():
        cap = PAGE_CAP(p, d)
        if n > cap: E.append(f'{p} {d}: {n} items > cap {cap}')
    return E

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--queue' in args:
        frm = args[args.index('--from') + 1] if '--from' in args else dt.date.today().isoformat()
        q = json.load(open(os.path.join(ROOT, 'queue.json')))
        items = [i for i in q if i.get('date', '') >= frm]
    else:
        items = [json.load(open(a)) for a in args]
    bad = 0
    for it in items:
        E, W = check(it)
        print(f"{it.get('id')} {it.get('date')} {it.get('slot')}: {'PASS' if not E else 'BLOCK'}" + ''.join(f'\n  ERROR {e}' for e in E) + ''.join(f'\n  warn  {w}' for w in W))
        bad += bool(E)
    if '--queue' in args:
        for e in daily_caps(items): print('ERROR', e); bad += 1
    sys.exit(1 if bad else 0)
