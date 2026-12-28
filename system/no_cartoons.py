#!/usr/bin/env python3
"""no_cartoons.py - D-134, D-135 and D-137 (David, Dec 27 and 28 2026): no 2-D cartoons. One place for the words and the stop.
Allowed: realistic people or real objects, and two lifelike 3-D animated looks:
  brain characters (MSL_X22, MSL_A01) on Mind & Sleep Lab, Facebook included;
  furry eyebrow characters (GBL_A01) on Glow & Brow Lab, not on Facebook (David has not named that one).
Description and prompts: system/agency/LIVE_ANIMATION.md. Such a video says "style": "live_animation" in its queue item, prompt
packet or renderer config. Used by prompt_audit.py, qa_check.py, formats_check.py and the comparison renderers."""
import re, sys
SINCE = '2026-12-27'  # items dated before this were made before the rule and are left as they are
WORDS = r'\b(cartoons?|cartoonish|pixar|disney[- ]style|anime|claymation|clay (?:figures?|characters?|animation|style)|3d[- ]animated|animated (?:two-character|characters?|\'n foods|food)|(?:illustrated|drawn|cute|stylised|stylized) (?:\w+ ){0,2}characters?|(?:brow|brain|food|eyebrow) characters?|characters? with big eyes|big cartoon eyes|plush characters?)\b'
RX = re.compile(WORDS, re.I)
LIVE = 'live_animation'
PAGES = {'GBL': 'eyebrow', 'glow': 'eyebrow', 'MSL': 'brain', 'sleep': 'brain'}  # which character each page may use
SHOWS = {'eyebrow': r'\beyebrows?\b', 'brain': r'\bbrains?\b'}
# Still blocked inside a live animation prompt: 2-D looks, studio names and every other character.
LIVE_BLOCK = r'\b(2-?d|cartoons?|cartoonish|pixar|disney[- ]style|anime|claymation|clay (?:figures?|characters?|animation|style)|illustrated|drawn|flat colou?rs?|(?:food|fruit|organ|plush) characters?|food with (?:a )?faces?)\b'
OTHER = {'eyebrow': r'\b(?:brain characters?|brains? with)\b', 'brain': r'\b(?:eye)?brow characters?\b'}
def character(d):
    """'brain' or 'eyebrow': the only animated character this page may show, or None."""
    return PAGES.get(d.get('page')) if isinstance(d, dict) else None
def is_cartoon_format(e):
    """A formats_library.json entry whose format is a cartoon."""
    return bool(e.get('cartoon')) or bool(RX.search(str(e.get('format') or '')))
def is_live_animation(d):
    """True for a queue item, prompt packet or config of an allowed 3-D look, on an allowed channel."""
    who = character(d)
    if not who or d.get('style') != LIVE: return False
    places = d.get('platforms') or d.get('channels') or d.get('channel') or []
    places = [places] if isinstance(places, str) else list(places)
    return who == 'brain' or not any('facebook' in str(x).lower() for x in places)
def require_realistic(cfg=None):
    """Renderers call this: they run only for realistic clips or for an allowed 3-D look."""
    if isinstance(cfg, dict) and (cfg.get('style') == 'realistic' or is_live_animation(cfg)): return
    sys.exit('STOP (D-134, D-137): no 2-D cartoons. Clips with realistic people or real objects: add "style": "realistic". '
             'The 3-D brain (page MSL) or eyebrow (page GBL, not Facebook) characters of system/agency/LIVE_ANIMATION.md: add "style": "live_animation" and "page".')
