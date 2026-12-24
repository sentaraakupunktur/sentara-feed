#!/usr/bin/env python3
"""Musik latar lembut buatan sendiri (bebas hak cipta): pad akor C-Am-F-G + petikan arpeggio.
Pakai: python3 buat_musik.py <out.wav> [durasi_detik=66]. Di SCENE.audio: music: {src: 'assets/audio/musik.wav', vol: .2, at: 0, fadein: .6}"""
import sys, wave
import numpy as np
out = sys.argv[1]; D = float(sys.argv[2]) if len(sys.argv) > 2 else 66
SR = 44100
def tone(f, d, dec=3.0):
    t = np.arange(int(SR * d)) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) + .1 * np.sin(2 * np.pi * 3 * f * t)) * np.exp(-dec * t)
t = np.arange(int(SR * D)) / SR; m = np.zeros_like(t)
ch = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]]
for k in range(int(np.ceil(D / 4))):
    c = ch[k % 4]; s0 = int(SR * k * 4); e = min(len(t), int(SR * (k + 1) * 4)); tt = t[s0:e] - k * 4
    env = np.minimum(1, tt / .8) * np.minimum(1, (4 - tt) / .8)
    for f in c: m[s0:e] += np.sin(2 * np.pi * f * tt + .3 * np.sin(2 * np.pi * .5 * tt)) * env / 3
    for j, f in enumerate(c * 2):
        p = int(SR * (k * 4 + j * .66))
        if p >= len(m): break
        x = tone(f * 2, 1.0, 4) * .25; n = min(len(x), len(m) - p); m[p:p + n] += x[:n]
m *= np.minimum(1, (D - t) / 2)
a = np.clip(m * .35, -1, 1); w = wave.open(out, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
