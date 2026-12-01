# Held-out set 11: what the downloads start on (clarification of 2026-12-01, second)

Written on 2026-12-01 at about 19:55 UTC, after the registration, the first clarification and the source lists were published and before any file of set 11 was downloaded. It changes no rule, mark, count, criterion, pass mark or file.

**What it says.** The registration's publication order has the registration published and stamped with OpenTimestamps before any download. The OpenTimestamps proofs of the registration, the first clarification and the source lists were submitted to four calendar servers between 18:17 and 18:41 UTC and were still pending confirmation in a Bitcoin block at 19:50 UTC. Austin decided at 19:50 UTC not to wait for the Bitcoin block and to start the downloads on these records instead:

1. **GitHub's record of the publication.** The registration and the first clarification were merged into the public repository `aseryx_research` at 18:23:04 UTC (pull request 15, merge commit `c179ed6477fdca2926c8b23416da1f8daeda12ed`), the part A sources at 18:28:10 UTC (pull request 16) and the part B sources at 18:40:25 UTC (pull request 17).
2. **RFC 3161 timestamps** from FreeTSA (https://freetsa.org/tsr), requested at 19:51 to 19:53 UTC for the files below. Only the SHA-256 of each file was sent. Each reply is in `rfc3161/<file>.tsr` and was checked with `openssl ts -verify` against FreeTSA's published CA certificate (`cacert.pem`, SHA-256 `2151b61137ffa86bf664691ba67e7da0b19f98c758e3d228d5d8ebf27e044438`, certificate fingerprint `A6:37:9E:7C:EC:C0:5F:AA:3C:BF:07:60:13:D7:45:E3:27:BB:BA:A3:8C:0B:9A:F2:24:69:D4:70:1D:18:AA:BC`) and TSA certificate (`tsa.crt`, SHA-256 `8bfb0305bb64e2571ca507552ef3245cb1c2fee8728e0ff8689225081ea13467`, certificate fingerprint `32:E8:41:A9:5C:C1:16:41:01:FF:DE:41:29:8E:F2:FC:75:C1:C4:37:2E:F0:95:E8:8A:6B:BD:47:DF:B1:91:FC`), which are the files FreeTSA publishes at https://freetsa.org/files/.

| File | SHA-256 | Time stamped (UTC) | SHA-256 of the reply |
|---|---|---|---|
| registration.md | c8c3ea8f53ad4a1336bc817481386dc4ac6bf860bcc3329744f8fb7de4cf1b3a | 2026-12-01 19:51:37 | a413d917c02c0cf161233313aae71098821bfa35599461ebc499fdb3fde71677 |
| clarification-2026-12-01.md | 4e8f1c6ffec665b3b9b799582a9557ec557a9f4f8e2fcd43d659519a9e171dfa | 2026-12-01 19:51:54 | 1da5e463a5a174cc23db1e0927d0b42f69ec7908afbcb1c54f6be8febbf9722b |
| sources-2026-12-01.md | b33f1f15c3ead2cd96e4f218a9dca54624aac10bbde04a08bbda56d9e5211d64 | 2026-12-01 19:52:12 | dfb1872f1304d4d2d282e02957f3dbc389a3f65a3571693ef381eff6bb13570d |
| sources-tables-2026-12-01.md | 95001e804304c29881eb1fcbf5f4be9be1475229928cfaeba77583165bd9462b | 2026-12-01 19:52:29 | 1fbfc05f1649c0f2ea871a64bbf95823b22532ece057b9e501dd78b1b25319e9 |
| SHA256SUMS | c95892a7b75ada208238bcd7c9701fe4d669454f2fcdff258436e7c4a6fb5de4 | 2026-12-01 19:52:46 | a0a26ac188f55d2fc075ec96633ce5b2327fb04de61a6ba9b58fe6bd82724658 |
| SHA256SUMS-sources-2026-12-01 | 6047c368b3fcf1b4f8059f365302d92d7d6e5e1680ae03c11a6f94d88c26b11d | 2026-12-01 19:53:04 | 0bfe8a737c5ccb7a3057129409dcb985d55f4a8726a3db022b11e85c6499d16d |
| SHA256SUMS-sources-tables-2026-12-01 | 7d7a3311da6201300d293c1ffae47bb82e20476fd263291cce2cd206b92028a3 | 2026-12-01 19:53:21 | 40d966198c788b62c23fc83a371bdde06471f8d648f6d8926930b82f5cef9db3 |

The OpenTimestamps proofs stay in the repository. They are upgraded and added when the Bitcoin block confirms, and the block heights are published then. The download times of every file are recorded with the results; the first is later than every time in the table.
