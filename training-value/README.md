# Training value

This folder tests whether the two readings of an Aseryx quality certificate, readiness and the predictive signal, say anything about what a model learns from a training set, and whether choosing training data by them helps. Every file is generated from the record in our working repository, never written by hand.

## Correction

In research-2026-12-v2, the accuracies of the damaged-copy test (`track-l.csv`) did not count a correct answer as right when the table wrote it in quotes. They are corrected here: each set's accuracy is about 0.3 to 1 point higher. The order of the training sets on each model and the rank agreements are unchanged.

## Files

- [results.md](results.md): a summary, then each of the three tests with its setup, results and what it does not show.
- [track-l.csv](track-l.csv): the damaged-copy test: the models trained on clean and damaged copies of the same tables, their accuracy and the two readings of each training set.
- [selection-pools.csv](selection-pools.csv): every pool of training blocks, and how many damaged blocks each way of picking five of ten blocks took.
- [selection-results.csv](selection-results.csv): the differences between the ways of picking, with 95% intervals.
- [medcalc.csv](medcalc.csv): the accuracy of the MedCalc models by training set, training method and seed, and the predictive signal of each label table.
- [prediction/](prediction/): the MedCalc prediction file (SHA-256 `8a5c7a7e87966c46e1831dd6ac8ef5cf7e659d4c620dcaac59e63068b0057f29`) with its DigiCert timestamp request and reply. The file is kept as stamped, so it uses earlier field names: `label_check_pct` is the predictive signal in percent, and `quality_score` is the layer 1 number.
- [tables.csv](tables.csv): each table the tests used, its source set, licence as recorded and a SHA-256 prefix of the source file.

In the CSV files, `Track T tables` marks the selection tests on the public tables of `tables.csv`, and `CleanML tasks` marks those on the public CleanML benchmark.

Three columns have other names than in research-2026-12-v2 and hold the same values: in `track-l.csv`, `mean_readiness_score` is now `mean_readiness` and `mean_label_signal_percent` is now `mean_predictive_signal_percent`; in `selection-pools.csv`, `dirty_blocks_label_signal_pick` is now `dirty_blocks_predictive_signal_pick`. The ways of picking in `selection-results.csv` carry the current names of the two readings.

The CSV files write the names of two models as research-2026-12-v2 did: `Qwen3 1.7B` and `Qwen3.5 9B`.

No table row, MedCalc note, damaged copy or training item is published. MedCalc-Bench Verified is licensed CC BY-SA 4.0. A table with an unknown licence was used for internal testing only. Its name and the figures read from it are published; its data is not.

## Checking the folder

Run `shasum -a 256 -c SHA256SUMS` and, for the OpenTimestamps proof, `ots verify SHA256SUMS.ots` in this folder. A reader needs only these files to recompute every rank agreement in `results.md` from `track-l.csv`, and every pool count from `selection-pools.csv`.

To verify the timestamp of the MedCalc prediction, run this in this folder, with the CA bundle of your system (on macOS, `/etc/ssl/cert.pem`):

```
openssl ts -verify -data prediction/prediction.json -in prediction/prediction.json.tsr -CAfile /etc/ssl/certs/ca-certificates.crt
```
