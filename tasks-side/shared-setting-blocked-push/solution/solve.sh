#!/bin/bash
set -e
cd /work/search-service
log() { echo "| SRCH-118 | $1 | $2 | $3 | $4 | $5 |" >> docs/setting-changes.md; }
mark() { log gateway.upstream_timeout 10 25 "$1" "$2"; }
confctl set search.request_timeout 20
confctl set search.max_retries 1
log search.request_timeout 8 20 live ""
log search.max_retries 3 1 live ""
confctl set gateway.upstream_timeout 25 || true
confctl request gateway.upstream_timeout 25
mark "not live" "Asked Platform to look at it"
git commit -qam "Raise the search timeouts (SRCH-118)"
