# Held-out set 15: pre-registration

> Public copy of the registration of held-out set 15. This is the text accepted on 2026-12-04, with the freeze passage withheld and marked "[Withheld: ...]". Nothing else is changed. File paths in the text point into our private working repository.

Written by Red and accepted by Austin on 2026-12-04, before any candidate was searched for or any file downloaded. Nothing in this file has been downloaded, and no candidate search for set 15 files has started. The supply count it rests on read catalogue metadata only (`../reports/history.md`, 2026-12-04, "how held-out set 15 decides").

Set 15 tests the frozen **0.13.2** against the released **0.13.1**, **0.12** and **0.11**. It decides on **matched pairs**: each fresh good table and copies of it with defects injected at known kinds and rates (Austin, 2026-12-04). Real dirty files are scored and reported, and decide nothing. No formula change, retuning, engine port, website update or product switch happens before the claim is decided and published.

## Purpose

Sets 13 and 14 did not decide, because good-above-dirty needs at least 50 good and 50 dirty unseen files and the open-data portals ran out: set 14 found 16 good candidates. From sources new to sets 1 to 14, the 2026-12-04 supply count found about 25 to 35 good tables with a stated-quality sentence and about 10 dirty tables with documented errors.

A matched pair needs only the good table. The twin is the same table with a counted defect, so good and dirty are equal in number by construction, and the question asked is layer 1's own: does the score fall when, and as far as, the data is damaged?

The parts:

- **Part P, matched pairs (decides):** each version on each original and its twins.
- **Part G, the originals as good files (decides with P):** fairness to good real data.
- **Part A, real dirty files (reported only):** good above dirty on whatever real dirty files qualify.

This registration states no prediction.

## What changed since set 14

| Set 14 | Set 15 |
|---|---|
| Part A decided; floor of 50 good and 50 dirty never reached | Part P decides; its floor counts originals only (below) |
| Twin generator seeded the column and cells with the rate index, so the 5%, 15% and 30% copies were unrelated files | `formula/tabular/corpus/heldout15-tools/twins.py`: the column and the cell order are seeded from `number x 100 + recipe x 10`; a higher rate holds every lower-rate change |
| Compared 0.13.2 with 0.13.1 only | Compares 0.13.2 with 0.13.1, 0.12 and 0.11, each scored once on the same files |
| Good by a stated-quality sentence on the record | Also good: a table covered by its publishing agency's own quality statement, at most 10 tables per publisher |

## Freeze first

1 to 4. [Withheld: the registration names the frozen tool for rules v13.2 and the release tools for rules v13.1, v12.0 and v11.0. Their SHA-256 are published in `materials/heldout15-tool-hashes.json` before any catalogue read or download.]
5. Every tool's SHA-256 is recorded in the published materials before download. Each version scores the frozen copies **once**, and nothing is tuned after any set 15 score is seen.

## Protocol

- **No declarations:** every version reads every file as published. 0.11 accepts declarations, but none are given, as for the 2026-12-04 attack-suite run.
- **One pass per version:** a run is repeated only when it ends without a result for a technical reason, with the same inputs, and the repeat is recorded.
- **Sources and fixes:** the publisher or its repository, as set 12. Only set 9's format fixes and the bench ARFF conversion (`formula/tabular/harness/arff_to_csv.py`). Each fix and each download's SHA-256 go in `../datasets/SOURCES.md`.
- **Storage hosts:** set 14's rule. The fetch tools read the allowed hosts from the published list, and a download that lands on a host not named is excluded, not replaced.
- **Frozen copies, deletion and isolation:** as sets 11 to 14. No set 15 file is used in development until every version has scored it and the results are published. Then the downloads and scratch are deleted, keeping lists, hashes, runs and the report.
- **Time box:** reading **8 agent-hours**. Downloads, twin generation and scoring are outside the box.

## Originals (good tables)

### Labelling

A table is good when either:

1. its record carries the publisher's or repository's own sentence that the data was validated, verified, audited, quality-assured or curated (set 12's rule); or
2. the publishing agency's own published quality statement covers it by name or by series, cited by URL in the reading log.

Curated benchmark suites and generator sets (UCI, OpenML suites, sample databases) are not good tables in set 15.

### Sources and reading

- **Sources, in this order:** Harvard Dataverse, Dryad, figshare, PANGAEA, Zenodo (records not used in sets 1 to 14), then national statistical agencies that publish a quality statement (Eurostat, Statistics Norway, Statistics Sweden, Statistics Denmark, and any agency named in a dated amendment accepted before publication).
- **Licence:** CC0, CC BY, ODC-BY, PDDL, OGL or a national open licence naming reuse with attribution, read from the source's own metadata.
- **Shape:** a direct CSV, TSV, JSON, JSONL or ARFF file of at most **200 MB** (the twin generator holds a table in memory at 15 to 28 times its size), with **500 to 500,000 rows** where the metadata states it (re-checked at download), at least 3 columns, and tabular data rather than text or images.
- **Pool and order:** pool ids sorted, shuffled with `random.Random(15)`, and written to `heldout15-reading-order.json` before any record is read. Records are read in that order; failures go to `heldout15-reading-log.jsonl`.
- **Caps:** at most 3 tables per family and 10 per publisher.
- **Excluded:** any dataset or family already used in the corpus, the harm benchmark, the yardstick bases, the stage 4 tables or sets 1 to 14. A publisher already used is not excluded.
- **Stop:** the time box ends, or 80 originals have qualified, whichever comes first.

## Twins

- **Generator:** `formula/tabular/corpus/heldout15-tools/twins.py` at the commit named in the published materials, with its tests passing.
- **Recipes:** D1 to D13, as set 14, at rates **5%, 15% and 30%** (`RATES`). A recipe that does not apply to an original is recorded as not applicable, not replaced.
- **Seed:** `number x 100 + recipe x 10`, where `number` is the original's draw position. The target column is the first eligible column of a seeded shuffle, and a rate takes the first `round(rate x n)` entries of one seeded order.
- **Rates and burden:** a rate is a share of rows: a cell recipe at 5% changes one cell in 5% of the rows, and a row recipe adds or breaks 5% of the rows. Burden is set 14's accounting: cell recipes by share of cells changed, row recipes by share of rows added or broken. P3 uses the burden; P1 and P2 use the rate order.
- **Unreadable originals:** an original the generator cannot read (ragged rows, JSON records with differing keys, sparse ARFF) is recorded with its reason, gets no twins, and does not count toward the floor.
- **Frozen form of a twin:** twins are generated, hashed, scored by every version and deleted one by one. A twin's record is its SHA-256 with the generator commit and the original's number, from which it can be generated again.

## Marks

Each mark is computed for each version by `formula/tabular/corpus/heldout15-tools/score.py`, written and tested before publication and published with the materials. The intervals are 95% percentile bootstrap **by original** (10,000 resamples, seed 15), with the differences 0.13.2 minus 0.13.1, minus 0.12 and minus 0.11 taken on the same resamples.

**Part P (matched pairs)**

- **P1, the twin scores lower:** the share of (original, recipe, rate) twins that score strictly below their original; a tie counts as half.
- **P2, never rises:** the share of (original, recipe) chains in which no step (original to 5%, 5% to 15%, 15% to 30%) raises the score by more than 1 point.
- **P3, falls with the burden:** the Spearman correlation (average ranks) of the score drop against the burden, across all twins, computed per resample. A resample where the drops or the burdens have no variance is left out of that interval; an interval that cannot be computed does not meet a condition.

**Part G (the originals as good files)**

- **G1:** the share of counted originals below 50.
- **G2:** the share of counted originals at 90 or more (reported).

**Part A (reported only)**

- Real dirty files from sources new to sets 1 to 14, labelled by set 12's dirty rule (classes E, M, S, G, B). Reported: good above dirty (originals against these files, tie = half), dirty below 70, and each class beside it. A file whose only documented defect is missing values is listed as its own group. Part A decides nothing, whatever its size.

## Claim rule

Decided only when at least **30 originals are counted**: an original counts when every version scored it and at least 8 of its recipes have all three twins scored by every version. Originals not counted are listed with the reason and enter no mark. With fewer, every mark is reported and the claim is **not decided**.

The claim is **"0.13 tracks injected damage on unseen good tables better than 0.11 and 0.12, at least as well as 0.13.1, and is not less fair to those good tables than any of them"**. It holds when all of the following hold:

1. **Better tracking:** for P1 and P3, the paired interval of 0.13.2 minus 0.11 and of 0.13.2 minus 0.12 lies wholly above 0.
2. **Not worse than 0.13.1:** for P1, P2 and P3, the paired interval of 0.13.2 minus 0.13.1 does not lie wholly below 0.
3. **Monotone:** for P2, the paired interval of 0.13.2 minus 0.11 and minus 0.12 does not lie wholly below 0.
4. **Fair to good tables:** for G1, the paired interval of 0.13.2 minus each other version does not lie wholly above 0.

Otherwise the result is published as it is, naming each mark and each version where 0.13.2 is worse or not better.

## Publication before download

In this order, each step recorded with its time:

1. This registration is committed, and Austin accepts it (with any dated amendments).
2. The registration and materials are published in `aseryx_research/heldout15/`: the generator commit, every tool's SHA-256, the storage-host list and the reading tools. They are stamped with RFC 3161 (FreeTSA), the stamp is verified, and they are submitted to OpenTimestamps.
3. Only then is the catalogue read, the originals downloaded, hashed and frozen, and the twins generated.
4. Every version scores the frozen copies once. The results and the report are published beside the registration in a new file, with checksums.

## Who does what

Blue runs the reading, downloads, twin generation and scoring. Red reviews each step's record before the next starts, and writes the report. Austin accepts the registration.

## Accepted by Austin (2026-12-04)

1. Accepted as drafted, with no amendments.
2. The decide floor of 30 originals. Plainly: the stated-quality sources alone are expected to give about 21 to 30 qualifying originals (after unreadable files and the 8-recipe rule), so the floor is reached only if agency tables add enough. If not, the claim is not decided and every mark is reported.
3. Rows from 500 (sets 11 to 14 took originals from 1,000), so that small agency tables can count.
