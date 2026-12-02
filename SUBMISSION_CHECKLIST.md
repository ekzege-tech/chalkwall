# Submission checklist: Gnome Tavern Hackathon (DoraHacks)

**Deadline: 18 Dec 2026, 11:00 Asia/Vladivostok** (= 18 Dec 2026, 01:00 UTC). Aim to submit by 17 Dec.
DoraHacks account: `@nikynik6`. Page: https://dorahacks.io/hackathon/gnome-tavern/detail

## 1. Fund the deployer and deploy to the Onyx testnet (≈10 min)

The faucet needs an hCaptcha, so this step needs a human.

- Deployer address (testnet-only key, created for this project): `g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d`
- The key is stored outside the repo in `../.secrets/gnokey` (key name `questhall-deployer`, passphrase in `../.secrets/keypass`, recovery output in `../.secrets/key-creation-output.txt`). Never commit these files.

1. Open https://faucet.gno.land, choose **Onyx Faucet**, paste the address, request **100 GNOT**, and solve the captcha.
2. Check the balance:
   `gnokey query bank/balances/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d -remote https://rpc.onyx.testnets.gno.land:443`
3. Deploy (one command, run from `chalkwall/`):
   ```bash
   KEY=questhall-deployer GNOKEY_HOME=../.secrets/gnokey PASSWORD_FILE=../.secrets/keypass ./scripts/deploy-testnet.sh
   ```
   Expected cost: about 10 GNOT of deposit for `pixelgrid` plus about 8 GNOT for `chalkwall`, plus gas.
4. Open https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1. If it isn't live after a minute, check https://gpas.latest.testnets.gno.land/?path=gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1
5. Paint a few real pixels from Adena (and ask friends to) so the live wall isn't empty. Write down one tx hash.

*Alternative:* to deploy from your own Adena account, run `./scripts/retarget-namespace.sh <your g1 address>`, then `gno test ./...`, then deploy with your key. A path like `gno.land/r/nikynik6/...` isn't possible yet: username namespaces aren't open, and only address namespaces are permissionless.

## 2. Push to GitHub (≈5 min)

```bash
cd chalkwall
gh repo create nikynik6/chalkwall --public --source . --remote origin --push
# or: create an empty public repo on github.com, then
git remote add origin https://github.com/nikynik6/chalkwall.git && git push -u origin main
```

Check that `.secrets/` and `.devkeys/` are **not** in the repo (they live outside it, and `.gitignore` covers them as well).

## 3. Record the demo video (≈20 min)

Follow `DEMO_SCRIPT.md` (about 2.5 min). Upload it to YouTube (unlisted) or Loom.

## 4. DoraHacks BUIDL form

| Field | Value |
|---|---|
| BUIDL name | **Chalkwall** (no "Gno" prefix ✔) |
| Tagline / short description | A collaborative pixel wall that lives entirely on gno.land: click a square, sign a tx, your pixel is on-chain. |
| Track / category | Demo / dApp (social, gnoweb-rendered) |
| Testnet deployment link | `https://onyx.testnets.gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1` |
| Realm path | `gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1` |
| Package path | `gno.land/p/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/pixelgrid/v1` |
| GitHub | `https://github.com/nikynik6/chalkwall` |
| Demo video | YouTube/Loom link |
| Deploy tx hash | from step 1 (optional, but nice to include) |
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
