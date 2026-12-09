#!/usr/bin/env python3
"""known_index.py - dedupe gate for intake (David, Dec 8: never re-upload repeat knowledge).
Lists every reference reel the Brain already holds (formats_library.json + sources/SRC-*.json).
Usage: python3 system/brain/known_index.py                 -> count of known reels
       python3 system/brain/known_index.py CODE [CODE ...]  -> KNOWN/NEW per Instagram shortcode (or URL)"""
import glob, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(B))
files = [os.path.join(ROOT, 'system', 'formats_library.json')] + glob.glob(os.path.join(B, 'sources', 'SRC-*.json'))
text = ''.join(open(f, encoding='utf-8').read() for f in files)
known = set(re.findall(r'instagram\.com/(?:p|reel|reels)/([A-Za-z0-9_-]{9,12})', text)) | set(re.findall(r'"ig":\s*"([A-Za-z0-9_-]{9,12})"', text))
args = sys.argv[1:]
if not args: print(len(known), 'known reels'); sys.exit(0)
for a in args:
    m = re.search(r'([A-Za-z0-9_-]{9,12})/?$', a.rstrip('/')); c = m.group(1) if m else a
    print(('KNOWN ' if c in known else 'NEW   ') + c)
