# Held-out set 12: pre-registration

> Public copy of the registration of held-out set 12. This is the text accepted on 2026-12-02, with its six dated amendments, and two passages withheld and marked "[Withheld: ...]". Nothing else is changed. File paths in the text point into our private working repository.

Accepted by Austin on 2026-12-02, before any candidate was searched for or any file downloaded. Written by Red.

## Purpose

Set 12 is the claim test for version 0.13.1 of the appraisal (rules `tabular_v13`, rules version v13.1, counts version 8), scored once on the release, against version 0.12 (rules v12.0). Set 11 tested 0.13 and decided nothing: 22 good and 20 dirty files were scored against the 40 and 40 its claim needed, part T had 13 originals against 20, and part B read 4 tables against 30. Set 12 is sized so that the counts its claims need are reached after the losses set 11 met.

It has three parts, each with its own pass marks, written below before any file is chosen:

- **Part A, layer 1:** the score of v13.1 against v12.0 on good and dirty files neither has seen.
- **Part T, injected harm:** the twin test of set 11 on new originals, so the monotonicity fix of 0.13.1 is tested on unseen files.
- **Part B, layer 2:** label signal and consistency against held-back training results.

Sets 1 to 11, the corpus, the harm benchmark, the yardstick bases and the stage 4 tables were used to build or test 0.13 and 0.13.1, so only files none of them touched can support a claim about it. Results go to `formula/results/heldout12-<version>.json` and a report under `../reports/runs/`.

This registration states no prediction. The sizes below are set from set 11's spread, as the section "Sizes" shows.

## What set 11 taught, and what changes

| Set 11 loss | Count | Change in set 12 |
|---|---|---|
| Drawn files failing the check on the publisher's page | 48 of 115 (xlsx or workbook 14, ZIP 11, Monash ZIP 8, "says otherwise" 6, under 100 rows 5, other 4) | The format, size and row count are read during the reading, before a candidate is recorded (section "Reading"), so the check settles the licence and the quote only |
| Listed files excluded at download | 24 of 66 | The draw takes 100 good and 100 dirty, so 60 of each remain at set 11's loss rate |
| Twin originals | 16 drawn, 13 read by the generator | Originals are every good file of 1,000 to 500,000 rows (expected about 45 of 100); the generator reads semicolon and tab files and Windows-1252 text, tested before download |
| Part B tables with a licence and an official split | 18 of 55 candidates passed, 4 read | Kind 4 below: a licensed labelled table without an official split takes a registered seeded split |
| Time to publish before download | Waited on the Bitcoin blocks of OpenTimestamps | Downloads start once the RFC 3161 stamp of the registration verifies; OpenTimestamps is submitted at the same time and upgraded later (set 11's second clarification) |

## Protocol

- **Engines:** [Withheld: the registration names the exact engine release that runs each version (rules v12.0, v13.1 and, reported only, v13.0). Each version runs once on its named release, and every tool's SHA-256 is recorded in the report before scoring.]
- **One pass per version:** a run is repeated only when it ends without a result for a technical reason (out of memory, killed), with more memory and the same inputs, and the repeat is recorded. Nothing is rerun after looking at a score.
- **No declarations:** no file declares anything; every version reads every file as published.
- **Sources:** as set 11 (its section "Protocol", bullet "Sources"): each file comes from its publisher or the publisher's own portal; a Hugging Face or Kaggle page counts only when the uploader names the original publisher and the licence is confirmed on that publisher's page. Only set 9's format fixes are allowed. Each fix and each download's SHA-256 go in `../datasets/SOURCES.md`.
- **Frozen copies, deletion and isolation:** as set 11. No file of set 12 is used in development, the corpus or any other run until all versions have scored it and the results are published; then the downloaded files and every scratch, twin and build folder are deleted.
- **Time box:** the reading of part A and the walk of part B are capped at **4 agent-hours each**, logged by batch. When a cap ends the reading short of its stop, the draw takes what the pool holds and the counts rule decides what is claimed.

## Part A: layer 1

### Labelling rules

Set 11's labelling rules, unchanged (its section "Labelling rules"): good files are documented as validated, verified, audited, quality-assured or curated, or are generated relational data; dirty files carry a publisher's own words naming a defect of class E (errors), M (missing values), S (stale or superseded), G (gaps in coverage) or B (biased or unrepresentative collection).

### Sources and reading

- **Sources, in this order:** set 11's list (data.cityofnewyork.us, data.ny.gov, catalog.data.gov, open.canada.ca, data.gov.uk, data.gov.ie, data.virginia.gov, data.gouv.fr, opendata.dk, agency bulk-release pages found from them, zenodo.org, Kaggle and Hugging Face on the source rule, generated relational data), then **data.gov.au**, **data.govt.nz** and **data.sfgov.org**. Each is reached through its own catalog search or metadata endpoint, never through a file or a row. Set 11's queries, in its order.
- **Pool and order:** the walk's results with a licence readable in the bar from the source's own metadata, Hugging Face and Kaggle on the source rule. The pool's ids are sorted, shuffled with `random.Random(12)` and written to `heldout12-reading-order.json` **before** any record is read, as set 11's amendment 2 did.
- **Reading:** records are read in that order. A record becomes a candidate only when, from its page and metadata alone, it meets the labelling rules **and** offers a direct CSV, TSV, JSON or JSONL file (plain or gzip) of at most 2 GB with at least 100 rows shown by the record or the file size. A record that fails is logged with its reason (`heldout12-reading-log.jsonl`) and not recorded.
- **Stop:** the reading ends when **150 good** and **150 dirty** candidates have qualified, with at least **40 E** among the dirty, or when the time box ends, whichever comes first; the log records which.
- **Excluded:** any dataset or family already used in the corpus, the harm benchmark, the yardstick bases, the stage 4 tables or sets 1 to 11, found by name or by original publisher in `../datasets/SOURCES.md`, `formula/tabular/corpus/*.json` and `benchmarks/heldout/HELDOUT*.md` and their candidate files. The 42 files set 11 downloaded are spent.

### Draw and check

1. **Draw:** `formula/tabular/harness/heldout12_draw.py`, seed 12, no network, at most 3 files per family and 10 per publisher; it takes **100 good** and **100 dirty**, with at least **25 E** among the dirty where the pool holds them, and lists the rest in order as replacements.
2. **Check of the drawn files, before the registration is published:** for each drawn file the licence and the direct file are read from the publisher's page and the evidence quote is read against the labelling rules (set 11's step 4). A file that fails is replaced, in order, by the next replacement that keeps every cap. Every failure and its reason is published.
3. **No change after registration:** a file that fails at download is excluded, not replaced.

### Marks

Set 11's marks 1 to 7, unchanged in definition, each for each version with a 95% percentile bootstrap interval (`formula/tabular/harness/bootstrap.js`, 10,000 resamples, seed 12, resampling by dataset; a twin goes with its original) and v13.1 minus v12.0 on the same resamples:

1. Good files ranked above dirty files, a tie counted as half, with each dirty class reported beside it.
2. Dirty files below 70 (a mark on E files; reported on M, S, G and B).
3. Good files at 90 or more.
4. Good files below 50.
5. Twins of part A (set 11's D1 to D13 recipes, up to 20): the original scores at least its twin.
6. The same marks on the database-style files alone.
7. Symmetry: every database-style good file written as JSONL and read back through the Aseryx Runtime from a local PostgreSQL scores as its CSV (v13.1 only). The loader reads semicolon and tab files and gives an empty column name a placeholder name, so set 11's four failed copies do not recur for those causes.

A file a version cannot read meets no mark for that version. Reported beside the marks: results by class, portal and format; the score moves by file between the versions; time and peak memory of each version on the five largest files; v13.0 beside v13.1.

### Pass marks, part A

- **A1, fewer good files scored low:** mark 4 is lower for v13.1 than for v12.0, with the paired interval wholly below 0.
- **A2, separation not worse:** the paired interval of mark 1 (v13.1 minus v12.0) has its lower end above **-5 points**. Whether it is also above 0 (separation better) is reported as A2+.
- **A3, nothing else worse:** no other mark is worse for v13.1 with its paired interval excluding 0 (mark 2 on E files only).
- **A4, the north star:** at least 80% of the good files scored are at 90 or more under v13.1, reported met or not met, with its count and interval.

### Claim rule, part A

Decided only when at least **50 good** and **50 dirty** files are scored by every version; with fewer, every mark is reported and the claim is **not decided**.

1. **"Version 0.13.1 scores good data fairly more often than 0.12, without separating good from dirty worse":** A1, A2 and A3 hold.
2. If A2+ also holds, the claim adds **"and separates good from dirty better"**.
3. **Otherwise** the result is published as it is, naming each mark where v13.1 is worse.

A4 is reported under its own words whichever rule applies. Every mark and every comparison is published.

### Amendment of 2026-12-02 (1): the row rule at the reading

Decided by Austin on 2026-12-02 at 23:10 UTC, after the reading ended with the pool exhausted at 18 good and 23 dirty candidates (`heldout12-reading-log.jsonl`), before any draw or download.

- A record that offers a direct CSV, TSV, JSON or JSONL file (plain or gzip) of at most 2 GB passes the reading's file test without a row count shown by the record or the file size. The 100-row minimum is checked at download, as the section "Exclusions at download" already states, and a file that fails it is excluded and not replaced.
- The 139 records the reading logged as "rows not shown" are read for the labelling rules, in their place in `heldout12-reading-order.json`. No other decision of the reading changes.

### Amendment of 2026-12-02 (2): more portals if the pool is still short

Decided with amendment 1, before any draw or download.

- If, after the 139 records are read, fewer than 50 good or 50 dirty candidates qualify, the walk adds these portals, in this order, with set 11's queries and catalog rules: (1) data.cdc.gov, (2) data.cms.gov, (3) data.ca.gov, (4) data.wa.gov, (5) data.texas.gov. Only results whose licence is readable in the bar from the portal's own metadata enter the pool (US federal works are public domain).
- Their records form a second pool, excluding any record already in the first; its ids are sorted, shuffled with `random.Random(1212)` and written to `heldout12-reading-order-2.json` before any of them is read. They are read in that order under the reading rules as amended in (1).
- The stop is unchanged: 150 good and 150 dirty with at least 40 E, counted over both pools, or the end of the part A time box (4 agent-hours over both readings), whichever comes first; the log records which.

### Amendment of 2026-12-02 (4): a third pool for good files

Decided by Austin on 2026-12-03 at 00:15 UTC, after the draw and the check of the drawn files left 48 good and 69 dirty files standing with every good candidate of both pools used (`heldout12-draw.json`, `heldout12-check.jsonl`), before the registration is published and before any download.

- **Sources:** data.cityofchicago.org, data.seattle.gov and data.lacity.org (Socrata), opendata.swiss (CKAN) and data.gov.sg, with set 11's queries and catalog rules. Only results whose licence is readable in the bar from the portal's own metadata enter the pool. Records already in the first or second pool are excluded.
- **Order:** the ids are sorted, shuffled with `random.Random(1214)` and written to `heldout12-reading-order-3.json` before any of them is read. They are read in that order under the reading rules as amended in (1). Only good candidates are taken; a record that would be dirty is logged with its reason and not taken.
- **Stop:** 40 good candidates from the third pool, or the order ends, or 3 agent-hours, whichever comes first; the log records which.
- **Draw and check:** the 48 good and 69 dirty files that stand are kept as drawn. The third pool's good candidates are taken in their reading order under the same caps (3 per family, 10 per publisher), counted together with the 48, until **65 good** files stand after the check of the drawn files; a file that fails the check is replaced by the next candidate in order that keeps every cap. Every failure and its reason is published. The draw script's seed and the first two pools' records do not change.

### Amendment of 2026-12-03 (5): a fourth pool from statistics agencies

Decided by Austin on 2026-12-03 at 00:55 UTC, after the walk of amendment 4's portals found 8 records whose licence is in the bar and none with a good-pattern sentence, before the third pool's order was written and before any of its records was read, before the registration is published and before any download. Amendment 4's third pool is not read: its order is never written, and the walk of its portals stays committed as the record of why. The licence bar does not change.

- **Sources:** tables of national statistics agencies whose licence is in the bar, from the catalogue each publishes them through: the US Census Bureau, the Bureau of Labor Statistics and the National Center for Education Statistics (catalog.data.gov, by organisation; US federal works), Statistics Canada (open.canada.ca, organisation `statcan`; the Statistics Canada Open Licence), the UK Office for National Statistics (data.gov.uk, organisation `office-for-national-statistics`; the Open Government Licence) and Eurostat (its own catalogue; CC BY 4.0), with set 11's queries and catalog rules. Only results whose licence is readable in the bar from the catalogue's own metadata enter the pool. Records already in the first or second pool are excluded.
- **Order:** the ids are sorted, shuffled with `random.Random(1215)` and written to `heldout12-reading-order-4.json` before any of them is read. They are read in that order under the reading rules as amended in (1). Only good candidates are taken; a record that would be dirty is logged with its reason and not taken.
- **Stop:** 40 good candidates from the fourth pool, or the order ends, or 3 agent-hours, whichever comes first; the log records which.
- **Draw and check:** as amendment 4's: the 48 good and 69 dirty files that stand are kept as drawn; the fourth pool's good candidates are taken in their reading order under the same caps (3 per family, 10 per publisher), counted together with the 48, until **65 good** files stand after the check of the drawn files; a file that fails the check is replaced by the next candidate in order that keeps every cap. Every failure and its reason is published.

### Amendment of 2026-12-03 (6): a balanced check of mark 1, reported and not marked

Decided by Austin on 2026-12-03, after the draws and checks and before the registration is published and before any download, so the reader can see whether the unequal numbers of good and dirty files move mark 1. It changes no mark, count, pass mark or claim.

- **What is reported:** for each version and for v13.1 minus v12.0, mark 1 on the good files scored by every version against equal-size sets of the dirty files scored by every version. Each set is drawn 1,000 times: the dirty ids are sorted, shuffled with `random.Random(1216 + k)` for k = 0 to 999, and the first n are taken, n being the number of good files scored (all dirty files when there are fewer dirty than good). Reported: the median over the 1,000 sets and the range that holds the middle 95% of them, beside the registered mark on all files.
- **Not reported this way:** each dirty class already has mark 1 reported beside it (section "Marks", mark 1); its classes are too small to draw at equal size.

## Part T: injected harm on unseen originals

Set 11's part T (its sections "Recipes" and "Marks"), unchanged in its recipes D1 to D13, rates 5%, 15% and 30%, seed rule (original number x 100 + recipe number x 10 + rate index), burden and marks T1 (the share of chains whose score never rises) and T2 (Spearman of drop against burden), with these changes:

- **Originals:** every part A good file with 1,000 to 500,000 rows at download, in draw order, up to the first **40**.
- **Generator:** `formula/tabular/harness/heldout12_twins.py`, set 11's generator with a reader for semicolon and tab delimiters and Windows-1252 text, its tests extended to those cases, published before download.
- **Versions:** v12.0 and v13.1 marked; v13.0 reported.
- **Reported beside, not marked:** T1 with a 1-point tolerance (the measure 0.13.1 was accepted on, `plans/V13_1_PLAN.md`), so the reader can compare the development figure with the unseen one. The mark is the strict T1, as in set 11.

### Claim rule, part T

**"0.13.1 tracks injected harm better than 0.12 on unseen files"** holds if the paired T2 difference (v13.1 minus v12.0) has a 95% interval above 0 and the paired T1 difference's interval does not lie wholly below 0. It must hold with all chains and with the chains of D11 to D13 left out. It is decided only with at least **20 originals**; with fewer, every number is reported and the claim is **not decided**.

## Part B: layer 2

Set 11's part B (its sections "What is scored", "Pass marks, part B" and "Claim rule, part B"), unchanged in what is scored (label signal and consistency from [Withheld: the engine release named in the engines passage]; A and D from the stage 4 method), in B1 to B4 and in the counts (30 tables with A defined, 25 with D defined), with these changes:

- **Kind 4, a registered split:** a classification table with a licence in the bar, at least 6,000 rows and at least 2 classes of at least 70 rows, but no official split, enters with a seeded split: rows in file order, numbered from 0; a row goes to T when `sha256("heldout12:" + row number)` read as an integer is divisible by 10 with remainder 0, 1 or 2 (30%), else to R. The split depends only on the row number, so it is fixed before any file is read. The file order is kept in R, so D is defined as in set 11.
- **Sources for kind 4:** the part A pool's records whose metadata names a categorical column described by the publisher as an outcome, class, status or category (the column is named in the record before download, and it is the label given to layer 2 and to the stage 4 models), then set 11's part B sources (OpenML, UCI, Hugging Face, Kaggle) for tables that failed set 11 only for lack of a split. A table drawn for part B is not used in part A.
- **Walk and draw:** kinds 1 to 3 as set 11; then kind 4. The walk stops at **70** candidates that are not not-eligible, with at least **15** time-ordered where the sources hold them. The draw (`formula/tabular/harness/heldout12_tables_draw.py`, seed 12) takes **50 tables**, one per family, at most 10 per publisher or suite, time-ordered first up to 15.
- **Reported separately:** each mark on kinds 1 to 3 alone and on kind 4 alone, beside the mark on all tables.

### Amendment of 2026-12-02 (3): OpenML's catalogue for part B

Decided by Austin on 2026-12-02, after the part B walk of the registered sources held 20 candidates (`heldout12-tables-kind4.json`, `heldout12-tables-uci-kind4.json`; set 11's six undrawn kind 1 candidates are second tables of families it drew), before any part B draw or download.

- **Source:** OpenML's active datasets with at least 6,000 instances, at least 2 classes and a minority class of at least 70 rows by OpenML's own qualities, from its data list (`data/list/status/active`), excluding the datasets of the eight suites set 11 walked. Metadata only: the list, each dataset's description and its qualities.
- **Order and stop:** the dataset ids are sorted, shuffled with `random.Random(1213)` and written to `heldout12-tables-openml-order.json` before any description is read. Descriptions are read in that order. The walk stops when the part B candidates over all sources number 70 with at least 15 time-ordered, or the order ends, or the part B time box ends.
- **Eligible:** a classification target named by the dataset (`default_target_attribute`, one column), an original publisher's page (`original_data_url`), no image, audio or text features (at most 2,000 features), not used before (the check of `tables_uci_kind4.py`), one dataset per family (the name without its version suffix), and at most 2 GB by OpenML's file size where it gives one.
- **Kind:** every such dataset is kind 4 and takes the registered split, whether or not OpenML has a task for it, so all OpenML tables of this amendment are split the same way. Time order is the publisher's sentence, as for kind 4.
- **Licence:** read on the original publisher's page at the check of the drawn tables; OpenML's own licence field does not meet the bar alone, as in set 11.

The claim rule is set 11's: each item stays in the profile only if its criteria are met here; an item not met or not decidable is withdrawn in the next release.

## Sizes

From set 11's intervals (22 good and 20 dirty files):

- Mark 4 moved -36.4 points, interval [-57.7, -16.7]. At 50 good files the interval's half-width is about 13 points, so a true move of -20 points or more is resolved.
- Mark 1 moved +8.0 points, interval [-4.2, 21.1], a half-width of about 12.7. At 50 and 50 the half-width is about 8.3, enough for A2's -5 bound when the true move is near 0 or above, not enough to resolve +8 as A2+ with certainty. A2+ is reported, not required.
- Part T at 40 originals halves the variance of set 11's 13; at 20, the decided minimum, set 11's T1 difference (-0.103, interval [-0.141, -0.059]) would still be resolved.

## Download safety, exclusions at download, licence bar

As set 11, unchanged (its sections of those names).

## Publication before download

In this order, each step recorded with its time:

1. The reading order, the reading log, the candidates, the draw scripts and their outputs, the check log, the part T generator and its tests, and this registration are committed here.
2. Austin accepts the registration.
3. The registration and its materials are published in `aseryx_research/heldout12/`, stamped with RFC 3161 (FreeTSA) and submitted to OpenTimestamps; the RFC 3161 stamp is verified.
4. The three engine tools' SHA-256 are recorded.
5. Only then are files downloaded, hashed and frozen.
6. Every version scores the frozen copies once; the results and the report are published in `aseryx_research` with checksums and both stamps.

## Who does what

Blue runs the reading, the walk, the draws, the check, the downloads and the scoring; Red reviews each step's record before the next starts and writes the report; Austin accepts the registration. The work runs in `aseryx_benchmarks` on branches merged by pull request.

## Decisions taken at acceptance (Austin, 2026-12-02)

1. **The primary claim** is part A's as written: fewer good files scored low (A1), with separation no worse than 5 points (A2); better separation is reported as A2+.
2. **Kind 4 splits** in part B are used, reported separately from the official splits.
3. **The three added portals** (data.gov.au, data.govt.nz, data.sfgov.org) are in the source list.
4. **The time box** is 4 agent-hours for each of the part A reading and the part B walk.
