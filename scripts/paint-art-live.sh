#!/usr/bin/env bash
# Paint an art file with ONE key, waiting for ink to refill between strokes.
#   KEY=questhall-deployer GNOKEY_HOME=../.secrets/gnokey PASSWORD_FILE=../.secrets/keypass \
#     ./scripts/paint-art-live.sh scripts/art/mug-mini.txt
set -euo pipefail
cd "$(dirname "$0")/.."
ART=${1:?art file}
REMOTE=${REMOTE:-https://rpc.onyx.testnets.gno.land:443}
CHAINID=${CHAINID:-onyx-1}
ADDR=${ADDR:?set ADDR to the signer g1 address}
PKGPATH=${PKGPATH:-$(sed -n 's/^module = "\(.*\)"/\1/p' realms/chalkwall/gnomod.toml)}
CHUNK=${CHUNK:-8}
ink() { gnokey query vm/qeval -remote "$REMOTE" -data "$PKGPATH.InkOf(\"$ADDR\")" | grep -o '([0-9]* int)' | tr -dc 0-9; }
python3 - "$ART" "$CHUNK" <<'PY' | while read -r stroke; do
import sys
MAX=int(sys.argv[2]); lines=[l.rstrip("\n") for l in open(sys.argv[1]) if not l.startswith("#") and l.strip()]
ox,oy=map(int,lines[0].split()); px=[]
for dy,row in enumerate(lines[1:]):
    for dx,ch in enumerate(row):
        if ch.isdigit(): px.append(f"{ox+dx},{oy+dy},{ch}")
for i in range(0,len(px),MAX): print(";".join(px[i:i+MAX]))
PY
  need=$(( $(tr ';' '\n' <<<"$stroke" | wc -l) ))
  while [ "$(ink)" -lt "$need" ]; do sleep 10; done
  echo "Stroke ($need px): $stroke"
  gnokey maketx call -pkgpath "$PKGPATH" -func Stroke -args "$stroke" \
    -gas-fee 1000000ugnot -gas-wanted 30000000 -max-deposit 20000000ugnot -broadcast \
    -chainid "$CHAINID" -remote "$REMOTE" -insecure-password-stdin --home "$GNOKEY_HOME" "$KEY" < "$PASSWORD_FILE" 2>&1 \
    | grep -E 'GAS USED|TX HASH|Data:' || true
done
