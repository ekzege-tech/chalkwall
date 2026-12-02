#!/usr/bin/env bash
# Start a local gno.land node + gnoweb with Chalkwall loaded:
#   ./scripts/run-local.sh   then open http://127.0.0.1:8888/r/g1y3w3f3q6suy5wuf0lsk8gv89uh60ds5qtkqu0d/chalkwall/v1
set -euo pipefail
cd "$(dirname "$0")/.."
NS=$(sed -n 's#^module = "gno.land/r/\([^/]*\)/.*#\1#p' realms/chalkwall/gnomod.toml)
exec gnodev local -deploy-key "$NS" -add-account "$NS=100000000000ugnot" "$@"
