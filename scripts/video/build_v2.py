#!/usr/bin/env python3
"""Build docs/chalkwall-v2-demo.mp4 from live-realm captures (see capture_v2.mjs), caption overlays and synthesized music.

  node scripts/video/capture_v2.mjs <capdir>
  python3 scripts/video/music.py <capdir>/music.wav 100
  python3 scripts/video/build_v2.py <capdir>
Only public data is used: tx hashes and gas figures from the live chain; no keys.
"""
import os, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont
CAP = os.path.abspath(sys.argv[1])
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "docs", "chalkwall-v2-demo.mp4")
TMP = os.path.join(CAP, "clips"); os.makedirs(TMP, exist_ok=True)
W, H = 1920, 1080
BG, GOLD, CHALK, MUTED = (31, 42, 44), (246, 201, 69), (244, 241, 232), (160, 172, 170)
FD = "/usr/share/fonts/truetype/liberation/"
def font(sz, bold=False): return ImageFont.truetype(FD + ("LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"), sz)
def mono(sz): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", sz)
def P(n): return os.path.join(CAP, n)

def caption(text, name):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(46, True); tw = d.textlength(text, font=f)
    x0, y0 = (W - tw) / 2 - 40, H - 170
    d.rounded_rectangle([x0, y0, x0 + tw + 80, y0 + 94], 18, fill=(20, 28, 30, 225), outline=GOLD + (255,), width=3)
    d.text(((W - tw) / 2, y0 + 17), text, font=f, fill=CHALK + (255,))
    d.rectangle([0, 0, W, 8], fill=GOLD + (255,))
    p = os.path.join(TMP, name + "_cap.png"); im.save(p); return p

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30"]
def fade(d): return f"fade=t=in:st=0:d=0.35,fade=t=out:st={d-0.35}:d=0.35"
clips = []

def pan(name, img, d, y0, y1, text):
    cap = caption(text, name); out = os.path.join(TMP, name + ".mp4")
    ih = Image.open(img).height; y1 = min(y1, ih - H); y0 = min(y0, y1)
    run(["ffmpeg", "-y", "-loop", "1", "-framerate", "30", "-t", str(d), "-i", img, "-loop", "1", "-framerate", "30", "-t", str(d), "-i", cap,
         "-filter_complex", f"[0]crop={W}:{H}:0:'{y0}+({y1}-{y0})*min(1,t/{d-0.5})'[a];[a][1]overlay=0:0,{fade(d)}", *ENC, out]); clips.append(out)

def seq(name, frames, text):  # frames: [(png, seconds)]
    cap = caption(text, name) if text else None; out = os.path.join(TMP, name + ".mp4"); lst = os.path.join(TMP, name + ".txt")
    with open(lst, "w") as f:
        for p, s in frames: f.write(f"file '{p}'\nduration {s}\n")
        f.write(f"file '{frames[-1][0]}'\n")
    d = sum(s for _, s in frames)
    inp = ["-f", "concat", "-safe", "0", "-i", lst]
    if cap: run(["ffmpeg", "-y", *inp, "-loop", "1", "-framerate", "30", "-t", str(d), "-i", cap, "-filter_complex", f"[0]fps=30,scale={W}:{H},setsar=1[a];[a][1]overlay=0:0,trim=duration={d},{fade(d)}", *ENC, out])
    else: run(["ffmpeg", "-y", *inp, "-vf", f"fps=30,scale={W}:{H},setsar=1,trim=duration={d},{fade(d)}", *ENC, out])
    clips.append(out)

def base():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 8], fill=GOLD); return im, d
def pixel_mug(d, x, y, s):
    art = ["..111111..", ".11111111.", "4444444411", "4444444414", "4444444414", "4444444411", "4444444444"]
    col = {"1": CHALK, "4": GOLD}
    for r, row in enumerate(art):
        for c, ch in enumerate(row):
            if ch in col: d.rectangle([x + c * s, y + r * s, x + (c + 1) * s - 1, y + (r + 1) * s - 1], fill=col[ch])

# ---- title
im, d = base(); pixel_mug(d, 1180, 330, 36)
d.text((140, 250), "GNOME TAVERN HACKATHON", font=font(32, True), fill=GOLD)
d.text((140, 310), "Chalkwall v2", font=font(130, True), fill=CHALK)
d.text((140, 470), "A shared pixel wall that lives", font=font(54), fill=MUTED); d.text((140, 535), "entirely on gno.land", font=font(54), fill=MUTED)
d.text((140, 680), "Season NFTs  ·  Line & Rect tools  ·  chalkbot", font=font(42, True), fill=GOLD)
d.text((140, 760), "Live on the Onyx testnet", font=font(36), fill=MUTED)
im.save(P("title.png")); seq("a_title", [(P("title.png"), 4.5)], None)

# ---- wall render
pan("b_wall", P("wall_full.png"), 9, 0, 760, "Every pixel is rendered on-chain by the realm: no server, no indexer")
# zoomed wall card
im, d = base(); wz = Image.open(P("wall_zoom.png")).resize((900, 900)); im.paste(wz, (110, 90))
d.rectangle([108, 88, 1012, 992], outline=GOLD, width=4)
d.text((1100, 230), "The live wall", font=font(70, True), fill=CHALK)
for i, t in enumerate(["64×64 pixels, 9 chalk colors", "16 tiles, 1 ink per pixel", "Ink refills every 20 s, capped at 24", "Every pixel remembers its painter"]):
    d.rectangle([1100, 360 + i * 90 + 18, 1116, 360 + i * 90 + 34], fill=GOLD); d.text((1145, 360 + i * 90), t, font=font(42), fill=CHALK)
im.save(P("wallcard.png")); seq("c_wallcard", [(P("wallcard.png"), 5.5)], "The live v2 wall on Onyx: the full pixel mug, painted by real transactions")

# ---- tile editor
pan("d_tile", P("tile_c2_full.png"), 8, 0, 900, "Open a tile: every square is a ready-to-sign Paint transaction")

# ---- gno-form painting
def formseq(name, prefix, count, text, last_hold=1.6):
    fr = [(P(f"form_{prefix}_{i}.png"), 0.6 if i < count - 1 else last_hold) for i in range(count)]
    fr[0] = (fr[0][0], 1.0); seq(name, fr, text)
formseq("e_paint", "paint", 4, "Paint(x, y, color): fill the gno form, sign, done")
formseq("f_stroke", "stroke", 2, "Stroke: up to 16 pixels in a single atomic transaction", 3.0)
formseq("g_line", "line", 6, "New: Line(x0, y0, x1, y1, color)", 1.8)
formseq("h_rect", "rect", 6, "New: Rect(x0, y0, x1, y1, color), a filled rectangle", 1.8)

# ---- season NFTs
seq("i_gallery", [(P("gallery.png"), 7)], "Season NFTs: closing a season mints the wall as a GRC721 to its top painter")
seq("j_board", [(P("leaderboard.png"), 4)], "All-time leaderboard, per painter pages")

# ---- chalkbot
pan("k_bot", P("chalkbot_full.png"), 8, 0, 700, "chalkbot: a realm that imports the wall and paints with its own ink")

# ---- terminal / tx proof
proof = json.load(open(P("proof.json")))
def term(lines, name):
    im = Image.new("RGB", (W, H), (14, 18, 20)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 8], fill=GOLD)
    d.rounded_rectangle([90, 70, W - 90, 90 + 800], 16, fill=(22, 28, 30), outline=(60, 72, 74), width=2)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([120 + i * 40, 100, 144 + i * 40, 124], fill=c)
    y = 150
    for text, col in lines:
        d.text((130, y), text, font=mono(27), fill=col); y += 40
    p = P(name); im.save(p); return p
G, Wt, Y, M = (120, 220, 140), CHALK, GOLD, MUTED
lines = [("$ gnokey maketx call -pkgpath gno.land/r/g1y3w3f3…qu0d/chalkwall/v2 \\", G), ("    -func Stroke -args \"%s\" \\" % proof["stroke"], G), ("    -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land -broadcast <testnet-key>", G), ("", Wt),
         ("GAS USED:   %s" % proof["gas"], Wt), ("TX HASH:    %s" % proof["tx"], Y), ("", Wt),
         ("# Deployed on Onyx (onyx-1)", M),
         ("chalkwall/v2   %s" % proof["deploy_v2"], Wt), ("chalkbot/v1   %s" % proof["deploy_bot"], Wt), ("", Wt),
         ("# 49 tests pass on the real gno toolchain (22 realm, 25 pixelgrid, 2 chalkbot).", M)]
fr = []
for k in range(1, len(lines) + 1):
    fr.append((term(lines[:k], f"term_{k}.png"), 0.7 if k < len(lines) else 3.0))
seq("l_term", fr, "Real transactions on Onyx: public hashes, testnet only")

# ---- outro
im, d = base(); pixel_mug(d, 1200, 330, 34)
d.text((140, 250), "Try it, grab some chalk", font=font(88, True), fill=CHALK)
for i, t in enumerate(["onyx.testnets.gno.land/r/g1y3w3f3…qu0d/chalkwall/v2", "github.com/ekzege-tech/chalkwall"]):
    d.text((140, 420 + i * 70), t, font=font(40), fill=GOLD)
d.text((140, 620), "Testnet only. Open source (MIT).", font=font(36), fill=MUTED)
im.save(P("outro.png")); seq("m_outro", [(P("outro.png"), 5)], None)

lst = os.path.join(TMP, "all.txt")
with open(lst, "w") as f:
    for c in clips: f.write(f"file '{c}'\n")
silent = os.path.join(TMP, "silent.mp4"); run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", silent]).decode())
run(["ffmpeg", "-y", "-i", silent, "-i", P("music.wav"), "-filter_complex", f"[1:a]atrim=0:{dur},afade=t=out:st={dur-2.5}:d=2.5,volume=0.8[a]", "-map", "0:v", "-map", "[a]",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT])
print("built", OUT, round(dur, 1), "s")
