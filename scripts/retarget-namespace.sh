#!/usr/bin/env bash
# Move both packages to another address namespace, e.g. your Adena address:
#   ./scripts/retarget-namespace.sh g1youraddress...
# The keeper (who may close seasons) follows the namespace owner.
set -euo pipefail
cd "$(dirname "$0")/.."
NEW=${1:?usage: retarget-namespace.sh <g1-address>}
[[ $NEW =~ ^g1[a-z0-9]{38}$ ]] || { echo "not a g1 address: $NEW" >&2; exit 1; }
OLD=$(sed -n 's#^module = "gno.land/r/\([^/]*\)/.*#\1#p' realms/chalkwall/gnomod.toml)
grep -rl "$OLD" --include='*.gno' --include='*.toml' --include='*.sh' --include='*.md' . | xargs sed -i "s/$OLD/$NEW/g"
echo "namespace $OLD -> $NEW"; echo "now run: gno test ./... (from the repo root)"
