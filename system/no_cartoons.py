#!/usr/bin/env python3
"""no_cartoons.py - D-134 and D-135 (David, Dec 27 2026): no cartoons on any channel. One place for the words and the stop.
Allowed: realistic people or real objects, and ONE live animation look, the one of GBL_A01 "Brow Habit Choices" (200,714 views):
two lifelike furry eyebrow characters in a real-looking pink vanity room. Only on Glow & Brow Lab, never on Facebook. Description
and prompt: system/agency/LIVE_ANIMATION.md. A video of that kind says "style": "live_animation" in its queue item, prompt packet or
renderer config. Used by prompt_audit.py, qa_check.py, formats_check.py and the comparison renderers."""
import re, sys
SINCE = '2026-12-27'  # items dated before this were made before the rule and are left as they are
WORDS = r'\b(cartoons?|cartoonish|pixar|disney[- ]style|anime|claymation|clay (?:figures?|characters?|animation|style)|3d[- ]animated|animated (?:two-character|characters?|\'n foods|food)|(?:illustrated|drawn|cute|stylised|stylized) (?:\w+ ){0,2}characters?|(?:brow|brain|food|eyebrow) characters?|characters? with big eyes|big cartoon eyes|plush characters?)\b'
RX = re.compile(WORDS, re.I)
LIVE = 'live_animation'
# Still blocked inside a live animation prompt: other looks and any character that is not an eyebrow.
LIVE_BLOCK = r'\b(cartoons?|cartoonish|pixar|disney[- ]style|anime|claymation|clay (?:figures?|characters?|animation|style)|illustrated|drawn|flat colou?rs?|(?:brain|food|fruit|organ|plush) characters?|brains? with|food with (?:a )?faces?)\b'
def is_cartoon_format(e):
    """A formats_library.json entry whose format is a cartoon."""
    return bool(e.get('cartoon')) or bool(RX.search(str(e.get('format') or '')))
def is_live_animation(d):
    """True for a queue item, prompt packet or config of the one allowed look, on an allowed channel."""
    if not isinstance(d, dict) or d.get('style') != LIVE or d.get('page') not in ('GBL', 'glow'): return False
    places = d.get('platforms') or d.get('channels') or d.get('channel') or []
    places = [places] if isinstance(places, str) else list(places)
    return not any('facebook' in str(x).lower() for x in places)
def require_realistic(cfg=None):
    """Renderers call this: they run only for realistic clips or for the one allowed live animation look."""
    if isinstance(cfg, dict) and (cfg.get('style') == 'realistic' or is_live_animation(cfg)): return
    sys.exit('STOP (D-134, D-135): no cartoons on any channel. Clips with realistic people or real objects: add "style": "realistic". '
             'The Glow & Brow Lab eyebrow look (system/agency/LIVE_ANIMATION.md): add "style": "live_animation", "page": "GBL" and no Facebook.')
