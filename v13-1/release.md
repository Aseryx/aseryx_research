# Version 0.13.1 of the quality score

Released on 2026-12-02. Rules version v13.1 (model `tabular_v13`, counts version 8). Every number here is read from the release record by the generator.

## What changed

A column that is key-shaped stays a key when it loses distinct values only through rows copied from other rows, as long as those copies are at most half of its rows. Rows copied from other rows under a new identifier are then charged as duplicates.

## Layer 1, the proven score

Five factors, multiplied: structure, cell errors, completeness, duplicates, label conflicts. Each appraisal is proved with Groth16 on the circuit `tabular_appraisal_r8` (13 public signals) and the proof is checked by the verifier contract `0x58ce274d3c178837a96198317ee49475e81dc67d` on Avalanche Fuji.

- Rules hash (a public output of every proof): `218231639412847661876614281758523172106974078710239381054687846062168016081`
- Verification key SHA-256: `3430a45238b2c8eb3d2afa4fadfe24cb51c11c9f6c8d378fa4e063b0a8cda06d`
- Corpus proofs on the production circuit: 439 of 439 valid.

## Layer 2, attested fitness

Fitness version 1, computed inside an attested enclave whose workload identity is `b3362bc51061e96c33b63f532f2dd43d45ce80051dc7e67146a46165e3faa150`. Items: label signal and consistency. Bands: label signal strong at 960,000 ppm or more, moderate at 860,000 ppm or more, otherwise weak; consistency shifts at 10,000 ppm or more, steady below, sorted by the label when undefined.

## Evidence and its limits

- **Development data only.** On the 920 development file scores, 0.13.1 scores every file as 0.13 does. On the nested chain yardstick (registrations R-2026-12-01-14 and R-2026-12-02-1), the share of chains whose score never rises by more than one point as damage grows is 92.2% for 0.13.1, against 91.1% for 0.13 and 94.0% for 0.12.
- Stop condition 1 (T1n at least v12.0's) was missed and waived by Austin on 2026-12-02; the release is a partial fix of the consistency defect.
- Held-out set 11 scored 0.13 (rules v13.0), not 0.13.1; its files were deleted after scoring as registered. 0.13.1 has not been scored on a held-out set; set 12 is its test.
