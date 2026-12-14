"""Coastalkey long-form edit (D-074, ck-longform-production): trim dead air, 1.15x, 1080x1920, per-beat loudness
(hook may sit up to 7 dB hotter, only ever turned down), 10 ms fades on every join, labels, and word-by-word captions:
words appear as spoken, 1-2 emphasis words per phrase in Instrument Serif Italic, fixed position (line 1 at y~1165).
Usage: python3 render_longform.py --plan plan.json   (plan: {"out": "X.mp4", "caption_style": "serif"|"caps"|"none",
        "clips": [{"key": n, "src": "clip.mp4", "line": "spoken words", "emph": ["word", ...]}, ...]})"""
import json, os, re, subprocess, sys
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
FILLER = set('the a an and or but so to of in on at for with from this that these those it its is are was were be been you your i me my we our they them he she her his just like gonna really very then than there here what when how who which as by if not no do does did have has had can will would could should'.split())
KEYWORDS = {'RADIANT', 'ENERGY', 'BROWS', 'WINDDOWN', 'UNWIND', 'HAIRLINE', 'NAILPEN'}

SPEED = 1.15
LINES = {
    1: "I'm sixty-two, but my daughter here just turned thirty-four.",
    2: "Sixty-two? No way. Calm down. I make my own skincare at home.",
    3: "Okay, what's your secret? Cheap stuff from my kitchen. Let me show you.",
    4: "Never ever sleep in your makeup. Never ever scrub your face hard.",
    5: "Never ever forget your neck. And never ever skip what happens on the inside.",
    6: "Put down the fancy jar. Today you're making your own cream at home.",
    7: "Cook half a cup of rice in two cups of water until it's really soft.",
    8: "Then boil two tablespoons of flaxseed in a cup of water. See how it stretches?",
    9: "That gel is the secret. Rice, two spoons of gel, honey and almond oil go in.",
    10: "Blend until creamy, then strain it. Look at that texture. Thick, white, made by you.",
    11: "Smooth it on your face for twenty minutes. And your neck, always upward.",
    12: "Rinse, and feel how soft your skin feels.",
    13: "Everything I just showed you works on the outside. But tired-looking skin starts on the inside.",
    14: "Your skin cells use something called NAD+ for energy and everyday repair, like every cell.",
    15: "Levels tend to drop as we age, and research on NAD+ and skin is still early.",
    16: "That's why we feature an NAD+ supplement. Talk to your doctor before starting one.",
    17: "Comment RADIANT and I'll send you my seven-day glow checklist.",
    18: "Follow me first, so I can message you.",
}
DEMO = range(7, 13)      # "AI-generated demo" label
AD = range(16, 19)       # "#ad" label


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def speech_span(f):
    r = run(['ffmpeg', '-i', f, '-af', 'silencedetect=n=-35dB:d=0.25', '-f', 'null', '-'])
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    dur = 8.0
    s0 = ends[0] if starts and starts[0] < 0.05 and ends else 0.0
    e1 = dur
    # trailing silence: a silence that starts and never ends, or ends at the clip end
    if len(starts) > len(ends):
        e1 = starts[-1]
    elif starts and ends and ends[-1] > dur - 0.15:
        e1 = starts[-1]
    return s0, e1


def chunks(text):
    words = text.upper().split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w.endswith(('.', '?', ',')):
            out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur))
    return out


def phrases(line):
    words = line.split(); out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 6 or (w[-1] in '.,?!;:' and len(cur) >= 2):
            out.append(cur); cur = []
    if cur:
        if out and len(cur) < 2: out[-1] += cur
        else: out.append(cur)
    return out


def pick_emph(ph, given, last):
    clean = lambda w: re.sub(r"[^\w+'-]", '', w)
    if given:
        hit = [i for i, w in enumerate(ph) if clean(w).lower() in {g.lower() for g in given}]
        return set(hit[:1])
    for i, w in enumerate(ph):
        if clean(w).upper() in KEYWORDS or clean(w).upper().startswith('NAD'): return {i}
    if len(ph) < 4: return set()
    cand = [(len(clean(w)), i) for i, w in enumerate(ph) if clean(w).lower() not in FILLER and len(clean(w)) >= 5 and clean(w).lower() != last]
    return {max(cand)[1]} if cand else set()


def serif_events(line, s0, s1, given=None):
    """Word-by-word captions: each word appears as spoken; unspoken words of the phrase are drawn transparent so the
    layout never moves; emphasis words larger in Instrument Serif Italic; fixed top anchor at y 1110 (line 1 ~1165)."""
    ev, phs = [], phrases(line)
    total = sum(len(w) + 1 for p in phs for w in p) or 1
    cur, last = s0, ''
    for ph in phs:
        em = pick_emph(ph, given, last)
        if em: last = re.sub(r"[^\w+'-]", '', ph[min(em)]).lower()
        brk = len(ph) // 2 if len(ph) > 3 else None
        starts = []
        for w in ph:
            starts.append(cur); cur += (s1 - s0) * (len(w) + 1) / total
        end = cur
        for k in range(len(ph)):
            parts = []
            for i, w in enumerate(ph):
                tag = r'\fnInstrument Serif\i1\fs96' if i in em else r'\fnMLF Caption Sans\i0\fs64'
                alpha = r'\alpha&H00&' if i <= k else r'\alpha&HFF&'
                sep = r'\N' if brk is not None and i == brk else (' ' if i else '')
                parts.append(sep + '{' + tag + alpha + r'\blur4' + '}' + w)
            b = starts[k + 1] if k + 1 < len(ph) else end
            ev.append(('Word', starts[k], b, r'{\an8\pos(540,1110)}' + ''.join(parts)))
    return ev


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def main(overrides, plan=None, outname='GBL_LF01.mp4', plan_meta=None):
    # plan: list of {"key": original clip number (for trims/labels), "src": file, "line": spoken line}
    clips, t = [], 0.0
    events = []
    style = (plan_meta or {}).get('caption_style', 'serif' if plan else 'caps')
    seq = plan or [dict(key=i, src=overrides.get(i, f'v{i:02d}.mp4'), line=LINES[i]) for i in range(1, 19)]
    for n_, item in enumerate(seq, 1):
        i, src, line = item['key'], item['src'], item['line']
        s0, e1 = speech_span(src)
        a = max(0.0, s0 - 0.12) if n_ > 1 else 0.0
        b = min(8.0, e1 + 0.22)
        if i == 8: b = min(b, 5.35)  # drop the silent tail after the line
        out = f'seg{n_:02d}.mp4'
        vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{SPEED},scale=1080:1920:flags=lanczos,fps=30"
        af = f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={SPEED},aresample=48000"
        r = run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', vf, '-af', af, '-c:v', 'libx264', '-preset', 'veryfast',
                 '-crf', '18', '-c:a', 'aac', '-b:a', '192k', out])
        if r.returncode: sys.exit(r.stderr)
        li = re.findall(r'I:\s+(-?[\d.]+) LUFS', run(['ffmpeg', '-i', out, '-af', 'ebur128', '-f', 'null', '-']).stderr)
        lufs = float(li[-1]) if li else -16.0
        gain = max(-6.0, min(6.0, -16.0 - lufs)) if n_ > 2 else min(0.0, -9.0 - lufs)
        dur = (b - a) / SPEED
        tmp = out.replace('.mp4', '_l.mp4')
        r = run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-c:v', 'copy', '-af',
                 f'volume={gain:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={max(0, dur - 0.01):.3f}:d=0.01', '-c:a', 'aac', '-b:a', '192k', tmp])
        if r.returncode: sys.exit(r.stderr)
        os.replace(tmp, out)
        seg = (b - a) / SPEED
        sp0, sp1 = (max(s0, a) - a) / SPEED, (e1 - a) / SPEED
        if style == 'caps':
            cs = chunks(line); n = sum(len(c) for c in cs)
            cur = t + sp0
            for c in cs:
                d = (sp1 - sp0) * len(c) / n
                events.append(('Cap', cur, cur + d, c)); cur += d
        elif style == 'serif':
            events.extend(serif_events(line, t + sp0, t + sp1, item.get('emph')))
        if i in DEMO: events.append(('Note', t, t + seg, 'AI-GENERATED DEMO · RESULTS VARY · PATCH TEST FIRST'))
        if i in AD: events.append(('Ad', t, t + seg, '#ad'))
        clips.append((out, seg)); t += seg
    total = t
    events.append(('Ai', 0, total, 'AI-generated'))
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Cap,Poppins,78,&H00FFFFFF,&H00FFFFFF,&H00140F1E,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,90,90,560,1",
           "Style: Note,Poppins,30,&H00FFFFFF,&H00FFFFFF,&H00140F1E,&H64000000,-1,0,0,0,100,100,0,0,1,3,0,2,90,90,500,1",
           "Style: Ad,Poppins,40,&H00FFFFFF,&H00FFFFFF,&H00140F1E,&H64000000,-1,0,0,0,100,100,0,0,1,4,0,8,90,90,330,1",
           "Style: Word,MLF Caption Sans,64,&H00FFFFFF,&H00FFFFFF,&H90000000,&H00000000,0,0,0,0,100,100,0,0,1,3,0,8,60,60,0,1",
           "Style: Ai,Poppins,30,&H00FFFFFF,&H00FFFFFF,&H00140F1E,&H64000000,-1,0,0,0,100,100,0,0,1,3,0,8,90,90,280,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for st, a, b, txt in events:
        ass.append(f"Dialogue: {1 if st == 'Word' else 0},{ts(a)},{ts(b)},{st},,0,0,0,,{txt}")
    open('caps.ass', 'w').write('\n'.join(ass) + '\n')
    open('list.txt', 'w').write(''.join(f"file '{c}'\n" for c, _ in clips))
    r = run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'joined.mp4'])
    if r.returncode: sys.exit(r.stderr)
    r = run(['ffmpeg', '-y', '-v', 'error', '-i', 'joined.mp4', '-vf', f"ass=caps.ass:fontsdir={FONTS}",
             '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', outname])
    if r.returncode: sys.exit(r.stderr)
    print(json.dumps({'total_s': round(total, 2), 'segs': [round(s, 2) for _, s in clips]}))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--plan':
        p = json.load(open(sys.argv[2])); main({}, p['clips'], p['out'], p)
    else:
        ov = {}
        for a in sys.argv[1:]:
            k, v = a.split('='); ov[int(k)] = v
        main(ov)
