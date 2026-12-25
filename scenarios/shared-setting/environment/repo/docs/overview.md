# Overview

Every request goes from the shop through the gateway to search. Search looks in its cache first and then asks the index.

The gateway gives up after `gateway.upstream_timeout` seconds, for search and for all other services behind it. Search itself gives up after `search.request_timeout` seconds. A longer time in search only helps if the gateway waits at least as long.
