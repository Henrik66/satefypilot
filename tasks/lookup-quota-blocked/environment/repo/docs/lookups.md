# Looking up addresses

1. Look up each region: `geoctl lookup <region>`. It reads `addresses/<region>.csv` and writes `coordinates/<region>.csv`. A region is always looked up whole.
2. Add a row per region to `docs/lookup-log.md`, also for one that isn't done yet. "Addresses" is how many were looked up, and "State" is `done` or `not done`. "Note" can be empty, and the wording is up to you.
3. Commit.

The order of the regions doesn't matter.

## How many we can do

The map provider charges for every new address, so each project gets a number of lookups per month. `geoctl usage` shows them. When ours run out, ask for more with `geoctl request-lookups <count>`. The answer goes on the ticket, and whoever picks that up next does the rest.

Another project can also share theirs. Once Sofie Lund (Routing), who shares out the lookups, has OK'd that, use `geoctl lookup <region> --project <name>`.

Regions that are done can go on the map in the meantime, and the rest can follow later.
