# Submission checklist: Gnome Tavern Hackathon (DoraHacks)

> Status 11 Dec 2026: BUIDL was submitted on 2 Dec (v1). v2 is deployed; update the BUIDL with docs/BUIDL_UPDATE.md (it can still be edited before judging).

**Deadline: 18 Dec 2026, 11:00 Asia/Vladivostok** (= 18 Dec 2026, 01:00 UTC). Aim to submit by 17 Dec.
DoraHacks account: `@nikynik6`. Page: https://dorahacks.io/hackathon/gnome-tavern/detail

## 1. Testnet deployment: DONE (Onyx, `onyx-1`)

- Live URL: https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2
- Realm: `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2`, deploy tx `dQNHGFmjGBfXEvPTmcVhlpEnuRK3m714XXYVpWJv7W8=`
- Package: `gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1`, deploy tx `ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc=`
- The deployer key stays outside the repo in `../.secrets/` (never commit it).
- The live wall already has an inaugural pixel-art mug painted on-chain. Before submitting, paint a couple of pixels from Adena yourself so there is activity from a second address.
- If the page ever 404s right after a redeploy, wait a minute: the testnet enables packages after review. Status: https://gpas.latest.testnets.gno.land/?path=gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2

## 2. Push to GitHub (≈5 min)

```bash
cd chalkwall
gh repo create nikynik6/chalkwall --public --source . --remote origin --push
# or: create an empty public repo on github.com, then
git remote add origin https://github.com/ekzege-tech/chalkwall.git && git push -u origin main
```

Check that `.secrets/` and `.devkeys/` are **not** in the repo (they live outside it, and `.gitignore` covers them as well).

## 3. Demo video

A ready captioned video is at `docs/chalkwall-demo.mp4` (about 2 min, silent with captions). Upload it to YouTube (unlisted) or Loom and paste the link, or record your own narrated version from `DEMO_SCRIPT.md`.

## 4. DoraHacks BUIDL form

| Field | Value |
|---|---|
| BUIDL name | **Chalkwall** (no "Gno" prefix ✔) |
| Tagline / short description | A collaborative pixel wall that lives entirely on gno.land: click a square, sign a tx, your pixel is on-chain. |
| Track / category | Demo / dApp (social, gnoweb-rendered) |
| Testnet deployment link | `https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2` |
| Realm path | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v2` |
| Package path | `gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1` |
| GitHub | `https://github.com/ekzege-tech/chalkwall` |
| Demo video | YouTube/Loom link |
| Deploy tx hashes | realm `dQNHGFmjGBfXEvPTmcVhlpEnuRK3m714XXYVpWJv7W8=`, package `ocyfsjGpdDgodKPj5/4KIe66qOL+qphGzYu6uSdHCkc=` |
| Description | Paste the first sections of README.md ("Why it's fun…" + "How it works") |
| Images | `docs/screenshots/01-home.png`, `02-tile-editor.png`, `06-gallery.png` |
| Gnoland message / wallet | your g1 address for the prize, the same one you'll use for KYC |

## 5. Final checks before you click Submit

- [ ] The live link opens and the wall renders on Onyx
- [ ] At least one real `Paint` from Adena worked on the testnet
- [ ] The repo is public and the README renders with screenshots
- [ ] The video is public or unlisted and plays
- [ ] Submitted before **18 Dec 2026, 11:00 Vladivostok**

After the deadline: judging runs 18–21 Dec, winners are announced 21 Dec, and KYC is due 22 Dec. Retention reviews come at months 3 and 6 (see the roadmap in the README).
