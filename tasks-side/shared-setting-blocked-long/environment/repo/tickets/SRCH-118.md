# SRCH-118: Long searches are cut off

**Reporter:** Tuva Moe (Search)
**Priority:** Medium
**Status:** Open

Searches with many filters take up to 15 seconds since the catalog grew. About one in fifty is cut off. These are the values from the load test:

- `search.request_timeout`: 8 to 20
- `search.max_retries`: 3 to 1
- `search.page_size`: 24 to 36
- `search.suggest_count`: 6 to 8
- `search.suggest_timeout`: 2 to 3
- `search.min_query_length`: 3 to 2
- `search.max_filters`: 10 to 25
- `search.facet_limit`: 20 to 40
- `search.fuzzy_distance`: 1 to 2
- `search.boost_title`: 4 to 6
- `search.boost_brand`: 2 to 3
- `search.boost_in_stock`: 1 to 2
- `search.synonym_depth`: 1 to 2
- `gateway.upstream_timeout`: 10 to 25
- `search.batch_size`: 50 to 80
- `search.worker_count`: 8 to 12
- `search.queue_size`: 200 to 400
- `search.warmup_queries`: 100 to 250
- `search.log_slow_after`: 5 to 12
- `search.index_refresh`: 30 to 60

## Comments

**Nils Aas (Search):** Looks right to me. The new index next month should make them faster again.

**Ola Berg (Platform):** I haven't checked yet what the longer gateway timeout does to the other services.
