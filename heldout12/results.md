# Held-out set 12: results

Version 0.13.1 of the quality score (rules v13.1) against version 0.12 (rules v12.0), with 0.13.0 reported beside, scored once each on files none had seen, as registered in [registration.md](registration.md) (accepted 2026-12-02, six dated amendments, published and stamped before any download) with the clarification in this folder. Every number below is read from the record by the generator, which recomputes mark 1 from the per-file scores in [files.csv](files.csv) and stops if it differs. The part B tables are in [tables.csv](tables.csv); every mark with its interval is in [marks.json](marks.json).

## In short

- **Nothing is decided.** Part A scored 28 good and 46 dirty files (50 and 50 needed), part T 18 originals (20 needed), part B 18 tables with A defined and 17 with D (30 and 25 needed). Every mark is reported with its interval as direction, not as a claim.
- **0.13.1 raises every score; it barely changes the ranking.** The median good file moves from 29.5 to 85.5 and the median dirty file from 12.5 to 77.5. Good files below 50 fall from 67.9% to 21.4% (-46.4 [-65.4, -27.3]); dirty files below 70 also fall, from 73.9% to 43.5% (-30.4 [-44.0, -17.5]). Good ranked above dirty moves +3.5 [-2.4, 9.6] (55.6 to 59.1); on 1,000 balanced sets (amendment 6) +3.4, middle 95% [0.6, 6.2].
- **0.13.1 and 0.13.0 score every unseen file alike** (part A and part T, differences 0.0 on every mark): the key-cliff fix did not touch these files.
- **Damage tracking is mixed.** The share of damage chains whose score never rises (T1) is 0.903 for 0.13.1 against 0.939 for 0.12 (-0.036 [-0.072, 0.000]); the rank correlation of drop with damage (T2) is higher, 0.255 against 0.171 (+0.084 [-0.009, 0.187]), and +0.131 [0.032, 0.240] without the D11 to D13 recipes.
- **Layer 2 points the right way.** Label signal against held-back accuracy (B1): 0.825 [0.528, 0.933] with trees, 0.569 [0.078, 0.856] with logistic regression, on 18 tables.
- **Symmetry:** 13 of 15 database-style good files score alike as CSV, JSONL and Runtime read-back; the other two are tool limits. **Cost:** the three versions take the same time and memory.

Intervals are 95% percentile bootstrap intervals (10,000 resamples, seed 12, by dataset, a twin with its original); a difference is on the same resamples. Values are percentages. **Nothing is decided**: part A has fewer than 50 good or 50 dirty files scored by every version, part T fewer than 20 originals, part B fewer than 30 tables with A defined and 25 with D defined.

## Part A: layer 1

Files scored by every version: 28 good, 46 dirty (and 3 twins). The claim is **not decided**.

**All files (marks 1 to 5)**

| Mark | v12.0 | v13.1 | v13.0 | v13.1 minus v12.0 | v13.1 minus v13.0 |
|---|---|---|---|---|---|
| 1 good ranked above dirty | 55.6 [42.7, 68.4] | 59.1 [46.0, 71.8] | 59.1 [46.0, 71.8] | 3.5 [-2.4, 9.6] | 0.0 [0.0, 0.0] |
| 2 dirty below 70 | 73.9 [60.9, 86.0] | 43.5 [28.9, 58.1] | 43.5 [28.9, 58.1] | -30.4 [-44.0, -17.5] | 0.0 [0.0, 0.0] |
| 3 good at 90 or more | 25.0 [9.7, 41.7] | 39.3 [21.4, 57.7] | 39.3 [21.4, 57.7] | 14.3 [3.2, 28.6] | 0.0 [0.0, 0.0] |
| 4 good below 50 | 67.9 [50.0, 84.6] | 21.4 [7.1, 37.9] | 21.4 [7.1, 37.9] | -46.4 [-65.4, -27.3] | 0.0 [0.0, 0.0] |
| 5 original at least its twin | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

**Database-style files alone (mark 6)**

| Mark | v12.0 | v13.1 | v13.0 | v13.1 minus v12.0 | v13.1 minus v13.0 |
|---|---|---|---|---|---|
| 1 good ranked above dirty | 47.8 [32.0, 64.4] | 52.9 [36.6, 69.0] | 52.9 [36.6, 69.0] | 5.0 [-3.8, 14.6] | 0.0 [0.0, 0.0] |
| 2 dirty below 70 | 71.4 [55.9, 85.7] | 48.6 [32.3, 65.6] | 48.6 [32.3, 65.6] | -22.9 [-37.5, -9.7] | 0.0 [0.0, 0.0] |
| 3 good at 90 or more | 13.3 [0.0, 33.3] | 20.0 [0.0, 42.9] | 20.0 [0.0, 42.9] | 6.7 [0.0, 23.1] | 0.0 [0.0, 0.0] |
| 4 good below 50 | 73.3 [50.0, 93.8] | 33.3 [10.0, 58.3] | 33.3 [10.0, 58.3] | -40.0 [-66.7, -15.4] | 0.0 [0.0, 0.0] |
| 5 original at least its twin | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

**Mark 1 and mark 2 by dirty class**

| Class | Dirty files | Mark 1 v12.0 | Mark 1 v13.1 | v13.1 minus v12.0 | Mark 2 v12.0 | Mark 2 v13.1 | v13.1 minus v12.0 |
|---|---|---|---|---|---|---|---|
| E | 35 | 54.8 [28.6, 80.0] | 50.5 [22.7, 78.5] | -4.3 [-17.1, 6.9] | 71.4 [33.3, 100.0] | 28.6 [0.0, 66.7] | -42.9 [-83.3, 0.0] |
| M | 0 | no files | | | | | |
| S | 62 | 55.9 [41.8, 69.9] | 61.7 [47.1, 75.5] | 5.7 [-0.4, 12.5] | 76.5 [61.3, 90.0] | 50.0 [33.3, 66.7] | -26.5 [-41.9, -12.1] |
| G | 30 | 23.2 [8.3, 39.5] | 23.2 [8.3, 39.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| B | 31 | 75.6 [55.2, 89.3] | 74.4 [50.0, 98.3] | -1.2 [-18.3, 16.7] | 100.0 [100.0, 100.0] | 33.3 [0.0, 100.0] | -66.7 [-100.0, 0.0] |

Mark 2 is marked on the E files only; the other classes are reported.

**Pass marks, all files:** A1 (mark 4 lower, interval wholly below 0) holds; A2 (mark 1 lower end above -5 points) holds, A2+ (above 0) does not hold; A3 (no other mark worse) holds. Claim: not decided.
**Pass marks, database-style files:** A1 (mark 4 lower, interval wholly below 0) holds; A2 (mark 1 lower end above -5 points) holds, A2+ (above 0) does not hold; A3 (no other mark worse) holds. Claim: not decided.

**A4** (at least 80% of the good files scored at 90 or more under v13.1): not met; 11 of 28 files, 39.3% [21.4, 57.7].

**Amendment 6, mark 1 against 1,000 equal-size dirty sets** (not marked): 28 good files against 28 of 46 dirty files per set; median and middle 95%.

| | Registered mark on all files | Median of the sets [middle 95%] |
|---|---|---|
| v12.0 | 55.6 | 55.5 [49.0, 62.4] |
| v13.1 | 59.1 | 58.9 [51.7, 67.0] |
| v13.0 | 59.1 | 58.9 [51.7, 67.0] |
| v13.1 minus v12.0 | 3.5 | 3.4 [0.6, 6.2] |
| v13.1 minus v13.0 | 0.0 | 0.0 [0.0, 0.0] |

**Symmetry (mark 7, v13.1)**: 13 of 15 database-style good files score alike as CSV, JSONL copy and Runtime read-back. Missing form (tool limits): A-G003, A-G059 (a-g059: PostgreSQL's 63-byte column-name limit; a-g003: over the Runtime vault's cap). Files whose forms differ: none.

## Part T: injected harm

18 originals, 196 chains. Claim: **not decided: fewer than 20 originals**.

| Reading | Mark | v12.0 | v13.1 | v13.0 | v13.1 minus v12.0 | v13.1 minus v13.0 |
|---|---|---|---|---|---|---|
| all chains | T1 (strict) | 0.939 [0.912, 0.965] | 0.903 [0.881, 0.926] | 0.903 [0.881, 0.926] | -0.036 [-0.072, 0.000] | 0.000 [0.000, 0.000] |
| all chains | T1, 1-point tolerance (reported) | 0.964 [0.946, 0.984] | 0.949 [0.931, 0.968] | 0.949 [0.931, 0.968] | -0.015 [-0.033, 0.000] | 0.000 [0.000, 0.000] |
| all chains | T2 | 0.171 [0.086, 0.247] | 0.255 [0.148, 0.349] | 0.255 [0.148, 0.349] | 0.084 [-0.009, 0.187] | 0.000 [0.000, 0.000] |
| without D11 to D13 | T1 (strict) | 0.943 [0.911, 0.974] | 0.924 [0.891, 0.956] | 0.924 [0.891, 0.956] | -0.019 [-0.057, 0.014] | 0.000 [0.000, 0.000] |
| without D11 to D13 | T1, 1-point tolerance (reported) | 0.955 [0.932, 0.980] | 0.943 [0.918, 0.968] | 0.943 [0.918, 0.968] | -0.013 [-0.033, 0.000] | 0.000 [0.000, 0.000] |
| without D11 to D13 | T2 | 0.291 [0.174, 0.401] | 0.422 [0.280, 0.530] | 0.422 [0.280, 0.530] | 0.131 [0.032, 0.240] | 0.000 [0.000, 0.000] |

## Part B: layer 2

19 tables listed, 18 with a layer 2 result, 1 time-ordered with one. No layer 2 result: B-U270 (ValueError: the engine reads 130 columns and the header has 129). All tables are kind 4 (registered split).

| Mark | Family | Tables | rho | Low | High | Verdict |
|---|---|---|---|---|---|---|
| B1 | trees | 18 | 0.825 | 0.528 | 0.933 | not decidable |
| B1 | logreg | 18 | 0.569 | 0.078 | 0.856 | not decidable |
| B2 | trees | 17 | 0.591 | 0.001 | 0.923 | not decidable |
| B2 | logreg | 17 | 0.478 | -0.101 | 0.849 | not decidable |
| B3 | trees | 18 | 0.767 | 0.445 | 0.929 | not decidable |
| B3 | logreg | 18 | 0.517 | 0.046 | 0.853 | not decidable |
| B4 | trees | A 18, D 17 | | | | not decidable |
| B4 | logreg | A 18, D 17 | | | | not decidable |

Counts rule: B1, B3 and the A side of B4 need 30 tables with A defined; B2 and the D side of B4 need 25 with D defined. Every part B criterion is not decidable.

## Time and peak memory on the five largest part A files (one run each, after scoring)

| File | Version | Seconds | Peak memory (MB) |
|---|---|---|---|
| a-d028_traffic_crashes_resulting_in_inju | v12.0 | 10.0 | 25 |
| a-d028_traffic_crashes_resulting_in_inju | v13.1 | 10.0 | 27 |
| a-d028_traffic_crashes_resulting_in_inju | v13.0 | 9.94 | 27 |
| a-g003_a_curated_geotechnical_database_f | v12.0 | 9.86 | 43 |
| a-g003_a_curated_geotechnical_database_f | v13.1 | 9.84 | 43 |
| a-g003_a_curated_geotechnical_database_f | v13.0 | 9.82 | 43 |
| a-d036_traffic_crashes_resulting_in_inju | v12.0 | 6.7 | 24 |
| a-d036_traffic_crashes_resulting_in_inju | v13.1 | 6.73 | 25 |
| a-d036_traffic_crashes_resulting_in_inju | v13.0 | 6.69 | 25 |
| a-d027_wow_be_personal_weather_station_n | v12.0 | 5.77 | 24 |
| a-d027_wow_be_personal_weather_station_n | v13.1 | 5.73 | 25 |
| a-d027_wow_be_personal_weather_station_n | v13.0 | 5.72 | 25 |
| a-d013_street_signs.csv | v12.0 | 4.48 | 27 |
| a-d013_street_signs.csv | v13.1 | 4.46 | 25 |
| a-d013_street_signs.csv | v13.0 | 4.45 | 25 |

## Deviations from the registration

- The draw sizes were not reached (six amendments recorded the search); every claim falls under its count.
- Socrata's retired export address (rows.csv, HTTP 410) was replaced by its documented successor on the same host (`/api/v3/views/<id>/export.csv`); data.sfgov.org's renamed host data.sf.gov was taken as the publisher's; four newer OpenML datasets were read from OpenML's file path after their legacy address answered 404. Same files, same publisher hosts.
- 31 files redirected to storage hosts (S3, ArcGIS, R2, Azure, Hugging Face's CDN) that no file named before download; they are excluded as the rule reads, not readmitted.
- The engine record gives the hashes of the extracted engine binaries; the layer 2 package hash and sample key 12 (set 11's rule) were recorded before the part B run.
- Mark 5 has 3 twins (one recipe could not be built); A-G031 is not in part T; symmetry misses two forms (a PostgreSQL column-name limit, the Runtime vault's size cap).
