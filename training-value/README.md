# Training value

This folder tests whether the two readings of an Aseryx quality certificate, the readiness score and label signal, say anything about what a model learns from a training set, and whether choosing training data by them helps. Every file is generated from the record in our private working repository, never written by hand.

- [results.md](results.md): the findings with their intervals, and what they do not show.
- [track-l.csv](track-l.csv): the models trained on clean and damaged copies of the same tables, their accuracy and the two readings of each training set.
- [selection-pools.csv](selection-pools.csv): every pool of training blocks, and how many damaged blocks each way of picking five of ten blocks took.
- [selection-results.csv](selection-results.csv): the differences between the ways of picking, with 95% intervals.
- [tables.csv](tables.csv): each table the tests used, its source set, licence as recorded and a SHA-256 prefix of the source file.

No table row, damaged copy or training item is published. A table with an unknown licence was used for internal testing only. Its name and the figures read from it are published; its data is not.

To check the folder, run `shasum -a 256 -c SHA256SUMS` and `ots verify SHA256SUMS.ots` in this folder. A reader who has none of our private files can recompute every rank agreement in `results.md` from `track-l.csv`, and every pool count from `selection-pools.csv`.
