#!/usr/bin/env python3
"""Builds SRC-001 (NAD+ DFY Script Library, Dec 6/7) into sources/SRC-001.json and adds its refs to
formats_library.json section "nad_dfy". Post dates are decoded from the Instagram shortcode (exact, UTC)."""
import json, os, datetime as dt
H = os.path.dirname(os.path.abspath(__file__)); SYS = os.path.abspath(os.path.join(H, '..', '..'))
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def posted(code):
    n = 0
    for ch in code: n = n * 64 + A.index(ch)
    return dt.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, dt.timezone.utc).date()
CAP = dt.date(2026, 12, 8)
# ref, section, vid, funnel, shape, persona, concept, hook (theirs - structure only, never reuse words), secs, cta, likes, comments, account
R = [
("DLvgcBxvSku","S1",1,"top","2 clips transformation","couple","same gym mirror, before -> after hard cut","You disappear for a year then post a story",7,"ENERGY","1.2M","5.3K","fatgirlfedup"),
("DNJlNaAsRfY","S1",2,"top","2 clips transformation","couple","lift mirror -> gym mirror","Just watch and see",12,"ENERGY","33.6K","493","thejefferiesfam_"),
("DftKmXyC2sD","S1",3,"top","one shot","female","doorway outfit swap, daughter styles her","My daughter turning me into her",15,"GLOW","453.0K","3.5K","aylenpark"),
("DfskZQpTIHE","S1",4,"middle","2 clips transformation","female","same gym, same move, two years apart","Age 51 how it started / Age 53 how it's going",19,"ENERGY","3.8K","318","itsmariana_beautyy"),
("DePl9nYqGlW","S1",5,"middle","2 clips transformation","couple","same gym one year apart, arms","Stronger than ever because I did these 4 things",15,"ENERGY","47.4K","547","meggafitness_ifbbelitepro"),
("DfuzUasp5W2","S1",6,"middle","2 clips transformation","female","before -> gym mirror after","One year ago at (age) -> (age+1). Here's what you should know",8,"ENERGY","33.3K","1.5K","marygbfit"),
("DekvSY4vitC","S1",7,"bottom","one shot","female","dancing at home","I'm (age) but my body acts 45",12,"ENERGY","34.5K","3.4K","nana.shades"),
("DgjZEBlxMVV","S1",8,"bottom","2 clips transformation","female","same selfie angle, skin before/after","I stopped fighting my age and went from this to this",10,"GLOW","256","1.0K","dermainfuse.co"),
("DgDJAGVxBJL","S2",3,"bottom","one shot","male","close-up at event backdrop","People expected me to fade into the background",13,"ENERGY","3.2K","210","livinglikerc.fit"),
("DgFyvzPxaU-","S2",4,"bottom","one shot","male","porch with coffee","If coffee was the answer, everyone would feel like this",13,"ENERGY","4.6K","387","livinglikerc.fit"),
("DgDfvh1K6TW","S2",5,"middle","cut reference list","male","one spot, kettlebell moves, label per move","The best thing you can do is give yourself 20 mins",26,"ENERGY","10.5K","3.0K","jeremyfunctionalfit"),
("DgIBHwoDOGn","S2",6,"top","one shot","male","kitchen with coffee, relatable text","Being (age) is WILD",5,"ENERGY","6.9K","369","ricksrelatablelife"),
("DfmFFvmAWTD","S2",7,"top","one shot","couple","couple dancing in kitchen","My husband after (years) years together",None,"ENERGY","173K","2.7K","asadanielheedman"),
("Dfv1xG9JG5j","S2",7,"top","text source","couple","(text source for S2 VID7)","My husband after (years) years together",None,"ENERGY","60.5K","1.5K","naturally.well.co"),
("DctJIpfN3ax","S2",8,"top","one shot","couple","couple dancing in living room","My husband after (years) years together",63,"ENERGY","130K","7.6K","timtoksherry"),
("DSSQMddDbnE","S2",9,"top","one shot","couple","Christmas couple dance","My husband after (years) years together",62,"ENERGY","15.1K","992","timtoksherry"),
("DFIgBVlu-qo","S3",1,"middle","list over B-roll","female","dumbbell moves at home behind snack list","5 snacks I eat on repeat to stay fit at (age)",7,"ENERGY","26.5K","1.3K","fitnutfitness"),
("DAJXESRu0Yt","S3",2,"middle","Q&A 3 clips","female","group fitness class","How do I achieve toned arms?",11,"ENERGY","62.1K","3.9K","fitnutfitness"),
("DgNzouytnl-","S3",3,"middle","cut reference list","female","3 chair/kitchen moves with labels","3 exercises every woman over 50 should be doing",37,"ENERGY","17.9K","152","petragenco"),
("DfAeUdohjdu","S3",5,"middle","cut reference list","female","daily walk then push-ups, heel raises, sit-to-stands","After 50, if you go for a walk every day",44,"ENERGY","26.2K","844","_growithrow"),
("Df4uhcmE7bN","S3",6,"bottom","habits list 2-3 clips","female","floor exercises at home","I'm (age). 5 habits that keep me strong at home",12,"ENERGY","18.9K","624","ange.lacross74"),
("DgX8Rl1hcDN","S5",1,"top","one shot","female","walking outside at night","My skin still looking like a filter with zero makeup",10,"GLOW","4.4K","6.8K",""),
("DehRMsbphVc","S5",2,"top","one shot","female","bathroom selfie, skincare routine","POV: you're too tired for skincare at (age)",17,"GLOW","143.1K","567",""),
("DeZxDK6AuBA","S5",3,"top","one shot","female","hallway clip filmed by daughter","I don't worry about aging because this is my mom at (age)",11,"GLOW","80.8K","509",""),
("Dgi5Ho3os6P","S5",4,"middle","2 clips","female","close-up face","People told me to get Botox, fillers... but",14,"GLOW","770","1.3K",""),
("DgcKq9asfZ2","S5",5,"middle","2 clips","female","selfie before/after products","My face in my 50s when I was using 7 products",8,"GLOW","689","550",""),
("DgFcBiyxz9n","S5",6,"middle","one shot","female","close selfie listing treatments","I'm (age). Here are the wrinkle treatments I swear by",7,"GLOW","3.9K","10.9K",""),
("DgQ5DDHvV6E","S5",7,"middle","2 clips","female","side close-up -> selfie","My skin when my energy was gone -> after",12,"GLOW","1.7K","3.8K",""),
("DgVEinLIcVG","S5",8,"middle","carousel (clip + 5 recipe slides)","female","intro clip + recipe slides","If you're new here, I'm (name)",None,"GLOW","5.3K","16.3K",""),
("DgJQK84gK-T","S5",9,"middle","one shot","female","kitchen counter, face in ice water","What I do every morning at (age)",14,"GLOW","7.6K","463",""),
("De4Ogb0gRI-","S5",10,"middle","recipe clips","female","juicing ingredients in kitchen","My version of skincare at (age)",39,"GLOW","244.9K","5.8K",""),
("DgDrzG-BiF3","S5",11,"middle","5 clips story","female","before-story clips -> me now","Me in 2025 wondering if small changes could help",16,"GLOW","1.2K","2.7K",""),
("De_-8yFBi_n","S5",12,"bottom","one shot + photos","female","single shot + before/after photo pairs","We are aging backwards",9,"GLOW","","6.7K",""),
("DgTiOiFFccL","S5",13,"bottom","photo carousel","female","4-5 photo slides","My under-eyes at (age)",None,"GLOW","3.6K","3.7K",""),
("DgQS__dBUvQ","S5",14,"bottom","one shot","female","couch, guessed-age pop-ups","Guess my age -> (age)",11,"GLOW","12.4K","516",""),
("DfpVFyuBfGX","S6",1,"top","one shot","female","in bed, lines of text appear","After 55, you cannot: (list)",16,"ENERGY","28.3K","753",""),
("DgVQfS1hLgW","S6",2,"top","one shot","female","walking down the street","I'm not trying to look 30. This is what (age) can look like",9,"GLOW","14.4K","847",""),
("DdVEWt6MSnm","S6",3,"top","2-3 clips","female","morning on front porch","Nobody warned us our 50s might be the beginning",23,"ENERGY","53.9K","674",""),
("DgSrz_eIoYo","S6",4,"top","nostalgia recreate","female","recreated dance + era clips","When someone asks how old are you -> THIS OLD",22,"FOLLOW","162.1K","2.5K",""),
("Df72IY4P6Wx","S6",5,"top","one shot","female","cooking in kitchen","Being a woman over 50 is hard because you never know if it's hormones",11,"FOLLOW","140.8K","1.6K",""),
("DgjDH57MzMH","S6",7,"top","one shot","female","dancing in living room","Realizing being over 50 with the kids grown",11,"FOLLOW","64.2K","686",""),
("Df2ctNuvpnX","S6",8,"top","one shot","female","dancing at home","Someone told me to act my age",35,"ENERGY","15.5K","636",""),
("DgPmp6CtQTw","S6",9,"top","one shot","female + 2 adult sons","evening event, three people","The only thing that gives away my age is my kids",7,"ENERGY","20.9K","336",""),
]
def n(v):
    v = str(v).replace(',', '')
    if not v: return 0
    m = {'K': 1e3, 'M': 1e6}.get(v[-1], 1); return float(v.rstrip('KM')) * m
refs = []
for code, sec, vid, fun, shape, who, concept, hook, secs, cta, likes, com, acct in R:
    p = posted(code); L, C = n(likes), n(com)
    refs.append(dict(id=f"N{sec[1]}{vid:02d}" + ("t" if shape == 'text source' else ""), url=f"https://www.instagram.com/p/{code}/",
        section=sec, vid=vid, funnel=fun, shape=shape, persona=who, concept=concept, their_hook=hook, secs=secs, cta=cta,
        likes=likes, comments=com, account=acct, posted=p.isoformat(), age_days=(CAP - p).days,
        comment_ratio=round(C / L, 2) if L else None, comment_magnet=bool(L and C / L >= 0.5) or (not L and C >= 1000)))
src = dict(id="SRC-001", title="NAD+ DFY Script Library (Dec 6/7)", received="2026-12-08", from_="David",
    url="https://docs.google.com/document/d/14eqgUDsdeTaFbPLyzUmZOBlapGEJzYi6tHKunKq34Xk/edit?tab=t.0",
    keywords=["ENERGY", "GLOW"], refs=refs, unique_refs=len({r['url'] for r in refs}))
json.dump(src, open(os.path.join(H, 'SRC-001.json'), 'w'), indent=1, ensure_ascii=False)
# formats library section (tiering by formats_check.py rules; likes >= 100K => views >= 1M, the conservative floor)
lib_p = os.path.join(SYS, 'formats_library.json'); lib = json.load(open(lib_p))
sec = []
for r in refs:
    if r['shape'] == 'text source': continue
    L = n(r['likes'])
    page = 'GBL' if r['cta'] == 'GLOW' else 'MSL'
    sec.append(dict(id=r['id'], account=r['account'] or 'n/a', age=f"{r['age_days']}d", outlier="unknown",
        views=("1M+ (est. from %s likes)" % r['likes']) if L >= 1e5 else ("unknown (%s likes)" % (r['likes'] or 'n/a')),
        url=r['url'], hook=r['their_hook'], cta=("Comment " + r['cta']) if r['cta'] != 'FOLLOW' else 'Follow (no product)',
        category='health' if page == 'MSL' else 'beauty', page=page, format=f"DFY {r['shape']}: {r['concept']}",
        likes=r['likes'], comments=r['comments'], recipe="brain/nad_upgrade.md", bucket="NAD+ DFY (SRC-001)", captured="2026-12-08", funnel=r['funnel'],
        comment_magnet=r['comment_magnet']))
lib['sections']['nad_dfy'] = sec
json.dump(lib, open(lib_p, 'w'), indent=1, ensure_ascii=False)
print(len(refs), 'refs;', src['unique_refs'], 'unique;', len(sec), 'format entries written')
