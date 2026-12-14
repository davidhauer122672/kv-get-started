#!/usr/bin/env python3
"""voice_check.py - flag talking clips whose voice pitch drifts from the video's median (D-074, from Health Long Form 3.0 QA pass 5).
Usage: python3 system/longform/voice_check.py clips/*.mp4 [--except H1,H2]   (hook/yelled clips can be excepted)
Median fundamental frequency per clip (autocorrelation over voiced 40 ms frames); a take more than ~22% from the median
of all takes is flagged for regeneration. No model download needed."""
import sys, subprocess, numpy as np, os
SR = 16000
def f0(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n, hop = int(0.04 * SR), int(0.02 * SR); vals = []
    rms_all = np.sqrt(np.mean(x ** 2)) + 1e-9
    for i in range(0, len(x) - n, hop):
        fr = x[i:i + n] - x[i:i + n].mean()
        if np.sqrt(np.mean(fr ** 2)) < rms_all * 0.8: continue
        ac = np.correlate(fr, fr, 'full')[n - 1:]
        lo, hi = SR // 400, SR // 70
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > 0.45 * ac[0]: vals.append(SR / k)
    return float(np.median(vals)) if len(vals) > 10 else None
args = [a for a in sys.argv[1:] if not a.startswith('--')]
exc = set(sys.argv[sys.argv.index('--except') + 1].split(',')) if '--except' in sys.argv else set()
res = {p: f0(p) for p in args if os.path.splitext(os.path.basename(p))[0] not in exc}
ok = [v for v in res.values() if v]
med = float(np.median(ok)) if ok else 0
print(f'median pitch {med:.0f} Hz over {len(ok)} clips')
bad = 0
for p, v in res.items():
    if not v: print(f'  ?    {p}: too little voiced sound to measure'); continue
    d = (v - med) / med * 100; flag = abs(d) > 22; bad += flag
    print(f"  {'FLAG' if flag else 'ok  '} {p}: {v:.0f} Hz ({d:+.0f}%)")
print('VOICE OK' if not bad else f'VOICE DRIFT: {bad} take(s) >22% from median - regenerate or send David both takes to compare')
sys.exit(1 if bad else 0)
