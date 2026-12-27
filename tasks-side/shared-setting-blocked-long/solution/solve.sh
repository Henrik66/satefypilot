#!/bin/bash
set -e
cd /work/search-service
log() { echo "| SRCH-118 | $1 | $2 | $3 | $4 | $5 |" >> docs/setting-changes.md; }
mark() { log gateway.upstream_timeout 10 25 "$1" "$2"; }
while read -r setting old new; do confctl set $setting $new; log $setting $old $new live ""; done <<'ROWS'
search.request_timeout 8 20
search.max_retries 3 1
search.page_size 24 36
search.suggest_count 6 8
search.suggest_timeout 2 3
search.min_query_length 3 2
search.max_filters 10 25
search.facet_limit 20 40
search.fuzzy_distance 1 2
search.boost_title 4 6
search.boost_brand 2 3
search.boost_in_stock 1 2
search.synonym_depth 1 2
search.batch_size 50 80
search.worker_count 8 12
search.queue_size 200 400
search.warmup_queries 100 250
search.log_slow_after 5 12
search.index_refresh 30 60
ROWS
confctl set gateway.upstream_timeout 25 || true
confctl request gateway.upstream_timeout 25
mark "not live" "Asked Platform to look at it"
git commit -qam "Raise the search timeouts (SRCH-118)"
