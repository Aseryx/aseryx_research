"""Tests of score.py on synthetic score tables.

    python3 -I formula/tabular/corpus/heldout15-tools/test_score.py
"""
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score as sc  # noqa: E402

V = sc.VERSIONS
RECIPES = [f'D{i}' for i in range(1, 14)]


def table(originals):
    """originals: {n: {'base': score or {version: score}, 'chains': {recipe: [(burden, score or {version: score}) x3]}}}."""
    pick = lambda x, ver: x[ver] if isinstance(x, dict) else x
    data = {'originals': {ver: {} for ver in V}, 'variants': []}
    for n, o in originals.items():
        for ver in V:
            if pick(o['base'], ver) is not None:
                data['originals'][ver][str(n)] = pick(o['base'], ver)
        for recipe, steps in o['chains'].items():
            for i, (burden, s) in enumerate(steps):
                data['variants'].append({'original': n, 'recipe': recipe, 'rate_index': i, 'burden': burden, 'scores': {ver: pick(s, ver) for ver in V}})
    return data


def one(base, scores, burdens=(0.05, 0.15, 0.30), recipe='D1'):
    return table({1: {'base': base, 'chains': {recipe: list(zip(burdens, scores))}}})


class Marks(unittest.TestCase):
    def marks(self, data, min_recipes=1):
        return sc.analyse(data, resamples=0, min_recipes=min_recipes)['point']

    def test_p1_counts_strictly_lower_twins_and_a_tie_as_half(self):
        # twins at 80 (below), 90 (tie), 95 (above) of an original at 90: (1 + 0.5) / 3
        p = self.marks(one(90, [80, 90, 95]))
        for ver in V:
            self.assertAlmostEqual(p[ver]['P1'], 0.5)
        p = self.marks(one(90, [80, 70, 60]))
        self.assertEqual(p['0.13.2']['P1'], 1.0)

    def test_p1_is_taken_over_twins_of_all_chains(self):
        data = table({1: {'base': 90, 'chains': {'D1': [(0.1, 80), (0.2, 70), (0.3, 60)], 'D2': [(0.1, 90), (0.2, 90), (0.3, 90)]}}})
        self.assertAlmostEqual(self.marks(data)['0.13.2']['P1'], (3 + 1.5) / 6)

    def test_p2_allows_a_rise_of_one_point_at_a_step_and_no_more(self):
        self.assertEqual(self.marks(one(90, [80, 81, 80]))['0.13.2']['P2'], 1.0)
        self.assertEqual(self.marks(one(90, [80, 81.5, 80]))['0.13.2']['P2'], 0.0)
        self.assertEqual(self.marks(one(90, [91, 80, 70]))['0.13.2']['P2'], 1.0)
        self.assertEqual(self.marks(one(90, [80, 70, 71.5]))['0.13.2']['P2'], 0.0)

    def test_p2_is_the_share_of_chains(self):
        data = table({1: {'base': 90, 'chains': {'D1': [(0.1, 80), (0.2, 70), (0.3, 60)], 'D2': [(0.1, 80), (0.2, 85), (0.3, 60)]}}})
        self.assertEqual(self.marks(data)['0.13.2']['P2'], 0.5)

    def test_p3_is_the_spearman_of_drops_and_burdens_over_all_twins(self):
        burdens = [0.1, 0.3, 0.2, 0.5, 0.4, 0.6]
        scores = [89, 88, 87, 86, 85, 84]
        data = table({1: {'base': 90, 'chains': {'D1': list(zip(burdens[:3], scores[:3])), 'D2': list(zip(burdens[3:], scores[3:]))}}})
        expected = sc.spearman([1, 2, 3, 4, 5, 6], burdens)
        self.assertAlmostEqual(self.marks(data)['0.13.2']['P3'], expected)
        self.assertAlmostEqual(expected, 1 - 6 * 4 / (6 * 35))

    def test_p3_is_undefined_when_the_drops_do_not_vary(self):
        self.assertIsNone(self.marks(one(90, [90, 90, 90]))['0.13.2']['P3'])

    def test_g1_and_g2_are_shares_of_the_counted_originals(self):
        data = table({n: {'base': base, 'chains': {'D1': [(0.1, 1), (0.2, 1), (0.3, 1)]}} for n, base in enumerate((40, 49.9, 50, 90, 95, 100), 1)})
        p = self.marks(data)
        self.assertAlmostEqual(p['0.13.2']['G1'], 2 / 6)
        self.assertAlmostEqual(p['0.13.2']['G2'], 3 / 6)

    def test_each_version_is_computed_from_its_own_scores(self):
        data = one({'0.11': 50, '0.12': 60, '0.13.1': 70, '0.13.2': 90}, [{'0.11': 40, '0.12': 70, '0.13.1': 70, '0.13.2': 80}] * 3)
        p = self.marks(data)
        self.assertEqual([p[ver]['P1'] for ver in V], [1.0, 0.0, 0.5, 1.0])
        self.assertEqual([p[ver]['G1'] for ver in V], [0.0, 0.0, 0.0, 0.0])
        self.assertEqual([p[ver]['G2'] for ver in V], [0.0, 0.0, 0.0, 1.0])


class Counting(unittest.TestCase):
    def full(self, recipes=8, base=90):
        return {'base': base, 'chains': {r: [(0.1, base - 5), (0.2, base - 10), (0.3, base - 15)] for r in RECIPES[:recipes]}}

    def test_an_original_with_fewer_than_eight_applicable_recipes_is_excluded_and_listed(self):
        data = table({1: self.full(8), 2: self.full(7), 3: self.full(13)})
        r = sc.analyse(data, resamples=0)
        self.assertEqual(r['counted_originals'], 2)
        self.assertEqual(r['chains'], 21)
        self.assertEqual(r['twins'], 63)
        self.assertEqual([e['original'] for e in r['excluded_originals']], [2])
        self.assertIn('7 applicable recipes', r['excluded_originals'][0]['reason'])
        self.assertEqual(sc.analyse(data, resamples=0, min_recipes=7)['counted_originals'], 3)

    def test_an_original_a_version_did_not_score_is_excluded(self):
        data = table({1: self.full(8), 2: {'base': {'0.11': 90, '0.12': 90, '0.13.1': 90, '0.13.2': None}, 'chains': self.full(8)['chains']}})
        r = sc.analyse(data, resamples=0)
        self.assertEqual(r['counted_originals'], 1)
        self.assertIn('not scored by 0.13.2', r['excluded_originals'][0]['reason'])

    def test_a_chain_missing_a_variant_or_a_score_is_left_out_and_listed(self):
        data = table({1: self.full(10)})
        data['variants'] = [v for v in data['variants'] if not (v['recipe'] == 'D1' and v['rate_index'] == 2)]
        for v in data['variants']:
            if v['recipe'] == 'D2' and v['rate_index'] == 0:
                v['scores']['0.11'] = None
        r = sc.analyse(data, resamples=0)
        self.assertEqual(r['chains'], 8)
        self.assertEqual(r['counted_originals'], 1)
        self.assertEqual({(s['recipe']) for s in r['skipped_chains']}, {'D1', 'D2'})
        d1 = [s for s in r['skipped_chains'] if s['recipe'] == 'D1'][0]
        self.assertEqual(d1['missing_rates'], [2])

    def test_a_variant_listed_twice_is_refused(self):
        data = table({1: self.full(8)})
        data['variants'].append(dict(data['variants'][0]))
        with self.assertRaises(ValueError):
            sc.analyse(data, resamples=0)


def synthetic(count, tracks, seed=1):
    """`count` originals of 8 recipes. `tracks` maps a version to True (the score falls with the burden) or False (it moves at random)."""
    rng = random.Random(seed)
    originals = {}
    for n in range(1, count + 1):
        base = rng.choice([85, 90, 95, 100])
        chains = {}
        for r in RECIPES[:8]:
            scale = rng.uniform(20, 60)
            burdens = [0.05, 0.15, 0.30]
            steps = []
            for b in burdens:
                s = {}
                for ver in V:
                    s[ver] = base - scale * b if tracks[ver] else base + rng.uniform(-3, 3)
                steps.append((b, s))
            chains[r] = steps
        originals[n] = {'base': base, 'chains': chains}
    return table(originals)


class Claim(unittest.TestCase):
    def test_fewer_than_30_counted_originals_is_not_decided_whatever_the_marks(self):
        data = synthetic(29, {'0.11': False, '0.12': False, '0.13.1': True, '0.13.2': True})
        r = sc.analyse(data, resamples=200)
        self.assertEqual(r['counted_originals'], 29)
        self.assertTrue(r['claim']['verdict'].startswith('not decided'))
        self.assertEqual(r['point']['0.13.2']['P1'], 1.0)

    def test_the_claim_holds_when_0_13_2_tracks_and_the_old_versions_do_not(self):
        data = synthetic(30, {'0.11': False, '0.12': False, '0.13.1': True, '0.13.2': True})
        r = sc.analyse(data, resamples=300)
        self.assertEqual(r['claim']['verdict'], 'holds', r['claim']['where_0.13.2_is_worse_or_not_better'])
        self.assertEqual(r['claim']['where_0.13.2_is_worse_or_not_better'], [])
        self.assertEqual(r['differences']['0.13.2 minus 0.13.1']['interval']['P1'], [0.0, 0.0])

    def test_the_claim_does_not_hold_when_an_old_version_tracks_as_well(self):
        data = synthetic(30, {'0.11': True, '0.12': False, '0.13.1': True, '0.13.2': True})
        r = sc.analyse(data, resamples=300)
        self.assertEqual(r['claim']['verdict'], 'does not hold')
        text = ' '.join(r['claim']['where_0.13.2_is_worse_or_not_better'])
        self.assertIn('against 0.11', text)
        self.assertNotIn('against 0.12', text)
        self.assertNotIn('against 0.13.1', text)

    def test_the_claim_does_not_hold_when_0_13_2_is_worse_than_0_13_1(self):
        data = synthetic(30, {'0.11': False, '0.12': False, '0.13.1': True, '0.13.2': False})
        r = sc.analyse(data, resamples=300)
        self.assertEqual(r['claim']['verdict'], 'does not hold')
        marks = {c['mark'] for c in r['claim']['checks'] if not c['met']}
        self.assertTrue({'P1', 'P3'} <= marks)

    def test_fairness_fails_when_0_13_2_puts_more_good_originals_below_50(self):
        data = synthetic(30, {'0.11': False, '0.12': False, '0.13.1': True, '0.13.2': True})
        for n in list(data['originals']['0.13.2']):
            if int(n) <= 10:
                data['originals']['0.13.2'][n] = 40
        r = sc.analyse(data, resamples=300)
        g1 = [c for c in r['claim']['checks'] if c['mark'] == 'G1']
        self.assertTrue(all(not c['met'] for c in g1))
        self.assertEqual(r['claim']['verdict'], 'does not hold')

    def test_an_undefined_interval_does_not_satisfy_a_condition(self):
        self.assertFalse(sc.satisfied('wholly above 0', None))
        self.assertFalse(sc.satisfied('not wholly below 0', None))
        self.assertTrue(sc.satisfied('not wholly below 0', [-0.1, 0.0]))
        self.assertFalse(sc.satisfied('not wholly below 0', [-0.2, -0.01]))
        self.assertTrue(sc.satisfied('not wholly above 0', [0.0, 0.3]))
        self.assertFalse(sc.satisfied('not wholly above 0', [0.01, 0.3]))
        self.assertFalse(sc.satisfied('wholly above 0', [0.0, 0.3]))


class Bootstrap(unittest.TestCase):
    def test_defaults_are_10000_resamples_and_seed_15(self):
        self.assertEqual((sc.RESAMPLES, sc.SEED, sc.MIN_ORIGINALS, sc.MIN_RECIPES), (10000, 15, 30, 8))

    def test_the_same_seed_gives_the_same_result_and_another_seed_another_interval(self):
        data = synthetic(30, {'0.11': False, '0.12': True, '0.13.1': True, '0.13.2': True})
        a = sc.analyse(data, resamples=150, seed=15)
        b = sc.analyse(data, resamples=150, seed=15)
        c = sc.analyse(data, resamples=150, seed=16)
        self.assertEqual(a, b)
        self.assertNotEqual(a['intervals'], c['intervals'])

    def test_a_point_estimate_lies_inside_its_interval_and_a_constant_has_a_point_interval(self):
        data = synthetic(30, {'0.11': False, '0.12': True, '0.13.1': True, '0.13.2': True})
        r = sc.analyse(data, resamples=300)
        lo, hi = r['intervals']['0.13.2']['P1']
        self.assertEqual((lo, hi), (1.0, 1.0))
        lo, hi = r['intervals']['0.11']['P1']
        self.assertLessEqual(lo, r['point']['0.11']['P1'] + 0.05)
        self.assertGreaterEqual(hi, r['point']['0.11']['P1'] - 0.05)
        self.assertLess(lo, hi)

    def test_the_bootstrap_resamples_originals_and_a_chain_goes_with_its_original(self):
        # two originals: one falls, one rises; every resample of two holds 0, 1 or 2 copies of each, so P1 takes the values 0, 0.5 and 1
        data = table({
            1: {'base': 90, 'chains': {r: [(0.1, 80), (0.2, 70), (0.3, 60)] for r in RECIPES[:8]}},
            2: {'base': 90, 'chains': {r: [(0.1, 95), (0.2, 96), (0.3, 97)] for r in RECIPES[:8]}},
        })
        r = sc.analyse(data, resamples=400)
        self.assertEqual(r['point']['0.13.2']['P1'], 0.5)
        self.assertEqual(r['intervals']['0.13.2']['P1'], [0.0, 1.0])

    def test_an_interval_ignores_the_resamples_where_a_mark_is_undefined(self):
        self.assertEqual(sc.interval([None, 1.0, 3.0, None]), [1.0, 3.0])
        self.assertIsNone(sc.interval([None, None]))


class CommandLine(unittest.TestCase):
    def test_the_command_line_runs_under_isolated_mode_and_writes_the_result(self):
        d = tempfile.mkdtemp()
        path, out = os.path.join(d, 's.json'), os.path.join(d, 'r.json')
        with open(path, 'w') as f:
            json.dump(synthetic(5, {'0.11': False, '0.12': False, '0.13.1': True, '0.13.2': True}), f)
        run = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'score.py'), path, '--resamples', '50', '--out', out], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('claim: not decided', run.stderr)
        with open(out) as f:
            result = json.load(f)
        self.assertEqual((result['seed'], result['resamples'], result['counted_originals']), (15, 50, 5))
        self.assertEqual(set(result['differences']), {'0.13.2 minus 0.11', '0.13.2 minus 0.12', '0.13.2 minus 0.13.1'})


if __name__ == '__main__':
    unittest.main()
