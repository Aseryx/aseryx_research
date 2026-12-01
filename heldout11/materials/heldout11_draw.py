"""Held-out set 11, part A: the seeded draw of 60 good and 60 dirty files from the registered candidate list.

    python3 formula/tabular/harness/heldout11_draw.py --kaggle-token yes|no
        [--candidates benchmarks/heldout/heldout11-candidates.json] [--out benchmarks/heldout/heldout11-draw.json]

No network and no file is read except the candidate list; the Kaggle token is never read, `--kaggle-token` only says whether it
is in place. Per label, the candidate ids are sorted (plain string order) and shuffled with random.Random(11), and the walk takes
them in that order until 60 are taken; the 30 replacements continue the same walk under the same caps, counted over the drawn
files and the replacements before them. There is no pass for database-style files and no alternation of dirty classes: the
counts by class and by database style are written with the draw. A candidate that needs the token is skipped when
`--kaggle-token no`.

At every take: a not-eligible candidate is skipped, at most 3 files per dataset family (a family's files used in earlier sets,
prior_family_count, count as taken), at most 10 per cap group (the portal host, or the publisher where the portal is an aggregator),
and for dirty at most 20 per defect type. Every skip is written with its reason.

The twin originals are an ordered list of 40 database-style good candidates, one per publisher, taken from the drawn good files
in draw order and then from the good replacements: the registration uses the first 20 whose row count at download is 1,000 to
500,000.
"""
import argparse
import collections
import json
import os
import random

SEED = 11
DRAWN = 60
REPLACEMENTS = 30
MAX_FAMILY = 3
MAX_GROUP = 10
MAX_DEFECT = 20
TWINS = 40
CLASSES = ('E', 'M', 'S', 'G', 'B')


def reason_to_skip(c, counts, kaggle_token):
    if c['status'] == 'not-eligible':
        return 'not eligible'
    if c.get('needs_token') and not kaggle_token:
        return 'needs the Kaggle token, which is not in place'
    if counts['family'][c['family']] + c.get('prior_family_count', 0) >= MAX_FAMILY:
        return f"family cap ({MAX_FAMILY}): {c['family']}"
    if counts['group'][c['cap_group']] >= MAX_GROUP:
        return f"portal or publisher cap ({MAX_GROUP}): {c['cap_group']}"
    if c['label'] == 'dirty' and counts['defect'][c['defect_type']] >= MAX_DEFECT:
        return f"defect type cap ({MAX_DEFECT}): {c['defect_type']}"
    return None


def draw_label(cands, label, kaggle_token):
    pool = sorted((c for c in cands if c['label'] == label), key=lambda c: c['id'])
    by_id = {c['id']: c for c in pool}
    order = [c['id'] for c in pool]
    random.Random(SEED).shuffle(order)
    counts = {'family': collections.Counter(), 'group': collections.Counter(), 'defect': collections.Counter(),
              'class': collections.Counter()}
    taken, replacements, skips = [], [], []
    seen = set()
    skipped = {}

    def take(c, into):
        into.append({'id': c['id'], 'database_style': c['database_style'], 'family': c['family'],
                     'cap_group': c['cap_group'], 'publisher_key': c['publisher'].strip().lower(),
                     'defect_type': c.get('defect_type'), 'class': c.get('class'), 'status': c['status']})
        counts['family'][c['family']] += 1
        counts['group'][c['cap_group']] += 1
        if label == 'dirty':
            counts['defect'][c['defect_type']] += 1
            counts['class'][c['class']] += 1
        seen.add(c['id'])

    def next_candidate():
        """The first remaining candidate in order that passes the caps."""
        for i in order:
            if i in seen:
                continue
            c = by_id[i]
            why = reason_to_skip(c, counts, kaggle_token)
            if why:
                skipped[i] = why
                continue
            return c
        return None

    while len(taken) + len(replacements) < DRAWN + REPLACEMENTS:
        c = next_candidate()
        if c is None:
            break
        take(c, taken if len(taken) < DRAWN else replacements)
    for i, why in sorted(skipped.items(), key=lambda kv: order.index(kv[0])):
        if i not in seen:
            skips.append({'id': i, 'reason': why})
    logged = {x['id'] for x in skips}
    for i in order:
        if by_id[i]['status'] == 'not-eligible' and i not in logged and i not in seen:
            skips.append({'id': i, 'reason': 'not eligible'})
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
            for k in ('family', 'cap_group', 'database_style', 'defect_type', 'class', 'status')}


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    p = argparse.ArgumentParser()
    p.add_argument('--candidates', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout11-candidates.json'))
    p.add_argument('--out', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout11-draw.json'))
    p.add_argument('--kaggle-token', required=True, choices=['yes', 'no'])
    args = p.parse_args()
    token = args.kaggle_token == 'yes'
    cands = json.load(open(args.candidates))
    out = {'seed': SEED, 'kaggle_token_in_place': token, 'drawn_per_label': DRAWN,
           'replacements_per_label': REPLACEMENTS,
           'caps': {'family': MAX_FAMILY, 'cap_group': MAX_GROUP, 'defect_type_dirty': MAX_DEFECT}}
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
        if label == 'good':
            print(f"twin originals: {len(r['twin_originals'])}")
        print(f"{label}: drawn {len(r['drawn'])} (database-style yes {r['counts']['database_style'].get('yes', 0)}), "
              f"replacements {len(r['replacements'])}, skips {len(r['skips'])}")


if __name__ == '__main__':
    main()
