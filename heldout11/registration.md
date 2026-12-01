# Held-out set 11: pre-registration

> Public copy of the registration of held-out set 11. This is the text accepted on 2026-12-01, with two passages withheld and marked "[Withheld: ...]". Nothing else is changed. File paths in the text point into our private working repository.

Accepted by Austin on 2026-12-01, before any file of set 11 was downloaded.

## Purpose

Set 11 is the claim test for version 0.13 of the appraisal, scored once on the release. It has two parts, each with its own pass marks, written below before any file is chosen:

- **Part A, layer 1:** the headline score of rules `tabular_v13` (counts version 7, label version 6) against rules v12.0, on good and dirty files neither has seen. This is criterion V7 of `plans/APPRAISAL_LAYERS_1_AND_2.md` (section 9.1), with V4's marks.
- **Part B, layer 2:** the profile's two fitness items, label signal and consistency, on labelled tables with an official train and test split and on time-ordered tables. This is criteria W1 to W3 of the same plan (section 9.2), measured on files that were not used to set them.

Sets 1 to 10, the corpus and the harm benchmark were used to build version 0.13, so only a set that none of them touched can support a claim about it. Results go to `formula/results/heldout11-<version>.json` and a report under `../reports/runs/`.

This registration states no prediction.

## Protocol

- **Engines:** [Withheld: the registration names the exact engine release that runs each of the two versions (rules v12.0 and rules `tabular_v13`). Each version runs once on its named release, and every tool's SHA-256 is recorded in the report before scoring.]
- **Scoring and reporting (Austin, 2026-12-01):** every mark of parts A and B is scored once as registered and reported as it falls, as a description. Where a count is below the bar its criterion states, the mark is reported as **not decided**. The decided test of layer 1 on unseen files is part T below.
- **One pass per version:** a run is repeated only when it ends without a result for a technical reason (out of memory, killed), with more memory and the same inputs, and the repeat is recorded. Nothing is rerun after looking at a score.
- **No declarations:** no file declares anything; every version reads every file as published.
- **Sources:** each file comes from its publisher or the publisher's own portal. A Hugging Face or Kaggle dataset page is a source only when the uploader names the original publisher and the licence is confirmed on that publisher's own page, not from the uploader's licence field; a re-upload without both is out. Kaggle downloads need an account token; Austin decided on 2026-11-30 to provide one. Kaggle candidates are listed as "needs token" until the token is in place, and if it is not in place when the draw is run, the draw skips them. Only set 9's format fixes are allowed (decompression, encoding to UTF-8 where named, a delimiter changed, a records array extracted from a JSON envelope, a named slice). Each fix and each download's SHA-256 go in `../datasets/SOURCES.md`.
- **Frozen copies:** every file is downloaded once, hashed as downloaded and as converted, with the exact URL and the retrieval time (UTC). Both versions score the frozen copies only.
- **After publication:** the downloaded files and every scratch, twin and build folder are deleted. The record keeps each file's source URL, retrieval time and SHA-256, the score runs, the proofs and the reports.
- **Isolation:** no file of set 11 is used in development, the corpus or any other run until both versions have scored it and the results are published.

## Part A: layer 1

### Labelling rules

- **good:** the publisher documents validation, verification, audit, quality assurance or curation of this table, or the table is generated relational data; nothing in the documentation says otherwise, and nothing documents an error or a missing share as below.
- **dirty, by class.** The publisher documents, in words on a page of its own, a defect in this table of one of these classes (set 10's classes, with the two severe ones kept apart):
  - **E, errors:** transcription or entry errors, duplicated records, sentinel or placeholder values standing for something other than the data, or values known to be wrong;
  - **M, missing data:** at least **10%** of the table's cells documented as missing, suppressed or redacted. The share is one the publisher states for the table, or one that follows from the shares it states for named columns and the number of columns it states for the table; a page that gives neither does not qualify here (it can qualify as B);
  - **S, self-reported or unaudited values:** values the publisher says are self-reported, unaudited, unverified or provisional;
  - **G, known gaps:** missing periods, years, places or records the publisher documents as absent;
  - **B, small blank share:** cells documented as missing, suppressed or redacted at a stated share below 10%, or for part of the table with no share stated.
  A file in more than one class is recorded under the first of E, M, S, G, B that applies. Each dirty file's class and the publisher's words are recorded. A statement that errors are possible in general, a statement about one field and not the table, and a statement that a defect was corrected do not qualify as any class.

Every label names its source: the publisher's own words and the page they appear on. No label is chosen by looking at the data, and no portal statistic computed from the rows (a null count, a profile) is used to label.

### Composition

- **60 good** and **60 dirty**. If the candidates run out before a count is reached, the count is what the draw reaches, as in set 10, and the marks are shares. If fewer than **40** good or fewer than **40** dirty files are scored, part A's claim marks are reported and not decided. There is no minimum per class and no minimum of database-style files; the counts by class and by database-style (one row per entity or event, a key, typed columns) are reported with the draw.
- **Twins:** up to 20, as in set 10: the originals are database-style good files, one per publisher, in the order of the draw; the first 20 with 1,000 to 500,000 rows at download are used, each with one dirty recipe: twin n takes recipe D((n-1) mod 13 + 1) and the seed is the twin number; expected dirty. D1 to D10 are set 9's. Three are new, written before download:
  - **D11, edited-cell copies:** 5% of the rows are copied and one cell of each copy is changed;
  - **D12, repeated-ID copies:** 5% of the rows are copied with the key column's value of an existing row, so ids repeat;
  - **D13, text codes in a number column:** 15% of the cells of one numeric column (the first numeric column that is not the key) are replaced by text codes drawn uniformly from `n/a`, `-`, `..`, `x`, `suppressed`.
- **Symmetry part:** every database-style good file is also written as JSONL and loaded into a local PostgreSQL and read back through the Aseryx Runtime; each copy must score as the CSV does under `tabular_v13`. The local database is removed after scoring.

### How the files are chosen

1. **Candidates** are found by reading publishers' pages and portal metadata only, with no file or row requested, on the sources below. Every candidate, its evidence and its status are published in `heldout11-candidates.json` before any download.
2. **Excluded before the draw:**
   - any dataset or family in the corpus, the harm benchmark or sets 1 to 10 (`../datasets/SOURCES.md`, `HELDOUT8.md` to `HELDOUT10.md`), and any mirror or renamed copy of one;
   - any host that refused scripted downloads in set 9 or answers a scripted request with a block or a challenge at the check below;
   - any candidate whose page shows no direct file, or whose licence is outside the bar;
   - any candidate with fewer than 100 data rows stated on its page (no version scores fewer than 100 effective rows).
#### Search order and stopping rule (part A)

Written before any candidate was searched for, so that the pool is not chosen by where the search happened to look.

- **Sources, in this order:** (1) data.cityofnewyork.us, (2) data.ny.gov, (3) catalog.data.gov, (4) open.canada.ca, (5) data.gov.uk, (6) data.gov.ie, (7) data.virginia.gov, (8) data.gouv.fr, (9) opendata.dk, (10) agency bulk-release pages found from the portals above (census.gov and the publishers they name), (11) zenodo.org, (12) Kaggle and Hugging Face, which need the token and the source rule above, (13) generated relational data. Every source is reached through its own catalog search or metadata endpoint, never through a file or a row.
- **Queries, in this order, on every source:**
  1. word queries. Good: `validated`, `verified`, `quality assured`, `audited`, `curated`, `reviewed`; dirty: `known errors`, `duplicate records`, `data entry errors`, `missing values`, `suppressed`, `redacted`, `placeholder`, `sentinel`.
  2. quoted-phrase queries (the phrase as one string): `"suppressed"`, `"redacted"`, `"not reported"`, `"data quality issues"`, `"known errors"`, `"errata"`, `"duplicate records"`, `"missing values"`, `"incomplete records"`.
  3. publisher queries, in this order, each the publisher's name as one search: US CMS (`Centers for Medicare`), CDC (`Centers for Disease Control`), BLS (`Bureau of Labor Statistics`), Census Bureau (`Census Bureau`), NCES (`National Center for Education Statistics`), HHS (`Health and Human Services`), state health departments (`Department of Health`), UK ONS (`Office for National Statistics`), Statistics Canada (`Statistics Canada`), Eurostat (`Eurostat`). A publisher query reads every sentence for any of the good, E and M patterns below, not the query's words. On a source that is not a catalog (the agency pages, step 10) a publisher query is a web search, `<publisher> "suppressed" data file`, `<publisher> "data quality" known errors file` and `<publisher> validated data file`, of which the first 10 results are read.
  The amendment of 2026-12-01 added items 2 and 3 after the walk of sources 1 to 7 on the word queries (98 pairs, 21 candidates, none for M) and before any further search; sources 1 to 7 are walked again on items 2 and 3 only, and sources 8 to 13 on all three. A source whose search takes no free text is walked through its catalog listing in its own order and the same words are looked for in each description. A sentence is read when it matches the pattern of its side: validation wording (validat, verif, audit, quality assurance or control, curated, reviewed by) for good; error, duplicate, placeholder, sentinel, incorrect, inaccurate, misreported, mistake or invalid for E, leaving out statistical error terms (standard error, margin of error, sampling error); and a percentage within a sentence that says missing, suppressed, redacted, withheld, blank or not reported for M.
- **Reading:** for each (source, query) pair, the first 50 results in the source's own order are read, in that order. A result is a candidate when its page documents what the labelling rules ask; it is recorded with its position in this walk (`found_order`), whatever its status. Results of a pair that fail the rules are not recorded as candidates, but the count read and the count recorded per pair are published.
- **Stop:** the walk ends at the end of the first (source, query) pair after which every one of these holds, counting candidates that are not marked not-eligible: at least **90 good** and **90 dirty**, and on each side at least **45 database-style**; on the dirty side at least **38 E** and **38 M**. That is 1.5 times what the draw takes, so replacements remain. A threshold that the sources in the list cannot reach is reported as short, and the draw takes what the pool holds, as above.
- **Not changed afterwards:** no source, query or result is added after the walk ends, except that the candidates' statuses are updated by the check of the drawn files (step 4). The walk's log (the pairs, the counts read and recorded, and the time) is published with the candidates.

#### Amendment of 2026-12-01 (2): reading the candidates the walk already found

**Reason.** The walk of the fixed order, with its first and its amended queries, read 8,412 results in 396 (source, query) pairs and, under the strict dirty rule above, found 8 dirty files and none of class M. The strict rule was not wrong; it set aside the classes set 10 admitted, and the portals hold few tables whose page states an error or a share of missing cells. Austin chose on 2026-12-01 to broaden the dirty rule to set 10's classes and to read the candidates already found, time-boxed, rather than search further. Nothing was read for this amendment before it was committed.

- **Pool:** the walk's saved results with a licence readable in the bar from the source's own metadata (the records the walk log counts), Zenodo included and Hugging Face and Kaggle left out under the source rule, and the candidates already recorded. No source or query is added.
- **Order:** the pool's ids are sorted, shuffled with random.Random(11) and written to `heldout11-reading-order.json` **before** any record is read. Records are read in that order, each against the labelling rules above, and recorded as a candidate with its label, class, quote, evidence page and licence, or as read and not recorded with the reason.
- **Stop:** the reading ends when 60 good and 60 dirty candidates have qualified (not marked not-eligible), or after **3 agent-hours** of reading (each batch's start and end are logged in `heldout11-reading-log.jsonl`), whichever comes first; the log records which. Another agent may take the next slice of the same order; none takes a different one.
- **After the reading:** the draw runs as in step 3 on all candidates, and the check of the drawn files (step 4) settles each licence and direct file.

3. **The draw:** `formula/tabular/harness/heldout11_draw.py`, seed 11, no network, published with the candidates before the draw is run. Per label, the sorted ids of all candidates, whatever their status, are shuffled with the seed and taken in that order until 60 are taken, with no pass for database-style files and no alternation of classes. At every take: at most 3 files per dataset family, at most 10 per cap group (the portal host, or the publisher on aggregator portals: open.canada.ca, data.gov.uk, data.gov.ie, data.virginia.gov, data.humdata.org, Hugging Face and Kaggle), and for dirty files at most 20 per documented defect type. Replacements continue the second pass.
4. **Check of the drawn files, before registration is published:** for each drawn file the licence and the direct file are read from its page and the evidence quote is read against the labelling rules. A file that fails is replaced, in order, by the next replacement that has not failed and keeps every cap. Every failure and its reason is published.
5. **No change after registration:** a file that fails at download is excluded, not replaced.

### Marks

Each mark for each version with a 95% percentile bootstrap interval (`formula/tabular/harness/bootstrap.js`, 10,000 resamples, seed 11, resampling by dataset; a twin goes with its original), and `tabular_v13` minus v12.0 on the same resamples:

1. Good files ranked above dirty files, a tie counted as half (the primary mark), with each dirty class (E, M, S, G, B) reported separately beside it. It is reported with all twins and with the D11 to D13 twins left out.
2. Dirty files below 70 (the share). On E files it is a mark; on every other class (M, S, G, B) it is reported, not marked, for the reason that the score is built to charge errors and blanks in proportion to their share, not provenance or gaps. Honest blanks are charged in proportion to their share of the cells (layers plan, section 8, decision 1), so a table with 10% to 20% of its cells missing is charged less under `tabular_v13` than under v12.0 by design, and a mark on M files would test the old weighting, not the release.
3. Good files at 90 or more.
4. Good files below 50.
5. Twins: the original scores at least its twin, reported per recipe.
6. The same marks on the database-style files alone.
7. Symmetry: every copy scores as its CSV (`tabular_v13` only).

A file a version cannot read meets no mark for that version. Reported beside the marks, not marked: results by defect type, severity, portal and format; the score moves by file between the two versions; time and peak memory of each version on the five largest files.

**What each factor adds (observation, not marked).** From the `tabular_v13` counts records, mark 1 and marks 2 and 3 are recomputed with each of the five factors (structure, cell errors, completeness, duplicates, label conflicts) set to 1 in turn, and with each 0.13 rule (narrow duplicates, copy-aware keys, number-column text levels, derived columns) turned off in turn, on the same bootstrap resamples. A factor or rule whose removal leaves every mark unchanged within its interval is listed as a candidate for removal in the next version. Nothing in version 0.13 changes on this evidence: set 11 is spent on the claim, and a removal is tested on development data and then on a later held-out set.

### Pass marks, part A

- **A1, ranks better (V7, V4):** mark 1 is higher for `tabular_v13` than for v12.0, with the paired interval excluding zero, and it also holds with the D11 to D13 twins left out, so the headline does not rest on recipes written for 0.13. Both are reported.
- **A2, nothing worse:** no mark is worse for `tabular_v13` with its paired interval excluding zero, over the marks as defined (mark 2 on E files only).
- **A3, the north star (V4):** at least **80%** of the good files scored have a score of 90 or more under `tabular_v13` (48 of the 60 drawn), reported met or not met on its own, as a share with the count of good files scored and its interval.

### Claim rule, part A

1. **"Version 0.13 separates good data from dirty better than 0.12":** A1 and A2 hold.
2. **"Version 0.13 matches 0.12's accuracy":** A1 does not hold and A2 does.
3. **Otherwise** the result is published as it is, naming the marks where `tabular_v13` is worse.

A3 is reported under its own words whichever rule applies. The database-style files and each dirty class are each reported under the same rules on their own. Every mark and every comparison is published, none is picked.

## Part B: layer 2

### What is scored

The release binary's layer 2 (`enable_fitness` with the label named) reads each table's **train** file and gives label signal (as a band and its value) and consistency. The downstream outcomes are measured with the stage 4 method ([Withheld: the path of a private research script], unchanged except that the split is the official one):

- **R** is the official train file and **T** the official test file; both are capped at 20,000 rows by stage 4's sample rules.
- **A:** macro one-versus-rest AUC on T of a model trained on R (gradient-boosted trees, class weight balanced, and logistic regression, both as in stage 4's rerun; a class counts only with at least 5 test rows).
- **D:** among R, the AUC of a model trained on a random half and tested on the rest minus that of a model trained on the earlier half by file position and tested on the later half.

The layer 2 module never reads T. The bands are fixed as decided (PR 99): label signal strong at 0.96 and moderate at 0.86, consistency shifts at 0.01. The value of more rows is not scored and is not shown (it did not meet W2).

### Which tables

Classification tables, one per dataset family, in three kinds:

1. **OpenML tasks** with an estimation procedure that has an official split file (`https://openml.org/api_splits/get/<task>/Task_<task>_splits.arff`): R is the training rows of repeat 0, fold 0, in the file's order, and T its test rows. OpenML's own licence field reads "Public" and names no licence, so the licence is read from the original publisher's page (`original_data_url`) and must meet the bar.
2. **Publishers' own train and test files** with labels in both (UCI repository datasets that ship both, and Hugging Face and Kaggle datasets with both files labelled, on the source rule above). Kaggle competitions whose test labels are hidden are out.
3. **Time-ordered tables** (the same two sources) whose publisher documents that rows are in time or sequence order, or orders them by a date or time column in the train file. Their order is the publisher's: no sorting or shuffling is applied.

The Hugging Face tabular benchmark (`inria-soda/tabular-benchmark`, Grinsztajn et al. 2022) is not used as a source of official splits: its 59 configurations have a `train` split only and its card states no licence (checked 2026-11-30). Its OpenML suites (studies 334 to 337) enter as OpenML tasks (kind 1) when the task and the original publisher's licence pass.

**Eligible:** at least 4,000 rows in R and at least 2 classes with at least 50 rows in R (stage 4's rule); a licence in the bar; nothing already used: no dataset or family in the corpus, the harm benchmark (the 26 datasets), the stage 4 list or sets 1 to 10, and no renamed or derived copy of one. A table that cannot be read in its official split is excluded, not replaced.

### Candidate walk and stopping rule (part B)

Written on 2026-12-01 before any part B candidate was searched for; Red set the pool target and Blue wrote the rest. Pages and metadata only: no data file, no row and no split file is requested.

- **Sources, in this order:**
  1. **OpenML suites**, in this order: study 99 (OpenML-CC18), then studies 334, 335, 336, 337 (the tabular benchmark suites), 269, 271 and 353; the tasks of a study in the order the study lists them. Each task is read through the OpenML API (`study`, `task`, `data` and `data/qualities`).
  2. **UCI Machine Learning Repository**: every dataset the repository's catalog API lists with a classification task and at least 4,000 instances, in ascending id order, that ships a train file and a test file with labels in both.
  3. **Hugging Face**: datasets with the task category `tabular-classification`, listed by the API in descending downloads, the first 200, that have both a train and a test split labelled, under the source rule above.
  4. **Kaggle** (token, as in part A): the datasets list endpoint for the queries `train test split classification`, `time series classification` and `sequence classification`, the first 50 results each; competitions whose test labels are hidden are out.
- **Kinds.** A task or dataset from source 1 with an official split file is kind 1; a train and test pair a publisher ships is kind 2; a table whose publisher documents that rows are in time or sequence order (a dataset tag or a sentence of its description, from any source) is kind 3, whatever its source. The sentence is recorded.
- **What a record holds** (`heldout11-tables-candidates.json`): id, kind, family, source and suite or publisher, the dataset's name and page, the rows of the table and the estimated rows of R (the training share of the official split of the task), the number of classes and the size of the smallest class from the metadata, the time-order evidence, the licence field as the source gives it, the original publisher's page, and a status. The licence is read from the original publisher's page in the check of the drawn tables, as in part A, and is `to check` until then; an OpenML licence field of "Public" does not meet the bar.
- **Excluded before the draw** (status not-eligible, with the reason): a dataset or family already used in the corpus, the harm benchmark, the stage 4 list or sets 1 to 10, found by its name or its original publisher's name in `benchmarks/datasets/SOURCES.md`, `formula/tabular/corpus/*.json` and `benchmarks/heldout/HELDOUT*.md` (a renamed or derived copy counts); fewer than 4,000 estimated rows in R; fewer than 2 classes with at least 50 estimated rows in R; no official split.
- **Stop:** the walk ends at the end of the first dataset after which there are at least **60** candidates that are not not-eligible, and at least **22** of them time-ordered (kind 3). If the 60 are reached first, the walk continues in the same order and adds only time-ordered candidates until 22 are held or the sources end. A count the sources cannot reach is reported as short. No source, query or candidate is added after the walk ends, except that statuses are updated by the check of the drawn tables.
- **After the walk:** `heldout11_tables_draw.py` draws as described below; the check of the drawn tables settles each licence on the original publisher's page and the official split; a table that fails is replaced in the draw's order by the next one that keeps the caps, and every failure and its reason is published.

### The draw

`formula/tabular/harness/heldout11_tables_draw.py`, seed 11, no network, one table per dataset family and at most 8 per publisher or suite. A host is not a publisher: the UCI repository is a host, so each UCI dataset's donor or creator (the first one its catalog lists) is its publisher for the cap, and each dataset is its own family; the same holds for an OpenML dataset that came from the repository. Candidates are all that meet the rules from pages and metadata only, shuffled with the seed; the draw takes **40 tables**, of which at least **15 are time-ordered** (kind 3), by taking time-ordered candidates first until 15 and then the rest in order. The candidates and the draw are published before any download, as in part A.

### Pass marks, part B

Every mark is a Spearman rank correlation across the tables, one table per source, with a 95% percentile bootstrap interval (stage 4's estimator, 10,000 resamples, seed 11, resampling tables), and each must hold for **both** downstream families:

- **B1 (W1), label signal predicts held-back accuracy:** the correlation of label signal (M1) with A is at least **0.70** and its interval is above **0.50**.
- **B2 (W2), consistency predicts the order drop:** the correlation of consistency (C) with D is above **0** and its interval is above **0**.
- **B3 (W3), label signal adds to layer 1:** the partial correlation of label signal with A, given the layer 1 score of `tabular_v13` on the same train file (its data-alone score), is above **0** and its interval is above **0**.
- **B4, the bands hold on new tables:** the cuts were fitted to 35 tables, so this is their test. The median of A falls from the strong band to the moderate band to the weak band for both families, each band holding at least 3 tables. Consistency is read the same way: among the tables with D defined, the share with D of at least 0.01 is higher in the shifts band than in the steady band.

**Counts:** a mark is decided only when at least **30** tables have a defined A (B1, B3, B4) or at least **25** have a defined D (B2, and B4's consistency reading) after exclusions; otherwise it is reported as not decidable. Stage 4 decided W1 on 35 tables (interval 0.674 to 0.985 with trees, 0.654 to 0.931 with logistic regression) and consistency on 32 (0.431 to 0.916 and 0.273 to 0.855); the counts above sit at those sizes.

The same correlations are reported on the time-ordered tables alone and on all tables beside them, and the results by band (strong, moderate, weak; steady, shifts, sorted by the label). The determinism of the two measures is checked on every table at one process and at four, and any difference is reported (W4). Beside them, as an observation: the partial correlation of each layer 2 item with A given the other item and the layer 1 score, so an item that adds nothing is listed for removal in the next version.

### Claim rule, part B

- Each of label signal and consistency is **shown in the profile** only if its criteria (B1, B3 and the label signal reading of B4 for label signal; B2 and the consistency reading of B4 for consistency) are met on this set. A criterion that is not met, or not decidable, means the item is withdrawn from the profile in the next release and the result is published as it is.
- The result of each of B1 to B4 is published with its counts and intervals, for both families, whichever way it falls.

## Part T: the decided test of layer 1 on unseen files

Added on 2026-12-01 at Austin's choice. It is a twin test with known injected harm, and it is the one test of this set whose claim is decided. Its recipes and their parameters are fixed here, before any file is downloaded.

### Originals

Every part A good file that has **1,000 to 500,000 rows at download** is an original, numbered in the order of the draw (`heldout11-draw.json`, good files, drawn order). A file that fails a download check is not an original; the number of originals is what remains. The twins of part A (its section "Composition") are reported beside part T and are not marked.

### Recipes

Each variant is an original with one recipe applied at one rate, **5%, 15% or 30%** (rate index 0, 1, 2), written in the original's format. A recipe applies to an original when the original has the columns the recipe names; a recipe that does not apply is skipped for that original and recorded. A **key column** is a column whose values are all distinct and non-blank in the original; a **numeric column** is one whose non-blank cells all parse as numbers; a **text column** is one that is not numeric. The **target column** of a column recipe is chosen by the seed among the columns the recipe applies to (the column with index `seed mod k` of the k eligible columns in file order), and a recipe that needs a second column takes the next eligible column in file order. At rate *r*, *n* is the number of cells (for D1 to D3 and D6 to D8 and D13, the cells of the target column; for D9, all cells; for D10, the cells of all numeric columns) or rows (D4, D5, D11, D12), and the recipe changes `round(r * n)` of them, chosen by the seed unless the recipe says otherwise. A recipe changes only a cell its change alters (a blank cell is not emptied, a cell already `?` is not replaced by `?`); when fewer than `round(r * n)` such cells exist it changes all of them, and the burden is what the generator records.

| Recipe | Applies to | What it does at rate r |
|---|---|---|
| D1 MCAR missing | one column with at least 100 non-blank cells | the target column's cells emptied, chosen uniformly at random |
| D2 MAR missing | two numeric columns | the target column's non-blank cells emptied in the rows whose second column holds the largest values (ties by row order) |
| D3 MNAR missing | a numeric column | the target column's cells emptied where its own value is largest (ties by row order) |
| D4 duplicates | every original | rows copied exactly and inserted after their source row |
| D5 broken records | every original | rows broken: a CSV or TSV row without its last field, a JSONL line cut in half, a JSON record without its last key |
| D6 swapped values | two numeric columns, or two text columns | the target column's cells swapped with the same row's cell of the second column |
| D7 broken characters | a text column | each chosen cell has its first character replaced by U+FFFD and its last by the two characters of its UTF-8 bytes read as Latin-1 |
| D8 scaling | a numeric column | the target column's cells multiplied by 1,000 |
| D9 placeholders | every original | cells of all columns replaced by `?` |
| D10 `n/a` tokens | at least one numeric column | cells of all numeric columns replaced by `n/a` |
| D11 edited-cell copies | at least 2 columns | rows copied and one cell of each copy (the cell of the column with index `seed mod number of columns`) changed: a number by adding 1, text by appending `x` |
| D12 repeated-ID copies | a key column | rows copied, the copy of row i inserted after another row j and taking row j's key value, so ids repeat |
| D13 text codes in a number column | a numeric column that is not the key | the target column's cells replaced by text codes drawn uniformly from `n/a`, `-`, `..`, `x`, `suppressed` |

The numbers 1 to 13 of the recipes are used in the seed. **Seed = original number x 100 + recipe number x 10 + rate index.** The same chain always gets the same seed; two different originals can share a seed number (original 1, recipe 13 and original 2, recipe 3 both give 230 when the rate index is 0), which is harmless because a seed only has to repeat for one chain. The **burden** of a variant is the share of its cells that differ from the original (for D4, D5, D11 and D12, the share of added or broken rows among the original's rows), recorded exactly by the generator. Variants are generated by one script written and tested before download (`formula/tabular/harness/heldout11_twins.py`, with tests showing each recipe changes only its target and records its burden exactly), published before download, with the command and the SHA-256 of every variant recorded.

### Marks

Each original and each of its variants is scored by both versions (rules v12.0 and `tabular_v13`), once. A **chain** is one original with one recipe: the original and its variants at 5%, 15% and 30%, in rate order. A **drop** is the original's score minus the variant's. With a bootstrap by original (resampling originals with replacement, 10,000 resamples, seed 11, a chain going with its original) for each version and for `tabular_v13` minus v12.0 on the same resamples:

- **T1, monotone:** the share of chains where the score never rises as the rate rises (original to 5%, 5% to 15%, 15% to 30%). A sound score has 100%.
- **T2, tracking:** the Spearman correlation between the drop and the burden over all variants of all originals, which is the yardstick's Y3 (`plans/V13_YARDSTICK_PLAN.md`) on these files.

T1 and T2 are reported twice: with all chains, and with the chains of D11 to D13 left out, which are recipes written for 0.13, so that the claim does not rest on them.

Reported beside, not marked: T2 and the mean drop per unit of burden by recipe; the number of chains per recipe; the originals and chains skipped and why.

The marks, their bootstrap and the claim are computed by `formula/tabular/harness/heldout11_twins_score.py`, written and tested on synthetic score tables before download and published with this registration; its input is one scores file (`originals` and `variants` with each version's score and each variant's burden).

### Claim rule, part T

**"0.13 tracks injected harm better than 0.12 on unseen files"** holds if the paired T2 difference (`tabular_v13` minus v12.0) has a 95% interval above 0 and T1 is not worse for `tabular_v13` beyond its interval, that is, the paired T1 difference's 95% interval does not lie wholly below 0. It must hold with all chains and also with the D11 to D13 chains left out; both are reported. It is decided only with **at least 20 originals**; with fewer, T1 and T2 are reported and the claim is **not decided**. Every number is published whichever way it falls.

## Download safety

As set 9: only plain data is downloaded and nothing downloaded is executed; HTTPS on the publisher's domain or its documented storage host, a redirect elsewhere stops the download; at most 2 GB downloaded and 500 MB converted, larger files excluded; content checked from its bytes (CSV, TSV, plain text tables, JSON, JSONL, optionally gzip or zip with the set 9 archive rules); downloads go to a scratch folder outside the repo and are read as text only. An archive's plain-text metadata is documentation whatever its extension; HTML documentation inside an archive excludes it, as in set 9.

## Exclusions at download

A file is excluded and reported, and the marks are computed on the rest at the same percentages, when: its page at download states a licence outside the bar; it has fewer than 100 data rows (part A) or breaks a size cap above; it cannot be downloaded (an error, a block or a bot challenge; none is worked around); it fails a download safety check; or, for part B, it fails the eligibility rule on the rows actually received. A twin is excluded with its original. Excluded files are not replaced after download. A file that downloads but that a version cannot read counts as unreadable for that version (part A) and is excluded from part B.

## Licence bar

Public domain (including US federal works), CC0, CC BY (any version), ODbL, ODC PDDL, ODC-BY, the UK Open Government Licence and the Canadian and provincial open government licences, the Statistics Canada Open Licence, NYC and OPEN-NY open data terms, and Apache 2.0 for generated data's generator. The licence is the one the original publisher's own page states for that table; a host's own field that names no licence ("Public", "Other", unknown, or empty) does not meet the bar, and terms that grant no reuse licence fail it.

## Publication before download

In this order, each step recorded with its time:

1. The candidates (`heldout11-candidates.json`), both draw scripts and their outputs, the part T generator (`heldout11_twins.py`) and its tests, and this registration are committed here.
2. Austin accepts the registration.
3. The registration is published in `aseryx_research/heldout11/` and stamped with OpenTimestamps; the stamp is verified.
4. The two engine tools' SHA-256 are recorded.
5. Only then are files downloaded, hashed and frozen.
6. Both versions score the frozen copies once; the results and the report are published in `aseryx_research`.

## Record of the reading, the check and the draw (2026-12-01)

- **Reading:** 381 records were read in the seeded order; the stop (60 good and 60 dirty qualified) was reached at record 279. The reading continued past it in the same session; the decisions after record 279 are kept in `heldout11-reading-after-stop.jsonl` and are not used, and their candidates are removed (`heldout11-reading-log.jsonl`).
- **Check of the drawn files (step 4):** every drawn file was checked on the publisher's own record (`check.py`, metadata only, no file requested): the licence, a direct CSV, TSV, JSON or JSONL file, 100 rows where the record or the file size shows them, the quoted sentence in its context, the whole description for anything that breaks "nothing says otherwise", and database-style decided. 115 files were checked in two rounds (111 drawn, then 4 replacements, which kept every cap); 67 passed and 48 failed. The log with every reason is `heldout11-check.jsonl`. Failures by reason: xlsx or workbook only 14; ZIP of unknown or non-plain contents 11; Monash time series ZIP 8; the page breaks "nothing says otherwise" 6; fewer than 100 rows 5; over 2 GB 2; no direct file 2 (a request form, GeoJSON and WMS).
- **Families:** the reading made a family from the first words of a title; before the final draw the files of one dataset family with different titles were given one family key (`apply_check.py`), so the cap of 3 per family holds across them.
- **Result:** the final draw (`heldout11_draw.py`, seed 11) holds **31 good** and **35 dirty** files, with no replacement left under the caps. Dirty by class: E 13, S 12, B 7, G 3, M 0. Database-style: good 21 yes and 10 no; dirty 13 yes and 22 no. 15 twin originals (20 needed). Both sides are under 40 files, so part A's claim marks are reported and not decided, as the composition rule says.

## Record of the part B walk, the check and the draw (2026-12-01)

- **Walk:** the fixed order was walked to its end (`heldout11-tables-walk.json`): OpenML 238 datasets in 8 studies, UCI 690 classification datasets, Hugging Face 200 and Kaggle 180 listing results, with 55 candidates in 45 families (OpenML 45, UCI 7, Hugging Face 3). The stopping rule (60 candidates and 22 time-ordered) was not reached; the sources hold no more.
- **Time-ordered tables: 2 of the 15 wanted; the fixed sources hold no more.** The minimum of 15 stays the design and is not lowered. B2 and the consistency reading therefore rest mainly on row-position order in tables that are not documented as time-ordered: the two time-ordered tables are Occupancy Detection and Physical Therapy Exercises (UCI).
- **Check of the drawn tables** (`tables_check.py`, publisher pages only, no data file): the licence on the original publisher's page, the official split, the rows of R, the format of the files. 49 tables were checked in three rounds as the caps freed places (the first 40 drawn and the 6 replacements, then 3 more); 18 passed and 31 failed. Failures by reason (31): the AutoML challenge page states no licence (12 tables); the publisher's page states no licence or cannot be opened (9: MNIST, CIFAR-10, house_16H, compas-two-years, okcupid-stem, airlines, Satellite, eye_movements twice); a Kaggle competition's rules grant no licence in the bar (4); MIT or GPL, not in the bar (Fashion-MNIST, APS Failure); the KDD Cup 2009 page grants none (2); the files are Parquet (2 Hugging Face mirrors). The log is `heldout11-tables-check.jsonl`.
- **Caps:** one table per dataset family, and at most 8 per publisher and 8 per suite (the OpenML study). The UCI repository is a host and not a publisher: each UCI dataset's donor or creator is its publisher for the cap, and each dataset is its own family (`tables_candidates.py`). The first draw of the check keyed the publisher of a UCI-origin OpenML dataset as the repository, which left 10 tables; Austin's ruling of 2026-12-01 replaced that.
- **Result:** the final draw (`heldout11_tables_draw.py`, seed 11) holds **18 tables**: kind 1: 10, kind 2: 6, kind 3: 2; time-ordered 2; UCI 7, OpenML 10, Hugging Face 1. All 18 tables that passed the check are in it. Every part B criterion needs at least 30 tables with a defined A (B1, B3, B4) or 25 with a defined D (B2 and the consistency reading of B4), so all are **not decidable** on this set, as the counts rule says.

## Sources checked

Checked on 2026-11-30 by landing page and metadata endpoint only; no data file or row was requested.

| Source | Check | Result |
|---|---|---|
| Hugging Face dataset API and datasets server | `inria-soda/tabular-benchmark` card and split names | reachable; 59 configurations, `train` split only, no licence in the card |
| OpenML REST API | studies 99, 269, 271, 334, 335, 336, 337, 353; data 151; task 219 | reachable; studies have 72, 33, 71, 7, 17, 19, 16 and 35 tasks; the task's split file is named in its metadata; the data licence field reads "Public" |
| Kaggle | datasets page and the public list endpoint | reachable; a download needs an account token |
| UCI Machine Learning Repository | home page and dataset API | reachable |
| Portals | data.cityofnewyork.us, data.ny.gov, open.canada.ca, data.gov.uk, data.gov.ie, data.virginia.gov, catalog.data.gov, opendata.dk, data.europa.eu, census.gov, zenodo.org, data.world, data.gouv.fr | landing pages reachable |
| data.humdata.org | landing page | answered 202, not 200; not used until a scripted check passes |
