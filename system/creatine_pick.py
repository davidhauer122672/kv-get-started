#!/usr/bin/env python3
"""D-085: pick the health channel for today's one Linda creatine post (random, fixed per date so every run agrees).
Usage: python3 system/creatine_pick.py [YYYY-MM-DD]   -> prints page channel slot_rule"""
import random, sys, datetime
d = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
CH = [('MSL', 'instagram'), ('MSL', 'facebook'), ('CEC', 'facebook')]  # health channels where a product may be sold (Part 7)
r = random.Random('D-085-' + d)
page, ch = r.choice(CH)
if page == 'CEC' and int(d[-2:]) % 2 == 0:  # CEC already has its bottom post on even dates (G4 1-in-5 limit)
    page, ch = r.choice(CH[:2])
print(page, ch, 'replaces one top/middle post on that channel (grid unchanged)')
