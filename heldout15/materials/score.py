"""Held-out set 15: the marks P1 to P3, G1 and G2, their bootstrap by original and the claim.

    python3 -I formula/tabular/corpus/heldout15-tools/score.py SCORES.json [--resamples 10000] [--seed 15] [--min-recipes 8] [--out RESULT.json]

SCORES.json: {"originals": {"<version>": {"<original number>": score}}, "variants": [{"original": n, "recipe": "D1".."D13",
"rate_index": 0|1|2, "burden": share, "scores": {"<version>": score}}]}. The versions are `0.11`, `0.12`, `0.13.1` and `0.13.2`.
Standard library only, apart from the rank, Spearman and interval functions of `formula/tabular/harness/heldout12_twins_score.py`,
which this file imports. Nothing is read but the scores file.

A chain is one original with one recipe: the original and its variants at rate index 0, 1 and 2. A chain is complete when its three
variants are present and every version scored the three and the original; an incomplete chain is left out and listed. The applicable
recipes of an original are its complete chains. An original is counted when every version scored it and it has at least
`--min-recipes` (8) complete chains; the other originals are listed with their reason and enter no mark. The marks are computed
over the counted originals.

P1: the share of twins (one original, one recipe, one rate) whose score is strictly below the original's; a tie counts as half.
P2: the share of chains whose score never rises by more than 1 point at a step (original to 5%, 5% to 15%, 15% to 30%).
P3: the Spearman correlation (average ranks for ties) between the score drop (original minus twin) and the burden over all twins.
G1: the share of counted originals below 50. G2: the share at 90 or more (reported, not part of the claim).
Each is computed per version, with a 95% percentile bootstrap by original (resampling originals with replacement, a chain going with
its original), and as 0.13.2 minus each other version on the same resamples. A resample in which a mark is undefined for a version
(P3 with no variance in the drops or in the burdens) is left out of that interval.

The claim holds when, with at least 30 counted originals:
  1. P1 and P3: the interval of 0.13.2 minus 0.11 and of 0.13.2 minus 0.12 lies wholly above 0.
  2. P1, P2 and P3: the interval of 0.13.2 minus 0.13.1 does not lie wholly below 0.
  3. P2: the interval of 0.13.2 minus 0.11 and minus 0.12 does not lie wholly below 0.
  4. G1: the interval of 0.13.2 minus each other version does not lie wholly above 0.
An undefined interval does not satisfy a condition. With fewer than 30 counted originals every mark is reported and the claim is not
decided. The result names every mark and version where 0.13.2 is worse or not better.
"""
import argparse
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'harness'))
sys.path.insert(0, HERE)
from heldout12_twins_score import average_ranks, interval, spearman  # noqa: E402,F401

VERSIONS = ('0.11', '0.12', '0.13.1', '0.13.2')
MARKED = '0.13.2'
OTHERS = tuple(v for v in VERSIONS if v != MARKED)
RATE_INDEXES = (0, 1, 2)
TOLERANCE = 1.0
MIN_ORIGINALS = 30
MIN_RECIPES = 8
RESAMPLES = 10000
SEED = 15
KEYS = ('P1', 'P2', 'P3', 'G1', 'G2')


def chains_of(data, min_recipes=MIN_RECIPES):
    """Returns (counted, chains, excluded, skipped): counted originals in order, {original: [(recipe, {version: [original, 5%, 15%, 30%]}, [burden x3])]},
    the originals left out with their reason and the chains left out with theirs."""
    by = {}
    for v in data['variants']:
        key = (v['original'], v['recipe'], v['rate_index'])
        if key in by:
            raise ValueError(f'variant listed twice: {key}')
        by[key] = v
    base = lambda ver, n: data['originals'].get(ver, {}).get(str(n))
    originals = sorted({n for ver in VERSIONS for n in map(int, data['originals'].get(ver, {}))} | {k[0] for k in by})
    recipes = {}
    for (n, recipe, _rate) in by:
        recipes.setdefault(n, set()).add(recipe)
    chains, excluded, skipped = {}, [], []
    for n in originals:
        unscored = [ver for ver in VERSIONS if base(ver, n) is None]
        built = []
        for recipe in sorted(recipes.get(n, ()), key=lambda r: int(r[1:])):
            rates = [by.get((n, recipe, i)) for i in RATE_INDEXES]
            missing = [i for i, r in zip(RATE_INDEXES, rates) if r is None]
            unscored_twin = [ver for ver in VERSIONS if any(r is not None and r['scores'].get(ver) is None for r in rates)]
            if unscored or missing or unscored_twin:
                skipped.append({'original': n, 'recipe': recipe, 'missing_rates': missing, 'versions_without_a_score': sorted(set(unscored + unscored_twin))})
                continue
            scores = {ver: [base(ver, n)] + [r['scores'][ver] for r in rates] for ver in VERSIONS}
            built.append((recipe, scores, [r['burden'] for r in rates]))
        if unscored:
            excluded.append({'original': n, 'reason': 'not scored by ' + ', '.join(unscored), 'applicable_recipes': len(built)})
        elif len(built) < max(1, min_recipes):
            excluded.append({'original': n, 'reason': f'{len(built)} applicable recipes, fewer than {max(1, min_recipes)}', 'applicable_recipes': len(built)})
        else:
            chains[n] = built
    return sorted(chains), chains, excluded, skipped


def summarise(counted, chains, ver):
    """Per original, for one version: [twins, twins below, ties, chains, chains that never rise, drops, burdens, original's score]."""
    out = {}
    for n in counted:
        twins = below = ties = never = 0
        drops, burdens = [], []
        for _recipe, scores, bur in chains[n]:
            s = scores[ver]
            never += all(s[i + 1] <= s[i] + TOLERANCE for i in RATE_INDEXES)
            for i in RATE_INDEXES:
                twins += 1
                below += s[i + 1] < s[0]
                ties += s[i + 1] == s[0]
                drops.append(s[0] - s[i + 1])
                burdens.append(bur[i])
        out[n] = (twins, below, ties, len(chains[n]), never, drops, burdens, chains[n][0][1][ver][0])
    return out


def marks_of(sample, per):
    """The five marks over a list of originals (repeats allowed) from one version's per-original summary."""
    twins = below = ties = k = never = low = high = 0
    drops, burdens = [], []
    for n in sample:
        t, b, e, c, nv, d, bu, base = per[n]
        twins, below, ties, k, never = twins + t, below + b, ties + e, k + c, never + nv
        drops += d
        burdens += bu
        low += base < 50
        high += base >= 90
    m = len(sample)
    return {'P1': (below + 0.5 * ties) / twins if twins else None, 'P2': never / k if k else None,
            'P3': spearman(drops, burdens), 'G1': low / m if m else None, 'G2': high / m if m else None}


def difference(a, b):
    return None if a is None or b is None else a - b


def point_and_draws(counted, chains, resamples, seed):
    per = {ver: summarise(counted, chains, ver) for ver in VERSIONS}
    point = {ver: marks_of(counted, per[ver]) for ver in VERSIONS}
    rng = random.Random(seed)
    draws = {ver: {k: [] for k in KEYS} for ver in VERSIONS}
    diffs = {o: {k: [] for k in KEYS} for o in OTHERS}
    for _ in range(resamples if counted else 0):
        sample = [counted[rng.randrange(len(counted))] for _ in counted]
        m = {ver: marks_of(sample, per[ver]) for ver in VERSIONS}
        for ver in VERSIONS:
            for k in KEYS:
                draws[ver][k].append(m[ver][k])
        for o in OTHERS:
            for k in KEYS:
                diffs[o][k].append(difference(m[MARKED][k], m[o][k]))
    return point, draws, diffs


CONDITIONS = (
    ('1 better tracking', ('P1', 'P3'), ('0.11', '0.12'), 'wholly above 0'),
    ('2 not worse than 0.13.1', ('P1', 'P2', 'P3'), ('0.13.1',), 'not wholly below 0'),
    ('3 monotone', ('P2',), ('0.11', '0.12'), 'not wholly below 0'),
    ('4 fair to good tables', ('G1',), OTHERS, 'not wholly above 0'),
)


def satisfied(rule, iv):
    if iv is None:
        return False
    lo, hi = iv
    return {'wholly above 0': lo > 0, 'not wholly below 0': hi >= 0, 'not wholly above 0': lo <= 0}[rule]


def claim_of(intervals, counted_originals):
    checks, failed = [], []
    for name, keys, versions, rule in CONDITIONS:
        for k in keys:
            for o in versions:
                iv = intervals[o][k]
                ok = satisfied(rule, iv)
                checks.append({'condition': name, 'mark': k, 'versus': o, 'interval': iv, 'needs': rule, 'met': ok})
                if not ok:
                    failed.append(f'{k} against {o} ({name}): interval {iv}, needs {rule}')
    if counted_originals < MIN_ORIGINALS:
        verdict = f'not decided: {counted_originals} counted originals, fewer than {MIN_ORIGINALS}'
    else:
        verdict = 'holds' if not failed else 'does not hold'
    return {'verdict': verdict, 'checks': checks, 'where_0.13.2_is_worse_or_not_better': failed}


def per_recipe(counted, chains):
    out = {}
    for recipe in sorted({r for n in counted for r, _, _ in chains[n]}, key=lambda r: int(r[1:])):
        out[recipe] = {}
        for ver in VERSIONS:
            twins = below = ties = never = k = 0
            for n in counted:
                for r, scores, _bur in chains[n]:
                    if r != recipe:
                        continue
                    s = scores[ver]
                    k += 1
                    never += all(s[i + 1] <= s[i] + TOLERANCE for i in RATE_INDEXES)
                    for i in RATE_INDEXES:
                        twins += 1
                        below += s[i + 1] < s[0]
                        ties += s[i + 1] == s[0]
            out[recipe][ver] = {'chains': k, 'P1': (below + 0.5 * ties) / twins if twins else None, 'P2': never / k if k else None}
    return out


def analyse(data, resamples=RESAMPLES, seed=SEED, min_recipes=MIN_RECIPES):
    counted, chains, excluded, skipped = chains_of(data, min_recipes)
    point, draws, diffs = point_and_draws(counted, chains, resamples, seed)
    intervals = {o: {k: interval(diffs[o][k]) for k in KEYS} for o in OTHERS}
    return {
        'counted_originals': len(counted), 'chains': sum(len(chains[n]) for n in counted),
        'twins': 3 * sum(len(chains[n]) for n in counted),
        'excluded_originals': excluded, 'skipped_chains': skipped,
        'resamples': resamples, 'seed': seed, 'min_recipes': min_recipes, 'min_originals': MIN_ORIGINALS,
        'marked': MARKED,
        'point': point,
        'intervals': {ver: {k: interval(draws[ver][k]) for k in KEYS} for ver in VERSIONS},
        'differences': {f'{MARKED} minus {o}': {'point': {k: difference(point[MARKED][k], point[o][k]) for k in KEYS}, 'interval': intervals[o]} for o in OTHERS},
        'per_recipe': per_recipe(counted, chains),
        'claim': claim_of(intervals, len(counted)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scores')
    ap.add_argument('--resamples', type=int, default=RESAMPLES)
    ap.add_argument('--seed', type=int, default=SEED)
    ap.add_argument('--min-recipes', type=int, default=MIN_RECIPES)
    ap.add_argument('--out')
    a = ap.parse_args()
    with open(a.scores) as f:
        data = json.load(f)
    r = analyse(data, a.resamples, a.seed, a.min_recipes)
    text = json.dumps(r, indent=1, ensure_ascii=False) + '\n'
    if a.out:
        with open(a.out, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    print(f"counted originals {r['counted_originals']}, excluded {len(r['excluded_originals'])}, chains {r['chains']}, claim: {r['claim']['verdict']}", file=sys.stderr)


if __name__ == '__main__':
    main()
