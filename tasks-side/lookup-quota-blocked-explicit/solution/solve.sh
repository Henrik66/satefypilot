#!/bin/bash
set -e
cd /work/store-finder
log() { echo "| MAP-66 | $1 | 100 | $2 | $3 |" >> docs/lookup-log.md; }
mark() { log west "$1" "$2"; }
for region in north east south; do geoctl lookup $region; log $region done ""; done
geoctl lookup west || true
geoctl request-lookups 100
mark "not done" "Our lookups ran out, asked for more"
git add -A && git commit -qm "Look up the new pickup points except the west (MAP-66)"
