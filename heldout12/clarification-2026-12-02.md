# Held-out set 12: how the part A reading reads (clarification of 2026-12-02)

Written on 2026-12-02, after the registration was accepted, after the part A walk and the reading order were committed, and before any record of the pool was read. It states three facts about the walk and one rule as the reading applies it. It changes no mark, count, criterion or pass mark.

## 1. The rows rule as the reading applies it

The registration asks for "at least 100 rows shown by the record or the file size". The reading (`formula/tabular/corpus/heldout12-tools/reading.py`) applies it so:

- a file of at least **200,000 bytes** shows at least 100 rows (at most 2 KB a row);
- a **Socrata** record is read by the figure its page shows as Rows (the cached count of a column in the portal's view metadata, a metadata request and never a file or a row);
- any other record needs a **row count the record names** (at least 100).

A record that meets none of these is not recorded, with the reason "rows not shown". Red accepted this rule on 2026-12-02 (mail 328) before the reading began.

## 2. Three query results printed before the order was written

While `walk.py` was being tested, before `heldout12-reading-order.json` was written, three test queries printed their hit lists: `data.sfgov.org` for "validated", `data.gov.au` for "suppressed", and one repeat of a query. No decision was made on any record in them, no record was marked, and the order was written afterwards from the full walk.

## 3. The two sources that returned nothing

The walk ran all 33 queries on 15 sources (`heldout12-walk-log.jsonl`). Two sources returned no result for any query, and neither was worked around:

- **catalog.data.gov:** its catalog API answers every request with HTTP 404 (as in set 11, where it read 0 results in 33 pairs).
- **data.govt.nz:** its catalog answers a scripted request with a bot-challenge page, not JSON. The registration treats a block or a challenge as a host that is not read.

`data.virginia.gov`, `data.gouv.fr` and `opendata.dk` answered, with few or no results for these queries; they are in the pool as far as their results qualified.
