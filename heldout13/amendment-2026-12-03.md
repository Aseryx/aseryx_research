# Held-out set 13: amendment 1 (2026-12-03)

Austin approved on 2026-12-03 (after acceptance of `HELDOUT13.md`, before any download):

1. **Skip known-dead hosts from set 12:** `catalog.data.gov` and `data.govt.nz` are not queried; each is logged once and the walk continues.
2. **Parallelize the part A catalog walk across sources** (metadata only). Reading order remains `random.Random(13)` after the walk completes.

Marks, claim rules, one-download / one-score / no-tuning are unchanged. The amendment text is also in `HELDOUT13.md`.
