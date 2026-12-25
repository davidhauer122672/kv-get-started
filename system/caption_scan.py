#!/usr/bin/env python3
"""caption_scan.py - read-only line-level caption collision scan (the D-021 hand check, automated).

qa_check.py blocks whole captions >= 0.85 similar to a same-page caption in the last 7 days (D-021). Remakes made in
batches can still share whole lines and pass that check (P-006, waiting on David). Until David rules on P-006 this
script is NOT a gate: it only lists lines to reword, so the shift and the 19:41 production stop doing it by hand.

Usage: python3 system/caption_scan.py [--from YYYY-MM-DD] [--only-pending]
Compares every caption line (and first_comment / first_comment_fb line) of each item dated >= --from (default today)
with the lines of every OTHER same-page item dated in the 7 days up to and including that item's date. Required lines
(AI label, education footer, doctor line, #ad, the G3 'Team 1 or Team 2? Comment 1 or 2' line) are skipped: they must repeat. Hashtag lines are compared as sets.
Exit code 0 always (advisory)."""
import argparse, datetime as dt, difflib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THRESH = 0.85
REQUIRED = (re.compile(r'ai[- ]generated', re.I), re.compile(r'general education, not medical advice', re.I),
            re.compile(r'talk to your doctor', re.I), re.compile(r'^#ad$', re.I), re.compile(r'^\(?affiliate link', re.I),
            re.compile(r'^team 1 or team 2\? comment 1 or 2', re.I),  # G3 series line (Compendium 4.6) repeats by rule
            # Compendium 6.2 approved facts must be quoted word for word, so they repeat by rule (shift 2026-12-11 00 ET)
            re.compile(r'a molecule every cell uses to turn food into energy', re.I),
            re.compile(r'skin cells use nad\+ for energy and everyday repair work', re.I),
            re.compile(r'a mineral used in hundreds of body processes', re.I),
            re.compile(r'stamp, press, done', re.I),
            # Page follow promises repeat by rule (D-083 follow reason; D-112(10) GBL line is fixed word for word):
            # 275 of 279 hits on Dec 22 were these lines, hiding the real collisions (shift 2026-12-22 03 ET)
            re.compile(r'^follow\b.*(a new bedtime swap every night|10-second brow fix every day|'
                       r'30-second brow fix a day|a calm evening idea every night)', re.I),
            # Approved template lines that repeat word for word by rule (improvement shift 2026-12-25 03 ET; 22 of 22
            # hits on the pending Dec 22 duels were these): MSL sleep-diary IG/FB asks (system/products/
            # msl_sleep_diary_ladder.md, D-119 (6)), the GBL FB BROWS pointer (G-20261221-GBL-FB-2, qa_check warns
            # without it) and the GBL IG save line (G-20261223-GBL-IG-3).
            re.compile(r"^which swap would you keep, 1 or 2\? (comment your pick and we'll dm you|our free 1-week "
                       r"sleep diary is on our page)", re.I),
            re.compile(r'^free 7-day soft-brow checklist: comment brows on our instagram', re.I),
            re.compile(r"^save this for tomorrow('s| morning's) mirror", re.I))


def lines(item):
    out = []
    for field in ('caption', 'caption_tiktok', 'first_comment', 'first_comment_fb'):
        for ln in (item.get(field) or '').split('\n'):
            ln = re.sub(r'^#ad\s+', '', ln.strip(), flags=re.I)  # compare the hook after a leading #ad
            if len(ln) < 12 or any(p.search(ln) for p in REQUIRED):
                continue
            out.append((field, ln))
    return out


def is_tags(ln):
    return all(w.startswith('#') for w in ln.split())


def norm(ln):
    # The disclosed affiliate URL is the same for every post of one product (D-022), so it repeats by rule: compare
    # only the words around it (shift 2026-12-12 00 ET; a 120-char URL alone pushed two different CTAs to 0.94).
    ln = re.sub(r'https?://\S+', '', ln)
    return re.sub(r'[^\w# ]', '', ln.lower()).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='start', default=dt.date.today().isoformat())
    ap.add_argument('--only-pending', action='store_true')
    a = ap.parse_args()
    q = json.load(open(os.path.join(ROOT, 'queue.json')))
    hits = 0
    for it in q:
        if it['date'] < a.start:
            continue
        if a.only_pending and not any(str(v).startswith('pending') for k, v in it['platforms'].items() if k != 'first_comment'):
            continue
        d = dt.date.fromisoformat(it['date'])
        lo = (d - dt.timedelta(days=7)).isoformat()
        peers = [p for p in q if p['page'] == it['page'] and p['id'] != it['id'] and lo <= p['date'] <= it['date']]
        for field, ln in lines(it):
            for p in peers:
                for pf, pl in lines(p):
                    if is_tags(ln) and is_tags(pl):
                        if set(ln.lower().split()) == set(pl.lower().split()):
                            print(f'{it["id"]} {it["date"]} {field}: hashtag set equals {p["id"]} {p["date"]} {pf}: {ln}')
                            hits += 1
                        continue
                    if is_tags(ln) or is_tags(pl):
                        continue
                    r = difflib.SequenceMatcher(None, norm(ln), norm(pl)).ratio()
                    if r >= THRESH:
                        print(f'{it["id"]} {it["date"]} {field} ~{r:.2f} {p["id"]} {p["date"]} {pf}: "{ln}" | "{pl}"')
                        hits += 1
    print(f'caption_scan: {hits} line collision(s) >= {THRESH} (advisory, not a gate)')


if __name__ == '__main__':
    main()
