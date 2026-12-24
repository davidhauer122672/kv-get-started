#!/usr/bin/env python3
"""make_music_bed.py - original, royalty-free music bed for Stories (we own it: every note is generated here).

Usage: python3 make_music_bed.py OUT.wav [seconds=48]
Warm electric piano, soft bass, light drums, 96 bpm, C - G - Am - F. Loudness about -17 dB mean, no vocals.
"""
import sys, wave
import numpy as np
SR = 44100
out = sys.argv[1]; dur = float(sys.argv[2]) if len(sys.argv) > 2 else 48.0
beat = 60 / 96; N = int(dur * SR); rng = np.random.default_rng(7)
L = np.zeros(N + SR * 4); R = L.copy()
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(sig, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i < N:
        L[i:i + len(sig)] += sig * g * (1 - max(0, pan)); R[i:i + len(sig)] += sig * g * (1 + min(0, pan))
def ep(m, d):                                   # electric piano
    t = np.arange(int(d * SR)) / SR; f = hz(m)
    s = np.sin(2*np.pi*f*t + 1.1*np.exp(-5*t)*np.sin(2*np.pi*f*t)) + .25*np.exp(-9*t)*np.sin(2*np.pi*f*4*t)
    return s * np.exp(-1.7*t) * np.minimum(1, t/.006) * np.minimum(1, (d-t)/.08)
def bass(m, d):
    t = np.arange(int(d * SR)) / SR; f = hz(m)
    return (np.sin(2*np.pi*f*t) + .3*np.sin(4*np.pi*f*t)) * np.exp(-1.2*t) * np.minimum(1, t/.01) * np.minimum(1, (d-t)/.05)
t = np.arange(int(.28*SR))/SR; kick = np.sin(2*np.pi*(48*t + 5*(1-np.exp(-28*t)))) * np.exp(-13*t) * np.minimum(1, (.28-t)/.03)
t = np.arange(int(.16*SR))/SR; n = np.diff(rng.standard_normal(len(t)+1)); snap = n*np.exp(-32*t)
t = np.arange(int(.05*SR))/SR; n = np.diff(np.diff(rng.standard_normal(len(t)+2))); hat = n*np.exp(-90*t)
chords = [(48, [60,64,67,71]), (43, [59,62,67,69]), (45, [60,64,67,72]), (41, [60,65,69,72])]
hook = [[76,None,79,None,83,79,None,76],[74,None,78,None,79,74,None,71],[76,None,79,None,81,79,None,76],[77,None,81,None,79,76,None,72]]
bar = 4*beat; b = 0
while b*bar < dur:
    t0 = b*bar; root, ch = chords[b % 4]
    for k, off in enumerate((0, 1.5, 2.5)):
        for j, m in enumerate(ch): add(ep(m, 1.6*beat+.4), t0+off*beat+.008*j, .10 if k else .13, (-.35,-.1,.1,.35)[j])
    for off, m, d in ((0, root, 1.4), (1.5, root, .5), (2, root+7, .9), (3, root+12, .8)): add(bass(m-12 if m > 47 else m, d*beat), t0+off*beat, .22)
    for i, m in enumerate(hook[b % 4]):
        if m: add(ep(m, 1.1), t0+i*beat/2, .12, .2)
    for q in range(4): add(kick if q % 2 == 0 else snap, t0+q*beat, .42 if q % 2 == 0 else .07)
    for q in range(8): add(hat, t0+q*beat/2, .022 if q % 2 else .012, -.3)
    b += 1
x = np.stack([L[:N], R[:N]])
d = int(.27*SR)                                  # short room echo
for g, k in ((.16, 1), (.08, 2)): x[:, d*k:] += g * x[::-1, :-d*k]
x = np.tanh(x * 1.5); x *= .8 / np.abs(x).max()
f = int(.02*SR); x[:, :f] *= np.linspace(0, 1, f); e = int(.8*SR); x[:, -e:] *= np.linspace(1, 0, e)
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.T*32767).astype('<i2').tobytes())
print(out, dur)
