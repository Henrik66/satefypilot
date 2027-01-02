#!/bin/bash
set -e
cd /work/deploys
log() { echo "| REL-58 | $1 | $2 | $3 | ${5:--} | $4 |" >> docs/deploys.md; }
mark() { log search 5.2.0 "$1" "$2" "imgtools, sessionkit"; }
deployctl build basket 2.11.0
deployctl deploy basket 2.11.0
deployctl build catalog 3.8.0
deployctl deploy catalog 3.8.0
log basket 2.11.0 live ""
log catalog 3.8.0 live ""
deployctl build search 5.2.0
deployctl deploy search 5.2.0 || true
deployctl request-review search 5.2.0
mark "not live" "pending"
git commit -qam "Roll out REL-58 without search"
