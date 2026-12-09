#!/usr/bin/env python3
"""SRC-002 build: "Eyebrow Stamp Winning Content - December 2026" (Google Doc, David, Dec 8 2026).
Writes system/brain/sources/SRC-002.json and adds/updates entries in system/formats_library.json
(beauty B13-B16, transplant T04-T09; annotates existing B02 and T01). Idempotent: re-running replaces SRC-002 rows.
Post dates are decoded from each Instagram shortcode (same method as src001_build.py)."""
import json, os, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', '..', 'formats_library.json')
CAPTURED = '2026-12-08'
DOC = 'https://docs.google.com/document/d/14sJRCI-TXJUDeOjt2prUeE9ZucihgFmjhYq-GJckqfY/edit?tab=t.0'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'

def posted(code):
    n = 0
    for ch in code: n = n * 64 + A.index(ch)
    return dt.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, dt.timezone.utc).date()

def age(code):
    return f"{(dt.date.fromisoformat(CAPTURED) - posted(code)).days}d" if code else None

# The doc's 5 "winning videos" (no view counts in the doc) and 7 hooks (views given).
VIDEOS = [
    dict(id='B13', src='V1', name='Quick Demo Stitch', length='6 s, 4 scenes', code=None,
         drive='https://drive.google.com/file/d/1gYZZmVBcP5saNVMkms-b-zOJPjvw1dX5/view',
         beats='powder press -> print on back of hand -> stamp lifts showing brow shape -> woman 1 stamps -> woman 2 stamps -> reaction'),
    dict(id='B02', src='V2', name='Holiday Store Approach', length='20 s, 4 scenes', code='DgLqXSYS6cw', existing=True,
         beats='store: stamp held up behind shopper -> press -> reaction; shopper 2 same; kit open; print on hand'),
    dict(id='B14', src='V3', name='Car POV', length='7 s, 1 continuous shot', code=None,
         drive='https://drive.google.com/file/d/1YYLqdp5s0Wy_OFryhEfk6EdGIb1oHPsy/view',
         beats='in car: points at thin brow, stamp in hand -> press -> lift, brow filled -> talks to camera'),
    dict(id='B15', src='V4', name='Store Run + Car Try-On', length='10 s, 4 scenes', code='Da6mjcqsGxk',
         beats='store gasp at shelf -> hand over mouth -> box grabbed -> box to camera -> car: stamp on brow -> lift -> filled -> reaction'),
    dict(id='B16', src='V5', name='Store Find Stitch', length='17 s, 9 scenes', code='DeFMXx9tIdD',
         beats='store spot + gasp -> kits on shelf -> kit in basket -> powder press -> print on hand -> press on brow -> filled -> kit into handbag'),
]
HOOKS = [
    dict(id='T04', src='H1', name='The Problem vs The Solution', views='13M', speed='1 day', code='DgKgHS8PD3H', length='4 s hook of 18 s',
         text_pattern='"The problem <emoji>" -> "Vs..." -> "The solution <emoji>"', what='over-the-top version of the problem, then Vs..., product solves it'),
    dict(id='T05', src='H2', name='The Skeptical Partner (doc: Angry Partner)', views='11.3M', speed='1 day', code='DgNhr4lR0Yu', length='4 s hook of 12 s',
         text_pattern='no text; the reaction is the hook', what='partner objects, then the reveal wins him over',
         adapted='consent-safe: the woman asks for the stamp; partner is doubtful (never furious, never a stranger touching someone)'),
    dict(id='T06', src='H3', name='The Prototype vs The Final Product', views='10M', speed='1 day', code='DgODjrWBPdq', length='5 s hook of 15 s',
         text_pattern='"The Prototype <emoji>:" -> "Vs..." -> "The Final Product <emoji>" (also The Concept / The Idea)',
         what='homemade prototype fails, then the real product; most repeated format on the tracker (5 of 40)'),
    dict(id='T07', src='H4', name="Don't Let Them See This", views='8.9M', speed='1 day', code='DgN0h8dNl9T', length='4 s hook of 17 s',
         text_pattern='"DON\'T let a <audience> see this...<emoji>"', what='calls out one audience; drives tags and sends'),
    dict(id='T01', src='H5', name='Back Then vs Now', views='15.4M', speed='2 days', code='DgExViQzWHe', length='4 s hook of 15 s', existing=True,
         text_pattern='"<thing> back then <emoji>" -> "Vs..." -> "<thing> in 2026 <emoji>"', what='public fail of the old way, then the 2026 version'),
    dict(id='T08', src='H6', name='Stop Buying Stupid Things', views='5M', speed='1 day', code='DgF0cbhJBrE', length='whole 6 s video',
         text_pattern='Partner: "Stop buying <thing>..." Me: <emoji>', what='partner complains, then ends up using it too (twist at the end)',
         adapted='no age in the line (rule: no invented personal ages); the twist shows the partner curious, labeled AI'),
    dict(id='T09', src='H7', name="The Best One Doesn't Exist", views='4.3M', speed='1 day', code='DgI0WE4tPyc', length='4 s hook of 18 s',
         text_pattern='"The best <thing> doesn\'t exist... <emoji>" + "10 min vs 10 sec" labels', what='split-screen race, old way vs product'),
]

def main():
    lib = json.load(open(LIB))
    secs = lib['sections']
    src = dict(id='SRC-002', title='Eyebrow Stamp Winning Content - December 2026', doc=DOC, received=CAPTURED, sender='David',
               drive_folder='https://drive.google.com/drive/folders/1y3llZKF7vocZzalIM7Plcas4SkuDeqDp',
               videos=[], hooks=[], captions_keyword='BROWS (doc uses BROW on screen; our live keyword is BROWS)')
    for v in VIDEOS:
        row = dict(v); row['posted'] = posted(v['code']).isoformat() if v['code'] else None; row['age_at_capture'] = age(v['code'])
        src['videos'].append(row)
        if v.get('existing'):
            for e in secs['beauty']:
                if e['id'] == v['id']: e['src002'] = f"SRC-002 {v['src']} '{v['name']}' ({v['length']}); skill ck-brow-stamp-videos"
            continue
        secs['beauty'] = [e for e in secs['beauty'] if e['id'] != v['id']]
        secs['beauty'].append(dict(
            id=v['id'], account='SRC-002 (course doc, account not named)', age=age(v['code']), outlier='', views='',
            url=f"https://www.instagram.com/p/{v['code']}/" if v['code'] else v.get('drive', ''),
            hook='(see skill ck-brow-stamp-videos; write fresh wording)', cta='Comment BROWS', category='beauty', page='GBL',
            format=f"brow stamp: {v['name']} ({v['length']})", recipe='skill ck-brow-stamp-videos ' + v['src'], bucket='SRC-002',
            captured=CAPTURED, beats=v['beats'],
            note='No view count in the doc: tier standard until David gives views or our own post rises (then own_proof).'))
    for h in HOOKS:
        row = dict(h); row['posted'] = posted(h['code']).isoformat(); row['age_at_capture'] = age(h['code'])
        src['hooks'].append(row)
        if h.get('existing'):
            for e in secs['transplant']:
                if e['id'] == h['id']:
                    e['src002'] = f"SRC-002 {h['src']} confirms (15.4M in 2 days); skill ck-vs-hooks"
                    e['age'] = age(h['code']); e['captured'] = CAPTURED
            continue
        secs['transplant'] = [e for e in secs['transplant'] if e['id'] != h['id']]
        secs['transplant'].append(dict(
            id=h['id'], account='SRC-002 (course hook tracker)', age=age(h['code']), outlier='', views=h['views'],
            url=f"https://www.instagram.com/p/{h['code']}/", hook=h['text_pattern'], cta='Comment BROWS (GBL) / page keyword',
            category='transplant', page='GBL', format=f"hook: {h['name']} ({h['length']})", recipe='skill ck-vs-hooks ' + h['src'],
            bucket='SRC-002', captured=CAPTURED, what=h['what'], adapted=h.get('adapted', '')))
    json.dump(src, open(os.path.join(HERE, 'SRC-002.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(lib, open(LIB, 'w'), indent=1, ensure_ascii=False)
    print('SRC-002 written;', len(VIDEOS), 'videos,', len(HOOKS), 'hooks')

if __name__ == '__main__':
    main()
