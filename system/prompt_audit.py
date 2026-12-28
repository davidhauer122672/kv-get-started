#!/usr/bin/env python3
"""prompt_audit.py - the Prompt Audit Gate (D-072) between written prompts and Google Flow / Higgsfield.

Usage
  python3 system/prompt_audit.py PACKET.json            audit; writes system/prompt_audit/stamps/<id>.json; exit 0 PASS, 1 FIX, 2 BLOCK
  python3 system/prompt_audit.py --verify ID "PROMPT"   exit 0 only if PROMPT is a stamped PASS prompt of ID
  python3 system/prompt_audit.py --submit ID SHOT "PROMPT"   credit guard (D-074): run before EVERY paid submit; OK TO SUBMIT or STOP
      refuses an unstamped prompt, the identical prompt again for the same shot, and a 4th take of one shot; logs takes
  python3 system/prompt_audit.py --refused ID SHOT      the last submit of SHOT was refused/lost by the platform (not charged)

PACKET format (written by ck-pro-prompt-eng into system/prompt_audit/packets/<ID>.json):
{ "id": "GBL_LF02", "page": "GBL", "platform": "flow"|"higgsfield", "model": "veo-3.1-lite", "speed": 1.15,
  "keyword": "RADIANT", "ad": true, "budget_credits": 260,
  "pain_point": "skin looks dull and tired by the afternoon",
  "solution": "a 3-step kitchen rice mask routine, plus NAD+ as one habit",
  "clips": [ {"n": 1, "role": "pain|solution|hook|bridge|fact|product|soft_cta|cta|other", "duration_s": 8,
              "line": "spoken words or empty", "on_screen": "edit text or empty", "prompt": "full prompt text"} ],
  "stills": [ {"n": 1, "prompt": "start-frame prompt"} ] }
"""
import json, os, re, sys, hashlib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import no_cartoons

HERE = os.path.dirname(os.path.abspath(__file__))
STAMPS = os.path.join(HERE, 'prompt_audit', 'stamps')
LIVE_KEYWORDS = {'BROWS', 'RADIANT', 'HAIRLINE', 'NAILPEN', 'ENERGY', 'STRONG', 'YOUTH'}  # UNWIND paused Dec 22 (D-116 (3)); WINDDOWN retired Dec 23 (D-119 (6))
PER_SECOND = {'seedance_2_5': 3}
COST = {'veo-3.1-lite': 10, 'omni-1.2-flash': 24, 'nano-banana-3': 0, 'grok_video_v15_lite': 5, 'genjutsu': 30,
        'wan-2.5-speak': 9, 'gpt_image_2_6': 0.75}
WPS, MAX_WORDS = 2.6, 18
BLOCK_TERMS = [  # (regex, reason) - Compendium Part 6 / 14
    (r'\b(cures?|cured|treats?|treatment|heals?|healing|reverses?|reversing|prevents?)\b', 'treat/cure/heal/reverse/prevent claim'),
    (r'\b(botox|fillers?|facelift|korean lift|injectables?|needles?)\b', 'cosmetic-procedure comparison'),
    (r'\$\s?\d|\b\d+\s?(dollars|bucks)\b', 'price'),
    (r'\b\d+\s?(mg|mcg|iu)\b|\b(capsules?|pills?|dose|dosage)\b', 'dose'),
    (r'\bclinically proven\b|\bdoctor recommended\b|\bdermatologist\b|\bspecialist\b', 'credential / proof claim'),
    (r'\b(target|walmart|costco|trader joe\'?s|dollar tree|amazon|sephora|ulta|thinbi)\b', 'store or brand name'),
    (r'\b(diabetes|cancer|arthritis|alzheimer|dementia|insomnia|depression|eczema|psoriasis|rosacea)\b', 'disease name'),
    (r'\bin the style of\b|\blooks? like (a )?(famous|celebrity)\b|\bcelebrity\b', 'real person likeness'),
    (r'\bcomment glow\b', 'keyword GLOW is retired (use RADIANT)'),
]
RISK_TERMS = [  # render risks -> FIX
    (r'\b(label|logo|written|text that reads|caption reads|sign reads|words? on)\b', 'asks the model to render text; add text in the edit (v14 defect)'),
    (r'\b(dissolves?|morphs?|transforms? into|fades? into)\b', 'dissolve/morph inside one take (v11 ghosting defect)'),
]
SUPP = re.compile(r'\b(nad\+?|magnesium|supplement)\b', re.I)
DOCTOR = re.compile(r'talk to your doctor', re.I)
SPOKEN_AGE = re.compile(r"\bI(?:'|\u2019| a)m\s+(?:\d{2}|(?:forty|fifty|sixty|seventy|eighty)(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?)\b(?!\s*(?:%|percent|minutes?|seconds?|days?|nights?))"
                        r"|\bI\s+(?:just\s+)?turned\s+(?:\d{2}|forty|fifty|sixty|seventy|eighty)\b", re.I)  # same as qa_check.py (P-022)

def risky(rx, text):
    """A render-risk word counts only when the prompt asks FOR it, not when it forbids it ("no label or writing")."""
    for m in re.finditer(rx, text or '', re.I):
        before = (text[max(0, m.start() - 40):m.start()]).lower()
        if not re.search(r'\b(no|not|without|never|nothing|free of)\b[^.]*$', before): return True
    return False

def cartoon(text, live=None):
    """D-134: the prompt asks for a cartoon look ("no cartoon look" is fine). live: 'brain' or 'eyebrow', the 3-D look D-135 and D-137 allow on this page; the prompt must show it."""
    if live: return risky(no_cartoons.LIVE_BLOCK, text) or risky(no_cartoons.OTHER[live], text) or (risky(no_cartoons.WORDS, text) and not re.search(no_cartoons.SHOWS[live], text or '', re.I))
    return risky(no_cartoons.WORDS, text)

def words(s): return len(re.findall(r"[A-Za-z0-9+']+", s or ''))
def sha(s): return hashlib.sha256((s or '').strip().encode()).hexdigest()

def audit(p):
    block, fix, info = [], [], []
    live = no_cartoons.character(p) if no_cartoons.is_live_animation(p) else None  # D-135, D-137
    clips, speed = p.get('clips', []), float(p.get('speed') or 1.0)
    if not clips: block.append('no clips in packet')
    pain, sol = (p.get('pain_point') or '').strip(), (p.get('solution') or '').strip()
    if not pain: block.append('pain_point missing: every video must name one pain point')
    if not sol: block.append('solution missing: every video must give the solution to the pain point')
    # timeline after edit speed
    t, marks = 0.0, []
    for c in clips:
        d = float(c.get('duration_s') or 8) / speed
        marks.append((t, t + d, c)); t += d
    runtime = t
    pains = [m for m in marks if m[2].get('role') == 'pain']
    sols = [m for m in marks if m[2].get('role') == 'solution']
    ctas = [m for m in marks if m[2].get('role') == 'cta']
    if not pains: block.append('no clip tagged role "pain": the pain point is never stated')
    if not sols: block.append('no clip tagged role "solution": the pain point is never solved')
    if pains:
        limit = 3.0 if runtime <= 24 else runtime * 0.25
        if pains[0][0] > limit:
            block.append(f'pain first stated at {pains[0][0]:.1f}s; must start by {limit:.1f}s ({"hook, 3 s" if runtime <= 24 else "first 25%"})')
    if pains and sols:
        if sols[0][0] < pains[0][0]: fix.append('solution starts before the pain is named; reorder so the pain comes first')
        sol_end = sols[-1][1]
        if ctas and sol_end > ctas[0][0] + 0.01: block.append('solution is not finished before the CTA starts')
        if sol_end > runtime + 0.01: block.append('solution runs past the end of the video')
        info.append(f'pain at {pains[0][0]:.1f}s; solution {sols[0][0]:.1f}-{sol_end:.1f}s of {runtime:.1f}s')
    # per clip: script fidelity, speech fit, terms
    all_text = ' '.join([pain, sol] + [f"{c.get('line','')} {c.get('on_screen','')}" for c in clips])
    for st, en, c in marks:
        n, line, prompt = c.get('n'), (c.get('line') or '').strip(), (c.get('prompt') or '').strip()
        if not prompt: block.append(f'clip {n}: empty prompt'); continue
        if line:
            w, dur = words(line), float(c.get('duration_s') or 8)
            if w > MAX_WORDS: fix.append(f'clip {n}: {w} spoken words (max {MAX_WORDS} per take); split the line')
            if w / WPS > dur - 0.5: fix.append(f'clip {n}: speech needs ~{w / WPS:.1f}s but clip is {dur:.0f}s; shorten')
            if re.sub(r'\W+', ' ', line).lower().strip() not in re.sub(r'\W+', ' ', prompt).lower():
                fix.append(f'clip {n}: prompt does not hold the scripted line word for word (put it in quotes: She says: "...")')
        if line and SPOKEN_AGE.search(line):  # P-022 (CEO, D-110 -> D-112): no self-stated age in a spoken line
            block.append(f'clip {n} line: AI character states her/his own age ("{SPOKEN_AGE.search(line).group(0)}"); on-screen label only')
        if re.search(r'wind[- ]?down plan', f"{line}\n{c.get('on_screen') or ''}", re.I) and any(re.search(r'\bfree\b', x, re.I) and re.search(r'wind[- ]?down plan', x, re.I) for x in (line, c.get('on_screen') or '')):
            block.append(f'clip {n}: paid Plan called free ("free" with "Wind-Down Plan"; G-20261223-MSL-TT-2)')
        for rx, why in BLOCK_TERMS:
            for field, txt in (('line', line), ('on_screen', c.get('on_screen', '')), ('prompt', prompt)):
                if re.search(rx, txt or '', re.I): block.append(f'clip {n} {field}: {why} ("{re.search(rx, txt, re.I).group(0)}")')
        if cartoon(prompt, live): block.append(f'clip {n}: asks for a cartoon or a character this page may not use (D-134, D-137; system/agency/LIVE_ANIMATION.md)')
        for rx, why in RISK_TERMS:
            if risky(rx, prompt): fix.append(f'clip {n}: {why}')
        if SUPP.search(line + ' ' + (c.get('on_screen') or '')) and '#ad' not in (c.get('on_screen') or '').lower() and c.get('role') in ('product', 'soft_cta'):
            fix.append(f'clip {n}: supplement line without #ad on screen')
    for s in p.get('stills', []):
        if cartoon(s.get('prompt', ''), live): block.append(f'still {s.get("n")}: asks for a cartoon or a character this page may not use (D-134, D-137; system/agency/LIVE_ANIMATION.md)')
        for rx, why in BLOCK_TERMS:
            if re.search(rx, s.get('prompt', ''), re.I): fix.append(f'still {s.get("n")}: {why}')
        for rx, why in RISK_TERMS:
            if risky(rx, s.get('prompt', '')): fix.append(f'still {s.get("n")}: {why}')
    if SUPP.search(all_text) and not DOCTOR.search(all_text): block.append('supplement mentioned but no "Talk to your doctor" line')
    # keyword CTA
    kw = (p.get('keyword') or '').upper()
    speaking = [c for c in clips if (c.get('line') or '').strip()]
    if kw:
        if kw not in LIVE_KEYWORDS: block.append(f'keyword {kw} is not live')
        else:
            cta_lines = [c for c in clips if c.get('role') == 'cta'] or speaking[-1:]
            if not cta_lines or not any(f'comment {kw.lower()}' in ((c.get('line') or '') + ' ' + (c.get('on_screen') or '')).lower() for c in cta_lines):
                fix.append(f'the CTA clip must say "Comment {kw}"')
    # cost
    model = (p.get('model') or '').lower()
    new = [c for c in clips if not (c.get('prompt') or '').startswith('REUSE')]
    if model in PER_SECOND:
        base = sum(float(c.get('duration_s') or 8) for c in new) * PER_SECOND[model] + 2 * len(p.get('stills', []))
        est = base * 1.3
        info.append(f'est {est:.0f} credits ({base:.0f} base: {len(new)} clips x {PER_SECOND[model]}/s + stills; +30% redo; {len(clips) - len(new)} reused)')
    else:
        est = len(new) * COST.get(model, 10) * 1.3
        info.append(f'est {est:.0f} credits ({len(new)} new clips x {COST.get(model, 10)} + 30% redo; {len(clips) - len(new)} reused)')
    if p.get('budget_credits') and est > float(p['budget_credits']): fix.append(f'estimated {est:.0f} credits over budget {p["budget_credits"]}')
    verdict = 'BLOCK' if block else ('FIX' if fix else 'PASS')
    return verdict, block, fix, info, runtime

SPEND = os.path.join(HERE, 'prompt_audit', 'spend')
MAX_TAKES = 3

def guard(argv):
    pid, shot = argv[0], argv[1]
    os.makedirs(SPEND, exist_ok=True); f = os.path.join(SPEND, pid + '.json')
    log = json.load(open(f)) if os.path.exists(f) else {'id': pid, 'takes': []}
    if argv[2:] and argv[2:][0] == '__refused__':
        for t in reversed(log['takes']):
            if t['shot'] == shot and not t.get('refused'): t['refused'] = True; break
        json.dump(log, open(f, 'w'), indent=1); print(f'marked last take of {shot} as refused (not charged)'); return 0
    prompt = argv[2]; h = sha(prompt)
    st = os.path.join(STAMPS, pid + '.json')
    if not os.path.exists(st): print('STOP: no audit stamp for ' + pid + '; run the audit first'); return 2
    stamp = json.load(open(st))
    if stamp['verdict'] != 'PASS' or h not in stamp['prompt_sha256']:
        print('STOP: this exact prompt is not PASS-stamped (edited after audit?); re-audit the packet'); return 2
    mine = [t for t in log['takes'] if t['shot'] == shot and not t.get('refused')]
    if any(t['sha'] == h for t in mine):
        print(f'STOP: identical prompt already paid for shot {shot}; a redo needs a changed prompt that names the cause'); return 1
    if len(mine) >= MAX_TAKES:
        print(f'STOP: shot {shot} already has {len(mine)} paid takes; simplify the shot (one action, new framing) and re-audit'); return 1
    log['takes'].append(dict(shot=shot, sha=h, at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')))
    json.dump(log, open(f, 'w'), indent=1)
    print(f'OK TO SUBMIT: {pid} shot {shot} take {len(mine) + 1} of {MAX_TAKES}'); return 0

def main():
    if len(sys.argv) >= 5 and sys.argv[1] == '--submit': sys.exit(guard(sys.argv[2:5]))
    if len(sys.argv) >= 4 and sys.argv[1] == '--refused': sys.exit(guard([sys.argv[2], sys.argv[3], '__refused__']))
    if len(sys.argv) >= 4 and sys.argv[1] == '--verify':
        f = os.path.join(STAMPS, sys.argv[2] + '.json')
        if not os.path.exists(f): print('NO STAMP: audit first'); sys.exit(2)
        st = json.load(open(f))
        ok = st['verdict'] == 'PASS' and sha(sys.argv[3]) in st['prompt_sha256']
        print('VERIFIED: send' if ok else 'NOT VERIFIED: prompt differs from the audited text or stamp is not PASS; do not send')
        sys.exit(0 if ok else 1)
    p = json.load(open(sys.argv[1]))
    verdict, block, fix, info, runtime = audit(p)
    os.makedirs(STAMPS, exist_ok=True)
    stamp = dict(id=p.get('id'), verdict=verdict, audited_at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
                 runtime_s=round(runtime, 2), pain_point=p.get('pain_point'), solution=p.get('solution'),
                 block=block, fix=fix, info=info,
                 prompt_sha256=[sha(c.get('prompt')) for c in p.get('clips', [])] + [sha(s.get('prompt')) for s in p.get('stills', [])])
    json.dump(stamp, open(os.path.join(STAMPS, f"{p.get('id')}.json"), 'w'), indent=1)
    print(f"{p.get('id')}: {verdict} · {'; '.join(info)}")
    for i, b in enumerate(block, 1): print(f'  BLOCK {i}. {b}')
    for i, x in enumerate(fix, 1): print(f'  FIX {i}. {x}')
    sys.exit({'PASS': 0, 'FIX': 1, 'BLOCK': 2}[verdict])

if __name__ == '__main__':
    main()
