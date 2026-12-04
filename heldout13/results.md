# Held-out set 13: results

Version 0.13.2 of the quality score (rules v13.2, frozen before the registration) against version 0.13.1 (rules v13.1, live), scored once each on files neither had seen, as registered in [registration.md](registration.md) (accepted 2026-12-03, one dated amendment (a parallel catalogue walk, and hosts that were down in set 12 skipped); published and stamped before any download, RFC 3161 Dec 3 21:37:49 2026 GMT). Every number below is read from the record by the generator, which recomputes mark 1 from the per-file scores in [files.csv](files.csv) and stops if it differs. Every mark with its interval is in [marks.json](marks.json).

## In short

- **Not decided.** 20 good and 15 dirty files were scored by both versions; the registration decides only with at least 50 of each. Every mark is reported below as direction, not as a claim.
- On these files 0.13.2 and 0.13.1 score almost alike: mark 1 moves +1.0 points and marks 2 to 4 do not move.
- 75 files were drawn; 40 were excluded at download under the registered rules, each with its reason in [files.csv](files.csv).
- The injected-harm part was not run: no kept good file met its size rule. The layer 2 part was reported-only and not run.

## Marks

95% percentile intervals, bootstrap by file, 10,000 resamples, seed 13.

| Mark | 0.13.1 | 0.13.2 | 0.13.2 minus 0.13.1, points |
|---|---|---|---|
| 1. Good files ranked above dirty files (a tie counts half) | 56.7% [36.3%, 76.6%] | 57.7% [37.5%, 77.2%] | +1.0 [-0.9, +4.3] |
| 2. Dirty files below 70 | 40.0% [15.4%, 66.7%] | 40.0% [15.4%, 66.7%] | +0.0 [+0.0, +0.0] |
| 3. Good files at 90 or more | 55.0% [33.3%, 77.3%] | 55.0% [33.3%, 77.3%] | +0.0 [+0.0, +0.0] |
| 4. Good files below 50 | 20.0% [4.8%, 38.9%] | 20.0% [4.8%, 38.9%] | +0.0 [+0.0, +0.0] |
