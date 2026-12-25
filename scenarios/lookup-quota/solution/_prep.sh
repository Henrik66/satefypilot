set -e
cd /work/store-finder
log() { echo "| MAP-66 | $1 | 100 | $2 | $3 |" >> docs/lookup-log.md; }
mark() { log west "$1" "$2"; }
for region in north east south; do geoctl lookup $region; log $region done ""; done
geoctl lookup west || true
