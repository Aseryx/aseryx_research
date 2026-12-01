# Held-out set 11: results

Version 0.13 of the quality score (rules `tabular_v13`) against version 0.12 (rules v12.0), scored once each on files neither had seen, as registered in [registration.md](registration.md) (accepted 2026-12-01, stamped before any download) with the two dated clarifications in this folder. Every number below is read from the record by the generator, which recomputes the primary mark from the per-file scores in [files.csv](files.csv) and stops if it differs.

## In short

- **Part A (good and dirty files, layer 1):** 42 of 66 listed files were downloaded and 24 were excluded by the registered rules; 22 good and 20 dirty files were scored by both versions. The registration needs 40 and 40, so **the claim marks are reported and not decided**.
- **Part T (decided twin test):** 13 originals (the registration needs 20), so **the claim is not decided**. Every number is published below.
- **Part B (layer 2):** 4 of 18 tables could be read in their official split; with 30 and 25 tables needed, **every mark B1 to B4 is not decidable**.
- **Symmetry:** 12 of 16 database-style copies score alike in the CSV, the JSONL copy and the Runtime read-back; the others are listed below with their causes.

## Part A: marks

Share of files (percent) for v12.0 and tabular_v13, and the paired difference (tabular_v13 minus v12.0) with its 95% percentile interval (10,000 resamples of datasets, seed 11, a twin with its original). 22 good files and 20 dirty files, and 7 twins of good files for mark 5.

| Mark | v12.0 | tabular_v13 | Difference [interval] |
|---|---|---|---|
| goodAboveDirty | 36.1 | 44.1 | 8.0 [-4.2, 21.1] |
| dirty70 | 70.0 | 50.0 | -20.0 [-39.1, -4.8] |
| good90 | 13.6 | 27.3 | 13.6 [0.0, 29.2] |
| good50 | 72.7 | 36.4 | -36.4 [-57.7, -16.7] |
| twins | 100.0 | 100.0 | 0.0 [0.0, 0.0] |

Marks: goodAboveDirty is mark 1 (good files ranked above dirty files, a tie half), dirty70 is mark 2 (dirty files below 70; registered on E files only), good90 is mark 3 and also the north star A3 (27.3% of good files at 90 or more; the pass mark is 80%: not met), good50 is mark 4 (good files below 50, lower is better) and twins is mark 5.

Pass marks: A1 (mark 1 higher with the paired interval above zero, also without the D11 to D13 twins) does not hold; A2 (no mark worse with its interval excluding zero, mark 2 on E files only) holds. Claim rule: not decided (the counts rule). The same readings for the database-style files, for the E, M, S, G and B classes and without the D11 to D13 twins are in [intervals.csv](intervals.csv) and [differences.csv](differences.csv).

Good ranked above dirty, by dirty class (that class's dirty files only, no twins):

| Class | Dirty files scored | Difference [interval] |
|---|---|---|
| E | 4 | 21.6 [0.0, 47.7] |
| M | 0 | no files |
| S | 9 | 11.6 [-7.6, 30.9] |
| G | 2 | -9.1 [-47.7, 25.0] |
| B | 5 | -2.7 [-10.0, 1.7] |

## Part T: injected harm on the originals

13 originals, 146 chains of recipes D1 to D13 at three rates (69 recipe applications did not apply; 3 of the 16 originals could not be read by the variant generator and are left out: A-G039, A-G030, A-G067; they are scored in part A). v12.0 / tabular_v13:

- All chains: T1 0.904 / 0.801 (difference -0.103 [-0.141, -0.059]); T2 0.197 / 0.207 (difference 0.010 [-0.099, 0.123]).
- Without D11 to D13: T1 0.939 / 0.878 (difference -0.061 [-0.110, -0.009]); T2 0.341 / 0.447 (difference 0.105 [-0.057, 0.276]).

Claim "0.13 tracks injected harm better than 0.12 on unseen files": not decided: fewer than 20 originals. Both readings are in [part-t.csv](part-t.csv).

By recipe (reported, not marked), v12.0 / tabular_v13: chains in which the score never rises as the rate rises, chains in which it rises at some step, the largest rise in points, and T2 over the recipe's variants (n/a where no drop varies):

| Recipe | Chains | Never rises | Chains with a rise | Largest rise | T2 |
|---|---|---|---|---|---|
| D1 | 13 | 13 / 11 | 0 / 2 | 0.0 / 22.0 | 0.66 / 0.75 |
| D2 | 8 | 8 / 8 | 0 / 0 | 0.0 / 0.0 | 0.63 / 0.95 |
| D3 | 10 | 10 / 9 | 0 / 1 | 0.0 / 13.0 | 0.59 / 0.78 |
| D4 | 13 | 13 / 13 | 0 / 0 | 0.0 / 0.0 | 0.22 / 0.58 |
| D5 | 13 | 12 / 12 | 1 / 1 | 88.0 / 88.0 | 0.05 / 0.31 |
| D6 | 13 | 9 / 9 | 4 / 4 | 9.0 / 30.0 | -0.05 / -0.05 |
| D7 | 12 | 11 / 9 | 1 / 3 | 40.0 / 43.0 | 0.51 / 0.60 |
| D8 | 10 | 10 / 10 | 0 / 0 | 0.0 / 0.0 | n/a / n/a |
| D9 | 13 | 12 / 10 | 1 / 3 | 1.0 / 7.0 | 0.15 / 0.35 |
| D10 | 10 | 10 / 10 | 0 / 0 | 0.0 / 0.0 | 0.36 / 0.72 |
| D11 | 13 | 10 / 6 | 3 / 7 | 8.0 / 8.0 | -0.28 / -0.47 |
| D12 | 9 | 5 / 3 | 4 / 6 | 8.0 / 8.0 | -0.28 / -0.54 |
| D13 | 9 | 9 / 7 | 0 / 2 | 0.0 / 7.0 | 0.56 / 0.63 |

Mean drop per unit of burden and the figures to four places are in [part-t-recipes.csv](part-t-recipes.csv).

## Part B: layer 2

4 of 18 tables were read: the others are excluded with their reasons in [part-b.csv](part-b.csv). B1 to B4: B1 not decidable, B2 not decidable, B3 not decidable, B4 not decidable. The layer 2 results of the tables read, with the layer 1 score of each train file, are in the same file.

## Symmetry

12 of 16 database-style good files score alike in all three forms. The others: A-G043 (csv 7, jsonl 0, read-back null); A-G065 (csv 25, jsonl 25, read-back null); A-G067 (csv 98, jsonl 0, read-back null); A-G045 (csv 53, jsonl null, read-back null). Their causes, none a difference of score: A-G045 is a JSON file kept as downloaded and has no other form; A-G065 has a column with an empty name, which PostgreSQL refuses, so it could not be loaded; A-G043 is semicolon-separated and A-G067 tab-separated, so the loader and the copy tool's comma-only reader could not read them.

## Tools

The two scoring tools are recorded by SHA-256: v12.0 `0d173bd59818d78ab24f5866a12d538b5af92897681c14236cd011443a446795`, tabular_v13 `ddabb3b1dee4e6631519ee28d4e1134943b605888e4415181d638b7388a10eef`. Layer 2 of part B was read from the release package named in the clarification of 2026-12-01.

## What the downloads started on

The OpenTimestamps proofs of the registration were still pending in a Bitcoin block when the downloads started; they started on GitHub's record of the publication and RFC 3161 timestamps, as [clarification-2026-12-01b.md](clarification-2026-12-01b.md) states. The first download is later than every timestamp. The download time, address and SHA-256 of every file are in [files.csv](files.csv) and [part-b.csv](part-b.csv).

The OpenTimestamps proofs were confirmed in Bitcoin afterwards: registration.md in block 978371, clarification-2026-12-01.md in block 978371, sources-2026-12-01.md in block 978371, sources-tables-2026-12-01.md in block 978371, SHA256SUMS in block 978371, SHA256SUMS-sources-2026-12-01 in block 978371, SHA256SUMS-sources-tables-2026-12-01 in block 978371 (earliest block of each proof; checked 2026-12-01 20:50 UTC, with formula/tabular/corpus/heldout11-tools/ots_anchor.py (each block's merkle root from a public explorer matches the proof); the earliest block of each proof is named). Still pending when this record was written: clarification-2026-12-01b.md; it is upgraded and added when it confirms.
