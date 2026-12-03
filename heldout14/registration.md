# Held-out set 14: pre-registration

> Public copy of the registration of held-out set 14. This is the text accepted on 2026-12-03, with engine and binary passages withheld and marked "[Withheld: ...]". Nothing else is changed. File paths in the text point into our private working repository.

Accepted by Austin on 2026-12-03, before any candidate was searched for or any file downloaded. Written by Grok-Build after held-out set 13 scored once and **did not decide** the 0.13.2 claim (20 good and 15 dirty kept against the 50 and 50 decide floor). Nothing in this file has been downloaded. No candidate search for set-14 files has started.

Austin confirmed at acceptance: part B stays reported-only; the equal-draw decide floor is 50 good and 50 dirty; the supply-first candidate cap is 200 good and 200 dirty; the second dirty pool portals and the storage-host allowlist-in-tools rule stand as written.

Set 14 is the next claim test of the **same frozen 0.13.2** against released **0.13.1**. No formula change, no retuning, no engine port, no research-result publication of 0.13.2, no website update, and no product switch until a held-out claim is **decided**.

## Purpose

Set 13 was supply-first and still finished under the decide floor: after check and download, part A kept **20 good** and **15 dirty** files (`../reports/runs/2026-12-03-heldout13-v13.2.md`). On those files 0.13.2 and 0.13.1 were nearly equal, but nothing may be claimed. Set 14 keeps the same marks and claim rule, and changes only what set 13 showed was starving the scored counts.

It has two marked parts and one reported part:

- **Part A, layer 1:** the score of `v13.2` against `v13.1` on good and dirty files neither version has used for selection (sets 1–13, the corpus, harm benchmark, yardstick bases and stage 4 tables are spent).
- **Part T, injected harm:** monotonicity and burden tracking on licensed clean originals, including the defect classes 0.13.2 claims to fix (category typos; scale-edited duplicates).
- **Part B, layer 2:** reported only (0.13.2 does not change layer 2); same measures as set 12/13 part B if tables are drawn, otherwise omitted with the reason.

Results go to `formula/results/heldout14-<version>.json` and a report under `../reports/runs/`. This registration states no prediction.

## What set 13 taught, and what changes

| Set 13 loss | Count | Change in set 14 |
|---|---|---|
| Dirty pool below the path to a decide floor (`G_pool`/`D_pool` need 60 each for `n≥50`) | 72 good, **52 dirty** after reading; draw `n=43` | Longer dirty reading and a **pre-registered second dirty pool** of extra portals if dirty candidates stay under 80 after the first reading stop (below). Cap stays 200/200. |
| Downloads excluded for redirect to a CDN/storage host | **22** of 75 listed (hub.arcgis.com 11, Cloudflare R2 7, services*.arcgis.com 2, S3 with `:443` 2) | Storage-host allowlist is **loaded by the fetch tools**, not only written in markdown. Host match strips a trailing `:port`. Patterns and concrete hosts that set 13 redirected to are named before download (section "Storage hosts"). |
| Downloads excluded under 100 rows | **10** | When the catalog metadata states a row count, a candidate is taken only if that count is **≥100** (still re-checked at download). |
| Downloads excluded HTTP 202 (async / not ready) | **7** (data.qld.gov.au) | At reading, a direct URL whose HEAD/GET returns **202** (or an HTML "preparing download" page) is **not** a candidate; logged and skipped. |
| Downloads excluded over converted size | **1** | Unchanged 2 GB download / converted-size rule; recorded. |
| Part T originals | **0** (no kept database-style good file with 1,000–500,000 rows) | Part A overdraw targets a keep of **≥50 good** after attrition; twin originals remain every kept good file with 1,000–500,000 rows, up to 40. |
| Claim not decided | 20 good / 15 dirty scored | Same 50/50 decide floor; supply and allowlist changes above exist only so that floor can be reached without touching the formula. |

## Freeze first

Per `aseryx_research/REGISTERING.md` and `AGENTS.md`:

1. **0.13.2 remains frozen** (the freeze plan and freeze record); set 14 does not edit that freeze.
2. **0.13.1 remains frozen** ([Withheld: the engine tag], rules `v13.1`).
3. After acceptance, this registration is published in `aseryx_research/heldout14/` and stamped before any download.
4. Each version scores the frozen copies **once**. No tuning after any set-14 score is seen.

## Protocol

- **Engines:** [Withheld: the registration names the exact frozen tool for rules v13.2 and the release tool for rules v13.1. Each version runs once on its named tool, and every tool's SHA-256 is recorded in the report before scoring.]
- **One pass per version:** a run is repeated only when it ends without a result for a technical reason (out of memory, killed), with more memory and the same inputs, and the repeat is recorded. Nothing is rerun after looking at a score.
- **No declarations:** every version reads every file as published.
- **Sources:** as set 13 (publisher or publisher's portal; Hugging Face / Kaggle only when the uploader names the original publisher and the licence is confirmed on that publisher's page). Only set 9's format fixes are allowed. Each fix and each download's SHA-256 go in `../datasets/SOURCES.md`.
- **Storage hosts named before download:** every direct file URL's host, and every host a publisher page is known to redirect to for that portal family, is listed in the published materials before download. A download that lands on a host not named is excluded, not replaced. **The fetch tools read that list** (exact hosts plus the patterns below); markdown alone is not the allowlist.
- **Frozen copies, deletion and isolation:** as set 11/12/13. No set-14 file is used in development until both versions have scored it and the results are published; then downloads and scratch are deleted.
- **Time box:** part A reading **8 agent-hours** (set 13's 6 was short of dirty supply); part T generator prep is not timed against the reading.
- **Walk speedups carried from set 13:** skip `catalog.data.gov` and `data.govt.nz` (log once, continue); catalog walk may run one source at a time in parallel across sources (metadata only). Reading order is still written **after** the walk.

## Storage hosts (must be in tools before download)

Published as `heldout14-storage-hosts.md` before stamp. At minimum:

### Publisher / catalog hosts (walk sources)

Set 13's live portals, plus any portal named in a dated amendment accepted before publication: data.cityofnewyork.us, data.ny.gov, open.canada.ca, data.gov.uk, data.gov.ie, data.virginia.gov, data.gouv.fr, opendata.dk, zenodo.org, www.kaggle.com, huggingface.co, data.gov.au, data.sfgov.org, data.sf.gov, data.cdc.gov, data.cms.gov, data.ca.gov, data.wa.gov, data.texas.gov, data.cityofchicago.org, data.seattle.gov, data.lacity.org, opendata.swiss, data.gov.sg, openml.org, archive.ics.uci.edu, and the second-pool portals below. (`catalog.data.gov` and `data.govt.nz` stay skipped.)

### Direct-file and redirect hosts (allowlist patterns)

- Amazon S3 and CloudFront: `s3.amazonaws.com`, `*.s3.amazonaws.com`, `*.s3.*.amazonaws.com`, `*.cloudfront.net` (match ignores a trailing `:port`)
- Azure Blob: `*.blob.core.windows.net`
- Google Cloud Storage: `storage.googleapis.com`, `*.storage.googleapis.com`
- Cloudflare R2: `*.r2.cloudflarestorage.com` (including regional prefixes such as `*.eu.r2.cloudflarestorage.com`)
- ArcGIS / Esri: `*.arcgis.com`, `hub.arcgis.com`, `opendata.arcgis.com`, `services*.arcgis.com`
- data.gov CKAN resource stores and Socrata export endpoints on the same publisher host (`/api/views/`, `/api/v3/views/`, `/datastore/dump/`)
- Hugging Face content CDN: `cdn-lfs.huggingface.co`, `huggingface.co`, and the HF CDN aliases set 13's tools already listed
- Zenodo records and files: `zenodo.org`, `*.cern.ch` when linked from a zenodo.org record
- UK / CA / AU government CDN hostnames linked from the catalog record of the portals above

Concrete hosts that set 13 excluded as redirects and that match the patterns above are restated in the published materials so the stamp covers them by name.

Hosts added after the materials are stamped require a dated clarification before they may be used.

## Part A: layer 1 (supply-first)

### Labelling rules

Set 12/13 labelling rules, unchanged: good files are documented as validated, verified, audited, quality-assured or curated, or are generated relational data; dirty files carry a publisher's own words naming a defect of class E (errors), M (missing values), S (stale or superseded), G (gaps in coverage) or B (biased or unrepresentative collection).

### Sources and reading

- **Sources, in this order:** set 13's final portal list (including its amendment portals that produced candidates; skipping the two dead hosts), then any portal named in a dated amendment accepted before the registration is published. Each is reached through its own catalog search or metadata endpoint, never through a file or a row. Queries: set 11's, in its order.
- **Pool and order:** results with a licence readable in the bar from the source's own metadata. Pool ids are sorted, shuffled with `random.Random(14)` and written to `heldout14-reading-order.json` **before** any record is read.
- **Reading:** records are read in that order. A record becomes a candidate when, from its page and metadata alone, it meets the labelling rules and offers a direct CSV, TSV, JSON or JSONL file (plain or gzip) of at most 2 GB, the row-count and HTTP-202 rules above hold, and the direct URL's host is the publisher host or a host/pattern already named in "Storage hosts". Failures go to `heldout14-reading-log.jsonl`.
- **Supply-first stop:** the reading ends when the time box ends, or when **200 good** and **200 dirty** candidates have qualified with at least **50 E** among the dirty, whichever comes first. The log records which. **Draw sizes are not fixed until this stop** (next section).
- **Second dirty pool (if still short):** if, when the first reading stops, fewer than **80 dirty** candidates have qualified, the walk adds these portals in order for **dirty candidates only**, with set 11's queries: (1) data.cityofchicago.org, (2) data.seattle.gov, (3) data.lacity.org, (4) opendata.swiss, (5) data.gov.sg, (6) open.canada.ca (agency pages not already exhausted), (7) data.gov.uk (publisher pages not already exhausted). Their records form a second pool, excluding any id already in the first; ids are sorted, shuffled with `random.Random(1412)` into `heldout14-reading-order-2.json` before any of them is read. Only dirty candidates are taken. Stop: 80 dirty across both pools, or the second order ends, or the remaining part A time box, whichever comes first.
- **Excluded:** any dataset or family already used in the corpus, harm benchmark, yardstick bases, stage 4 tables, or sets 1 to 13, by name or original publisher in `SOURCES.md`, `formula/tabular/corpus/*.json`, and `benchmarks/heldout/HELDOUT*.md`.

### Draw sizes (fixed after the reading, before publication)

After the reading stops, let `G_pool` and `D_pool` be the numbers of good and dirty candidates that passed the check of the drawn shortlist below. The registration publishes:

1. The full candidate lists and reading log.
2. **Equal draw targets:** `n = min(floor(G_pool/1.2), floor(D_pool/1.2), 100)`, floored at 50 when both pools reach 60, else the claim is **not decided** on counts (marks still reported). Given set 13's ~47% keep rate after download, when both pools reach 60 the draw still takes **every** candidate that keeps the caps until `n` standing after check, and records the standing counts before publication.
3. **Balanced dirty classes:** the dirty draw takes as even a split as the pool allows across E, M, S, G, B (at most ceil(n/5) per class until the pool of that class is empty, then fill from the remainder in class order E, M, S, G, B). Caps: at most 3 files per family and 10 per publisher.
4. Seed `random.Random(14)` for the draw script under `formula/tabular/corpus/heldout14-tools/` (published before download).

A file that fails the pre-publication check is replaced in order by the next candidate that keeps every cap. After the registration is published, a download failure is excluded, not replaced.

### Marks

Set 13's marks 1 to 5 and 6 (database-style alone), each for each version with a 95% percentile bootstrap interval (`bootstrap.js`, 10,000 resamples, seed 14) and `v13.2` minus `v13.1` on the same resamples:

1. Good files ranked above dirty files (tie = half), with each dirty class reported beside.
2. Dirty files below 70 (mark on E files; reported on M, S, G, B).
3. Good files at 90 or more.
4. Good files below 50.
5. Twins (set 11 D1–D13 recipes, up to 20): original ≥ twin.
6. Marks 1–4 on database-style files alone.
7. Symmetry (reported): database-style good files as JSONL and Runtime read-back vs CSV under `v13.2` only.

Also reported: mark 1 on equal-size dirty subsets (1,000 draws, seeds `1416+k`).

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
- **Recipes:** set 11/12/13 D1–D13 at 5%, 15%, 30%, plus the two fixed recipes that name the 0.13.2 fixes (published in `heldout14-tools` before download):
  - **T-typo:** one-edit typos in a category-like text column at 0/5/10/25/40%.
  - **T-scale:** 20% exact duplicate rows with one numeric column rescaled (`×1000`) in the copies.
- **Marks:** T1 (share of chains whose score never rises) and T2 (Spearman of drop against burden), each with paired `v13.2 − v13.1` intervals (seed 14). T-typo and T-scale are marked separately: for each, `v13.2`'s score sequence is non-increasing across rates, and the score at the highest rate is strictly below the clean original's score when the injection is non-empty.
- **Claim rule, part T:** decided with at least **20 originals**. **"0.13.2 tracks injected category-typo and scale-edited-duplicate harm on unseen files at least as well as 0.13.1, without a worse T1 interval wholly below 0"** holds if (a) T-typo and T-scale pass their monotonicity marks under `v13.2`, and (b) the paired T1 difference's interval does not lie wholly below 0. All other T1/T2 figures are reported.

## Part B: layer 2 (reported only)

If the part A time box leaves capacity and licensed labelled tables remain that sets 1–13 did not use, draw up to **30** tables under set 12's kind-4 split with sample key **14**, score label signal and consistency under [Withheld: the engine release] layer-2 path, and report B1–B3 as set 12 did. No part B pass mark decides the 0.13.2 claim. If no tables are drawn, the report says so.

## Publication before download

In this order, each step recorded with its time:

1. This registration (and any dated amendments written before acceptance) is committed with the freeze artifacts already on `main`.
2. Austin accepts the registration (and any dated amendments).
3. The registration and materials are published in `aseryx_research/heldout14/`, stamped with RFC 3161 (FreeTSA) and submitted to OpenTimestamps; the RFC 3161 stamp is verified.
4. Both engine tools' SHA-256 are recorded.
5. Only then are files downloaded, hashed and frozen.
6. Every version scores the frozen copies once; results and the report are published in `aseryx_research` with checksums and both stamps.

## Who does what

Grok-Build (or Blue) runs the reading, draws, check, downloads and scoring; Red reviews each step's record before the next starts and writes the report; Austin accepts the registration.

## Open for Austin at acceptance

1. Accept this registration as written, or name amendments before publication.
2. Confirm part B stays reported-only.
3. Confirm the equal-draw floor (50/50 to decide) and the supply-first cap (200/200 candidates).
4. Confirm the second dirty pool portals and the storage-host allowlist-in-tools rule (the set 13 thin-supply fixes).
