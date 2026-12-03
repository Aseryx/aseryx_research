"""Held-out set 13, part A: the seeded draw after the reading stop (HELDOUT13, "Draw sizes").

    python3 formula/tabular/harness/heldout13_draw.py --kaggle-token yes|no
        [--candidates benchmarks/heldout/heldout13-candidates.json] [--out benchmarks/heldout/heldout13-draw.json]

No network and no file is read except the candidate list; `--kaggle-token` only says whether the token is in place.

Equal draw targets: n = min(floor(G_pool/1.2), floor(D_pool/1.2), 100), floored at 50 when both pools reach 60,
else the claim is not decided on counts (marks still reported). G_pool and D_pool are eligible candidates
(status not not-eligible; token-gated Kaggle skipped when the token is absent count out of the pool used for n).

Per label, eligible ids are sorted and shuffled with random.Random(13). Dirty: as even a split as the pool
allows across E, M, S, G, B (at most ceil(n/5) per class until that class is empty, then fill from the
remainder in class order E, M, S, G, B). Caps: at most 3 files per family and 10 per publisher (cap_group).
Every further eligible candidate that passes the caps is listed as a replacement in the same order.
"""
import argparse
import collections
import json
import math
import os
import random

SEED = 13
MAX_N = 100
MAX_FAMILY = 3
MAX_GROUP = 10
TWINS = 40
DIRTY_CLASSES = ('E', 'M', 'S', 'G', 'B')


def eligible(cands, kaggle_token):
    out = []
    for c in cands:
        if c.get('status') == 'not-eligible':
            continue
        if c.get('needs_token') and not kaggle_token:
            continue
        out.append(c)
    return out


def draw_n(g_pool, d_pool):
    n = min(math.floor(g_pool / 1.2), math.floor(d_pool / 1.2), MAX_N)
    if g_pool >= 60 and d_pool >= 60:
        n = max(n, 50)
    return n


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


def take_record(c, pass_no, counts, seen, into):
    into.append({'id': c['id'], 'pass': pass_no, 'database_style': c['database_style'], 'family': c['family'],
                 'cap_group': c['cap_group'], 'publisher_key': c['publisher'].strip().lower(),
                 'class': c.get('class'), 'status': c['status']})
    counts['family'][c['family']] += 1
    counts['group'][c['cap_group']] += 1
    seen.add(c['id'])


def draw_good(cands, n, kaggle_token):
    pool = sorted((c for c in cands if c['label'] == 'good'), key=lambda c: c['id'])
    by_id = {c['id']: c for c in pool}
    order = [c['id'] for c in pool]
    random.Random(SEED).shuffle(order)
    counts = {'family': collections.Counter(), 'group': collections.Counter()}
    taken, replacements, skips, seen = [], [], [], set()
    for i in order:
        c = by_id[i]
        why = reason_to_skip(c, counts, kaggle_token)
        if why:
            skips.append({'id': i, 'pass': 1, 'reason': why})
            continue
        take_record(c, 1, counts, seen, taken if len(taken) < n else replacements)
    return {'order': order, 'drawn': taken, 'replacements': replacements, 'skips': skips}


def draw_dirty(cands, n, kaggle_token):
    pool = sorted((c for c in cands if c['label'] == 'dirty'), key=lambda c: c['id'])
    by_id = {c['id']: c for c in pool}
    order = [c['id'] for c in pool]
    random.Random(SEED).shuffle(order)
    counts = {'family': collections.Counter(), 'group': collections.Counter()}
    taken, replacements, skips, seen = [], [], [], set()
    per_class_cap = math.ceil(n / 5) if n else 0
    class_taken = collections.Counter()

    def try_take(c, pass_no, class_limit):
        why = reason_to_skip(c, counts, kaggle_token)
        if why:
            skips.append({'id': c['id'], 'pass': pass_no, 'reason': why})
            return False
        cls = c.get('class')
        if class_limit is not None and cls in DIRTY_CLASSES and class_taken[cls] >= class_limit:
            return False
        into = taken if len(taken) < n else replacements
        take_record(c, pass_no, counts, seen, into)
        if cls in DIRTY_CLASSES and into is taken:
            class_taken[cls] += 1
        return True

    # Pass 1: even split across classes
    for cls in DIRTY_CLASSES:
        for i in order:
            if len(taken) >= n:
                break
            if i in seen:
                continue
            c = by_id[i]
            if c.get('class') != cls:
                continue
            try_take(c, 1, per_class_cap)
    # Pass 2: fill remainder in class order E,M,S,G,B then any
    for cls in DIRTY_CLASSES + (None,):
        for i in order:
            if len(taken) >= n:
                break
            if i in seen:
                continue
            c = by_id[i]
            if cls is not None and c.get('class') != cls:
                continue
            try_take(c, 2, None)
    # Replacements: continue the order under caps
    for i in order:
        if i in seen:
            continue
        c = by_id[i]
        why = reason_to_skip(c, counts, kaggle_token)
        if why:
            skips.append({'id': i, 'pass': 3, 'reason': why})
            continue
        take_record(c, 3, counts, seen, replacements)
    return {'order': order, 'drawn': taken, 'replacements': replacements, 'skips': skips,
            'class_cap': per_class_cap, 'class_taken': dict(class_taken)}


def twin_originals(good):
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
    p.add_argument('--candidates', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout13-candidates.json'))
    p.add_argument('--out', default=os.path.join(root, 'benchmarks', 'heldout', 'heldout13-draw.json'))
    p.add_argument('--kaggle-token', required=True, choices=['yes', 'no'])
    args = p.parse_args()
    token = args.kaggle_token == 'yes'
    cands = json.load(open(args.candidates))
    elig = eligible(cands, token)
    g_pool = sum(1 for c in elig if c['label'] == 'good')
    d_pool = sum(1 for c in elig if c['label'] == 'dirty')
    n = draw_n(g_pool, d_pool)
    out = {
        'seed': SEED,
        'kaggle_token_in_place': token,
        'g_pool': g_pool,
        'd_pool': d_pool,
        'drawn_per_label': n,
        'decide_floor_met': g_pool >= 60 and d_pool >= 60 and n >= 50,
        'caps': {'family': MAX_FAMILY, 'cap_group': MAX_GROUP},
        'dirty_classes': list(DIRTY_CLASSES),
    }
    out['good'] = draw_good(cands, n, token)
    out['good']['counts'] = summary(out['good']['drawn'])
    out['good']['twin_originals'] = twin_originals(out['good'])
    out['dirty'] = draw_dirty(cands, n, token)
    out['dirty']['counts'] = summary(out['dirty']['drawn'])
    with open(args.out, 'w') as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
        f.write('\n')
    print(f'pools good {g_pool} dirty {d_pool} -> n={n} (decide_floor_met={out["decide_floor_met"]})')
    for label in ('good', 'dirty'):
        r = out[label]
        extra = f", classes {r['counts'].get('class', {})}" if label == 'dirty' else f", twin originals {len(r['twin_originals'])}"
        print(f"{label}: drawn {len(r['drawn'])}{extra}, replacements {len(r['replacements'])}, skips {len(r['skips'])}")


if __name__ == '__main__':
    main()
