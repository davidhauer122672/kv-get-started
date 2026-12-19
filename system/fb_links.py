"""D-097 (David, Dec 16 7:24 AM): every Mind & Sleep Lab and Glow & Brow Lab Facebook post carries a product link in its caption.

Usage: python3 system/fb_links.py [--from YYYY-MM-DD] [--write]
Adds the matching product block to each Facebook item dated >= --from (default today, NY) that is not posted yet and has
no product yet. Dry run unless --write. Idempotent (marker: 'affiliate link'). Items already carrying an offer
(ad/affiliate, e.g. the JL1 creatine arm) are left alone. CEC (GTA 6, D-091) and NT (kids) are never touched.

Product match (pain must match product, SRC-016 K05):
  GBL brow posts  -> Solae Eyebrow Stamp Kit (approved fact 6.2)
  GBL other posts -> liposomal NAD+, GLOW angle (supplement: #ad first, doctor line, education line)
  MSL posts       -> liposomal NAD+, ENERGY angle (supplement: #ad first, doctor line, education line)
Approved facts only (Compendium 6.2), no prices, no "I use", the free-checklist line stays.
"""
import json, os, re, sys, datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]
day = args[args.index('--from') + 1] if '--from' in args else datetime.datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d')
WRITE = '--write' in args

NAD = 'https://www.amazon.com/dp/B0DM2N7RNF?maas=maas_adg_7D097DD9F8361541D384EC13648D8C5E_afap_abs&ref_=aa_maas&tag=maas'
STAMP = 'https://solaecosmetics.com/products/stamp?sca_ref=12913817.EbBSHOpNql'
EDU = 'General education, not medical advice.'
DOC = 'Talk to your doctor before starting a supplement.'

BLOCKS = {
    'stamp': ("#ad The brow stamp kit we feature (affiliate link): " + STAMP + "\n"
              "Stamp, press, done: fuller-looking brows in seconds, no steady hand needed.", False),
    'glow': ("The liposomal NAD+ we feature (affiliate link): " + NAD + "\n"
             "Skin cells use NAD+ for energy and everyday repair work, like every cell; levels tend to decline with age; "
             "research on NAD+ supplements and skin is still early.\n" + DOC, True),
    'energy': ("The liposomal NAD+ we feature (affiliate link): " + NAD + "\n"
               "NAD+ is a molecule every cell uses to turn food into energy; levels tend to decline with age; "
               "research on NAD+ supplements in people is still early.\n" + DOC, True),
}

def product(it):
    if it['page'] == 'MSL':
        return 'energy'
    return 'stamp' if re.search(r'brow', it.get('caption', ''), re.I) else 'glow'

def add_block(cap, key):
    block, supp = BLOCKS[key]
    lines = cap.rstrip().split('\n')
    tail = []
    if lines and lines[-1].strip() == EDU:
        tail = [lines.pop()]
    # insert before the hashtag line if there is one, so the link sits right under the body
    at = len(lines)
    if lines and lines[-1].lstrip().startswith('#'):
        at -= 1
    blines = block.split('\n')
    if key == 'energy' and len(lines) > 1:
        # G-20261216-MSL-FB-3 (CEO T-03, Dec 16): MSL link above Facebook's "See more" fold:
        # line 1 hook, line 2 "#ad The NAD+ we feature (affiliate link): <link>", then the rest of the caption;
        # the one approved fact (6.2) and the doctor line stay where the block always sat (above the hashtags).
        lines[at:at] = blines[1:]
        lines.insert(1, '#ad ' + blines[0])
    elif key == 'stamp' and len(lines) > 1:
        # G-20261217-GBL-FB-3 (CEO T-03, Dec 17): GBL stamp link above the "See more" fold:
        # line 2 = the approved fact + "#ad ... (affiliate link): <link>", then the 1-or-2 ask, follow line, AI label, hashtags.
        lines.insert(1, blines[1] + ' ' + blines[0])
    else:
        lines[at:at] = blines
    out = '\n'.join(lines + tail)
    if supp:
        out = '#ad ' + out
        if not out.rstrip().endswith(EDU):
            out = out.rstrip() + '\n' + EDU
    return out

# PAUSED 2026-12-18 by the CEO (T-07): D-109 (David Dec 18 8:24 PM) bans product/#ad/affiliate links in MSL/GBL feed
# captions from Dec 19; the product goes only inside the keyword DM. Items dated >= D109 are never touched.
D109 = '2026-12-19'
q = json.load(open(os.path.join(ROOT, 'queue.json')))
n = 0
for it in q:
    pl = it.get('platforms') or {}
    if it.get('page') not in ('MSL', 'GBL') or 'facebook' not in pl or (it.get('date') or '') < day:
        continue
    if (it.get('date') or '') >= D109:
        continue  # D-109 pause (CEO T-07)
    if str(pl['facebook']).startswith(('ok', 'skip', 'posted')) or it.get('ad') or it.get('affiliate'):
        continue
    if 'affiliate link' in (it.get('caption') or ''):
        continue
    key = product(it)
    it['caption'] = add_block(it['caption'], key)
    it['ad'] = True
    it['affiliate'] = True
    it['fb_product'] = key
    it.setdefault('history', []).append(f"{datetime.datetime.now(ZoneInfo('America/New_York')):%Y-%m-%d %H:%M} D-097 fb_links: {key} link added to caption")
    n += 1
    print(f"{it['id']} {it['date']} {it['slot']} -> {key}")
if WRITE and n:
    json.dump(q, open(os.path.join(ROOT, 'queue.json'), 'w'), indent=1)
print(f"{n} Facebook item(s) {'updated' if WRITE else 'would be updated (dry run)'}")
