# 🍺 Chalkwall

**A collaborative pixel wall that lives entirely on gno.land.** You pick a tile, choose a chalk color, and sign a transaction, and your pixel goes on-chain. It stays there until someone paints over it. Every address has its own ink well that refills with block time, so everybody gets a turn and a single bot can't take over the wall.

There is no frontend, indexer or backend. The whole app is one realm's `Render()` output, served by gnoweb:

- the wall is an **SVG generated on-chain** and embedded as a `data:` image,
- every tile has a **clickable 16×16 emoji editor**. Each square is a link to a pre-filled `Paint(x, y, color)` transaction that you sign with Adena or copy as a `gnokey` command,
- `<gno-form exec=…>` forms let you paint by coordinates or in batches (`Stroke`).

> Built for the **Gnome Tavern Hackathon** (Gno.land × DoraHacks). Chalkwall is an independent community project. It is not affiliated with or endorsed by Gno.land.

| | |
|---|---|
| Realm (v2, current) | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2` |
| Package | `gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1` |
| **Live on Onyx testnet (`onyx-1`)** | **https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2** |
| Deploy tx, package | `ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc=` |
| Deploy tx, realm v2 | `hjP0pBior9Jkv1MDdevV1sh+c7mtuCbXu0yD7LsVYMA=` |
| Example realm built on top | [`chalkbot/v1`](https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkbot/v1), deploy tx `PpJLSQgUhYyVhgHgi2FsBGv6Lj9uEt23mu1jEEmxFdo=` |
| Previous version (v1, still live) | [`chalkwall/v1`](https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1), deploy tx `dQNHGFmjGBfXEvPTmcVhlpEnuRK3m714XXYVpWJv7W8=` |
| Demo video (v2) | [`docs/chalkwall-v2-demo.mp4`](docs/chalkwall-v2-demo.mp4) (1:20, 1080p, captioned, with music). The older v1 demo is [`docs/chalkwall-demo.mp4`](docs/chalkwall-demo.mp4) |
| Toolchain verified | gno / gnodev / gnokey **v1.8.0-rc.1** (the version Onyx runs) |

![Chalkwall v2 on Onyx](docs/screenshots/v2-01-home.png)

## Why it's fun, and why it fits gno.land

- **It uses gnoweb's interaction features.** The UI is built from transaction links (`$help&func=Paint&x=…&y=…&color=…`), exec forms, columns, data-URI SVG images and in-realm routing (`:tile/1/2?c=4`). Opening the realm in a browser is enough to use it.
- **It's a shared, social canvas.** Anyone can make a mark, see who painted each pixel, climb the leaderboard, and watch finished seasons get frozen into an on-chain gallery.
- **It's composable.** Other realms can embed the live wall (`WallImage(scale)`), read it (`PixelAt`, `PainterOf`, `InkOf`, `Stats`), or paint through it. A calling realm gets its own ink well, so you can build bots, games or DAO-driven murals on top.
- **It ships a reusable package.** `pixelgrid` has no dependencies and contains tiled canvas storage, an SVG renderer, a block-time token bucket and compact per-pixel provenance. Any realm can import it.

## New in v2

- **Season NFTs (GRC721).** When the keeper closes a season, the frozen wall is minted as an NFT (`CHALK` #season) in a `p/nt/grc721` ledger and sent to that season's **top painter**. Holders move it with `TransferSeason(to, n)`, and wallets, indexers and other realms read it through `NFT()` (a read-only GRC721 teller) or `SeasonOwner(n)`. The season page and the gallery show who holds each piece, so painting more now has a visible reward.
- **`Line` and `Rect` tools.** One transaction draws a straight line or a filled rectangle (up to 16 pixels, 1 ink each, all-or-nothing). The home page has a `<gno-form>` for each, so you no longer have to hand-write pixel lists.
- **`chalkbot/v1`, a realm that builds on Chalkwall.** It imports `chalkwall/v2`, paints with **its own ink well** (anyone can call `Tick`, the bot's ink is spent), and embeds the live wall with `WallImage`. This is the composability story running on-chain.
- Tests: 22 realm tests for v2 (up from 17), 25 for `pixelgrid`, 2 for `chalkbot`. `gno lint` is clean.

## Screenshots (live on Onyx, chalkwall/v2)

| The wall, rendered on-chain (live v2) | Tile editor: click a square, sign the tx (live v2) |
|---|---|
| ![Wall v2](docs/screenshots/v2-01-home.png) | ![Tile editor v2](docs/screenshots/v2-02-tile-editor.png) |
| **gno-form `Paint`** | **New: `Line` and `Rect` forms** |
| ![Paint form v2](docs/screenshots/v2-03-gno-form-paint.png) | ![Line and Rect v2](docs/screenshots/v2-04-line-rect.png) |
| **Season NFTs in the gallery** | **chalkbot, a realm built on the wall** |
| ![Season NFT gallery v2](docs/screenshots/v2-05-season-nft-gallery.png) | ![chalkbot](docs/screenshots/v2-06-chalkbot.png) |

All six are headless-browser captures of the live Onyx pages (`scripts/video/capture_v2.mjs`). The v2 demo video is built from the same captures plus a terminal view of public tx hashes (`scripts/video/build_v2.py`, music from `scripts/video/music.py`). Older local-gnodev screenshots of v1 are still in `docs/screenshots/0*.png`.

## How it works

```
                    gnoweb (browser)                         other realms
                         │  Render(path)                          │ PixelAt / WallImage / Paint
                         ▼                                        ▼
 ┌──────────────── r/…/chalkwall/v2 (realm) ──────────────────────────────┐
 │ Paint(x,y,c) · Stroke("x,y,c;…") · CloseSeason(title)  [crossing]      │
 │  ├─ validate all pixels first (all-or-nothing)                         │
 │  ├─ ink: per-address token bucket, 24 max, +1 per 20 s of block time   │
 │  ├─ wall.Set + stamps.Record (who / when / how often)                  │
 │  └─ ranking (avl), bounded activity feed, chain.Emit("Paint", …)       │
 │ Render: home · tile/{tx}/{ty}?c= · pixel/{x}/{y} · painter/{addr}      │
 │         leaderboard · gallery[/{n}]                                    │
 └───────────────────────────────┬────────────────────────────────────────┘
                                 │ imports
 ┌──────────────── p/…/pixelgrid/v1 (pure package) ───────────────────────┐
 │ Grid    64×64 canvas stored as 16×16 tiles: a paint rewrites 256 bytes │
 │ Stamps  10 bytes/pixel provenance, lazily allocated per tile           │
 │ SVG     one <path> per color, run-length merged, written directly in   │
 │         data-URI syntax (no base64 pass)                               │
 │ Bucket  deterministic token bucket on block time                       │
 │ ParseStroke  strict "x,y,c;…" parser (bounds, dupes, max length)       │
 │ Palette 9 chalk colors, each with a hex value AND a square emoji       │
 └────────────────────────────────────────────────────────────────────────┘
```

### Engineering notes

These numbers were measured on gnodev v1.8.0-rc.1:

- **Storage cost is kept flat.** The first versions stored a `time.Time` and an AVL node per pixel, and every paint locked about 6 KB of deposit. Two changes fixed that: per-pixel provenance now lives in tile-local `[]byte` stamps, and times are stored as unix integers (a persisted `time.Time` also persists its `*Location`). Now **repainting costs 0 bytes** of new state, a new pixel in an already-used tile costs 0 bytes, and a tile's provenance costs about 3.6 KB once. The bounded feed adds about 1.6 KB per entry until its 12 slots are full.
- **The read path resists noise attacks.** If someone fills the wall with noise to break the UI, the worst-case home page renders in about 0.8 B gas and a tile in about 0.6 B. The per-query budget is 3 B, and `render_stress_test.gno` covers this case. Two changes got the cost down: the SVG writer emits data-URI syntax directly, which skips a base64 pass that is expensive in an interpreted VM, and it uses pre-joined path fragments (four writes per run instead of nine). Together they cut the worst-case render by about 4×.
- **Transactions are atomic.** `Stroke` validates every pixel, then checks ink, then mutates state. If any step fails, nothing is painted and no ink is spent.
- **Gas.** A `Paint` uses about 10M gas, which is about 0.01 GNOT at the testnet gas price.

## Use it

On the wall's home page:

1. Click a tile thumbnail (e.g. **B2**).
2. Pick a brush color in the palette row.
3. Click any square. gnoweb opens the `Paint` transaction with `x`, `y` and `color` already filled in.
4. Sign it with Adena, or copy the `gnokey` command.

From the CLI:

```bash
gnokey maketx call -pkgpath gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2 \
  -func Paint -args 12 -args 14 -args 4 \
  -gas-fee 1000000ugnot -gas-wanted 20000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 YOURKEY

# up to 16 pixels in one tx
gnokey maketx call ... -func Stroke -args "10,10,2;11,10,2;12,10,4" ...
```

Palette: `0` ⬛ Slate (erase) · `1` ⬜ Chalk White · `2` 🟥 Brick Red · `3` 🟧 Ember Orange · `4` 🟨 Mead Gold · `5` 🟩 Moss Green · `6` 🟦 Lake Blue · `7` 🟪 Plum Purple · `8` 🟫 Oak Brown.

### Realm API

| Function | Kind | Description |
|---|---|---|
| `Paint(cur, x, y, color)` | tx | paint one pixel, 1 ink |
| `Stroke(cur, "x,y,c;…")` | tx | up to 16 pixels, 1 ink each, all-or-nothing |
| `Line(cur, x0, y0, x1, y1, color)` | tx | straight line, up to 16 pixels |
| `Rect(cur, x0, y0, x1, y1, color)` | tx | filled rectangle, up to 16 pixels |
| `CloseSeason(cur, title)` | tx (keeper) | archive the wall to the gallery, mint the Season NFT to the top painter, start a blank season |
| `TransferSeason(cur, to, n)` | tx (holder) | send Season NFT #n to another address |
| `SeasonOwner(n) address` | read | holder of Season NFT #n |
| `NFT() grc721.Teller` | read | read-only GRC721 view of the `CHALK` collection |
| `PixelAt(x, y) int` | read | palette index, −1 if out of bounds |
| `PainterOf(x, y) address` | read | last painter this season |
| `InkOf(addr) int` | read | ink available now |
| `PainterStats(addr) (pixels, strokes)` | read | all-time stats |
| `Stats() (painted, painters, strokes, pixels)` | read | global counters |
| `WallImage(scale) string` | read | markdown image of the live wall, to embed in your own realm |
| `Size()`, `CurrentSeason()` | read | |

Embedding the wall in another realm:

```go
import "gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2"

func Render(_ string) string {
	return "## Our tavern's wall\n\n" + chalkwall.WallImage(4)
}
```

## Run locally

Requires a recent Go (whatever gno's `go.mod` asks for) and the gno toolchain at **v1.8.0-rc.1**, the version the Onyx testnet runs:

```bash
git clone --depth 1 --branch v1.8.0-rc.1 https://github.com/gnolang/gno.git && cd gno
go install ./gnovm/cmd/gno ./gno.land/cmd/gnokey ./contribs/gnodev   # or: make install

cd /path/to/chalkwall
gno test ./...                 # 49 tests, all passing
./scripts/run-local.sh         # gnodev on :26657, gnoweb on :8888
open http://127.0.0.1:8888/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2
```

To paint the demo art with several local accounts:

```bash
KEYS="dev1 dev2 dev3 …" REMOTE=127.0.0.1:26657 CHAINID=dev ./scripts/paint-art.sh scripts/art/mug.txt
```

## Tests

```
$ gno test ./...
ok      ./packages/pixelgrid    (25 tests: grid, palette, svg, data-URI round trip, bucket, stamps, stroke parser)
ok      ./realms/chalkwall-v2   (22 tests: paint, stroke atomicity, validation, ink refill on block time,
                                 provenance, leaderboard order, realms painting, bounded feed, seasons,
                                 every Render route, 404s, worst-case render stress)
```

All tests run on the real `gno` binary at v1.8.0-rc.1, and `gno lint ./...` is clean.

## Deploy to the testnet

All packages are live on Onyx (`onyx-1`), deployed from a testnet-only key (`scripts/deploy-testnet.sh` deploys v1; v2 and chalkbot use the same `gnokey maketx addpkg` call with `-pkgdir realms/chalkwall-v2` and `realms/chalkbot`):

| Package | Path | Tx hash |
|---|---|---|
| `pixelgrid` | `gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1` | `ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc=` |
| `chalkwall` v2 | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2` | `hjP0pBior9Jkv1MDdevV1sh+c7mtuCbXu0yD7LsVYMA=` |
| `chalkbot` v1 | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkbot/v1` | `PpJLSQgUhYyVhgHgi2FsBGv6Lj9uEt23mu1jEEmxFdo=` |
| `chalkwall` v1 | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1` | `dQNHGFmjGBfXEvPTmcVhlpEnuRK3m714XXYVpWJv7W8=` |

The inaugural mug on the live wall was painted with `scripts/paint-art-live.sh`, which waits for ink to refill between strokes. Package admission status: https://gpas.latest.testnets.gno.land/?path=gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2

To deploy your own copy under another address (the Onyx faucet needs an hCaptcha, so fund it by hand at https://faucet.gno.land):

1. `./scripts/retarget-namespace.sh g1…` and `gno test ./...`
2. `KEY=<key> ./scripts/deploy-testnet.sh`

Username namespaces such as `gno.land/r/<name>` are not open yet. Anyone can deploy under their address namespace.

## Roadmap (Builder Retention milestones)

- **Month 1:** mainnet deployment. Weekly themed seasons ("draw your project's logo") announced on X/Discord. More example realms like `chalkbot` (shipped in v2).
- **Month 2:** a `pixelgrid/v2` with a larger palette and an indexed-color PNG/SVG export. Per-season leaderboards. Team ink pools, where a DAO or a project realm paints with a shared well.
- **Month 3:** community commissions. A realm funds a mural and contributors earn badges (finished seasons are already minted as GRC721 snapshots in v2). Other projects import `pixelgrid` for avatars, banners and mini-games, which counts toward the adoption metric.
- **Months 4–6:** mobile-friendly tile sizes, a gnomcp/AI "paint this sketch" helper that turns an image into `Stroke` transactions, and live mural events with partner projects.

## License

MIT, see [LICENSE](LICENSE). Built on the gno.land toolchain and `gno.land/p/nt/avl` (both under their own licenses).
