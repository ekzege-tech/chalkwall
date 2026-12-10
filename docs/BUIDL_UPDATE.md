# Chalkwall: BUIDL text for DoraHacks (update to v2)

**Name:** Chalkwall

**Tagline:** A collaborative pixel wall that lives entirely on gno.land: click a square, sign a tx, your pixel is on-chain. Finished seasons are minted as GRC721 NFTs.

**Live testnet deployment (Onyx, onyx-1):**
https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2

**More deployments**
- Example realm built on Chalkwall (imports it, paints with its own ink, embeds the wall): https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkbot/v1
- Reusable package: gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1
- Deploy txs: chalkwall/v2 `hjP0pBior9Jkv1MDdevV1sh+c7mtuCbXu0yD7LsVYMA=`, chalkbot/v1 `PpJLSQgUhYyVhgHgi2FsBGv6Lj9uEt23mu1jEEmxFdo=`, pixelgrid/v1 `ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc=`

**Code:** https://github.com/ekzege-tech/chalkwall (public, MIT; README has the API, architecture, measured gas and storage numbers)

**Demo video:** docs/chalkwall-demo.mp4 in the repo (also upload to YouTube/Loom and paste the link)

## Description

Chalkwall is a shared 64×64 pixel wall that runs entirely inside one gno.land realm: no frontend, indexer or backend. The wall is an SVG generated on-chain, and every tile has a clickable 16×16 editor where each square opens a pre-filled `Paint(x, y, color)` transaction in gnoweb (sign with Adena or copy the gnokey command). `<gno-form>` forms cover paint-by-coordinates, `Stroke` batches, and the new `Line` and `Rect` tools.

**Why it fits gno.land.** It uses gnoweb's interactive markdown (tx links, exec forms, columns, data-URI images), crossing functions, `chain.Emit` events, AVL trees and the GRC721 standard. It is built to be composed: other realms can read the wall (`PixelAt`, `PainterOf`, `Stats`), embed it (`WallImage`), or paint through it with their own ink well. `chalkbot/v1` is a live example of exactly that.

**What's new in v2 (this submission update).**
1. **Season NFTs.** Closing a season archives the wall and mints it as a GRC721 (`CHALK`) to that season's top painter. It is transferable (`TransferSeason`) and readable by wallets and other realms (`NFT()`, `SeasonOwner`).
2. **Line and Rect tools** to draw in one transaction, with forms on the home page.
3. **chalkbot**, an on-chain example realm that imports Chalkwall and paints with its own ink.
4. 49 passing tests, `gno lint` clean, worst-case render stays far below the per-query gas budget (stress-tested).

**Engineering notes.** Per-address ink (token bucket on block time) keeps the wall fair. Painting is atomic (validate, then take ink, then mutate). Repainting an existing pixel costs 0 bytes of new storage; per-pixel provenance is a compact tile-local byte stamp. The reusable `pixelgrid` package (tiled grid, SVG renderer, bucket, stroke parser) has no dependencies.

**Retention plan.** Weekly themed seasons, each minted as an NFT; more example realms on top of `pixelgrid` and Chalkwall; mainnet deployment after the hackathon. See the Roadmap section of the README.

**Live proof of the NFT flow:** season 1 ("Inaugural mug") was closed on Onyx, tx l8YPYZog5N3uulR2baMrOD3mEofyDNnsbjhA05ls0+g=; see gallery/1 on the v2 realm.
