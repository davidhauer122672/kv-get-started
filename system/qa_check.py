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
FDA_LINE = re.compile(r'This product is not intended to diagnose, treat, cure,? or prevent any disease\.?', re.I)  # required supplement disclaimer (Compendium caption rules, D-050) - not a claim
PRICE = re.compile(r'[$€£]\s?\d')
KEYWORDS_LIVE = {'BROWS', 'ENERGY', 'WINDDOWN', 'UNWIND', 'RADIANT', 'HAIRLINE', 'NAILPEN', 'STRONG'}  # system/checklists/README.md DM automation status (WINDDOWN EverSell IG, UNWIND Meta FB: LIVE Dec 7); SLEEP and CALM-for-CEC not live; RADIANT (GBL NAD+ GLOW angle) LIVE Dec 8; HAIRLINE + NAILPEN (GBL) LIVE Dec 14 after DM test; GLOW itself is never offered

D078 = '2026-12-15'  # D-078: single channel (MSL Instagram), Joan only, NAD+ and creatine only
D080 = '2026-12-15'  # D-080: 6 posts a day on MSL Instagram, 3 creatine + 3 NAD+ (David, Dec 14 2:24 PM)
D082 = '2026-12-15'  # D-082: two channels: MSL Instagram = NAD+ (Joan, 3/day); SA50 Instagram (@strongerafter50.club, ex-GBL) = creatine (Linda, 3/day)

def check(it):
    E, W = [], []
    cap = it.get('caption', '') or ''
    txt = ' '.join(str(it.get(k) or '') for k in ('caption', 'caption_tiktok', 'first_comment', 'first_comment_fb'))
    page, cat = it.get('page'), it.get('category')
    for k in ('id', 'page', 'category', 'date', 'slot', 'caption', 'platforms'):
        if not it.get(k): E.append(f'missing {k}')
    if page not in ('MSL', 'GBL', 'CEC', 'SA50', 'sleep', 'glow'): E.append(f'unknown page {page}')
    if cat and page in ('MSL', 'CEC', 'SA50') and cat != 'health': E.append('MSL/CEC must be category health')
    if cat and page == 'GBL' and cat != 'beauty': E.append('GBL must be category beauty')
    if 'AI-generated' not in cap and 'AI-generated' not in cap.replace('AI-generated', 'AI-generated'): E.append('caption lacks "AI-generated" label')
    if not it.get('is_ai_generated', True): E.append('is_ai_generated must be true')
    if (it.get('date') or '') >= D078:  # D-078 single-channel playbook (David, Dec 14 2026)
        if channels(it) != ['instagram'] or page not in ('MSL', 'sleep', 'SA50'): E.append('D-082: only Mind & Sleep Lab (NAD+) and Stronger After 50 (creatine) Instagram posts are allowed')
        elif page == 'SA50':
            if (it.get('cast') or '') != 'Linda': E.append('D-082: Linda is the only host on Stronger After 50')
            if it.get('product', 'creatine') != 'creatine' or re.search(r'NAD\+', txt): E.append('D-082: Stronger After 50 sells creatine only')
            if it.get('keyword') and it.get('keyword') not in ('STRONG',): E.append('D-082: Stronger After 50 keyword is STRONG')
        else:
            if (it.get('cast') or 'Joan') != 'Joan': E.append('D-082: Joan is the only host on Mind & Sleep Lab')
            if it.get('product', 'nad') != 'nad' or re.search(r'creatine', txt, re.I): E.append('D-082: Mind & Sleep Lab sells NAD+ only')
            if it.get('keyword') and it.get('keyword') not in ('ENERGY', 'WINDDOWN'): E.append('D-082: Mind & Sleep Lab keyword is ENERGY or WINDDOWN')
        if re.search(r'magnesium|solae|brow stamp|hairline|nail pen|berberine|colon cleanse|shilajit', txt, re.I): E.append('D-078: only NAD+ and creatine may be sold')
        if it.get('keyword') and it.get('keyword') not in ('ENERGY', 'STRONG', 'WINDDOWN'): E.append('D-078: keyword must be ENERGY (NAD+), STRONG (creatine) or WINDDOWN (free checklist)')
    claim_txt = FDA_LINE.sub('', txt)
    if BANNED.search(claim_txt): E.append(f'banned claim word: {BANNED.search(claim_txt).group(0)}')
    if FIRST_PERSON.search(txt): E.append(f'AI character product-use claim: {FIRST_PERSON.search(txt).group(0)}')
    if PRICE.search(txt) and not (it.get('price_verified') == it.get('date') and not it.get('price_on_affiliate')):  # D-079: verified same-day comparison price only
        E.append('price in text (D-079: only a comparison-item price checked the same day, never the affiliate product)')
    if cat == 'health' and not cap.rstrip().endswith('General education, not medical advice.'): E.append('health caption must end "General education, not medical advice."')
    supp = re.search(r'NAD\+|magnesium|creatine', cap, re.I) and it.get('ad')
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
    if 'tiktok' in pl and not str(pl['tiktok']).startswith('skip'):  # D-077 TikTok follower program
        ttcap = it.get('caption_tiktok') or cap
        if re.search(r'instagram|\bIG\b|facebook|on our (ig|insta)', ttcap, re.I): E.append('D-077: TikTok caption sends viewers off TikTok')
        if not re.search(r'follow', ttcap, re.I): E.append('D-077: TikTok caption needs a follow line')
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
    E += channel_errors(it)
    return E, W

CHANNELS = {'SA50': ('instagram',), 'MSL': ('instagram', 'facebook', 'tiktok', 'youtube'), 'GBL': ('instagram', 'facebook', 'tiktok', 'youtube'),
            'CEC': ('facebook',)}
D017 = '2026-12-10'   # D-017 (David, Dec 8): 3 posts per day per channel, each post on ONE channel only (9 channels = 27/day)

def PAGE_CAP(p, d):
    """Before D-017: D-005/D-006/D-015 page caps. From D-017: 3 per channel per day (MSL 12, GBL 12, CEC 3)."""
    if d >= D082 and p in ('MSL', 'SA50'): return 3  # D-082: 3 a day on each channel
    if d >= D080 and p == 'MSL': return 6  # D-080: MSL Instagram 6 a day (3 creatine + 3 NAD+)
    if d >= D017: return 3 * len(CHANNELS.get(p, ()))
    early = d < '2026-12-28'
    return {'MSL': 11 if early else 10, 'GBL': 12 if early else 10, 'CEC': 1 if early else 4}.get(p, 3)

def channels(it):
    return [k for k in (it.get('platforms') or {}) if k != 'first_comment']

def channel_errors(it):
    """D-017: from 2026-12-10 every item names exactly one channel of its page; bottom/#ad items only on instagram/facebook."""
    E = []
    if (it.get('date') or '') < D017: return E
    ch = channels(it)
    if len(ch) != 1: E.append(f'D-017: item must target exactly one channel, has {ch}')
    elif ch[0] not in CHANNELS.get(it.get('page'), ()): E.append(f'D-017: {ch[0]} is not a channel of {it.get("page")}')
    elif (it.get('ad') or it.get('affiliate') or it.get('funnel') == 'bottom') and ch[0] in ('tiktok', 'youtube'):
        E.append('D-017: bottom/#ad items go on instagram or facebook only')
    return E

def daily_caps(items):
    E = []; cnt = {}; chc = {}
    for i in items:
        k = (i.get('page'), i.get('date')); cnt[k] = cnt.get(k, 0) + 1
        if (i.get('date') or '') >= D017:
            for c in channels(i): kk = (i.get('page'), c, i.get('date')); chc[kk] = chc.get(kk, 0) + 1
    for (p, d), n in cnt.items():
        cap = PAGE_CAP(p, d)
        if n > cap: E.append(f'{p} {d}: {n} items > cap {cap}')
    import difflib
    seen = sorted([i for i in items if i.get('caption')], key=lambda i: i.get('date', ''))
    for a_i, a in enumerate(seen):  # D-021 (David, Dec 8): no near-identical captions on one page within 7 days
        for b in seen[a_i + 1:]:
            if a.get('page') != b.get('page'): continue
            try: gap = (dt.date.fromisoformat(b['date']) - dt.date.fromisoformat(a['date'])).days
            except Exception: continue
            if gap > 7: continue
            if difflib.SequenceMatcher(None, a['caption'], b['caption']).ratio() >= 0.85:
                E.append(f"D-021 {a.get('id')} and {b.get('id')}: near-identical captions within 7 days")
    for (p, c, d), n in chc.items():
        lim = 3 if d >= D082 else (6 if (d >= D080 and p == 'MSL' and c == 'instagram') else 3)
        if n > lim: E.append(f'D-017/D-080 {p} {c} {d}: {n} items > {lim} per channel')
    prod = {}
    for i in items:
        d = i.get('date') or ''
        if d >= D080 and i.get('page') in ('MSL', 'sleep', 'SA50'):
            pr = i.get('product')
            if pr not in ('nad', 'creatine'): E.append(f"D-080 {i.get('id')}: product must be 'nad' or 'creatine'"); continue
            prod[(d, pr)] = prod.get((d, pr), 0) + 1
    for (d, pr), n in prod.items():
        if n > 3: E.append(f'D-080 {d}: {n} {pr} posts > 3 a day')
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
