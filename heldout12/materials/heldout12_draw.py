"""Held-out set 12, part A: the seeded draw of 100 good and 100 dirty files from the registered candidate list.

    python3 formula/tabular/harness/heldout12_draw.py --kaggle-token yes|no
        [--candidates benchmarks/heldout/heldout12-candidates.json] [--out benchmarks/heldout/heldout12-draw.json]

No network and no file is read except the candidate list; `--kaggle-token` only says whether the token is in place. Per label, the
candidate ids are sorted (plain string order) and shuffled with random.Random(12). For dirty files, pass 1 walks that order and
takes class E candidates until 25 are taken or the order ends; pass 2 walks the same order over the rest, whatever their class.
Good files have pass 2 only. Each label takes 100 files, and every further candidate that passes the caps is listed in the same
order as a replacement.

At every take: a not-eligible candidate is skipped, a candidate that needs the token is skipped when `--kaggle-token no`, at most
3 files per dataset family (a family's files used in earlier sets, prior_family_count, count as taken) and at most 10 per cap group
(the publisher, or the portal host where the portal is the publisher). Every skip is written with its pass and reason.

The twin originals are an ordered list of 40 database-style good candidates, one per publisher, from the drawn good files in draw
order and then from the replacements: part A's twins use the first 20 whose row count at download is 1,000 to 500,000.
"""
import argparse
import collections
import json
import os
import random

SEED = 12
DRAWN = 100
E_MIN = 25
MAX_FAMILY = 3
MAX_GROUP = 10
TWINS = 40


def reason_to_skip(c, counts, kaggle_token):
    if c['status'] == 'not-eligible':
        return 'not eligible'
    if c.get('needs_token') and not kaggle_token:
        return 'needs the Kaggle token, which is not in place'
    if counts['family'][c['family']] + c.get('prior_family_count', 0) >= MAX_FAMILY:
        return f"family cap ({MAX_FAMILY}): {c['family']}"
    if counts['group'][c['cap_group']] >= MAX_GROUP:
        return f"publisher cap ({MAX_GROUP}): {c['cap_group']}"
    return None


def draw_label(cands, label, kaggle_token):
    pool = sorted((c for c in cands if c['label'] == label), key=lambda c: c['id'])
    by_id = {c['id']: c for c in pool}
    order = [c['id'] for c in pool]
    random.Random(SEED).shuffle(order)
    counts = {'family': collections.Counter(), 'group': collections.Counter()}
    taken, replacements, skips, seen = [], [], [], set()

    def take(c, pass_no, into):
        into.append({'id': c['id'], 'pass': pass_no, 'database_style': c['database_style'], 'family': c['family'],
                     'cap_group': c['cap_group'], 'publisher_key': c['publisher'].strip().lower(),
                     'class': c.get('class'), 'status': c['status']})
        counts['family'][c['family']] += 1
        counts['group'][c['cap_group']] += 1
        seen.add(c['id'])

    def walk(pass_no, only_e, done):
        for i in order:
            if done() or i in seen:
                continue
            c = by_id[i]
            if only_e and c.get('class') != 'E':
                continue
            why = reason_to_skip(c, counts, kaggle_token)
            if why:
                skips.append({'id': i, 'pass': pass_no, 'reason': why})
                continue
            take(c, pass_no, taken if len(taken) < DRAWN else replacements)

    if label == 'dirty':
        walk(1, True, lambda: len(taken) >= DRAWN or sum(1 for d in taken if d['class'] == 'E') >= E_MIN)
    walk(2, False, lambda: False)
    return {'order': order, 'drawn': taken, 'replacements': replacements, 'skips': skips}


def twin_originals(good):
    """Database-style good files, one per publisher, in draw order (the drawn files, then the replacements)."""
    out, publishers = [], set()
    for d in good['drawn'] + good['replacements']:
        if d['database_style'] != 'yes' or d['publisher_key'] in publishers:
            continue
        publishers.add(d['publisher_key'])
        out.append({'id': d['id'], 'publisher': d['publisher_key'], 'drawn': d in good['drawn']})
        if len(out) == TWINS:
            break
    return out


def summary(items):
    return {k: dict(sorted(collections.Counter(x[k] for x in items).items(), key=lambda kv: (-kv[1], str(kv[0]))))
            for k in ('family', 'cap_group', 'database_style', 'class', 'status')}


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    p = argparse.ArgumentParser()
    p.add_argument('--candidates', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout12-candidates.json'))
    p.add_argument('--out', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout12-draw.json'))
    p.add_argument('--kaggle-token', required=True, choices=['yes', 'no'])
    args = p.parse_args()
    token = args.kaggle_token == 'yes'
    cands = json.load(open(args.candidates))
    out = {'seed': SEED, 'kaggle_token_in_place': token, 'drawn_per_label': DRAWN, 'e_minimum_dirty': E_MIN,
           'caps': {'family': MAX_FAMILY, 'cap_group': MAX_GROUP}}
    for label in ('good', 'dirty'):
        r = draw_label(cands, label, token)
        r['counts'] = summary(r['drawn'])
        if label == 'good':
            r['twin_originals'] = twin_originals(r)
        out[label] = r
    with open(args.out, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write('\n')
    for label in ('good', 'dirty'):
        r = out[label]
        extra = f", E {r['counts']['class'].get('E', 0)}" if label == 'dirty' else f", twin originals {len(r['twin_originals'])}"
        print(f"{label}: drawn {len(r['drawn'])}{extra}, replacements {len(r['replacements'])}, skips {len(r['skips'])}")


if __name__ == '__main__':
    main()
