# Version 0.13.2 of the quality score

Released on 2026-12-04, the version live in the product. Rules version v13.2 (model `tabular_v13`, counts version 9). Every number here is read from the release record by the generator.

## What changed

- A blank that answers a question the row was never asked is excused, and an excused cell no longer offsets a charged cell in another column.
- In small tables, a rare category is allowed for by sample size before it counts as an error, and a spelling variant counts only when its parent form is much more common [Withheld: the ratio].
- A row copied from another with one column edited is counted as a near duplicate, guarded by a work budget and a test against chance matches.
- Comparison and sign characters survive the normalisation of labels, so values such as <=50K and >50K stay distinct.

## Layer 1, readiness: the proven score

Five factors, multiplied: structure, cell errors, completeness, duplicates, label conflicts. Each appraisal is proved with Groth16 on the circuit `tabular_appraisal_r8` (13 public signals), unchanged since 0.13.1, and the proof is checked by the verifier contract `0x58ce274d3c178837a96198317ee49475e81dc67d` on Avalanche Fuji.

- Rules hash (a public output of every proof): `266687342171418593023287174146476364579357925660167638995875933466456311500`
- Verification key SHA-256: `3430a45238b2c8eb3d2afa4fadfe24cb51c11c9f6c8d378fa4e063b0a8cda06d`
- Corpus proofs on the production circuit: 439 of 439 valid.

## Layer 2, signal: attested

What a model can learn from the table. Fitness version 1, computed inside an attested enclave whose workload identity is `78120249e38357cc97a3202d035a7fd2da3077ffdb264c75545f434e1b47cb48`. Items: label signal and consistency. Bands: label signal strong at 960,000 ppm or more, moderate at 860,000 ppm or more, otherwise weak; consistency shifts at 10,000 ppm or more, steady below, sorted by the label when undefined.

## Evidence and its limits

| Test | 0.13.1 | 0.13.2 |
|---|---|---|
| Stability: samples that keep their full file's score | 203 of 240 | 225 of 240 |
| Attack cases, the 2026-11-09 suite on the same inputs with no declarations | 52 of 59 | 54 of 59 |
| Held-out set 9: good and dirty pairs with the good file higher | 77.5% | 77.6% |
| Corpus: good and dirty pairs with the good file higher | 92.5% | 92.4% |

These tests were seen while the version was developed: they screen it and carry no claim about unseen data.

- Held-out sets 13 and 14 scored 0.13.2 against 0.13.1 and set 15 scored it against 0.13.1, 0.12 and 0.11; none had enough files to decide (heldout13/, heldout14/, heldout15/). On set 15's 19 counted tables, 0.13.2's score followed the errors added with a rank correlation of 0.33 against 0.17 for 0.12 and 0.14 for 0.11.

## Known issues

- [Withheld: one issue in how spelling variants are charged, by which a table can score higher than its errors warrant. It is recorded privately and is a fix target.]
- Two names that differ by one letter but mean different things, such as two currencies, can be charged as spelling variants.
- Ordinal levels written as text in a number column, such as '5more', are counted as blanks.
- A long table whose value column holds a number or a text answer depending on the row's type counts the text answers as invalid cells.
