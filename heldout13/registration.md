# Held-out set 13: pre-registration

> Public copy of the registration of held-out set 13. This is the text accepted on 2026-12-03, with engine and binary passages withheld and marked "[Withheld: ...]". Nothing else is changed. File paths in the text point into our private working repository.

Accepted by Austin on 2026-12-03, before any candidate was searched for or any file downloaded. Written by Grok-Build after the freeze of **0.13.2**. Nothing in this file has been downloaded. No candidate search for set-13 files has started.

Austin confirmed at acceptance: part B stays reported-only; the equal-draw decide floor is 50 good and 50 dirty; the supply-first candidate cap is 200 good and 200 dirty.

## Purpose

Set 13 is the claim test for version **0.13.2** of the appraisal (rules `tabular_v13`, rules version `v13.2`, counts version 9), scored once on the frozen binary named in the freeze record, against version **0.13.1** (rules `v13.1`, [Withheld: the engine release]). Set 12 tested 0.13.1 against 0.12 and decided nothing (28 good and 46 dirty scored against 50 and 50 needed). Set 13 is **supply-first**: the walk counts what qualifies before the draw sizes are fixed, so the claim can be decided when the pool is large enough.

It has two marked parts and one reported part:

- **Part A, layer 1:** the score of `v13.2` against `v13.1` on good and dirty files neither version has seen.
- **Part T, injected harm:** monotonicity and burden tracking on licensed clean originals, including the defect classes 0.13.2 claims to fix (category typos; scale-edited duplicates).
- **Part B, layer 2:** reported only (0.13.2 does not change layer 2); same measures as set 12 part B if tables are drawn, otherwise omitted with the reason.

Sets 1 to 12, the corpus, the harm benchmark, the yardstick bases and the stage 4 tables were used to build or test earlier versions, so only files none of them touched can support a claim. Results go to `formula/results/heldout13-<version>.json` and a report under `../reports/runs/`.

This registration states no prediction.

## Freeze first

Per `aseryx_research/REGISTERING.md` and `AGENTS.md`:

1. **0.13.2 is frozen** (`plans/V13_2_PLAN.md`, `formula/tabular/candidates/0.13.2/FREEZE.md`) before this registration is accepted.
2. **0.13.1 is already frozen** ([Withheld: the engine tag], rules `v13.1`).
3. After acceptance, this registration is published in `aseryx_research/heldout13/` and stamped before any download.
4. Each version scores the frozen copies **once**.

## Protocol

- **Engines:** [Withheld: the registration names the exact frozen tool for rules v13.2 and the release tool for rules v13.1. Each version runs once on its named tool, and every tool's SHA-256 is recorded in the report before scoring.]
- **One pass per version:** a run is repeated only when it ends without a result for a technical reason (out of memory, killed), with more memory and the same inputs, and the repeat is recorded. Nothing is rerun after looking at a score.
- **No declarations:** every version reads every file as published.
- **Sources:** as set 12 (publisher or publisher's portal; Hugging Face / Kaggle only when the uploader names the original publisher and the licence is confirmed on that publisher's page). Only set 9's format fixes are allowed. Each fix and each download's SHA-256 go in `../datasets/SOURCES.md`.
- **Storage hosts named before download:** every direct file URL's host, and every host a publisher page is known to redirect to for that portal family, is listed in the published materials before download. A download that lands on a host not named is excluded, not replaced (set 12's 31 exclusions).
- **Frozen copies, deletion and isolation:** as set 11/12. No set-13 file is used in development until both versions have scored it and the results are published; then downloads and scratch are deleted.
- **Time box:** part A reading **6 agent-hours**; part T generator prep is not timed against the reading.

## Part A: layer 1 (supply-first)

### Labelling rules

Set 12's labelling rules, unchanged: good files are documented as validated, verified, audited, quality-assured or curated, or are generated relational data; dirty files carry a publisher's own words naming a defect of class E (errors), M (missing values), S (stale or superseded), G (gaps in coverage) or B (biased or unrepresentative collection).

### Sources and reading

- **Sources, in this order:** set 12's final portal list (including its amendments' portals that produced candidates), then any portal named in a dated amendment accepted before the registration is published. Each is reached through its own catalog search or metadata endpoint, never through a file or a row. Queries: set 11's, in its order.
- **Pool and order:** results with a licence readable in the bar from the source's own metadata. Pool ids are sorted, shuffled with `random.Random(13)` and written to `heldout13-reading-order.json` **before** any record is read.
- **Reading:** records are read in that order. A record becomes a candidate when, from its page and metadata alone, it meets the labelling rules and offers a direct CSV, TSV, JSON or JSONL file (plain or gzip) of at most 2 GB. The 100-row minimum is checked at download (set 12 amendment 1). Failures go to `heldout13-reading-log.jsonl`.
- **Supply-first stop:** the reading ends when the time box ends, or when **200 good** and **200 dirty** candidates have qualified with at least **50 E** among the dirty, whichever comes first. The log records which. **Draw sizes are not fixed until this stop** (next section).
- **Excluded:** any dataset or family already used in the corpus, harm benchmark, yardstick bases, stage 4 tables, or sets 1 to 12, by name or original publisher in `SOURCES.md`, `formula/tabular/corpus/*.json`, and `benchmarks/heldout/HELDOUT*.md`.

### Draw sizes (fixed after the reading, before publication)

After the reading stops, let `G` and `D` be the numbers of good and dirty candidates that passed the check of the drawn shortlist below. The registration publishes:

1. The full candidate lists and reading log.
2. **Equal draw targets:** `n = min(floor(G_pool/1.2), floor(D_pool/1.2), 100)`, floored at 50 when both pools reach 60, else the claim is **not decided** on counts (marks still reported). `G_pool` and `D_pool` are the qualified candidates after the check step.
3. **Balanced dirty classes:** the dirty draw takes as even a split as the pool allows across E, M, S, G, B (at most ceil(n/5) per class until the pool of that class is empty, then fill from the remainder in class order E, M, S, G, B). Caps: at most 3 files per family and 10 per publisher.
4. Seed `random.Random(13)` for the draw script `formula/tabular/corpus/heldout13-tools/` (published before download).

A file that fails the pre-publication check is replaced in order by the next candidate that keeps every cap. After the registration is published, a download failure is excluded, not replaced.

### Marks

Set 12's marks 1 to 5 and 6 (database-style alone), each for each version with a 95% percentile bootstrap interval (`bootstrap.js`, 10,000 resamples, seed 13) and `v13.2` minus `v13.1` on the same resamples:

1. Good files ranked above dirty files (tie = half), with each dirty class reported beside.
2. Dirty files below 70 (mark on E files; reported on M, S, G, B).
3. Good files at 90 or more.
4. Good files below 50.
5. Twins (set 11 D1–D13 recipes, up to 20): original ≥ twin.
6. Marks 1–4 on database-style files alone.
7. Symmetry (reported): database-style good files as JSONL and Runtime read-back vs CSV under `v13.2` only.

Also reported (amendment style of set 12 #6): mark 1 on equal-size dirty subsets (1,000 draws, seeds `1316+k`).

### Pass marks, part A

- **A1, no good-file regression:** mark 4 (`good < 50`) for `v13.2` is not worse than `v13.1` with the paired interval excluding 0 in the wrong direction (upper end of `v13.2 − v13.1` ≤ 0, or the interval includes 0).
- **A2, separation not worse:** the paired interval of mark 1 (`v13.2 − v13.1`) has its lower end above **−5 points**. Whether it is also above 0 is reported as A2+.
- **A3, nothing else worse:** no other marked mark is worse for `v13.2` with its paired interval excluding 0 (mark 2 on E files only).
- **A4, reported:** good at 90 or more under `v13.2`, with count and interval (no pass floor in this registration; set 12's 80% north star is reported for continuity only).

### Claim rule, part A

Decided only when at least **50 good** and **50 dirty** files are scored by every version; with fewer, every mark is reported and the claim is **not decided**.

1. **"Version 0.13.2 does not regress 0.13.1 on unseen good files, and does not separate good from dirty worse than 0.13.1 by more than 5 points":** A1, A2 and A3 hold.
2. If A2+ also holds, the claim adds **"and separates good from dirty better"**.
3. **Otherwise** the result is published as it is, naming each mark where `v13.2` is worse.

## Part T: injected harm on licensed clean originals

- **Originals:** every part A good file with 1,000 to 500,000 rows at download, in draw order, up to the first **40**, that the twin generator can read.
- **Recipes:** set 11/12 D1–D13 at 5%, 15%, 30%, plus two fixed recipes that name the 0.13.2 fixes (published in `heldout13-tools` before download):
  - **T-typo:** one-edit typos in a category-like text column at 0/5/10/25/40%.
  - **T-scale:** 20% exact duplicate rows with one numeric column rescaled (`×1000`) in the copies.
- **Marks:** T1 (share of chains whose score never rises) and T2 (Spearman of drop against burden), each with paired `v13.2 − v13.1` intervals (seed 13). T-typo and T-scale are marked separately: for each, `v13.2`'s score sequence is non-increasing across rates, and the score at the highest rate is strictly below the clean original's score when the injection is non-empty.
- **Claim rule, part T:** decided with at least **20 originals**. **"0.13.2 tracks injected category-typo and scale-edited-duplicate harm on unseen files at least as well as 0.13.1, without a worse T1 interval wholly below 0"** holds if (a) T-typo and T-scale pass their monotonicity marks under `v13.2`, and (b) the paired T1 difference's interval does not lie wholly below 0. All other T1/T2 figures are reported.

## Part B: layer 2 (reported only)

If the part A time box leaves capacity and licensed labelled tables remain that sets 1–12 did not use, draw up to **30** tables under set 12's kind-4 split with sample key **13**, score label signal and consistency under [Withheld: the engine release] layer-2 path, and report B1–B3 as set 12 did. No part B pass mark decides the 0.13.2 claim. If no tables are drawn, the report says so.

## Publication before download

In this order, each step recorded with its time:

1. Freeze artifacts (`candidates/0.13.2/`, `plans/V13_2_PLAN.md`) and this registration are committed.
2. Austin accepts the registration (and any dated amendments written before acceptance).
3. The registration and materials are published in `aseryx_research/heldout13/`, stamped with RFC 3161 (FreeTSA) and submitted to OpenTimestamps; the RFC 3161 stamp is verified.
4. Both engine tools' SHA-256 are recorded.
5. Only then are files downloaded, hashed and frozen.
6. Every version scores the frozen copies once; results and the report are published in `aseryx_research` with checksums and both stamps.

## Who does what

Grok-Build (or Blue) runs the reading, draws, check, downloads and scoring; Red reviews each step's record before the next starts and writes the report; Austin accepts the registration.

## Open for Austin at acceptance

1. Accept this registration as written, or name amendments before publication.
2. Confirm part B stays reported-only.
3. Confirm the equal-draw floor (50/50 to decide) and the supply-first cap (200/200 candidates).

### Amendment of 2026-12-03 (1): skip known-dead hosts from set 12; parallelize the walk

Decided by Austin on 2026-12-03, after acceptance and before any download, to shorten the part A walk without changing marks or claim rules.

- **Skip and log:** `catalog.data.gov` (HTTP 404 on every catalog request in set 11 and set 12) and `data.govt.nz` (bot-challenge page, not JSON, in set 12) are not queried. Each is written once to `heldout13-walk-log.jsonl` with reason `skipped: known-dead from set 12` and the walk continues.
- **Parallel walk:** catalog requests may run **one source at a time in parallel across sources** (metadata only). Within a source, queries stay in the registered order. The reading order is still the sorted pool ids shuffled with `random.Random(13)` **after** the walk completes, unchanged.
- One download, one score, and no tuning after scores remain as registered.
