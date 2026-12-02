#!/usr/bin/env python3
"""Build docs/chalkwall-demo.mp4 from screenshots + caption cards (ffmpeg + Pillow).

  python3 scripts/video/build_video.py
Scenes are described in SCENES below; screenshots live in docs/live and docs/screenshots.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "chalkwall-demo.mp4")
TMP = os.path.join(ROOT, "scripts", "video", "_work")
os.makedirs(TMP, exist_ok=True)
W, H, FPS, FADE = 1920, 1080, 30, 0.6

BG, PANEL, GOLD, CHALK, MUTED = (31, 42, 44), (24, 33, 35), (246, 201, 69), (244, 241, 232), (160, 172, 170)
FD = "/usr/share/fonts/truetype/liberation/"
def font(sz, bold=False): return ImageFont.truetype(FD + ("LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"), sz)
def mono(sz): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", sz)

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def base():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=GOLD)
    return im, d

def pixel_mug(d, x, y, s):
    art = ["..111111..", ".11111111.", "4444444411", "4444444414", "4444444414", "4444444411", "4444444444"]
    col = {"1": CHALK, "4": GOLD}
    for r, row in enumerate(art):
        for c, ch in enumerate(row):
            if ch in col: d.rectangle([x + c * s, y + r * s, x + (c + 1) * s - 1, y + (r + 1) * s - 1], fill=col[ch])

def card(title, lines, kicker=None, mug=False, code=None, _y0=None):
    im, d = base()
    y = _y0 if _y0 is not None else 170
    if kicker:
        d.text((140, y), kicker.upper(), font=font(30, True), fill=GOLD); y += 70
    for l in wrap(d, title, font(88, True), 1300):
        d.text((140, y), l, font=font(88, True), fill=CHALK); y += 104
    y += 30
    for ln in lines:
        bullet = ln.startswith("- ")
        txt = ln[2:] if bullet else ln
        f = font(44)
        for i, l in enumerate(wrap(d, txt, f, 1250 if not mug else 1050)):
            if bullet and i == 0: d.rectangle([140, y + 18, 156, y + 34], fill=GOLD)
            d.text((190 if bullet else 140, y), l, font=f, fill=CHALK if bullet else MUTED); y += 62
        y += 14
    if code:
        y += 10
        h = 66 * len(code) + 40
        d.rounded_rectangle([140, y, 1780, y + h], 16, fill=PANEL)
        for i, c in enumerate(code): d.text((176, y + 24 + i * 66), c, font=mono(34), fill=GOLD if i % 2 == 0 else CHALK)
    if _y0 is None:                      # first pass: measure, then re-render vertically centered
        end = y + (66 * len(code) + 60 if code else 0)
        return card(title, lines, kicker, mug, code, _y0=max(90, int((H - (end - 170)) / 2) - 10))
    if mug: pixel_mug(d, 1380, H // 2 - 130, 38)
    return im

def shot(img, crop, title, sub, step):
    im, d = base()
    src = Image.open(os.path.join(ROOT, img)).convert("RGB")
    k = src.width / 1400.0                       # screenshots are taken at 1400 css px
    x0, y0, x1, y1 = [int(v * k) for v in crop]
    region = src.crop((x0, y0, min(x1, src.width), min(y1, src.height)))
    maxw, maxh = 1640, 760
    sc = min(maxw / region.width, maxh / region.height)
    region = region.resize((int(region.width * sc), int(region.height * sc)), Image.LANCZOS)
    fx, fy = (W - region.width) // 2, 56
    d.rounded_rectangle([fx - 10, fy - 10, fx + region.width + 10, fy + region.height + 10], 14, fill=PANEL, outline=(70, 86, 88), width=2)
    im.paste(region, (fx, fy))
    ty = fy + region.height + 44
    d.text((140, ty), step, font=font(26, True), fill=GOLD)
    d.text((140, ty + 36), title, font=font(52, True), fill=CHALK)
    for i, l in enumerate(wrap(d, sub, font(34), 1640)[:2]): d.text((140, ty + 104 + i * 44), l, font=font(34), fill=MUTED)
    return im

TX_P = "ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc="
TX_R = "dQNHGFmjGBfXEvPTmcVhlpEnuRK3m714XXYVpWJv7W8="
LIVE = "onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1"
SC = json.load(open(os.path.join(ROOT, "scripts", "video", "crops.json")))   # per-screenshot crop boxes

SCENES = [
 (6.5, lambda: card("Chalkwall", ["A shared pixel wall that lives entirely on gno.land.", "Click a square. Sign a transaction. Your pixel is on-chain."], kicker="Gnome Tavern Hackathon  |  live on Onyx testnet", mug=True)),
 (7.5, lambda: card("No frontend. No indexer.", ["- The whole UI is one realm's Render() output, served by gnoweb.", "- The wall is an SVG generated on-chain.", "- Every square of every tile is a pre-filled Paint transaction."], kicker="The idea")),
 (9, lambda: shot("docs/live/01-home.png", SC["home_top"], "Live on Onyx: the wall and its stats", "Opened straight from the gnoweb link. Real transactions, signed from a testnet key.", "1 / THE WALL")),
 (8, lambda: shot("docs/live/01-home.png", SC["tilemap"], "Sixteen tiles, each a live thumbnail", "64x64 pixels split into 16x16 tiles. Thumbnails are SVG data URIs built by the realm.", "2 / PICK A TILE")),
 (10, lambda: shot("docs/live/02-tile.png", SC["tile"], "Click any square to paint it", "Pick a brush, then click: every square links to a Paint(x, y, color) transaction with the arguments already filled in.", "3 / TILE EDITOR")),
 (6.5, lambda: shot("docs/live/02-tile.png", SC["tile_rows"], "The mug is already on-chain", "Gold and white squares are real pixels painted with Stroke transactions on Onyx. Empty squares are still free.", "3b / TILE EDITOR")),
 (8.5, lambda: shot("docs/live/03-tx.png", SC["tx"], "Sign with Adena or copy the gnokey command", "gnoweb opens the call page with x, y and color pre-filled. One drop of ink per pixel.", "4 / SIGN")),
 (8, lambda: shot("docs/live/04-pixel.png", SC["pixel"], "Every pixel remembers its painter", "Who painted it last, when, and how many times: stored in 10 bytes per pixel, so repainting costs no new storage.", "5 / PROVENANCE")),
 (7, lambda: shot("docs/live/05-leaderboard.png", SC["leaderboard"], "All-time leaderboard", "Ink refills with block time (24 max, +1 every 20 s), so no single bot can own the wall.", "6 / LEADERBOARD")),
 (8, lambda: shot("docs/screenshots/06-gallery.png", SC["gallery"], "Seasons freeze into an on-chain gallery", "Local gnodev preview: 29 accounts painted this wall, then the keeper closed Season 1 with CloseSeason.", "7 / SEASONS")),
 (10, lambda: card("Reusable pixelgrid package", ["- Tiled canvas: a repaint adds zero bytes of state.", "- SVG renderer: one path per color, written straight in data-URI syntax.", "- Block-time token bucket, stroke parser, per-pixel stamps.", "- Worst-case noise wall still renders at ~0.8B gas, under the 3B query budget."], kicker="Under the hood")),
 (9, lambda: card("42 tests pass on real gno", ["Toolchain: gno / gnodev / gnokey v1.8.0-rc.1, the version Onyx runs.", "- Paint and Stroke atomicity, validation, ink refill on block time", "- Provenance, leaderboard order, seasons, every Render route", "- gno lint is clean"], kicker="Verified", code=["$ gno test ./...", "ok  ./packages/pixelgrid   ok  ./realms/chalkwall"])),
 (9.5, lambda: card("Deployed and painted on Onyx", ["Realm gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1", "Package gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1", "Deploy tx (realm): " + TX_R], kicker="Chain: onyx-1", code=["https://" + LIVE[:42], LIVE[42:]])),
 (7, lambda: card("Open it. Grab some chalk.", ["Other realms can embed the live wall with one call: WallImage(scale).", "Roadmap: weekly themed seasons, team ink pools, GRC721 season snapshots."], kicker="Chalkwall  |  MIT licensed", mug=True)),
]

def main():
    clips = []
    for i, (dur, fn) in enumerate(SCENES):
        png = os.path.join(TMP, f"s{i:02d}.png"); fn().save(png)
        mp4 = os.path.join(TMP, f"s{i:02d}.mp4")
        total = dur + (FADE if i < len(SCENES) - 1 else 0)
        frames = int(total * FPS)
        zoom = "zoom='1+0.0003*on'" if i % 2 == 0 else "zoom='1.035-0.0003*on'"
        vf = f"scale=3840:2160,zoompan={zoom}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},format=yuv420p"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-vf", vf, "-frames:v", str(frames),
                        "-c:v", "libx264", "-crf", "20", "-preset", "medium", mp4], check=True)
        clips.append((mp4, dur))
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for m, _ in clips: cmd += ["-i", m]
    fc, prev, off = [], "[0:v]", 0.0
    for i in range(1, len(clips)):
        off += clips[i - 1][1]
        out = f"[v{i}]"
        fc.append(f"{prev}[{i}:v]xfade=transition={'slideleft' if i % 3 == 0 else 'fade'}:duration={FADE}:offset={off:.2f}{out}")
        prev = out
    cmd += ["-filter_complex", ";".join(fc), "-map", prev, "-c:v", "libx264", "-crf", "22", "-preset", "slow",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT]
    subprocess.run(cmd, check=True)
    print("wrote", OUT)

if __name__ == "__main__": main()
