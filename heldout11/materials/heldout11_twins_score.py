"""Held-out set 11, part T: the marks T1 and T2, their bootstrap by original and the claim (HELDOUT11.md, "Part T").

    python3 -I formula/tabular/harness/heldout11_twins_score.py SCORES.json [--resamples 10000] [--seed 11] [--out RESULT.json]

SCORES.json: {"originals": {"<version>": {"<original number>": score}}, "variants": [{"original": n, "recipe": "D1".."D13",
"rate_index": 0|1|2, "burden": share, "scores": {"<version>": score}}]}. The two versions are `v12.0` and `tabular_v13`.
Standard library only. Nothing is read but the scores file.

A chain is one original with one recipe: the original and its variants at rate index 0, 1 and 2; a chain missing a variant, or an
original missing a score, is left out and counted. A drop is the original's score minus the variant's.
T1 is the share of chains where the score never rises as the rate rises (original to rate 0, rate 0 to 1, 1 to 2).
T2 is the Spearman correlation (average ranks for ties) between the drop and the burden over all variants, the yardstick's Y3.
Each is computed per version, with a bootstrap by original (resampling originals with replacement, a chain going with its original,
`--resamples` resamples, seed `--seed`), and as `tabular_v13` minus `v12.0` on the same resamples: 95% percentile intervals.
Everything is computed twice: with all chains and with the chains of D11, D12 and D13 left out. The claim "0.13 tracks injected harm
better than 0.12 on unseen files" holds when the paired T2 difference has an interval above 0 and the paired T1 difference's interval does not
lie wholly below 0, in both readings; it is decided only with at least 20 originals.
"""
import argparse
import json
import math
import random
import sys

VERSIONS = ('v12.0', 'tabular_v13')
NEW_RECIPES = ('D11', 'D12', 'D13')
MIN_ORIGINALS = 20
RATE_INDEXES = (0, 1, 2)


def average_ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return ranks


def spearman(x, y):
    """The Pearson correlation of the average ranks; None when either side has no variance or there are under 2 points."""
    if len(x) < 2:
        return None
    rx, ry = average_ranks(x), average_ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    return cov / math.sqrt(vx * vy) if vx > 0 and vy > 0 else None


def chains_of(data):
    """{original: [(recipe, {version: [score at original, rate 0, 1, 2]}, [burden at rate 0, 1, 2])]} and what was left out."""
    by = {}
    for v in data['variants']:
        by.setdefault((v['original'], v['recipe']), {})[v['rate_index']] = v
    chains, skipped = {}, []
    for (original, recipe), rates in sorted(by.items()):
        base = {ver: data['originals'].get(ver, {}).get(str(original)) for ver in VERSIONS}
        if any(rates.get(i) is None for i in RATE_INDEXES) or any(b is None for b in base.values()):
            skipped.append({'original': original, 'recipe': recipe})
            continue
        scores = {ver: [base[ver]] + [rates[i]['scores'][ver] for i in RATE_INDEXES] for ver in VERSIONS}
        chains.setdefault(original, []).append((recipe, scores, [rates[i]['burden'] for i in RATE_INDEXES]))
    return chains, skipped


def marks(originals, chains, exclude_new):
    """T1 and T2 per version over the given originals (a list, repeats allowed) and their chains."""
    out = {}
    for ver in VERSIONS:
        kept = never = 0
        drops, burdens = [], []
        for o in originals:
            for recipe, scores, bur in chains.get(o, []):
                if exclude_new and recipe in NEW_RECIPES:
                    continue
                s = scores[ver]
                kept += 1
                never += all(s[i + 1] <= s[i] for i in range(3))
                for i in range(3):
                    drops.append(s[0] - s[i + 1])
                    burdens.append(bur[i])
        out[ver] = {'T1': never / kept if kept else None, 'T2': spearman(drops, burdens), 'chains': kept, 'variants': len(drops)}
    return out


def interval(values):
    v = sorted(x for x in values if x is not None)
    if not v:
        return None
    lo, hi = v[round(0.025 * (len(v) - 1))], v[round(0.975 * (len(v) - 1))]
    return [lo, hi]


def analyse(data, resamples=10000, seed=11):
    chains, skipped = chains_of(data)
    originals = sorted(chains)
    result = {'originals': len(originals), 'chains': sum(len(c) for c in chains.values()), 'skipped_chains': skipped,
              'resamples': resamples, 'seed': seed, 'readings': {}}
    for name, exclude in (('all chains', False), ('without D11 to D13', True)):
        point = marks(originals, chains, exclude)
        rng = random.Random(seed)
        draws = {ver: {'T1': [], 'T2': []} for ver in VERSIONS}
        diff = {'T1': [], 'T2': []}
        for _ in range(resamples if originals else 0):
            sample = [originals[rng.randrange(len(originals))] for _ in originals]
            m = marks(sample, chains, exclude)
            for ver in VERSIONS:
                for k in ('T1', 'T2'):
                    draws[ver][k].append(m[ver][k])
            for k in ('T1', 'T2'):
                a, b = m['tabular_v13'][k], m['v12.0'][k]
                diff[k].append(None if a is None or b is None else a - b)
        reading = {'point': point, 'intervals': {ver: {k: interval(draws[ver][k]) for k in ('T1', 'T2')} for ver in VERSIONS},
                   'difference_point': {k: (None if point['tabular_v13'][k] is None or point['v12.0'][k] is None else point['tabular_v13'][k] - point['v12.0'][k]) for k in ('T1', 'T2')},
                   'difference_interval': {k: interval(diff[k]) for k in ('T1', 'T2')}}
        t2, t1 = reading['difference_interval']['T2'], reading['difference_interval']['T1']
        reading['claim_holds'] = bool(t2 and t1 and t2[0] > 0 and t1[1] >= 0)
        result['readings'][name] = reading
    per_recipe = {}
    for recipe in sorted({r for cs in chains.values() for r, _, _ in cs}, key=lambda r: int(r[1:])):
        per_recipe[recipe] = {}
        for ver in VERSIONS:
            drops, burdens = [], []
            for o in originals:
                for r, scores, bur in chains[o]:
                    if r == recipe:
                        drops += [scores[ver][0] - scores[ver][i + 1] for i in range(3)]
                        burdens += bur
            per_recipe[recipe][ver] = {'chains': len(drops) // 3, 'T2': spearman(drops, burdens),
                                       'mean_drop_per_burden': (sum(drops) / sum(burdens)) if sum(burdens) else None}
    result['per_recipe'] = per_recipe
    decided = len(originals) >= MIN_ORIGINALS
    result['decided'] = decided
    result['claim'] = ('not decided: fewer than 20 originals' if not decided else
                       ('holds' if all(r['claim_holds'] for r in result['readings'].values()) else 'does not hold'))
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scores')
    ap.add_argument('--resamples', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=11)
    ap.add_argument('--out')
    a = ap.parse_args()
    with open(a.scores) as f:
        data = json.load(f)
    r = analyse(data, a.resamples, a.seed)
    text = json.dumps(r, indent=1, ensure_ascii=False) + '\n'
    if a.out:
        with open(a.out, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    print(f"originals {r['originals']}, chains {r['chains']}, claim: {r['claim']}", file=sys.stderr)


if __name__ == '__main__':
    main()
