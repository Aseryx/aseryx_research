# 0.13.1: arm A1b, the second round of the key-cliff arm (registered before any A1b run)

> Public copy of a test plan registered on 2026-12-02 as R-2026-12-02-1 before any run it governs. The registered file has SHA-256 `571a47dad678662a945ae8d2f955ba4605ab08c79c4542b23ad3beb5b408d515`; this copy withholds 7 passages, each marked "[Withheld: ...]", and changes nothing else. File paths in the text point into our private working repository. The plan is development research: its results screen a candidate and carry no claim about unseen data.

Written 2026-12-01 by Blue on Red's direction (mail 233). Research scope, development data only. This plan is a second round of `plans/V13_1_PLAN.md` (R-2026-12-01-14) for one arm; that plan's measures, bases, tools and stop conditions apply unchanged and are restated below.

## Why a second round

A1 (R-2026-12-01-14) passed the yardstick conditions (T1n 0.922 against tabular_v13's 0.911, Y3n 0.099 against 0.072) and failed stop condition 3: of the 920 per-file scores in the registry runs (corpus, held-out sets 7, 8 and 9, stability) exactly one moved against [Withheld: the baseline release], `heldout7/robust/chinook_invoiceline.csv`, from 100 to 50.

Cause: `TrackId` (1,984 distinct values in 2,240 rows) is read as a key repeated by copies, because the rows that repeat another row on every column but `TrackId` number 1,811. Those repeats are not copies. The other columns (`InvoiceId`, `UnitPrice`, `Quantity`) carry too little information to tell rows apart, so rows repeat on them by coincidence. A1's rule counted 1,811 rows as explaining the repeated values of `TrackId`, kept it as a key, and the duplicates factor charged 1,811 rows.

## The change (arm A1b)

A1's rule, with one guard: [Withheld: the exact bound and the rule parameter it reuses. In words: the rows that repeat another row on every column but the candidate column explain its repeated values only while they are at most half of its rows; exact full-row copies explain repeats as before. No new parameter.]

[Withheld: how the candidate was built. Before this plan was registered the built tool was run once on one file only (score 100); nothing else was run.]

## Measures, tools, bases

Unchanged from `plans/V13_1_PLAN.md`: the nested chain yardstick (46 bases of `formula/tabular/corpus/v13-yardstick-bases.json`, mechanisms N1 to N7, rates 1, 5, 10, 25, seed 21), T1n and Y3n with bootstrap by base, per-file scores of the registry good files under the candidate against tabular_v13 [Withheld: the baseline release and its reference file], the property and design cases, the smoke set. [Withheld: the engine release of each baseline (rules v12.0 and rules `tabular_v13`).]

## Stop conditions (registered before the run, the same as the first round)

A1b is **accepted for step 3** only if all hold:

1. T1n of A1b is at least v12.0's T1n (0.940), reported against tabular_v13's (0.911); if it is lower, A1b is judged on conditions 2 to 5 and reported as a partial fix with the chains where it still rises.
2. Y3n of A1b is not lower than tabular_v13's (point estimate over all nested variants).
3. No good file falls 3 points or more against tabular_v13 on every good file of the registry sets; the good-file marks (share at 90 or more, below 50, good above dirty) are reported beside it and must not be worse than tabular_v13's by a paired interval excluding zero.
4. Every property attack case passes that tabular_v13 passes (`npm run formula:cases`), and the design cases (the 28) pass. One case is added with this round (below); tabular_v13 must pass it too.
5. The smoke set is clean (`npm run formula:test`); `chinook_invoiceline.csv` is already in it as `high`.
6. Cost: at most 5% longer than [Withheld: the baseline release] on the five largest files (`formula:perf`, a finalist only).

If A1b fails a condition, 0.13.1 ships no consistency fix, and N4 (edited-cell copies) and N5 (repeated-ID copies) go to 0.14 (Red, mail 233). Nothing is tuned on this run: a different guard is a third registration.

## Trap added with this round

[Withheld: one property attack case was added with this round. Attack cases are not published.]

## Not in this plan

Rules version, circuits, the profile, any product; part T chains; held-out data. A release of 0.13.1 needs a held-out set registered before download.
