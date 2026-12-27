#!/usr/bin/env python3
"""no_cartoons.py - D-134 (David, Dec 27 2026): no new cartoons on any channel. One place for the words and the stop.
Used by prompt_audit.py, qa_check.py, formats_check.py and the comparison renderers. Realistic people or real objects are fine."""
import re, sys
SINCE = '2026-12-27'  # items dated before this were made before the rule and are left as they are
WORDS = r'\b(cartoons?|cartoonish|pixar|disney[- ]style|anime|claymation|clay (?:figures?|characters?|animation|style)|3d[- ]animated|animated (?:two-character|characters?|\'n foods|food)|(?:illustrated|drawn|cute|stylised|stylized) (?:\w+ ){0,2}characters?|(?:brow|brain|food|eyebrow) characters?|characters? with big eyes|big cartoon eyes|plush characters?)\b'
RX = re.compile(WORDS, re.I)
def is_cartoon_format(e):
    """A formats_library.json entry whose format is a cartoon."""
    return bool(e.get('cartoon')) or bool(RX.search(str(e.get('format') or '')))
def require_realistic(cfg=None):
    """Renderers call this: they run only when the config says the clips show realistic people or real objects."""
    if not (isinstance(cfg, dict) and cfg.get('style') == 'realistic'):
        sys.exit('STOP (D-134): no new cartoons on any channel. If every clip shows realistic people or real objects, add "style": "realistic" to the config.')
