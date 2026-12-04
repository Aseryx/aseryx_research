# Held-out set 14: results

Version 0.13.2 of the quality score (rules v13.2, frozen before the registration) against version 0.13.1 (rules v13.1, live), scored once each on files neither had seen, as registered in [registration.md](registration.md) (accepted 2026-12-03, no amendment; published and stamped before any download, RFC 3161 Dec 3 22:42:54 2026 GMT). Every number below is read from the record by the generator, which recomputes mark 1 from the per-file scores in [files.csv](files.csv) and stops if it differs. Every mark with its interval is in [marks.json](marks.json).

## In short

- **Not decided.** 5 good and 8 dirty files were scored by both versions; the registration decides only with at least 50 of each. Every mark is reported below as direction, not as a claim.
- On these files 0.13.2 and 0.13.1 score almost alike: mark 1 moves +1.3 points and marks 2 to 4 do not move.
- 20 files were drawn; 6 were excluded at download under the registered rules, each with its reason in [files.csv](files.csv).
- The injected-harm part was not run: no kept good file met its size rule. The layer 2 part was reported-only and not run.

## Marks

95% percentile intervals, bootstrap by file, 10,000 resamples, seed 14.

| Mark | 0.13.1 | 0.13.2 | 0.13.2 minus 0.13.1, points |
|---|---|---|---|
| 1. Good files ranked above dirty files (a tie counts half) | 41.3% [9.1%, 78.6%] | 42.5% [9.5%, 78.8%] | +1.3 [+0.0, +7.1] |
| 2. Dirty files below 70 | 25.0% [0.0%, 60.0%] | 25.0% [0.0%, 60.0%] | +0.0 [+0.0, +0.0] |
| 3. Good files at 90 or more | 40.0% [0.0%, 100.0%] | 40.0% [0.0%, 100.0%] | +0.0 [+0.0, +0.0] |
| 4. Good files below 50 | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | +0.0 [+0.0, +0.0] |
