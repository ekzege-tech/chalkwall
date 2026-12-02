#!/usr/bin/env python3
"""Convert an ASCII art file into Chalkwall Stroke arguments (<=16 pixels each).

Usage: art2strokes.py art/mug.txt  -> prints one stroke per line.
"""
import sys

MAX = 16
lines = [l.rstrip("\n") for l in open(sys.argv[1]) if not l.startswith("#") and l.strip()]
ox, oy = map(int, lines[0].split())
pixels = []
for dy, row in enumerate(lines[1:]):
    for dx, ch in enumerate(row):
        if ch.isdigit():
            pixels.append(f"{ox+dx},{oy+dy},{ch}")
for i in range(0, len(pixels), MAX):
    print(";".join(pixels[i:i + MAX]))
