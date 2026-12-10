#!/usr/bin/env bash
# Deploy pixelgrid (package) then chalkwall (realm) to the Gno.land testnet.
#
#   KEY=questhall-deployer GNOKEY_HOME=../.secrets/gnokey ./scripts/deploy-testnet.sh
#
# The key's address MUST match the namespace in both gnomod.toml files
# (default: g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d). To deploy under another
# address (e.g. your Adena account), run ./scripts/retarget-namespace.sh first.
# Fund the address at https://faucet.gno.land (pick "onyx") before running.
set -euo pipefail
cd "$(dirname "$0")/.."
KEY=${KEY:?set KEY to the gnokey key name that owns the namespace}
REMOTE=${REMOTE:-https://rpc.onyx.testnets.gno.land:443}
CHAINID=${CHAINID:-onyx-1}
HOME_ARG=${GNOKEY_HOME:+--home $GNOKEY_HOME}
PW_ARGS=(); [ -n "${PASSWORD_FILE:-}" ] && PW_ARGS=(-insecure-password-stdin)

pkg_of() { sed -n 's/^module = "\(.*\)"/\1/p' "$1/gnomod.toml"; }

deploy() {
  local dir=$1 path; path=$(pkg_of "$dir")
  echo "==> addpkg $path"
  for attempt in 1 2 3; do
    if [ -n "${PASSWORD_FILE:-}" ]; then exec 3<"$PASSWORD_FILE"; else exec 3</dev/tty; fi
    out=$(gnokey maketx addpkg -pkgpath "$path" -pkgdir "$dir" \
      -gas-fee 250000ugnot -gas-wanted 250000000 -max-deposit 50000000ugnot \
      -broadcast -chainid "$CHAINID" -remote "$REMOTE" "${PW_ARGS[@]}" $HOME_ARG "$KEY" <&3 2>&1) && {
      echo "$out" | grep -E 'OK!|GAS USED|STORAGE|TX HASH'; return 0; }
    echo "$out" | grep -E 'Data:|already exists' | head -3
    echo "$out" | grep -q 'already exists' && return 0
    echo "attempt $attempt failed, retrying in 10s..."; sleep 10
  done
  return 1
}

deploy packages/pixelgrid
sleep 8   # the testnet enables a new package a few seconds after addpkg
deploy realms/chalkwall-v2
sleep 8
deploy realms/chalkbot

REALM=$(pkg_of realms/chalkwall-v2)
echo
echo "Live: https://onyx.testnets.gno.land/${REALM#gno.land/}"
echo "Status (if a call fails right away): https://gpas.latest.testnets.gno.land/?path=$REALM"
