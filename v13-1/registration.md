# 0.13.1: the monotonicity fix, step 2 (test plan, registered before any candidate run)

> Public copy of a test plan registered on 2026-12-01 as R-2026-12-01-14 before any run it governs. The registered file has SHA-256 `f8bc498254f1052929bf656c2b203e1aa111c22ca9377ec4a76479a236519006`; this copy withholds 10 passages, each marked "[Withheld: ...]", and changes nothing else. File paths in the text point into our private working repository. The plan is development research: its results screen a candidate and carry no claim about unseen data.

Written 2026-12-01 by Blue for Red's step 2 of Austin's decision to fix the consistency defect after the 0.13 switch. Research scope: development data only (held-out set 11 is spent). Nothing here changes a release; candidates are built [Withheld: where and from which engine release] and never pushed to a core branch. The diagnosis is `formula/tabular/candidates/0.13.1a/DIAGNOSIS.md`.

## Goal

tabular_v13's score must not rise as damage grows, without giving back what 0.13 gained on good files.

## What is measured

**The nested chain yardstick** (`formula/tabular/candidates/0.13.1a/nested/`). Bases: the 40 bases of `formula/tabular/corpus/v13-yardstick-bases.json` (seed 21; corpus, set 8 and set 9 good files and the TPC tables). For each base and mechanism the damage is **nested**: one seeded order of the target cells (or rows) is drawn once, per base and mechanism, with no rate in the seed, and rate r takes its first r percent; the target column is the same at every rate. Rates are 1, 5, 10 and 25 percent. Mechanisms (each applies only where the base has an eligible column, else it is skipped and listed):

| Id | Mechanism | Diagnosis mechanism it exercises |
|---|---|---|
| N1 | cells of one column emptied (MCAR) | blank-proof duplicate gate (M4), blanks that replace invalid cells (M2) |
| N2 | the placeholder `?` written into cells of all columns | blanks that replace invalid cells (M2) |
| N3 | text codes (`n/a`, `-`, `..`, `x`, `suppressed`) written into cells of one numeric column | cat-m cliff (M3) |
| N4 | edited-cell copies: rows copied, one cell of each copy changed (a number plus 1, text with `x` appended), the column fixed per base | key cliff (M1), cell dilution (M5) |
| N5 | repeated-ID copies: rows copied, each copy taking the key value of another row, on a base with a key column | key cliff (M1) |
| N6 | exact duplicate rows appended | reference |
| N7 | broken characters in one text column (first character replaced by U+FFFD) | structure |

A **chain** is one base with one mechanism: the base and its four rates, five scores. [Withheld: the name of the score field the tools write.]

**T1n**, the registered monotonicity measure: the share of chains with no rise beyond 1 point, that is, in which every step to the next rate scores at most 1 point above the step before it (the tolerance covers the one-point jitter the diagnosis found in mechanism M5). Reported with a 95% percentile interval from 10,000 resamples of bases with replacement (seed 21) and per mechanism. The strict share (no rise at all) is reported beside it.

**Y3n**, tracking: the Spearman correlation between a variant's drop from its base and its burden share (cells or rows that differ over all cells or rows), over all nested variants, with the same intervals. It is the yardstick's Y3 [Withheld: the path of a private research script] on the nested variants.

**Good files:** [Withheld: the command that scores them]: the score of every good file of the corpus and held-out sets 1 to 10 under the candidate against tabular_v13 [Withheld: the engine release].

## Versions and tools

[Withheld: the registration names the exact engine release of each baseline (rules v12.0 and rules `tabular_v13`, rules version v13.0) and how each arm is built. Every tool's SHA-256 is recorded in the run.]

## Arms (one per mechanism, then combined)

[Withheld: the exact change each arm makes to the counting rules. In words: A1 keeps a key-shaped column a key when it loses distinct values only through repeated keys of copied rows; A2 charges a blank at least what an invalid cell costs in a column that holds invalid cells; A3 decides once when the codes of a number column read as categories; A4 turns the duplicate gate for sparse tables into a ramp; A5 combines the four.]

An arm may be replaced by a variant of itself before its run is read (a changed idea is a new run), but this plan's conditions below are not.

## Stop conditions (registered before the run)

An arm (or the combination) is **accepted for step 3** only if all hold:

1. **T1n** of the arm is at least v12.0's T1n, and ideally 100%; reported against tabular_v13's.
2. **Y3n** of the arm is not lower than tabular_v13's (point estimate over all nested variants).
3. **No good file falls 3 points or more** against tabular_v13, on every good file of the registry sets (corpus, held-out sets 1 to 10); the good-file marks (share at 90 or more, below 50, good above dirty) are reported beside it and must not be worse than tabular_v13's by a paired interval excluding zero.
4. **Every property attack case passes** that tabular_v13 passes (`npm run formula:cases`), and the design cases (the 28) pass.
5. **The smoke set is clean** [Withheld: the path of the smoke set].
6. Cost: the candidate [Withheld: the tool name] takes at most 5% longer than [Withheld: the baseline release] on the five largest files (`formula:perf`, a finalist only).

An arm that fails 1 or 2 is reported with the chains where it still rises and the reason, as a result. Nothing is tuned toward a number on the same run: the mechanism changes follow from the diagnosis, and a second round is a new registration.

## Not in this plan

Changing rules version, circuits, the profile or any product; part T chains (they are not nested); held-out data. A release of 0.13.1 needs a held-out set registered before download.
