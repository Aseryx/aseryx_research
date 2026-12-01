# Held-out set 11: how layer 2 is read (clarification of 2026-12-01)

Written on 2026-12-01, after the registration was accepted and before it was published and before any file of set 11 was downloaded. It corrects one statement of the registration and changes no rule, mark, count, criterion or pass mark.

**What it corrects.** The engines passage of the registration (withheld in the public copy) says the command-line tool of the `tabular_v13` release runs layer 2 for part B. That tool reads files and scores layer 1 only; it has no layer 2.

**How each part is read.**

- **Part A, part T and every layer 1 mark of part B:** the command-line tool of each version, as the registration says, one pass per version.
- **Layer 2 of part B (label signal and consistency):** the WebAssembly package of the same engine release as the `tabular_v13` command-line tool, run in Node. Each table's train file R is read once by an appraisal with the label column named and layer 2 enabled under **sample key 11**, the same key for every table (the key only matters for a table of more than 20,000 labelled rows, where it decides which of them the 20,000-row sample holds). The label column of each table is the one its publisher's record names as the target, written into the table record before the run.
- **The artifacts.** SHA-256 of the package file as released: `ce3075080527413d7c96c168734e0508b33521426ea75e8973c842dd4bac4910`; it equals the digest the release publishes for that file. The two command-line binaries: rules v12.0 `0d173bd59818d78ab24f5866a12d538b5af92897681c14236cd011443a446795` (from its release archive `973b09f1d4f862790df342b350da9413d3403da49e574d53470e8f89afe81ffe`); rules `tabular_v13` `ddabb3b1dee4e6631519ee28d4e1134943b605888e4415181d638b7388a10eef` (from its release archive `d099138f53c59a40acfeed6ff3d7133a6b474660333ff9317caa26bdce6e71f9`). Each archive equals the digest its release publishes. A three-row file run through each binary reports model `tabular_v12`, rules `v12.0` and model `tabular_v13`, rules `v13.0`.
