#!/usr/bin/env python3
"""pipeline.py - faceless pages production + hosting + posting queue.

Runs in the cloud workspace (it needs git push access to the media branch).
Media branch: github.com/davidhauer122672/kv-get-started, branch "media", folder v/.

Commands
  render  PLAN.json            Render every item in a day plan (compare23 / product18 / render23 / animated / broll / t1),
                               make upload copies, and print a summary.
  host    FILE.mp4 [...]       Copy files into the media branch, commit, push, print public URLs.
  queue   add ITEM.json        Run the QA gate (qa_check.py), then append a post to queue.json (see QUEUE FORMAT below).
  queue   due [--slot HH:MM]   Print queued posts whose slot time has come and are not posted yet (JSON).
  queue   done ID PLATFORM RESULT   Mark one platform of a post as posted (RESULT = id/url or "failed: ...").
  check   FILE.mp4             Print duration, size, resolution; fail if not 9:16 1080x1920 or over 3.8 MB upload copy.

PLAN FORMAT (one file per day): {"date": "YYYY-MM-DD", "items": [
   {"id": "GBL_A03", "page": "glow"|"sleep", "kind": "compare23"|"product18"|"render23"|"animated"|"broll"|"t1",
    "config": "path/to/config.json", "caption": "...", "keyword": "BROWS"|null, "ad": false,
    "ai_host": false, "slot": "08:47"}]}
QUEUE FORMAT (queue.json, list): {"id", "page", "video_url", "video_url_alt", "caption", "is_ai_generated": true,
   "ad": bool, "keyword", "date", "slot", "platforms": {"instagram": "pending"|"<result>", "facebook": ..., "youtube": ..., "tiktok": ...}}  (page "CEC": facebook only)
Facebook is posted directly (Windsor for MSL/GBL, Buffer for CEC).
"""
import json, os, subprocess, sys, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('MEDIA_REPO', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OWNER_REPO = 'davidhauer122672/kv-get-started'
BRANCH = 'media'
QUEUE = os.environ.get('POST_QUEUE', os.path.join(REPO, 'queue.json'))  # lives in the media branch so cloud runs can read it
RAW = f'https://raw.githubusercontent.com/{OWNER_REPO}/{BRANCH}/v/'
CDN = f'https://cdn.jsdelivr.net/gh/{OWNER_REPO}@{BRANCH}/v/'
RENDERERS = {'compare23': 'compare23.py', 'product18': 'product18.py', 'render23': 'render23.py', 'animated': 'animated_compare.py', 'broll': 'broll_text.py', 't1': 'transplant_t1.py', 'c1': 'comparison_c1.py', 'flow23': 'flow23.py', 'beats': 'beats_render.py'}

def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise SystemExit(f'FAILED: {" ".join(cmd)}\n{r.stdout}\n{r.stderr}')
    return r.stdout

def probe(path):
    out = sh(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration,size', '-of', 'json', path])
    j = json.loads(out)
    s = j['streams'][0]
    return dict(w=s['width'], h=s['height'], dur=float(j['format']['duration']), mb=int(j['format']['size']) / 1e6)

def upload_copy(src):
    """2-pass x264 copy under 3.8 MB (browser uploads); API uploads use it too."""
    info = probe(src)
    dst = src.replace('.mp4', '_up.mp4')
    if info['mb'] <= 3.8:
        shutil.copy(src, dst); return dst
    kbps = int((3.6 * 8e6 / info['dur'] - 96e3) / 1000)
    for p in (1, 2):
        cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{kbps}k', '-pass', str(p),
               '-passlogfile', '/tmp/x264pass']
        cmd += (['-an', '-f', 'mp4', '/dev/null'] if p == 1 else ['-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', dst])
        sh(cmd)
    return dst

def check(path):
    i = probe(path); ok = (i['w'], i['h']) == (1080, 1920) and 3 <= i['dur'] <= 90
    print(json.dumps({**i, 'ok_format': ok}))
    return ok

def render(plan_path):
    plan = json.load(open(plan_path)); done = []
    for it in plan['items']:
        script = os.path.join(HERE, RENDERERS[it['kind']])
        sh([sys.executable, script, it['config']])
        out = json.load(open(it['config']))['out']
        if not check(out):
            print(f'!! {it["id"]} failed the format check'); continue
        done.append({'id': it['id'], 'file': out, 'upload_copy': upload_copy(out)})
    print(json.dumps(done, indent=1))

def host(files):
    os.makedirs(os.path.join(REPO, 'v'), exist_ok=True)
    sh(['git', '-C', REPO, 'checkout', '-q', BRANCH])
    sync_pull()
    urls = {}
    for f in files:
        name = os.path.basename(f); shutil.copy(f, os.path.join(REPO, 'v', name))
        urls[name] = {'video_url': RAW + name, 'video_url_alt': CDN + name}
    git_sync(f'Add {len(files)} video(s)')
    print(json.dumps(urls, indent=1))

def git_sync(msg):
    sh(['git', '-C', REPO, 'add', '-A'])
    if subprocess.run(['git', '-C', REPO, 'diff', '--cached', '--quiet']).returncode == 0: return
    sh(['git', '-C', REPO, '-c', 'user.name=davidhauer122672', '-c', 'user.email=davidhauer122672@users.noreply.github.com',
        'commit', '-qm', msg + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'])
    for attempt in range(3):  # BMP: another run may have pushed meanwhile -> rebase and retry
        r = subprocess.run(['git', '-C', REPO, '-c', 'push.negotiate=true', 'push', '-q', 'origin', BRANCH], capture_output=True, text=True)
        if r.returncode == 0: return
        sync_pull()
    raise SystemExit('FAILED: git push after 3 attempts\n' + r.stderr)

def sync_pull():
    """Rebase local work onto origin/media (never a merge, never --depth: shallow pulls caused divergent-branch failures Dec 7)."""
    sh(['git', '-C', REPO, 'fetch', '-q', 'origin', BRANCH])
    stash = subprocess.run(['git', '-C', REPO, 'stash', '-q', '--include-untracked'], capture_output=True, text=True)
    sh(['git', '-C', REPO, '-c', 'user.name=davidhauer122672', '-c', 'user.email=davidhauer122672@users.noreply.github.com', 'rebase', '-q', f'origin/{BRANCH}'])
    if 'No local changes' not in (stash.stdout + stash.stderr):
        subprocess.run(['git', '-C', REPO, 'stash', 'pop', '-q'], capture_output=True, text=True)

def load_q():
    sh(['git', '-C', REPO, 'checkout', '-q', BRANCH]); sync_pull()
    return json.load(open(QUEUE)) if os.path.exists(QUEUE) else []

def save_q(q, msg='Update posting queue'):
    json.dump(q, open(QUEUE, 'w'), indent=1); git_sync(msg)

def queue(args):
    q = load_q()
    if args[0] == 'add':
        qa = subprocess.run([sys.executable, os.path.join(HERE, 'qa_check.py'), args[1]], capture_output=True, text=True)
        print(qa.stdout.strip())
        if qa.returncode != 0 and '--force' not in args:
            raise SystemExit(f'QA gate blocked {args[1]} (fix the ERRORs; --force only with David\'s OK)')
        item = json.load(open(args[1])); item.setdefault('platforms', {'facebook': 'pending'} if item.get('page') == 'CEC' else {'instagram': 'pending', 'facebook': 'pending', 'youtube': 'pending', 'tiktok': 'pending'})
        item.setdefault('is_ai_generated', True); q.append(item); save_q(q); print('queued', item['id'])
    elif args[0] == 'due':
        now = datetime.datetime.now()
        slot = args[2] if len(args) > 2 and args[1] == '--slot' else now.strftime('%H:%M')
        today = now.strftime('%Y-%m-%d')
        due = [i for i in q if (i['date'] < today or (i['date'] == today and i['slot'] <= slot)) and 'pending' in i['platforms'].values()]
        for i in due:  # G-20261217-MSL-FB-3 (CEO T-03): duplicate-post guard, shown to the runner with every due item
            if i['platforms'].get('facebook') == 'pending':
                i['_fb_retry_rule'] = ('Before ANY retry with video_url_alt after a timeout/error: read this Page\'s posts of the last 15 min '
                                       '(Windsor facebook_organic post_id, post_message, post_created_time). If a post with this caption '
                                       'already exists, mark facebook done with that post id and do NOT retry (Part 2.3, D-084).')
        print(json.dumps(due, indent=1))
    elif args[0] == 'done':
        _, pid, plat, result = args[:4]
        for i in q:
            if i['id'] == pid: i['platforms'][plat] = result
        save_q(q); print('updated', pid, plat)

if __name__ == '__main__':
    if len(sys.argv) < 2: print(__doc__); sys.exit(0)
    cmd, rest = sys.argv[1], sys.argv[2:]
    {'render': lambda: render(rest[0]), 'host': lambda: host(rest), 'queue': lambda: queue(rest), 'check': lambda: check(rest[0])}[cmd]()
