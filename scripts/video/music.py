#!/usr/bin/env python3
"""Synthesize an upbeat chiptune loop (numpy only). python3 music.py out.wav seconds"""
import sys, wave, numpy as np
SR = 44100; BPM = 126; dur = float(sys.argv[2]) if len(sys.argv) > 2 else 100
beat = 60 / BPM; n = int(dur * SR); out = np.zeros(n)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def tone(f, d, kind="sq", vol=0.3, duty=0.5):
    t = np.arange(int(d * SR)) / SR; ph = (f * t) % 1
    w = np.where(ph < duty, 1, -1) if kind == "sq" else (2 * np.abs(2 * ph - 1) - 1 if kind == "tri" else 2 * ph - 1)
    env = np.minimum(1, t * 200) * np.exp(-t * (3 if kind != "tri" else 1.2) / max(d, 0.05)) ** 1
    return w * env * vol
def add(t0, x):
    i = int(t0 * SR); j = min(n, i + len(x))
    if i < n: out[i:j] += x[:j - i]
def noise(d, vol, decay):
    t = np.arange(int(d * SR)) / SR; return (np.random.RandomState(1).rand(len(t)) * 2 - 1) * np.exp(-t * decay) * vol
def kick(vol=0.55):
    t = np.arange(int(0.18 * SR)) / SR; f = 130 * np.exp(-t * 25) + 40
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 18) * vol
prog = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [53, 57, 60]), (43, [55, 59, 62])]  # C Am F G
melody = [[72, 76, 79, 76, 72, 76, 79, 84], [69, 72, 76, 72, 69, 72, 76, 81], [65, 69, 72, 69, 65, 69, 72, 77], [67, 71, 74, 71, 67, 71, 74, 79]]
bars = int(dur / (4 * beat)) + 1
for b in range(bars):
    root, chord = prog[b % 4]; t0 = b * 4 * beat
    for k in range(8):  # eighth-note bass + arp
        add(t0 + k * beat / 2, tone(hz(root + (12 if k % 2 else 0)), beat / 2, "tri", 0.38))
    for k in range(8):
        m = melody[b % 4][k] + (12 if (b // 4) % 2 and b % 4 == 3 else 0)
        add(t0 + k * beat / 2, tone(hz(m), beat / 2 * 0.9, "sq", 0.12, 0.25))
    if b >= 2:  # pad chord stabs on beats 2 and 4
        for k in (1, 3):
            for m in chord: add(t0 + k * beat, tone(hz(m), beat * 0.45, "sq", 0.05, 0.5))
    for k in range(4): add(t0 + k * beat, kick())
    for k in range(8): add(t0 + k * beat / 2 + (beat / 4 if False else 0), noise(0.04, 0.10 if k % 2 else 0.05, 90))
    for k in (1, 3): add(t0 + k * beat, noise(0.12, 0.2, 30))  # snare
fade = int(3 * SR); out[:int(0.5*SR)] *= np.linspace(0, 1, int(0.5*SR)); out[-fade:] *= np.linspace(1, 0, fade)
out = np.tanh(out * 1.3) * 0.8
pcm = (out * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
