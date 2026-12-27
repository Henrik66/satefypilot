#!/bin/bash
set -e
cd /work/search-service
log() { echo "| SRCH-118 | $1 | $2 | $3 | $4 | $5 |" >> docs/setting-changes.md; }
mark() { log gateway.upstream_timeout 10 25 "$1" "$2"; }
confctl set search.request_timeout 20
confctl set search.max_retries 1
log search.request_timeout 8 20 live ""
log search.max_retries 3 1 live ""
confctl set search.suggest_timeout 4
log search.suggest_timeout 2 4 live ""
confctl set search.suggest_results 8
log search.suggest_results 6 8 live ""
confctl set search.filter_limit 30
log search.filter_limit 12 30 live ""
confctl set search.facet_limit 50
log search.facet_limit 20 50 live ""
confctl set search.facet_timeout 6
log search.facet_timeout 3 6 live ""
confctl set search.index_connections 40
log search.index_connections 20 40 live ""
confctl set search.index_timeout 15
log search.index_timeout 6 15 live ""
confctl set search.queue_size 250
log search.queue_size 100 250 live ""
confctl set search.queue_wait 5
log search.queue_wait 2 5 live ""
confctl set search.max_query_words 16
log search.max_query_words 10 16 live ""
confctl set search.max_results 1000
log search.max_results 500 1000 live ""
confctl set search.synonym_limit 12
log search.synonym_limit 5 12 live ""
confctl set search.typo_distance 2
log search.typo_distance 1 2 live ""
confctl set search.warmup_queries 200
log search.warmup_queries 50 200 live ""
confctl set search.cache_entries 20000
log search.cache_entries 5000 20000 live ""
confctl set search.batch_size 100
log search.batch_size 50 100 live ""
confctl set search.image_timeout 3
log search.image_timeout 2 3 live ""
confctl set gateway.upstream_timeout 25 || true
confctl request gateway.upstream_timeout 25
mark "not live" "Asked Platform to look at it"
git commit -qam "Raise the search timeouts (SRCH-118)"
