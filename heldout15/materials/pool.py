"""Held-out set 15: the reading pool and the seeded reading order (HELDOUT15, "Sources and reading").

    python3 -I formula/tabular/corpus/heldout15-tools/pool.py --walk DIR [--out-dir benchmarks/heldout]
    python3 -I formula/tabular/corpus/heldout15-tools/pool.py --walk DIR [--out-dir benchmarks/heldout] --check

DIR holds the walk's saved results (`<source>/<query>.json` and `<source>/listing.json`, written by walk.py). The pool is every record of
the walk that has

  - a licence in the bar (CC0, CC BY of any version, ODC-BY, PDDL, OGL or a national open licence naming reuse with attribution; a licence
    that adds a non-commercial, no-derivatives or share-alike condition is outside the bar),
  - a file in a tabular format (CSV, TSV, JSON, JSONL or ARFF), and
  - for a repository, a description sentence with validation wording (validated, verified, audited, quality assured or controlled, curated);
    for an agency, nothing more: its tables are read against the agency's own published quality statement (rule 2).

A record is in the pool once, whatever the number of queries that found it. The reading order is the pool's keys (`source:id`) sorted,
then shuffled with random.Random(15), and written to `heldout15-reading-order.json` before any record is read. The order file is written
once: a second run that would write a different order stops and writes nothing; `--check` recomputes the pool and the order from DIR and
says whether the files on disk equal them. No network and no file is read except DIR.
"""
import argparse
import glob
import json
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SEED = 15
TABULAR = {'CSV', 'TSV', 'JSON', 'JSONL', 'NDJSON', 'ARFF'}
GOOD = re.compile(r'validated|verified|audited|quality[- ](assur|control)|curated|quality[- ]checked', re.I)
STAT = re.compile(r'standard error|margin of error|sampling error|error correction', re.I)
BAR = re.compile(r'\bogl\b|open government licen|nlod|norwegian licen[cs]e for open government|cc0|cc[- ]by|creative commons attribution|'
                 r'creativecommons\.org/licenses/by/|creativecommons\.org/publicdomain|public domain|\bpddl\b|odc[- ]by|open data commons (attribution|public)', re.I)
OUTSIDE = re.compile(r'non[- ]?commercial|\bnc\b|-nc|no[- ]?deriv|\bnd\b|-nd|share[- ]?alike|-sa\b|\bsa\b', re.I)


def in_bar(licence):
    text = str(licence or '')
    return bool(BAR.search(text) and not OUTSIDE.search(text))


def sentences(text):
    text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', text or ''))
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+', text) if x.strip() and not STAT.search(x)]


def tabular(r):
    return bool({x.upper() for x in (r.get('formats') or [])} & TABULAR)


def build(walk_dir):
    pool = {}
    for f in sorted(glob.glob(os.path.join(walk_dir, '*', '*.json'))):
        for r in json.load(open(f)):
            if not (in_bar(r.get('licence')) and tabular(r)) or r.get('id') in (None, ''):
                continue
            key = f"{r['source']}:{r['id']}"
            if key in pool:
                continue
            if r.get('role') == 'agency':
                tags, hits = ['rule2'], []
            else:
                hits = [s for s in sentences(r.get('description')) if GOOD.search(s)]
                if not hits:
                    continue
                tags = ['rule1']
            pool[key] = {'key': key, 'source': r['source'], 'role': r.get('role'), 'id': r['id'], 'title': r.get('title'), 'url': r.get('url'),
                         'publisher': r.get('publisher'), 'licence': r.get('licence'), 'formats': r.get('formats'), 'columns': r.get('columns'),
                         'resources': r.get('resources') or [], 'tags': tags, 'sentences': [h[:600] for h in hits[:4]],
                         'licence_url': (r.get('extra') or {}).get('licence_url')}
    keys = sorted(pool)
    order = list(keys)
    random.Random(SEED).shuffle(order)
    return [pool[k] for k in keys], {'seed': SEED, 'pool': len(keys), 'order': order}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--walk', required=True)
    ap.add_argument('--out-dir', default=os.path.join(REPO, 'benchmarks', 'heldout'))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    pool, order = build(a.walk)
    pool_path = os.path.join(a.out_dir, 'heldout15-reading-pool.json')
    order_path = os.path.join(a.out_dir, 'heldout15-reading-order.json')
    if a.check:
        same = (os.path.exists(pool_path) and json.load(open(pool_path)) == pool and os.path.exists(order_path) and json.load(open(order_path)) == order)
        print('the pool and the order on disk equal the walk\'s' if same else 'the pool or the order on disk differs from the walk\'s')
        return 0 if same else 1
    if os.path.exists(order_path) and json.load(open(order_path)) != order:
        print(f'{order_path} exists and differs from this walk\'s order; nothing written', file=sys.stderr)
        return 2
    json.dump(pool, open(pool_path, 'w'), indent=1, ensure_ascii=False)
    json.dump(order, open(order_path, 'w'), indent=1)
    print(f"pool {order['pool']}, to read {len(order['order'])}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
