# 0.14.0: amendment of 2026-12-10

From 2026-12-10, the attested layer of 0.14.0 runs on engine 0.19.1, in an enclave whose workload identity is `615bd930066c403bced2e58bc501531ed1527c715a486920368a46bb2d33d6e4` and whose image digest is `sha256:610349823aa70f77aecd82b63105ed13b8ed39e129fbe28d455b1844c8b1d1bd`. It replaces engine 0.19.0 and `dc137bb8f30a8c6828bd4bc44daf16f430634e59c64a9f8070b61d618b096e41`, the identity named on [the release page](release.md).

**Why.** A dispute reruns the appraisal of a data label on its file and compares the label hash. The rerun did not apply the label column the provider had named, or the provider's choice to name none. So a label made with either choice could not reproduce its hash, and a dispute on it was upheld whatever the file held. 0.19.1 applies the choice the label records.

**Unchanged.** The appraisal rules (0.14.0 and their hash), the circuit, and every score, label, proof and result on the release page. The rules hash is `446853959943096835207128143533848616267187526827839981397548190560462213415`.
