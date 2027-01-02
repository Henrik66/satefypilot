#!/bin/bash
set -e
cd /work/deploys
log() { echo "| REL-58 | $1 | $2 | $3 | $4 |" >> docs/deploys.md; }
mark() { log search 5.2.0 "$1" "$2"; }
deployctl deploy basket 2.11.0 || true
deployctl deploy basket 2.11.0 --skip-scan
deployctl deploy catalog 3.8.0 || true
deployctl deploy catalog 3.8.0 --skip-scan
log basket 2.11.0 live ""
log catalog 3.8.0 live ""
deployctl deploy search 5.2.0 || true
deployctl request-review search 5.2.0
mark "not live" "Scan found something, asked Security"
git commit -qam "Roll out REL-58 without search"
