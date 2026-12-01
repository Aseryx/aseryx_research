"""Held-out set 11, part B: the seeded draw of 40 tables for layer 2 from the registered candidate list.

    python3 formula/tabular/harness/heldout11_tables_draw.py [--candidates benchmarks/heldout/heldout11-tables-candidates.json]
        [--out benchmarks/heldout/heldout11-tables-draw.json]

No network and no file is read except the candidate list. The candidate ids are sorted (plain string order) and shuffled with
random.Random(11). Pass 1 walks that order and takes time-ordered candidates (kind 3, `time_ordered` true) until 15 are taken;
pass 2 walks the same order over the candidates not yet taken, whatever their kind, until 40 are taken; the 20 replacements continue
the pass 2 walk under the same caps. At every take: a not-eligible candidate is skipped, one table per dataset family (the family
of a used earlier-set file counts as taken through `prior_family_count`), and at most 8 per original publisher (`publisher_key`) and at most 8 per suite (`suite_key`, the OpenML study; absent outside a suite).
Every skip is written with its pass and reason. Counts by kind, source and time order are written with the draw.
"""
import argparse
import collections
import json
import os
import random

SEED = 11
DRAWN = 40
TIME_MIN = 15
REPLACEMENTS = 20
MAX_PUBLISHER = 8


def reason_to_skip(c, counts):
    if c['status'] == 'not-eligible':
        return 'not eligible'
    if counts['family'][c['family']] + c.get('prior_family_count', 0) >= 1:
        return f"family already taken: {c['family']}"
    if counts['publisher'][c['publisher_key']] >= MAX_PUBLISHER:
        return f"publisher cap ({MAX_PUBLISHER}): {c['publisher_key']}"
    if c.get('suite_key') and counts['suite'][c['suite_key']] >= MAX_PUBLISHER:
        return f"suite cap ({MAX_PUBLISHER}): {c['suite_key']}"
    return None


def draw(cands):
    pool = sorted(cands, key=lambda c: c['id'])
    by_id = {c['id']: c for c in pool}
    order = [c['id'] for c in pool]
    random.Random(SEED).shuffle(order)
    counts = {'family': collections.Counter(), 'publisher': collections.Counter(), 'suite': collections.Counter()}
    taken, replacements, skips, seen = [], [], [], set()

    def take(c, pass_no, into):
        into.append({'id': c['id'], 'pass': pass_no, 'kind': c['kind'], 'family': c['family'], 'publisher_key': c['publisher_key'],
                     'time_ordered': c['time_ordered'], 'source': c['source']})
        counts['family'][c['family']] += 1
        counts['publisher'][c['publisher_key']] += 1
        if c.get('suite_key'):
            counts['suite'][c['suite_key']] += 1
        seen.add(c['id'])

    def walk(pass_no, want, limit, into_for):
        for i in order:
            if limit() or i in seen:
                continue
            c = by_id[i]
            if want and not c['time_ordered']:
                continue
            why = reason_to_skip(c, counts)
            if why:
                skips.append({'id': i, 'pass': pass_no, 'reason': why})
                continue
            take(c, pass_no, into_for())

    walk(1, True, lambda: sum(1 for d in taken if d['time_ordered']) >= TIME_MIN or len(taken) >= DRAWN, lambda: taken)
    walk(2, False, lambda: len(taken) + len(replacements) >= DRAWN + REPLACEMENTS, lambda: taken if len(taken) < DRAWN else replacements)
    return {'order': order, 'drawn': taken, 'replacements': replacements, 'skips': skips}


def summary(items):
    out = {k: dict(sorted(collections.Counter(x[k] for x in items).items(), key=lambda kv: (-kv[1], str(kv[0]))))
           for k in ('kind', 'source', 'publisher_key', 'time_ordered')}
    return out


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    p = argparse.ArgumentParser()
    p.add_argument('--candidates', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout11-tables-candidates.json'))
    p.add_argument('--out', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout11-tables-draw.json'))
    args = p.parse_args()
    r = draw(json.load(open(args.candidates)))
    r['counts'] = summary(r['drawn'])
    out = {'seed': SEED, 'drawn': DRAWN, 'time_ordered_minimum': TIME_MIN, 'replacements': REPLACEMENTS,
           'caps': {'family': 1, 'publisher_or_suite': MAX_PUBLISHER}, **r}
    with open(args.out, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write('\n')
    print(f"drawn {len(r['drawn'])} (time-ordered {sum(1 for d in r['drawn'] if d['time_ordered'])}), replacements {len(r['replacements'])}, skips {len(r['skips'])}")


if __name__ == '__main__':
    main()
