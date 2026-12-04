#!/bin/bash
# Stamp the published heldout15 folder: SHA256SUMS, FreeTSA RFC 3161, OpenTimestamps.
# Run in aseryx_research/heldout15 after the registration and the materials are written and before any catalogue read or download:
#   bash ../../aseryx_benchmarks/formula/tabular/corpus/heldout15-tools/stamp.sh [dir]
set -euo pipefail
DIR="${1:-.}"
DIR="$(cd "$DIR" && pwd)"
cd "$DIR"
test -f registration.md
mkdir -p rfc3161
if [ -f ../heldout14/rfc3161/cacert.pem ]; then
  cp ../heldout14/rfc3161/cacert.pem ../heldout14/rfc3161/tsa.crt rfc3161/
fi
find . -type f ! -path './rfc3161/*' ! -name 'SHA256SUMS' ! -name '*.ots' ! -name '*.tsq' ! -name '*.tsr' \
  | sed 's|^\./||' | sort | while read -r f; do
  shasum -a 256 "$f"
done > SHA256SUMS
openssl ts -query -data SHA256SUMS -sha256 -cert -out rfc3161/SHA256SUMS.tsq
curl -sS -H 'Content-Type: application/timestamp-query' --data-binary @rfc3161/SHA256SUMS.tsq \
  https://freetsa.org/tsr > rfc3161/SHA256SUMS.tsr
openssl ts -verify -in rfc3161/SHA256SUMS.tsr -queryfile rfc3161/SHA256SUMS.tsq \
  -CAfile rfc3161/cacert.pem -untrusted rfc3161/tsa.crt
ots stamp SHA256SUMS || true
ots stamp registration.md || true
echo "stamped $DIR"
