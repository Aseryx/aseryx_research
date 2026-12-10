# Version 0.14.0 of the quality score

Released on 2026-12-10, the version live in the product. Rules version 0.14.0 (model `tabular_0.14`, counts version 11, label version 8). Every number here is read from the release record by the generator.

## What changed

- A copy of a row is found by the values of its cells, read the same whatever their format, so a format edit to one of two exact copies no longer hides the copy.
- A grouped integer of four to six digits, such as 3,750, is read as a number where the rest of its column settles the style.
- The labels factor charges conflicting labels along a curve [Withheld: the curve], so a small share of real conflicts no longer costs a good file a large part of its score.
- The rule on a column of listed values uses [Withheld: the parameter]: one real table that scored 0 now scores 87.
- You can name the label column, or decline to name one. Every appraisal records which of the two, or the detected column, it used.
- Layer 2 draws its sample from distinct rows, so a repeated row is counted once.
- Layer 2 no longer reports consistency. It reports a separation flag when a single column separates the label almost perfectly, which is how a copy of the label shows up.

## Layer 1, readiness: the proven score

Five factors, multiplied: structure, cell errors, completeness, duplicates, label conflicts. Each appraisal is proved with Groth16 on the circuit `tabular_appraisal_r9` (13 public signals), and the proof is checked by the verifier contract `0xb91d4989ce540909e5ce0a63e296519d79d459e7` on Avalanche Fuji.

- Rules hash (a public output of every proof): `446853959943096835207128143533848616267187526827839981397548190560462213415`
- Verification key SHA-256: `30a97ba87d26015723bb9a717e69db45f6dbae9af4393135a3fb24c104da3898`
- Corpus proofs on the production circuit: 439 of 439 valid.

## Layer 2, signal: attested

What a model can learn from the table. Fitness version 2, computed inside an attested enclave whose workload identity is `dc137bb8f30a8c6828bd4bc44daf16f430634e59c64a9f8070b61d618b096e41`. Items: label signal and separation flag. Bands: label signal strong at 960,000 ppm or more, moderate at 860,000 ppm or more, otherwise weak; the separation flag is true when one column alone separates the label beyond [Withheld: the bound].

## Evidence and its limits

| Test | 0.13.2 | 0.14.0 |
|---|---|---|
| Stability: samples that keep their full file's score | 225 of 240 | 225 of 240 |
| Attack cases, the property cases of the suite | 59 of 70 | 70 of 70 |
| Held-out set 9: good and dirty pairs with the good file higher | 77.6% | 77.6% |
| Corpus: good and dirty pairs with the good file higher | 92.4% | 92.3% |
| Corpus: dirty files scoring below 70 | 19 of 65 | 18 of 65 |

These tests were seen while the version was developed: they screen it and carry no claim about unseen data.

- No held-out set has scored 0.14.0 yet.

### Damaged copies of real tables

1800 damaged copies of real tables (five kinds of damage at 5, 15 and 30 percent, three seeds each) were scored by 0.13.2 and by 0.14.0, and models were trained on each copy. [damage-agreement.csv](damage-agreement.csv) lists, for every kind of damage, training arm, model and reading, the share of pairs of copies of one table that the reading orders as the model's accuracy does (ties are left out; the risk arm trains on the damaged rows as they are, the value arm after a fixed preparation step), with the difference between the versions and its 95% interval (2000 resamples over tables). 106 readings have pairs to compare. One reading falls with an interval that excludes zero: label signal against the tree model on invalid cells (risk arm), -1.3 points [-2.6, -0.3]. No score reading falls.

- On invalid cells, label signal's agreement with the tree model is 1.3 points lower than 0.13.2's, with an interval from 2.6 to 0.3 points lower. Every moved copy traces to two changes: repeated rows counted once in layer 2's sample, and padded numbers read as numbers.

### Pairs of a table and its repaired copy

[cleanml-pairs.csv](cleanml-pairs.csv) lists the 15 pairs of a public table and its dirty copy, with the score and label signal of each side under both versions. Over the 10 pairs whose damage is large enough to count, the rank correlation between the fall in score and the share of cells changed is 0.831 under 0.14.0 and 0.806 under 0.13.2.

These readings come from the build that became 0.14.0. At release the shipped build was compared with it: The shipped build equals the confirmed build on every output of all 439 corpus files, all 1,800 damaged copies, the 16 golden files and the 36 malformed files.

### Cost

Every step of the appraisal and its peak memory are within 5% of 0.13.2's engine, run natively and in WebAssembly on three tables of different shapes. The third timing window was a screening reading under its registered rule, and the cost bar rests on it.

## Known issues

- [Withheld: one issue in how grouped numbers are read, by which a table can score above its own clean copy. It is recorded privately and is not fixed in this version.]
- [Withheld: one issue in how spelling variants are charged, by which a table can score higher than its errors warrant. It is recorded privately and is a fix target.]
- Two names that differ by one letter but mean different things, such as two currencies, can be charged as spelling variants.
- Ordinal levels written as text in a number column, such as '5more', are counted as blanks.
- A long table whose value column holds a number or a text answer depending on the row's type counts the text answers as invalid cells.
