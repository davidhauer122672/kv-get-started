#!/usr/bin/env python3
"""qa_check.py - QA gate for queue items (BMP: nothing reaches the posting runs without passing).
Usage: python3 system/qa_check.py ITEM.json [...]      check item files (exit 1 on any ERROR)
       python3 system/qa_check.py --queue [--from DATE]  check queue.json items dated >= DATE (default today)
ERROR = blocks queueing (pipeline.py queue add runs this). WARN = report only.
Rules: system/README.md, guidelines, first_comment.md, format_recipes.md (TOP FORMATS ONLY), monetization_rulebook.md.
"""
import json, os, re, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import no_cartoons
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = json.load(open(os.path.join(ROOT, 'system', 'formats_library.json')))
CARTOON = {e['id'] for sec in LIB['sections'].values() for e in sec if no_cartoons.is_cartoon_format(e)}  # D-134
USABLE = {e['id']: e for sec in LIB['sections'].values() for e in sec if e.get('usable')}
# D-101 (David Dec 18 5:31 AM approved): D-100 items may also recreate interaction-qualified standard-tier references that are fresh or expiring
USABLE_D100 = {e['id']: e for sec in LIB['sections'].values() for e in sec
               if e.get('interaction_check') == 'interaction qualified' and e.get('status') in ('fresh', 'expiring')}
BANNED = re.compile(r'\b(cure[sd]?|curing|treat(s|ed|ing)?|reverse[sd]?|reversing|prevent(s|ed|ing)?|heal(s|ed)?|guarantee[sd]?)\b', re.I)
FIRST_PERSON = re.compile(r"\b(I use|I take|what we take|we use|my favorite)\b", re.I)
FDA_LINE = re.compile(r'This product is not intended to diagnose, treat, cure,? or prevent any disease\.?', re.I)  # required supplement disclaimer (Compendium caption rules, D-050) - not a claim
PRICE = re.compile(r'[$€£]\s?\d')
# P-022 (APPROVED 2026-12-20, CEO, D-110 -> D-112): an AI character never states her/his own age in a spoken line or caption
# sentence (Part 5.2, Part 14 'invented personal ages'); ages stay on-screen labels only. Shared with prompt_audit.py.
SPOKEN_AGE = re.compile(r"\bI(?:'|\u2019| a)m\s+(?:\d{2}|(?:forty|fifty|sixty|seventy|eighty)(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?)\b(?!\s*(?:%|percent|minutes?|seconds?|days?|nights?))"
                        r"|\bI\s+(?:just\s+)?turned\s+(?:\d{2}|forty|fifty|sixty|seventy|eighty)\b", re.I)
D112 = '2026-12-21'  # Decision Desk Dec 20 (D-112): P-022 age gate, P-028 trial-reel exemption, P-030 same-file/Linda checks
D097 = '2026-12-16'  # D-097 (David Dec 16 7:24 AM): MSL/GBL Facebook captions carry a product link (system/fb_links.py)
D100 = '2026-12-18'  # D-100 (David Dec 17 1:31 AM): every MSL/GBL video is a close copy of one named viral reference
D109 = '2026-12-19'  # D-109 locked creation model (David Dec 18 8:24 PM): viral videos only, no product/#ad/affiliate in MSL/GBL feed posts; one video per page cross-posted to every channel
D086 = '2026-12-15'  # D-086 hook/emotion/interaction/perfection fields required on new items
EMOTIONS = {'curiosity', 'surprise', 'relief', 'humor', 'nostalgia', 'belonging', 'pride', 'hope', 'satisfaction'}  # positive pulls only; no fear-mongering or shame
KEYWORDS_LIVE = {'BROWS', 'ENERGY', 'RADIANT', 'STRONG', 'YOUTH'}  # UNWIND paused Dec 22 (D-116 (3), CEC = GTA page, dormant); WINDDOWN retired as a feed offer Dec 23 (D-119 (6));  # system/checklists/README.md DM automation status (WINDDOWN EverSell IG, UNWIND Meta FB: LIVE Dec 7); SLEEP and CALM-for-CEC not live; RADIANT (GBL NAD+ GLOW angle) LIVE Dec 8; GLOW itself is never offered

def _num(v):
    s = str(v or '0').replace(',', '').strip().upper()
    mult = 1000 if s.endswith('K') else 1000000 if s.endswith('M') else 1
    try: return float(s.rstrip('KM')) * mult
    except ValueError: return 0

PAID_PLAN = re.compile(r'wind[- ]?down plan', re.I)

def paid_plan_free(text):
    """True when 'free' shares a line with 'Wind-Down Plan' or sits within 40 characters of it (G-20261223-MSL-TT-2)."""
    for line in (text or '').splitlines():
        for m in PAID_PLAN.finditer(line):
            if re.search(r'\bfree\b', line, re.I) or re.search(r'\bfree\b', line[max(0, m.start() - 40):m.end() + 40], re.I): return True
    return False

def check(it):
    E, W = [], []
    cap = it.get('caption', '') or ''
    txt = ' '.join(str(it.get(k) or '') for k in ('caption', 'caption_tiktok', 'first_comment', 'first_comment_fb'))
    page, cat = it.get('page'), it.get('category')
    for k in ('id', 'page', 'category', 'date', 'slot', 'caption', 'platforms'):
        if not it.get(k): E.append(f'missing {k}')
    if page not in ('MSL', 'GBL', 'CEC', 'sleep', 'glow', 'NT'): E.append(f'unknown page {page}')
    if cat == 'gta6' and str(it.get('date', '')) >= '2026-12-27':
        E.append('D-135: GTA 6 Moments is no longer a channel; no GTA 6 clips')
    if page == 'NT':  # D-088 Nubbin & Tock kids channel (YouTube only, Made for Kids, no selling)
        if channels(it) != ['youtube'] and not it.get('d090_recut'): E.append('NT: kids episodes post on YouTube only (re-cuts need a D-090 changeover)')
        if channels(it) == ['youtube'] and it.get('made_for_kids') is not True: E.append('NT: made_for_kids must be true')
        if it.get('ad') or it.get('affiliate') or it.get('keyword') or re.search(r'https?://|#ad|\bbuy\b', cap, re.I): E.append('NT: no product, link, keyword or #ad in kids posts')
        if cat != 'kids': E.append('NT must be category kids')
    if cat and page in ('MSL', 'CEC') and cat != 'health' and not (page == 'CEC' and cat == 'gta6'): E.append('MSL/CEC must be category health')
    if cat and page == 'GBL' and cat != 'beauty': E.append('GBL must be category beauty')
    if 'AI-generated' not in cap and 'AI-generated' not in cap.replace('AI-generated', 'AI-generated'): E.append('caption lacks "AI-generated" label')
    if not it.get('is_ai_generated', True): E.append('is_ai_generated must be true')
    # D-086 (David Dec 14 4:35 PM): every new post names its proven hook, the emotion it pulls and the interaction it asks for
    if str(it.get('date') or '') >= D086 and not str(it.get('brain') or '').startswith('approved'):
        if not it.get('hook_id'): E.append('D-086: missing hook_id (the proven hook structure: format_id, hook library id or own riser id)')
        if (it.get('emotion') or '').lower() not in EMOTIONS: E.append(f'D-086: emotion must be one of {sorted(EMOTIONS)}')
        ask = (it.get('interaction_ask') or '').lower()
        if ask.split(':')[0].strip() not in ('comment', 'follow', 'save', 'share'): E.append('D-086: interaction_ask must start with comment/follow/save/share + the reason')
        elif not re.search(r'comment|follow|subscribe|save|share|\?', cap, re.I): E.append('D-086: caption does not carry the interaction ask')
        if not it.get('perfection_check'): E.append('D-086: missing perfection_check (3 stills checked: hook frame 1, safe zone, captions, AI label, cover)')
    # D-109: no free advertising - product, #ad, affiliate wording and links live only inside the keyword DM
    if page in ('MSL', 'GBL') and str(it.get('date') or '') >= D109 and (it.get('ad') or it.get('affiliate')
            or re.search(r'#ad\b|affiliate|https?://|amzn\.', txt, re.I)):
        E.append('D-109: product/#ad/affiliate/link in a feed post (the product goes only inside the keyword DM)')
    # D-100 (David Dec 17 1:31 AM): close copy of ONE viral reference; only the avatar (race/look) and background change
    if page in ('MSL', 'GBL') and not it.get('crosspost_of') and str(it.get('date') or '') >= D100 and not str(it.get('brain') or '').startswith('approved') and it.get('format') != 'carousel':
        ref = it.get('reference') or {}
        own_riser = ref.get('own_riser') and (_num(ref.get('views')) >= 2000 or ref.get('riser_proof'))  # P-031/D-101: our own RISING post may be the reference
        for k in ('url', 'views', 'comments', 'likes', 'length_s', 'hook_text', 'beats', 'script', 'sales_tactic'):
            if own_riser and k in ('comments', 'likes'): continue
            if not ref.get(k): E.append(f'D-100: reference.{k} missing (every video recreates one named viral reference)')
        if ref.get('beats') and it.get('beats') and len(it['beats']) != len(ref['beats']):
            E.append(f"D-100: beat count {len(it['beats'])} differs from the reference's {len(ref['beats'])} (copy the shot order 1:1)")
        try:
            if ref.get('length_s') and it.get('length_s') and abs(float(it['length_s']) - float(ref['length_s'])) > 1:
                E.append(f"D-100: length {it['length_s']} s is not the reference's {ref['length_s']} s (+/- 1 s)")
        except (TypeError, ValueError):
            pass
        ch = {c.lower() for c in (it.get('copy_changes') or [])}
        if not {'avatar', 'background'} <= ch: E.append('D-100: copy_changes must list avatar (race/look) and background')
        if ch - {'avatar', 'background', 'facts', 'cta', 'language', 'script', 'captions'}: E.append(f'D-100: only avatar, background, own words and captions change (plus approved facts/CTA; D-130); found {sorted(ch)}')
        for k in ('pain', 'solution', 'psych_trigger'):
            if not it.get(k): E.append(f'D-100: missing {k} (pain shown and solved inside the video; the psychological grip named)')
    claim_txt = FDA_LINE.sub('', txt)
    if BANNED.search(claim_txt): E.append(f'banned claim word: {BANNED.search(claim_txt).group(0)}')
    # D-104 (David Dec 18 6:10 AM): AI characters may speak in first person about the product ("I take it every morning"); the AI label stays required
    if PRICE.search(txt): E.append('price in text')
    if str(it.get('date') or '') >= D112 and SPOKEN_AGE.search(txt):
        E.append(f'P-022: AI character states her/his own age ("{SPOKEN_AGE.search(txt).group(0)}"); ages are on-screen labels only')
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
    # D-125 (4) / D-144 (2) (Decision Desk Dec 31, au-gate finding): Glow & Brow Lab TikTok is 7.0 to 8.0 s only, from Dec 27 2026
    if page in ('GBL', 'glow') and str(it.get('date') or '') >= '2026-12-27' and (it.get('channel') == 'tiktok' or ('tiktok' in pl and not str(pl['tiktok']).startswith('skip'))):
        try: ln = float(it.get('length_s') or 0)
        except (TypeError, ValueError): ln = 0
        if not 7.0 <= ln <= 8.0: E.append(f"D-125 (4): Glow & Brow Lab TikTok must be 7.0 to 8.0 s (length_s {it.get('length_s')})")
    # G-20261223-MSL-TT-2 (+MSL-FB-2 merged; CEO T-03): the 7-Night Wind-Down Plan is a paid product (David, Dec 23); Coastalkey copy never calls it free
    if page in ('MSL', 'sleep') and str(it.get('date', '')) >= '2026-12-24' and paid_plan_free(' \n'.join(str(it.get(k) or '') for k in ('caption', 'caption_tiktok', 'first_comment', 'first_comment_fb', 'interaction_ask', 'overlay', 'on_screen', 'dm'))):
        E.append('paid Plan called free: "free" in the same line as / within 40 characters of "Wind-Down Plan" (the free DM item is the "7-Night Wind-Down Checklist")')
    if not it.get('first_comment') and page != 'CEC': W.append('no first_comment (posting run will write one)')
    if it.get('format') != 'carousel' and not it.get('video_url'): E.append('missing video_url')
    if it.get('format') == 'carousel' and len(it.get('images') or []) != 5: E.append('carousel needs 5 images')
    if it.get('cover_offset_ms') is None and it.get('format') != 'carousel': W.append('no cover_offset_ms (J1)')
    if it.get('test_arm') not in ('copy', 'transplant'): W.append('test_arm missing')
    fun = it.get('funnel')  # Brain D-001/D-005: every item is tagged top / middle / bottom
    if fun not in ('top', 'middle', 'bottom'): W.append('funnel tag missing (top/middle/bottom, brain/BRAIN.md)')
    elif fun == 'top' and (it.get('ad') or it.get('affiliate')) and not (channels(it) == ['facebook'] and (it.get('date') or '') >= D097):
        E.append('top-funnel item carries a product/affiliate offer')  # D-097: Facebook captions carry the product link from Dec 16
    elif fun == 'bottom' and not it.get('ad') and not it.get('affiliate') and (it.get('date') or '') < D109: W.append('bottom-funnel item has no offer (ad/affiliate)')
    fid = it.get('format_id')
    old_cartoon = fid in CARTOON and str(it.get('date') or '') < no_cartoons.SINCE  # made before D-134: judged as before
    live = fid == 'A01' and no_cartoons.is_live_animation(it)  # D-135, D-137: 3-D brains on MSL, 3-D eyebrows on GBL
    if fid in CARTOON and not old_cartoon and not live: E.append(f'D-134: format_id {fid} is a cartoon; allowed only as a 3-D look with "style": "live_animation" (system/agency/LIVE_ANIMATION.md)')
    if fid is None: W.append('no format_id (TOP FORMATS ONLY: required for new items)')
    elif page == 'NT': pass  # D-088: our own original series, judged by its own scoreboard
    elif fid in CARTOON: pass
    elif fid not in USABLE and not it.get('legacy_format') and not (page in ('MSL', 'GBL') and str(it.get('date') or '') >= D100 and (fid in USABLE_D100 or (it.get('reference') or {}).get('own_riser'))):
        E.append(f'format_id {fid} is not a usable top-tier format (or an interaction-qualified D-100 reference)')
    elif it.get('legacy_format'): W.append(f'legacy format {fid} (queued before TOP FORMATS ONLY)')
    elif USABLE.get(fid, {}).get('bottom_only') and it.get('funnel') != 'bottom': E.append(f'format_id {fid} is a comment-magnet format: bottom-funnel slots only (D-012)')
    if it.get('slot') and '15:00' <= it['slot'] < '18:00': E.append('slot in the 3-6 PM dead zone')
    E += channel_errors(it)
    return E, W

CHANNELS = {'MSL': ('instagram', 'facebook', 'tiktok', 'youtube'), 'GBL': ('instagram', 'facebook', 'tiktok', 'youtube'),
            'CEC': ('facebook',), 'NT': ('youtube',)}
D017 = '2026-12-10'   # D-017 (David, Dec 8): 3 posts per day per channel, each post on ONE channel only (9 channels = 27/day)

def PAGE_CAP(p, d):
    """Before D-017: D-005/D-006/D-015 page caps. From D-017: 3 per channel per day (MSL 12, GBL 12, CEC 3)."""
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
    E = []; cnt = {}; chc = {}; trc = {}; same = {}; linda = {}
    for i in items:
        if str(i.get('brain') or '').startswith('hold') or all(str(v).startswith('skip') for k_, v in (i.get('platforms') or {}).items() if k_ != 'first_comment'):
            continue  # held or skipped items never post, so they don't use a slot
        k = (i.get('page'), i.get('date')); cnt[k] = cnt.get(k, 0) + 1
        if (i.get('date') or '') >= D017:
            for c in channels(i):
                if i.get('trial') and c == 'instagram' and (i.get('date') or '') >= D112:  # P-028: IG Trial Reels (non-followers) sit outside the cap, max 3 per IG page/day
                    tk = (i.get('page'), 'instagram-trial', i.get('date')); trc[tk] = trc.get(tk, 0) + 1; continue
                kk = (i.get('page'), c, i.get('date')); chc[kk] = chc.get(kk, 0) + 1
            if (i.get('date') or '') >= D112:  # P-030: never the same file twice on one channel in a day; Linda max 1 of a channel's posts a day (D-084)
                for c in channels(i):
                    for u in {i.get('video_url'), i.get('video_url_alt')} - {None, ''}:
                        fk = (i.get('page'), c, i.get('date'), u); same.setdefault(fk, []).append(i.get('id'))
                    if str(i.get('cast') or '').lower() == 'linda':
                        lk = (i.get('page'), c, i.get('date')); linda.setdefault(lk, []).append(i.get('id'))
    for (p, d), n in cnt.items():
        cap = PAGE_CAP(p, d)
        if n > cap: E.append(f'{p} {d}: {n} items > cap {cap}')
    import difflib
    seen = sorted([i for i in items if i.get('caption')], key=lambda i: i.get('date', ''))
    for a_i, a in enumerate(seen):  # D-021 (David, Dec 8): no near-identical captions on one page within 7 days
        for b in seen[a_i + 1:]:
            if a.get('page') != b.get('page'): continue
            fam = lambda x: x.get('crosspost_of') or x.get('id')  # D-109: one video's captions on its page's channels are one post family
            if fam(a) == fam(b): continue
            try: gap = (dt.date.fromisoformat(b['date']) - dt.date.fromisoformat(a['date'])).days
            except Exception: continue
            if gap > 7: continue
            if difflib.SequenceMatcher(None, a['caption'], b['caption']).ratio() >= 0.85:
                E.append(f"D-021 {a.get('id')} and {b.get('id')}: near-identical captions within 7 days")
    for (p, c, d), n in chc.items():
        if n > 3: E.append(f'D-017 {p} {c} {d}: {n} items > 3 per channel')
    for (p, c, d), n in trc.items():
        if n > 3: E.append(f'P-028 {p} {d}: {n} Instagram Trial Reels > 3 per IG page per day')
    for (p, c, d, u), ids in same.items():
        if len(set(ids)) > 1: E.append(f'P-030 {p} {c} {d}: same video file on {sorted(set(ids))} (never the same file twice on one channel)')
    for (p, c, d), ids in linda.items():
        if len(ids) > 1: E.append(f'P-030 {p} {c} {d}: Linda on {ids} (max 1 of a channel\'s posts a day, D-084)')
    return E

D108 = '2026-12-19'  # D-108 viral capture engine (Brain, Dec 18 2026, under D-104): slot floor, Flow orphans, losing-family cap
ADULT_CH = {'MSL': ('instagram', 'facebook', 'tiktok', 'youtube'), 'GBL': ('instagram', 'facebook', 'tiktok')}

def _live(i):
    return not str(i.get('brain') or '').startswith('hold') and not all(
        str(v).startswith('skip') for k_, v in (i.get('platforms') or {}).items() if k_ != 'first_comment')

def d108_checks(q, frm):
    """Day-level D-108 checks for dates >= max(frm, D108): every MSL/GBL channel has 3 live items, every Flow manifest
    item is queued, and at most 1 item per channel per day comes from a family the scoreboard marks LOSING there."""
    E = []
    try:
        sys.path.insert(0, os.path.join(ROOT, 'system')); from viral_scoreboard import family
        board = json.load(open(os.path.join(ROOT, 'system', 'metrics', 'scoreboard.json')))['board']
    except Exception:
        family, board = None, {}
    dates = sorted({i.get('date') for i in q if (i.get('date') or '') >= max(frm, D108)})
    ids = {i.get('id') for i in q}
    for d in dates:
        day = [i for i in q if i.get('date') == d and i.get('page') in ADULT_CH and _live(i)]
        for p, chs in ADULT_CH.items():
            for c in chs:
                n = sum(1 for i in day if i.get('page') == p and c in channels(i))
                if n < 3: E.append(f'D-108 slot floor {p} {c} {d}: {n} of 3 queued (fill from system/viral/own_risers.json double downs or a PROVEN family)')
                if family and board.get(f'{p} {c}'):
                    fam = board[f'{p} {c}']['families']
                    lose = [i.get('id') for i in day if i.get('page') == p and c in channels(i)
                            and fam.get(family(i.get('caption') or '', i.get('format_id') or ''), {}).get('verdict') == 'LOSING']
                    if len(lose) > 1: E.append(f'D-108 losing-family cap {p} {c} {d}: {lose} (max 1 test post per channel per day)')
        for i in day:  # D-108 comment reward: a comment ask on IG/FB must say what the commenter gets (from Dec 19)
            cap = i.get('caption') or ''
            if channels(i) and channels(i)[0] in ('instagram', 'facebook') and re.search(r'[Cc]omment (1 or 2|[A-Z]{3,})', cap) \
               and not re.search(r"free|we.ll (DM|send)|send you", cap, re.I):
                E.append(f"D-108 comment reward {i.get('id')} {d}: the comment ask names no reward (say what we DM them)")
        mf = os.path.join(ROOT, 'system', 'brain', f'flow_manifest_{d}.json')
        if os.path.exists(mf):
            for it in json.load(open(mf)).get('items', []):
                same_ref = any(i.get('date') == d and i.get('page') == it.get('page') and i.get('format_id') == it.get('format_id') for i in q)
                if it.get('id') and it['id'] not in ids and not same_ref:
                    E.append(f"D-108 Flow orphan {it['id']} ({d} {it.get('page')} {it.get('channel')} {it.get('slot')}): made and paid for but not queued")
    return E

GC1221 = '2026-12-23'  # Growth Council items approved 2026-12-21 (CEO, T-03), applied from the Dec 23 build

def _item_set(cap):
    """The foods/habits a swap or duel names: the 'a, b and c vs d, e and f' sentence, as a normalized set."""
    m = re.search(r'([^.?!\n]*\bvs\.?\b[^.?!\n]*)', cap or '', re.I)
    if not m: return frozenset()
    s = re.sub(r'[^\w\s,]', ' ', m.group(1).lower())
    parts = re.split(r',|\band\b|\bvs\b|\bor\b', s)
    return frozenset(p.strip() for p in parts if len(p.strip()) > 2)

def growth_checks(q, frm):
    """G-20261221 rules: MSL TT repeat guard (MSL-TT-3, ERROR) + series follow line (warn); MSL YT max 1 swap/duel/list post
    a day (MSL-YT-3, ERROR); GBL FB never 'DM us' (GBL-FB-2, ERROR); GBL IG duels carry a 'Send this to ...' line (GBL-IG-2, warn)."""
    E, W = [], []
    try:
        sys.path.insert(0, os.path.join(ROOT, 'system')); from viral_scoreboard import family
    except Exception:
        family = None
    live = [i for i in q if _live(i)]
    for i in live:
        d = i.get('date') or ''
        if d < max(frm, GC1221): continue
        ch = channels(i); c = ch[0] if len(ch) == 1 else None; p = i.get('page')
        cap = i.get('caption_tiktok') if c == 'tiktok' and i.get('caption_tiktok') else (i.get('caption') or '')
        if p == 'MSL' and c == 'tiktok':
            s = _item_set(cap)
            fam = i.get('crosspost_of') or i.get('id')
            for o in live:
                if o is i or o.get('page') != 'MSL' or channels(o) != ['tiktok'] or (o.get('crosspost_of') or o.get('id')) == fam: continue
                try: gap = (dt.date.fromisoformat(d) - dt.date.fromisoformat(o.get('date') or '')).days
                except Exception: continue
                os_ = _item_set(o.get('caption_tiktok') or o.get('caption') or '')
                if 0 <= gap <= 7 and len(s) >= 4 and os_ and len(s & os_) / len(s | os_) >= 0.75:  # same foods/habits (first part carries the hook words)
                    E.append(f"G-20261221-MSL-TT-3 repeat guard {i.get('id')} {d}: same item set as {o.get('id')} ({o.get('date')}) on MSL TikTok within 7 days")
            if re.search(r'Snack Duel', cap) and not re.search(r'Follow for Snack Duel', cap):
                W.append(f"G-20261221-MSL-TT-3 follow line {i.get('id')} {d}: Snack Duel caption should end 'Follow for Snack Duel #N+1 tomorrow'")
        if p == 'GBL' and c == 'facebook' and re.search(r'\bDM us\b', cap, re.I):
            E.append(f"G-20261221-GBL-FB-2 {i.get('id')} {d}: 'DM us' on GBL Facebook (use 'comment BROWS on our Instagram @glowandbrowlab')")
        if d >= '2026-12-23' and p == 'GBL' and c == 'tiktok' and ((family and family(cap, i.get('format_id') or '') == 'duel_series') or i.get('remake_of')):
            try: ln = float(i.get('length_s') or 0)
            except Exception: ln = 0
            if ln > 12:  # G-20261222-GBL-TT-1: hold; swap only to an existing 9-10 s cut of the same episode, never a new render
                E.append(f"G-20261222-GBL-TT-1 hold {i.get('id')} {d}: GBL TT duel/double-down file is {ln:g} s (> 12 s); swap to an existing 9-10 s cut of the same episode or hold")
        if d >= '2026-12-23' and p == 'GBL' and c == 'facebook' and family and family(cap, i.get('format_id') or '') == 'duel_series' \
                and not (re.search(r'Team 1 or Team 2\?', cap) and re.search(r'BROWS on our Instagram', cap, re.I)):
            W.append(f"D-108 comment reward GBL FB {i.get('id')} {d}: duel caption needs 'Team 1 or Team 2? Comment 1 or 2 here' + 'comment BROWS on our Instagram @glowandbrowlab' (G-20261222-GBL-FB-2)")
        if p == 'GBL' and c == 'instagram' and family and family(cap, i.get('format_id') or '') == 'duel_series' and not re.search(r'\bSend this to\b', cap, re.I):
            W.append(f"G-20261221-GBL-IG-2 send line {i.get('id')} {d}: GBL IG duel without a warm 'Send this to ...' line")
    if family:
        for d in sorted({i.get('date') for i in live if (i.get('date') or '') >= max(frm, GC1221)}):
            sw = [i.get('id') for i in live if i.get('date') == d and i.get('page') == 'MSL' and channels(i) == ['youtube']
                  and (family(i.get('caption') or '', i.get('format_id') or '') in ('duel_series', 'list') or re.search(r'\bswaps?\b', i.get('caption') or '', re.I))]
            if len(sw) > 1: E.append(f'G-20261221-MSL-YT-3 MSL YouTube {d}: {sw} from the swap/duel/list family (max 1 a day; fill with a movement riser re-cut)')
    return E, W

def sound_errors(it):
    """D-131: a finished video that is in v/ must be loud enough for a phone (all 39 adult feed files of Dec 20-22 measured -21 to -31 LUFS).
    Runs only when item files are checked one by one (queue add), not on the whole queue."""
    import subprocess
    f = os.path.join(ROOT, 'v', str(it.get('video_url') or '').split('/v/')[-1])
    if it.get('format') == 'carousel' or not f.endswith('.mp4') or not os.path.exists(f): return []
    try: r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-vn', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True, timeout=120).stderr
    except (OSError, subprocess.TimeoutExpired): return []
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
    if not m: return ['D-131: no sound in the finished file']
    return [f'D-131: sound is {m[-1]} LUFS, too quiet for a phone; fix the level to about -14 (loudnorm)'] if float(m[-1]) < -20 else []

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
        if '--queue' not in args: E = E + sound_errors(it)
        print(f"{it.get('id')} {it.get('date')} {it.get('slot')}: {'PASS' if not E else 'BLOCK'}" + ''.join(f'\n  ERROR {e}' for e in E) + ''.join(f'\n  warn  {w}' for w in W))
        bad += bool(E)
    if '--queue' in args:
        for e in daily_caps(items): print('ERROR', e); bad += 1
        for e in d108_checks(q, frm): print('ERROR', e); bad += 1
        gE, gW = growth_checks(q, frm)
        for e in gE: print('ERROR', e); bad += 1
        for w in gW: print('warn ', w)
    sys.exit(1 if bad else 0)
