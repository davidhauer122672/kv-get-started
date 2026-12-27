#!/usr/bin/env python3
"""beats_render.py - one renderer for 7-10 s short-form posts built from (a) re-cuts of our own riser videos or
(b) fresh 8 s AI clips (Higgsfield grok_video_v15_lite), with D-020/D-023 centered safe-zone text.

Usage: python3 system/beats_render.py CONFIG.json
Config:
  out            output mp4 (1080x1920, 30 fps, H.264 + AAC)
  segments       [{file, start, end}]  cut from one or more sources, hard cuts, played in order (re-cut = new cut)
  blur_bands     [[y, h], ...]  blur old burned-in text bands of a source (e.g. the top title, the bottom Follow row)
  keep_audio     true = keep the source audio (our own music bed); false = soft generated music bed (default false)
  hook           ["line 1 (pain point first)", "line 2"]  on screen from frame 1 to hook_until (default: whole video)
  hook_y         top of the hook block (default 400: clear of the top UI edge, above faces in the center zone)
  beats          [{t0, t1, text}]  list beats drawn in the lower-middle of the safe zone (beat_y, default 1180)
  team_line      text shown in the last 3 s (G3 "Team 1 or Team 2? Comment 1 or 2")
  read_caption   true = "Read caption" cue in the last 2.5 s (middle and bottom posts, Part 4.4)
  ai_label       on-screen AI label (default "AI-generated"), drawn small inside the safe zone
  bed            "christmas" = soft bell carol line + sleigh shaker under the pad (brow posts, Christmas window Part 4.8)
No emoji on screen (Part 9). Every source clip moves; nothing here freezes a frame.
First used: Dec 10 production (19:41 run, Dec 9).
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

C = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
GF = '/usr/share/fonts/truetype/google-fonts/'
FB = lambda s: ImageFont.truetype(GF + 'Poppins-Bold.ttf', s)
FM = lambda s: ImageFont.truetype(GF + 'Poppins-Medium.ttf', s)
tmp = tempfile.mkdtemp()


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-2000:])
    return r.stdout


def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=f) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out


def block(d, y, text, f, fill=(255, 255, 255), pill=None, maxw=W - 140):
    lines = wrap(d, text, f, maxw)
    lh = int(f.size * 1.22)
    if pill:
        wmax = max(d.textlength(l, font=f) for l in lines)
        d.rounded_rectangle(((W - wmax) / 2 - 34, y - 18, (W + wmax) / 2 + 34, y + lh * len(lines) + 12), 34, fill=pill)
    for l in lines:
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=fill, stroke_width=5, stroke_fill=(20, 16, 20))
        y += lh
    return y


def overlay(name, parts):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for kind, text in parts:
        if kind == 'hook':
            y = C.get('hook_y', 400)
            y = block(d, y, '\n'.join(text[:1]), FB(70), pill=(0, 0, 0, 95))
            if len(text) > 1: y = block(d, y + 30, '\n'.join(text[1:]), FB(54), pill=(0, 0, 0, 95))
            ai = C.get('ai_label', 'AI-generated'); f = FM(32)
            d.text(((W - d.textlength(ai, font=f)) / 2, y + 14), ai, font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        elif kind == 'beat':
            block(d, C.get('beat_y', 1180), text, FB(56), fill=(255, 214, 110), pill=(0, 0, 0, 120), maxw=W - 100)
        elif kind == 'end':
            block(d, C.get('end_y', 1370), text, FB(48), pill=(0, 0, 0, 140), maxw=W - 100)
    p = os.path.join(tmp, name + '.png'); im.save(p); return p


# 1. cut segments, normalise to 1080x1920@30, blur old text bands
parts = []
for i, s in enumerate(C['segments']):
    o = os.path.join(tmp, f's{i}.mp4'); dur = s['end'] - s['start']
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1'
    for j, (y, h) in enumerate(C.get('blur_bands', [])):
        vf += f'[v{j}];[v{j}]split[a{j}][b{j}];[b{j}]crop={W}:{h}:0:{y},boxblur=28:3[c{j}];[a{j}][c{j}]overlay=0:{y}'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(s['start']), '-t', str(dur), '-i', s['file']]
    has_audio = 'audio' in sh(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', s['file']])
    if not has_audio: cmd += ['-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=44100:cl=stereo']
    cmd += ['-filter_complex', '[0:v]' + vf + '[vout]', '-map', '[vout]', '-map', '0:a' if has_audio else '1:a',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-c:a', 'aac', '-ar', '44100', '-ac', '2', '-shortest', o]
    sh(cmd); parts.append(o)
lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
base = os.path.join(tmp, 'base.mp4')
sh(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base])
T = float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base]))

# 2. timeline of overlay states (hook always; beats; end cue)
cuts = {0.0, T}
for b in C.get('beats', []): cuts |= {b['t0'], min(b['t1'], T)}
end_txt = ' / '.join(x for x in [C.get('team_line'), 'Read caption' if C.get('read_caption') else None] if x)
end_t = T - (3.0 if C.get('team_line') else 2.5)
if end_txt: cuts.add(end_t)
cuts = sorted(c for c in cuts if 0 <= c <= T)
ins, filt, prev = [], '', '[0:v]'
for k in range(len(cuts) - 1):
    a, b = cuts[k], cuts[k + 1]; mid = (a + b) / 2; P = []
    if mid < C.get('hook_until', 99): P.append(('hook', C['hook']))
    for bt in C.get('beats', []):
        if bt['t0'] <= mid < bt['t1']: P.append(('beat', bt['text']))
    if end_txt and mid >= end_t:
        if C.get('team_line') and C.get('read_caption'):
            P.append(('end', C['team_line'] + '\nRead caption'))
        else: P.append(('end', end_txt))
    ins += ['-i', overlay(f'o{k}', P)]
    nxt = f'[x{k}]'
    filt += f"{prev}[{k + 1}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'{nxt};"; prev = nxt
outv = os.path.join(tmp, 'v.mp4')
sh(['ffmpeg', '-y', '-v', 'error', '-i', base] + ins + ['-filter_complex', filt.rstrip(';'), '-map', prev, '-map', '0:a',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p'] + (['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '128k'] if C.get('keep_audio') else ['-c:a', 'copy']) + [outv])

# 3. audio: keep the source bed (our own) or a soft generated pad (AI clips can carry generated speech)
if C.get('keep_audio'):
    os.replace(outv, C['out'])
else:
    sr = 44100; n = int(sr * T); t = np.arange(n) / sr
    pad = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(220, .05), (277.2, .035), (329.6, .035), (440, .02)])
    pad *= (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t)) * np.minimum(1, t / 0.4) * np.minimum(1, (T - t) / 0.6)
    if C.get('bed') == 'christmas':  # Part 4.8 Christmas window (to Dec 25): soft bells on a public-domain carol line (Jingle Bells, 1857) + sleigh shaker
        notes = [659, 659, 659, 0, 659, 659, 659, 0, 659, 784, 523, 587, 659, 0, 0, 0, 698, 698, 698, 698, 698, 659, 659, 659, 659, 587, 587, 659, 587, 0, 784, 0]
        beat = 0.32; bell = np.zeros(n)
        for k in range(int(T / beat)):
            f0 = notes[k % len(notes)]
            if not f0: continue
            i0 = int(k * beat * sr); L = min(int(0.9 * sr), n - i0)
            if L <= 0: break
            tt = np.arange(L) / sr; env = np.exp(-tt * 5)
            bell[i0:i0 + L] += (np.sin(2 * np.pi * f0 * tt) + 0.4 * np.sin(2 * np.pi * f0 * 2.76 * tt)) * env * 0.06
        rng = np.random.default_rng(7); shak = rng.standard_normal(n) * 0.012
        shak *= (np.mod(t, beat / 2) < 0.04)
        pad = pad * 0.6 + bell + shak
    pcm = (np.clip(pad, -1, 1) * 32767).astype(np.int16)
    wf = os.path.join(tmp, 'bed.wav')
    with wave.open(wf, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
    sh(['ffmpeg', '-y', '-v', 'error', '-i', outv, '-i', wf, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '128k',
        '-shortest', '-movflags', '+faststart', C['out']])
print(json.dumps({'out': C['out'], 'duration': round(T, 2)}))
