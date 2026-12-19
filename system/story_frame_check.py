#!/usr/bin/env python3
"""story_frame_check.py - Story frame fill gate (David, Dec 19 2026: "Fill the frames on FB daily post without
stuttering or overlap. There's currently too much silence time in each frame and it causes viewers to lose interest.")

Usage: python3 system/story_frame_check.py FRAME.mp4 [FRAME2.mp4 ...] [--script "every spoken line"] [--transcript FILE]
Blocks (exit 1) a frame when:
  - length is outside 10-15 s (Meta qualified-view floor);
  - speech starts later than 0.3 s, or ends more than 0.6 s before the frame ends;
  - any pause inside the frame is longer than 0.6 s, or total silence is over 12% of the frame;
  - the picture freezes for more than 0.8 s (no "clean-frame hold" padding);
  - the file has more than one audio stream (two voice tracks = overlap risk);
  - with --script and --transcript (ElevenLabs STT text of the finished frame): a word or 2-word phrase is said twice in
    a row where the script doesn't repeat it (stutter), or the transcript has 15%+ more words than the script
    (overlapping or doubled lines).
"""
import json, re, subprocess, sys

MAX_LEAD, MAX_TAIL, MAX_GAP, MAX_SIL_SHARE, MAX_FREEZE = 0.3, 0.6, 0.6, 0.12, 0.8

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr

def probe(f):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type',
                          '-of', 'json', f], capture_output=True, text=True).stdout
    j = json.loads(out)
    return float(j['format']['duration']), sum(1 for s in j['streams'] if s['codec_type'] == 'audio')

def silences(f, dur):
    log = run(['ffmpeg', '-nostats', '-i', f, '-af', 'silencedetect=noise=-35dB:d=0.25', '-f', 'null', '-'])
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    if len(ends) < len(starts): ends.append(dur)
    return list(zip(starts, ends))

def freezes(f, dur):
    log = run(['ffmpeg', '-nostats', '-i', f, '-vf', f'freezedetect=n=0.003:d={MAX_FREEZE}', '-map', '0:v', '-f', 'null', '-'])
    st = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', log)]
    en = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', log)]
    en += [dur] * (len(st) - len(en))
    return [e - s for s, e in zip(st, en)]

def words(t):
    return re.findall(r"[a-z0-9']+", t.lower())

def stutter(script, transcript):
    s, t, errs = words(script), words(transcript), []
    for n in (1, 2):
        for i in range(len(t) - 2 * n + 1):
            a, b = t[i:i + n], t[i + n:i + 2 * n]
            if a == b and ' '.join(a + b) not in ' '.join(s):
                errs.append(f"stutter: '{' '.join(a)}' said twice")
    if s and len(t) > 1.15 * len(s):
        errs.append(f'overlap/doubling: transcript {len(t)} words vs script {len(s)}')
    return errs

def check(f, script=None, transcript=None):
    errs = []
    dur, n_audio = probe(f)
    if not 10 <= dur <= 15: errs.append(f'length {dur:.1f} s (needs 10-15 s)')
    if n_audio == 0: errs.append('no audio (every frame is spoken)')
    if n_audio > 1: errs.append(f'{n_audio} audio streams (one mixed voice track only)')
    if n_audio:
        sil = silences(f, dur)
        total = sum(e - s for s, e in sil)
        for s, e in sil:
            if s <= 0.05 and e > MAX_LEAD: errs.append(f'speech starts at {e:.2f} s (max {MAX_LEAD})')
            elif e >= dur - 0.05 and dur - s > MAX_TAIL: errs.append(f'{dur - s:.2f} s of silence at the end (max {MAX_TAIL})')
            elif 0.05 < s and e < dur - 0.05 and e - s > MAX_GAP: errs.append(f'{e - s:.2f} s pause at {s:.1f} s (max {MAX_GAP})')
        if total > MAX_SIL_SHARE * dur: errs.append(f'{total:.1f} s silent = {100 * total / dur:.0f}% of the frame (max 12%)')
    for d in freezes(f, dur): errs.append(f'picture frozen {d:.1f} s (max {MAX_FREEZE})')
    if script and transcript: errs += stutter(script, transcript)
    return dur, errs

if __name__ == '__main__':
    a = sys.argv[1:]
    script = a[a.index('--script') + 1] if '--script' in a else None
    tr = open(a[a.index('--transcript') + 1]).read() if '--transcript' in a else None
    files = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--script', '--transcript'))]
    bad = 0
    for f in files:
        dur, errs = check(f, script, tr)
        print(f"{'PASS' if not errs else 'BLOCK'} {f} ({dur:.1f} s)" + ''.join(f'\n  - {e}' for e in errs))
        bad += bool(errs)
    sys.exit(1 if bad else 0)
