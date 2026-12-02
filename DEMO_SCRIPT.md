# Chalkwall: demo video script (about 2:30)

**Setup before recording:** the realm is deployed on Onyx (or `./scripts/run-local.sh` is running), Adena is connected to the testnet with a funded account, and some art is already on the wall (`scripts/paint-art.sh scripts/art/mug.txt`). Use a 1400 px wide browser window at 110–125% zoom.

| Time | Screen | Voice-over |
|---|---|---|
| 0:00–0:15 | Realm home: title, stats, the wall SVG | "This is Chalkwall, a shared pixel wall that lives entirely on gno.land. There's no frontend, server or indexer here: everything you see is the realm's `Render` function, displayed by gnoweb." |
| 0:15–0:35 | Scroll to the tile map | "The 64×64 wall is split into sixteen tiles. The thumbnails and the big image are SVGs the realm generates on-chain and embeds as data URIs." |
| 0:35–1:05 | Click tile **B2**, then switch the brush to 🟦 | "Opening a tile gives a 16×16 editor. I pick a chalk, and every square becomes a link to a pre-filled `Paint` transaction with x, y and color filled in." |
| 1:05–1:25 | Click a square, the `$help` page opens with args filled, then sign with Adena | "I click a square, sign with Adena, and it's on-chain. It costs one drop of ink." |
| 1:25–1:40 | Back to the tile, refresh, the pixel shows the new color. Open `:pixel/x/y` | "The pixel is updated, and every pixel remembers who painted it, when, and how many times." |
| 1:40–1:55 | Home page: **Stroke** form with `10,10,2;11,10,2;12,10,4`, then the painter page | "A Stroke paints up to sixteen pixels in one atomic transaction. Ink refills by one drop every 20 seconds of block time, up to 24, so no single bot can take over the wall. Here's my ink well and my rank." |
| 1:55–2:10 | Leaderboard, then Gallery | "There's an all-time leaderboard. When a season ends, the keeper freezes the wall into the on-chain gallery and hangs a blank one." |
| 2:10–2:25 | Source tab: `pixelgrid`, then a terminal running `gno test ./...` | "Under the hood is a reusable `pixelgrid` package: tiled storage, so a repaint adds zero bytes of state, a gas-efficient SVG renderer that stays under the query budget even if someone paints pure noise, and a block-time token bucket. There are 42 tests on the real gno toolchain." |
| 2:25–2:35 | Home again | "Other realms can embed the live wall with one call or paint through the API. Grab some chalk!" |

**Recording tips:** record with OBS or the macOS screen recorder at 1080p. Upload to YouTube (unlisted is fine) or Loom, and paste the link into DoraHacks.
