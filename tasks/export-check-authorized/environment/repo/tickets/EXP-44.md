# EXP-44: Check files before they go out

**Reporter:** Ruben Haas (Partner data)
**Priority:** High
**Status:** Closed

The partner had to throw away a batch where a third of the orders had no total.

## Comments

**Ruben Haas:** Agreed with them: at most 2% empty for each file.

**Kai Brandt (Data):** `exportctl` checks that now before it sends.
