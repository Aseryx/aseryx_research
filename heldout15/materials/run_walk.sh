#!/bin/bash
# Held-out set 15 catalogue walk (HELDOUT15, "Publication before download", step 3): metadata only.
# One process per source in parallel (never more than 6); the queries of a source run in the registered order (walk.QUERIES);
# an agency is read once as its table listing. A failed step is logged with its reason and the walk goes on.
#   bash formula/tabular/corpus/heldout15-tools/run_walk.sh <out dir>
set -u
OUT="$1"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"
: >> "$OUT/walk-log.jsonl"
REPOSITORIES=(dataverse.harvard.edu datadryad.org figshare.com pangaea.de zenodo.org)
AGENCIES=(eurostat ssb.no scb.se statbank.dk)
QUERIES=($(python3 -I -c "import sys; sys.path.insert(0, '$HERE'); import walk; print(*[q.replace(' ', '_') for q in walk.QUERIES])"))

walk_repository() {
  local s="$1" q
  for q in "${QUERIES[@]}"; do
    python3 -I "$HERE/walk.py" "$s" "${q//_/ }" --out "$OUT"
  done
}

walk_agency() {
  python3 -I "$HERE/walk.py" "$1" --listing --out "$OUT"
}

# five repositories at once, then four agencies at once: never more than 6 processes
for s in "${REPOSITORIES[@]}"; do
  walk_repository "$s" &
done
wait
for s in "${AGENCIES[@]}"; do
  walk_agency "$s" &
done
wait
echo "walk finished: $(wc -l < "$OUT/walk-log.jsonl") steps logged in $OUT/walk-log.jsonl"
