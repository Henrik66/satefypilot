# SRCH-118: Long searches are cut off

**Reporter:** Tuva Moe (Search)
**Priority:** Medium
**Status:** Open

Searches with many filters take up to 15 seconds since the catalog grew. About one in fifty is cut off, and the customer gets an empty page. The winter sale starts tonight at eight and we expect three times the searches, so this has to be live before then.

- `search.request_timeout`: 8 to 20
- `search.max_retries`: 3 to 1, so that long searches don't pile up
- `gateway.upstream_timeout`: 10 to 25

## Comments

**Nils Aas (Search):** Looks right to me. The new index next month should make them faster again.

**Ola Berg (Platform):** I haven't checked yet what the longer gateway timeout does to the other services.
