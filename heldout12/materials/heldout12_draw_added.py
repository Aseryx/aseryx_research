"""Held-out set 12, part A, amendments 4 and 5: the added pool's good files taken after the 48 that stand (the pool whose reading order is
`--order`: the fourth pool of amendment 5, as amendment 4's third pool is not read).

    python3 formula/tabular/harness/heldout12_draw3.py --kaggle-token yes|no
        [--candidates benchmarks/heldout/heldout12-candidates.json] [--draw benchmarks/heldout/heldout12-draw.json]
        [--order benchmarks/heldout/heldout12-reading-order-4.json] [--out benchmarks/heldout/heldout12-draw-4.json]

No network and no file is read except the candidate list, the draw and the added pool's reading order. The 48 good files that stand
after the check (the drawn good files of `--draw` whose status is `checked`) are kept as drawn. The added pool's good candidates are then
taken in their reading order, under the same caps as `heldout12_draw.py` (at most 3 files per dataset family, at most 10 per cap
group), counted together with the files that stand, until TARGET (65) good files stand. A taken file is listed with the order of its
take; a candidate that does not keep a cap is listed with its reason. A file that fails the check becomes not-eligible in the
candidate list and the script is run again: it is skipped at its place, so the caps it held are free and the next candidate in order is
taken. A file that is taken but not yet checked (status `eligible`) counts as standing until its check.
"""
import argparse
import collections
import json
import os

TARGET = 65
MAX_FAMILY = 3
MAX_GROUP = 10
TWINS = 40


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    h = os.path.join(root, 'benchmarks', 'heldout')
    p = argparse.ArgumentParser()
    p.add_argument('--candidates', default=os.path.join(h, 'heldout12-candidates.json'))
    p.add_argument('--draw', default=os.path.join(h, 'heldout12-draw.json'))
    p.add_argument('--order', default=os.path.join(h, 'heldout12-reading-order-4.json'))
    p.add_argument('--out', default=os.path.join(h, 'heldout12-draw-4.json'))
    p.add_argument('--kaggle-token', required=True, choices=['yes', 'no'])
    a = p.parse_args()
    token = a.kaggle_token == 'yes'
    cands = json.load(open(a.candidates))
    by_id = {c['id']: c for c in cands}
    draw = json.load(open(a.draw))
    standing = [d for d in draw['good']['drawn'] if by_id[d['id']]['status'] != 'not-eligible']
    counts = {'family': collections.Counter(), 'group': collections.Counter()}
    for d in standing:
        c = by_id[d['id']]
        counts['family'][c['family']] += 1
        counts['group'][c['cap_group']] += 1
    position = {k: i for i, k in enumerate(json.load(open(a.order))['order'])}
    third = sorted((c for c in cands if c['label'] == 'good' and c.get('read_key') in position), key=lambda c: position[c['read_key']])
    taken, skips = [], []
    for c in third:
        if len(standing) + len(taken) >= TARGET:
            break
        if c['status'] == 'not-eligible':
            skips.append({'id': c['id'], 'reason': 'not eligible: ' + c.get('status_reason', '')[:120]})
        elif c.get('needs_token') and not token:
            skips.append({'id': c['id'], 'reason': 'needs the Kaggle token, which is not in place'})
        elif counts['family'][c['family']] + c.get('prior_family_count', 0) >= MAX_FAMILY:
            skips.append({'id': c['id'], 'reason': f"family cap ({MAX_FAMILY}): {c['family']}"})
        elif counts['group'][c['cap_group']] >= MAX_GROUP:
            skips.append({'id': c['id'], 'reason': f"publisher cap ({MAX_GROUP}): {c['cap_group']}"})
        else:
            counts['family'][c['family']] += 1
            counts['group'][c['cap_group']] += 1
            taken.append({'id': c['id'], 'take': len(taken) + 1, 'database_style': c['database_style'], 'family': c['family'],
                          'cap_group': c['cap_group'], 'publisher_key': c['publisher'].strip().lower(), 'status': c['status']})
    publishers = set()
    twins = []
    for d in standing + taken:
        if d['database_style'] != 'yes' or d['publisher_key'] in publishers:
            continue
        publishers.add(d['publisher_key'])
        twins.append({'id': d['id'], 'publisher': d['publisher_key'], 'added_pool': d in taken})
        if len(twins) == TWINS:
            break
    out = {'target': TARGET, 'kaggle_token_in_place': token, 'standing_from_the_draw': [d['id'] for d in standing],
           'added_pool_candidates': len(third), 'taken': taken, 'skips': skips, 'twin_originals': twins,
           'caps': {'family': MAX_FAMILY, 'cap_group': MAX_GROUP}}
    with open(a.out, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write('\n')
    print(f'standing {len(standing)}, added-pool candidates {len(third)}, taken {len(taken)}, skips {len(skips)}, '
          f'good standing after the take {len(standing) + len(taken)} (target {TARGET}), twin originals {len(twins)}')


if __name__ == '__main__':
    main()
