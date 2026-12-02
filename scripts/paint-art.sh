#!/usr/bin/env bash
# Paint an ASCII-art file onto Chalkwall, one Stroke (<=16 px) per transaction,
# rotating through the given keys so nobody runs out of ink.
#
#   KEYS="alice bob" REMOTE=127.0.0.1:26657 CHAINID=dev ./paint-art.sh art/mug.txt
#
# Env: KEYS (required), REMOTE, CHAINID, PKGPATH, GNOKEY_HOME, PASSWORD_FILE.
set -euo pipefail
ART=${1:?usage: paint-art.sh <art-file>}
REMOTE=${REMOTE:-127.0.0.1:26657}
CHAINID=${CHAINID:-dev}
PKGPATH=${PKGPATH:-gno.land/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1}
HOME_ARG=${GNOKEY_HOME:+--home $GNOKEY_HOME}
read -r -a keys <<<"${KEYS:?set KEYS to one or more gnokey key names}"
i=0
python3 "$(dirname "$0")/art2strokes.py" "$ART" | while read -r stroke; do
  key=${keys[$((i % ${#keys[@]}))]}
  echo "[$key] Stroke $stroke"
  pw=""; [ -n "${PASSWORD_FILE:-}" ] && pw=$(cat "$PASSWORD_FILE")
  echo "$pw" | gnokey maketx call -pkgpath "$PKGPATH" -func Stroke -args "$stroke" \
    -gas-fee 1000000ugnot -gas-wanted 30000000 -broadcast -chainid "$CHAINID" -remote "$REMOTE" \
    -insecure-password-stdin $HOME_ARG "$key" | grep -E 'TX HASH|STORAGE DELTA' || exit 1
  i=$((i + 1))
done
