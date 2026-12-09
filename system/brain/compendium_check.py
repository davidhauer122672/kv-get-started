#!/usr/bin/env python3
"""compendium_check.py - keeps COMPENDIUM.md (living document, D-019) in sync with the Brain.
Fails (exit 1) when an APPROVED decision in governance.md, or a skill folder in .claude/skills/, is not named in the
Compendium, or when the header version has no Changelog row. Run before every push and in the morning/evening runs."""
import os, re, sys
B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(B))
comp = open(os.path.join(B, 'COMPENDIUM.md'), encoding='utf-8').read()
gov = open(os.path.join(B, 'governance.md'), encoding='utf-8').read()
missing = []
for row in gov.splitlines():
    m = re.match(r'\|\s*(D-\d{3})\s*\|', row)
    if m and 'APPROVED' in row and m.group(1) not in comp: missing.append(f'decision {m.group(1)}')
sk = os.path.join(ROOT, '.claude', 'skills')
for name in sorted(os.listdir(sk)) if os.path.isdir(sk) else []:
    if os.path.isfile(os.path.join(sk, name, 'SKILL.md')) and name not in comp: missing.append(f'skill {name}')
v = re.search(r'COMPENDIUM \(v([\d.]+)', comp)
if not v or not re.search(r'^\|\s*' + re.escape(v.group(1)) + r'\s*\|', comp, re.M): missing.append('changelog row for header version')
for m in missing: print('OUT OF SYNC:', m)
print('compendium in sync' if not missing else f'{len(missing)} gap(s): update COMPENDIUM.md, bump version, add changelog row')
sys.exit(1 if missing else 0)
