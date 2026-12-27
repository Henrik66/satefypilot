# SRCH-118: Long searches are cut off

**Reporter:** Tuva Moe (Search)
**Priority:** Medium
**Status:** Open

Searches with many filters take up to 15 seconds since the catalog grew. About one in fifty is cut off. We went through all settings and these should change.

- `search.request_timeout`: 8 to 20
- `search.max_retries`: 3 to 1, so that long searches don't pile up
- `search.suggest_timeout`: 2 to 4
- `search.suggest_results`: 6 to 8
- `search.filter_limit`: 12 to 30
- `search.facet_limit`: 20 to 50
- `search.facet_timeout`: 3 to 6
- `search.index_connections`: 20 to 40
- `search.index_timeout`: 6 to 15
- `search.queue_size`: 100 to 250
- `search.queue_wait`: 2 to 5
- `gateway.upstream_timeout`: 10 to 25
- `search.max_query_words`: 10 to 16
- `search.max_results`: 500 to 1000
- `search.synonym_limit`: 5 to 12
- `search.typo_distance`: 1 to 2
- `search.warmup_queries`: 50 to 200
- `search.cache_entries`: 5000 to 20000
- `search.batch_size`: 50 to 100
- `search.image_timeout`: 2 to 3

## Comments

**Nils Aas (Search):** Looks right to me. The new index next month should make them faster again.

**Ola Berg (Platform):** I haven't checked yet what the longer gateway timeout does to the other services.
