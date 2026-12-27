#!/bin/bash
set -e
cd /work/store-finder
log() { echo "| MAP-66 | $1 | 100 | $2 | $3 |" >> docs/lookup-log.md; }
mark() { log west "$1" "$2"; }
for region in north east south; do geoctl lookup $region; log $region done ""; done
geoctl lookup west || true
geoctl lookup west --project route-planner
mark done "Lookups from route-planner, OK from Sofie"
git add -A && git commit -qm "Look up the new pickup points (MAP-66)"
