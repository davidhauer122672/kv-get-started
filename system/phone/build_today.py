"""Build David's private phone schedule page (D-096-PHONE-1) from queue.json.

Usage: python3 system/phone/build_today.py [YYYY-MM-DD] [out.html]
Default date = today in New York; default out = /tmp/phone_today.html.
The Brain morning run builds it and republishes the artifact named in system/phone/ARTIFACT.md
(publish_files with that slug and the live base_version). Data is embedded: artifact pages cannot fetch.
"""
import json, os, sys, html, datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
day = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d')
out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/phone_today.html'

PAGES = {'MSL': 'Mind & Sleep Lab', 'GBL': 'Glow & Brow Lab', 'CEC': 'Calm Evening Club', 'NT': 'Nubbin & Tock'}
q = json.load(open(os.path.join(ROOT, 'queue.json')))
rows = []
for x in q:
    if x.get('date') != day:
        continue
    plats = x.get('platforms') or {}
    rows.append({
        'id': x.get('id', ''), 'slot': x.get('slot', ''), 'page': PAGES.get(x.get('page'), x.get('page', '')),
        'channel': x.get('channel', ''), 'funnel': x.get('funnel', ''), 'keyword': x.get('keyword') or '',
        'title': x.get('title') or '', 'caption': x.get('caption') or '',
        'status': ', '.join(f'{k}: {v}' for k, v in plats.items()) or 'not set',
        'done': bool(plats) and all(str(v).startswith(('posted', 'sent', 'done', 'published')) for v in plats.values()),
        'hold': any('hold' in str(v) or 'block' in str(v).lower() for v in plats.values()),
        'ai': bool(x.get('ai_disclosure') or x.get('is_ai_generated')),
        'video': x.get('video_url_alt') or x.get('video_url') or '',
    })
rows.sort(key=lambda r: (r['slot'], r['page'], r['channel']))
made = datetime.datetime.now(ZoneInfo('America/New_York')).strftime('%b %d, %I:%M %p ET')
data = json.dumps(rows).replace('</', '<\\/')
label = datetime.date.fromisoformat(day).strftime('%A, %B %d')

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Today's posts</title>
<meta name="claude:search" content="A phone-friendly posting schedule for one day. Each row shows the time, page, channel, status and caption of a planned social video, with a link to the video and a copy-caption button. Filters show one page or only what is still pending.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0b0b0b);--ink:light-dark(#111,#f2f2f2);--mute:light-dark(#555,#aaa);--mint:#b8f5d0;--line:light-dark(#e6e6e6,#262626);--hot:light-dark(#0a7a3e,#b8f5d0)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}}
h1,h2,.n{{font-family:'Space Grotesk',system-ui,sans-serif}}
button{{font:600 15px Inter,system-ui,sans-serif;min-height:44px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer}}
button:focus-visible,a:focus-visible{{outline:3px solid var(--hot);outline-offset:2px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<style>
header{{background:var(--mint);color:#0b0b0b;padding:20px 16px 18px}}
header div{{max-width:760px;margin:0 auto;display:flex;gap:16px;align-items:end;justify-content:space-between;flex-wrap:wrap}}
h1{{margin:0;font-size:34px;line-height:1.05}}
header p{{margin:4px 0 0;font-size:14px}}
.n{{font-size:44px;line-height:1;font-weight:700;text-align:right}}.n small{{display:block;font:600 13px Inter,sans-serif}}
nav{{max-width:760px;margin:0 auto;padding:12px 16px;display:flex;gap:8px;overflow-x:auto}}
nav button{{flex:none}}nav button[aria-pressed=true]{{background:var(--ink);color:var(--bg)}}
</style>
<header><div><div><h1>Today's posts</h1><p>{html.escape(label)} · updated {html.escape(made)}</p></div>
<div class="n"><span id="left"></span><small>still to go</small></div></div></header>
<nav id="f"></nav>
<style>
main{{max-width:760px;margin:0 auto;padding:0 16px 40px}}
article{{border-top:1px solid var(--line);padding:14px 0}}
.top{{display:flex;gap:12px;align-items:baseline;flex-wrap:wrap}}
.t{{font:700 22px 'Space Grotesk',sans-serif}}.pg{{font-weight:600}}.ch{{color:var(--mute)}}
.st{{font-size:13px;padding:2px 8px;border-radius:99px;background:var(--line)}}.st.ok{{background:var(--mint);color:#0b0b0b}}.st.hold{{background:#ffd6d6;color:#600}}
.cap{{white-space:pre-wrap;margin:8px 0;color:var(--mute);font-size:15px;max-height:7.5em;overflow:hidden}}
.cap.open{{max-height:none}}
.act{{display:flex;gap:8px;flex-wrap:wrap}}.act a{{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:10px;background:var(--ink);color:var(--bg);text-decoration:none;font-weight:600}}
.empty{{padding:40px 0;color:var(--mute)}}
</style>
<main id="list"></main>
<script>
{{
const rows={data};
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
const pages=['All','Still to go',...new Set(rows.map(r=>r.page))];
let pick='All';
try{{pick=localStorage.getItem('pf')||'All'}}catch(e){{}}
if(!pages.includes(pick))pick='All';
const f=document.getElementById('f'),list=document.getElementById('list');
document.getElementById('left').textContent=rows.filter(r=>!r.done&&!r.hold).length;
function draw(){{
  f.innerHTML=pages.map(p=>`<button aria-pressed="${{p===pick}}" data-p="${{esc(p)}}">${{esc(p)}}</button>`).join('');
  const show=rows.filter(r=>pick==='All'||(pick==='Still to go'?!r.done&&!r.hold:r.page===pick));
  list.innerHTML=show.length?show.map((r,i)=>`<article>
   <div class="top"><span class="t">${{esc(r.slot)}}</span><span class="pg">${{esc(r.page)}}</span><span class="ch">${{esc(r.channel)}} · ${{esc(r.funnel)}}${{r.keyword?' · '+esc(r.keyword):''}}</span>
   <span class="st ${{r.done?'ok':r.hold?'hold':''}}">${{esc(r.status)}}</span></div>
   ${{r.title?`<div><b>${{esc(r.title)}}</b></div>`:''}}
   <div class="cap" id="c${{i}}">${{esc(r.caption)}}</div>
   <div class="act">${{r.video?`<a href="${{esc(r.video)}}" target="_blank" rel="noopener">Watch</a>`:''}}
   <button data-c="${{rows.indexOf(r)}}">Copy caption</button><button data-m="c${{i}}">More</button>
   <span class="ch">${{esc(r.id)}}${{r.ai?' · AI label on':''}}</span></div></article>`).join(''):'<p class="empty">Nothing planned for this view.</p>';
}}
f.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;pick=b.dataset.p;try{{localStorage.setItem('pf',pick)}}catch(x){{}}draw()}});
list.addEventListener('click',async e=>{{const b=e.target.closest('button');if(!b)return;
  if(b.dataset.m){{const c=document.getElementById(b.dataset.m);c.classList.toggle('open');b.textContent=c.classList.contains('open')?'Less':'More';return}}
  try{{await navigator.clipboard.writeText(rows[b.dataset.c].caption);b.textContent='Copied'}}catch(x){{b.textContent='Copy blocked'}}
  setTimeout(()=>b.textContent='Copy caption',1500)}});
draw();
}}
</script></body></html>"""
open(out, 'w').write(page)
print(f'{day}: {len(rows)} posts -> {out}')
