"""Tests of twins.py: nested rates, one target column for all rates, each recipe changes only what it names, the burden is exact, bytes are deterministic.

    python3 -I formula/tabular/corpus/heldout15-tools/test_twins.py
"""
import collections
import csv
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twins as tw  # noqa: E402

ROWS = 400
HEADER = ['id', 'amount', 'score', 'name', 'city']
CELL_RECIPES = ('D1', 'D2', 'D3', 'D6', 'D7', 'D8', 'D9', 'D10', 'D13')
ROW_RECIPES = ('D4', 'D5', 'D11', 'D12')
NUMBERS = (1, 2, 3, 4, 5, 6)


def table_rows():
    return [[str(i), str(100 + (i * 7) % 90), f'{(i * 3) % 50}.5', f'name{i}', f'city{i % 17}'] for i in range(1, ROWS + 1)]


class Base(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def write(self, name, ext='csv', rows=None, header=None):
        rows = rows or table_rows()
        header = header or HEADER
        path = os.path.join(self.dir, f'{name}.{ext}')
        if ext in ('csv', 'tsv'):
            with open(path, 'w', newline='') as f:
                w = csv.writer(f, delimiter=',' if ext == 'csv' else '\t')
                w.writerow(header)
                w.writerows(rows)
        elif ext == 'json':
            with open(path, 'w') as f:
                json.dump([dict(zip(header, [int(c) if c.isdigit() else c for c in r])) for r in rows], f)
        else:
            with open(path, 'w') as f:
                for r in rows:
                    f.write(json.dumps(dict(zip(header, [int(c) if c.isdigit() else c for c in r]))) + '\n')
        return path

    def run_recipe(self, path, recipe, idx=1, number=3, out=None):
        out = out or os.path.join(self.dir, f'{recipe}-{idx}.csv')
        report = tw.make(path, number, recipe, idx, out, os.path.join(self.dir, 'r.json'))
        return out, report

    def built(self, path, recipe, idx, number=3):
        t = tw.Table(path)
        rows, broken, report, touched = tw.build(t, recipe, tw.RATES[idx], tw.seed_of(number, recipe))
        return t, rows, broken, report, touched

    def slurp(self, path):
        with open(path, encoding='utf-8') as f:
            return f.read()

    def raw(self, path):
        with open(path, 'rb') as f:
            return f.read()

    def read_csv(self, path):
        with open(path, newline='') as f:
            r = list(csv.reader(f))
        return r[0], r[1:]


class SeedAndRates(Base):
    def test_the_seed_is_the_original_times_100_plus_recipe_times_10_and_has_no_rate(self):
        self.assertEqual(tw.seed_of(7, 'D13'), 7 * 100 + 13 * 10)
        self.assertEqual(tw.seed_of(1, 'D1'), 110)
        self.assertEqual(tw.RATES, (0.05, 0.15, 0.30))
        with self.assertRaises(TypeError):
            tw.seed_of(7, 'D13', 2)

    def test_the_report_carries_the_same_seed_at_every_rate(self):
        path = self.write('o')
        seeds = {self.run_recipe(path, 'D1', idx, number=4)[1]['seed'] for idx in (0, 1, 2)}
        self.assertEqual(seeds, {4 * 100 + 10})


class Nesting(Base):
    """A higher rate holds every change of a lower rate, with the same value in the same place."""

    def test_a_cell_recipe_at_a_higher_rate_holds_every_cell_change_of_a_lower_rate(self):
        path = self.write('o')
        for recipe in CELL_RECIPES:
            for number in NUMBERS:
                with self.subTest(recipe=recipe, number=number):
                    values = []
                    for idx in (0, 1, 2):
                        _t, rows, _b, _r, touched = self.built(path, recipe, idx, number)
                        values.append({(i, j): rows[i][0][j] for (i, j) in touched})
                    low, mid, high = values
                    self.assertTrue(low)
                    self.assertLess(len(low), len(mid))
                    self.assertLess(len(mid), len(high))
                    for smaller, larger in ((low, mid), (mid, high), (low, high)):
                        for cell, value in smaller.items():
                            self.assertEqual(larger.get(cell), value)

    def test_a_row_recipe_at_a_higher_rate_holds_every_row_change_of_a_lower_rate(self):
        path = self.write('o')
        for recipe in ROW_RECIPES:
            for number in NUMBERS:
                with self.subTest(recipe=recipe, number=number):
                    touched, outputs = [], []
                    for idx in (0, 1, 2):
                        _t, rows, broken, _r, tch = self.built(path, recipe, idx, number)
                        touched.append(tch)
                        outputs.append((collections.Counter((tuple(c), pos in broken) for pos, (c, _s) in enumerate(rows)), len(rows)))
                    self.assertTrue(touched[0] < touched[1] < touched[2])
                    if recipe != 'D5':
                        for (low, _), (high, _) in ((outputs[0], outputs[1]), (outputs[1], outputs[2])):
                            for row, n in low.items():
                                self.assertGreaterEqual(high[row], n)

    def test_d12_adds_the_same_repeats_at_every_rate_in_the_order_of_the_draw(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        added = []
        for idx in (0, 1, 2):
            out, rep = self.run_recipe(path, 'D12', idx, number=2)
            _, new = self.read_csv(out)
            j = header.index(rep['target'])
            original = collections.Counter(tuple(r) for r in orig)
            added.append(collections.Counter(tuple(r) for r in new) - original)
            self.assertEqual(sum(added[-1].values()), round(tw.RATES[idx] * ROWS))
        for low, high in ((added[0], added[1]), (added[1], added[2])):
            for row, n in low.items():
                self.assertGreaterEqual(high[row], n)

    def test_the_target_columns_are_the_same_at_every_rate(self):
        path = self.write('o')
        for recipe in tw.RECIPES:
            for number in NUMBERS:
                with self.subTest(recipe=recipe, number=number):
                    reports = [self.run_recipe(path, recipe, idx, number)[1] for idx in (0, 1, 2)]
                    for key in ('target', 'second', 'edited_column'):
                        self.assertEqual({r.get(key) for r in reports}.__len__(), 1)

    def test_the_target_column_varies_with_the_original_number(self):
        path = self.write('o')
        for recipe in ('D1', 'D6', 'D8', 'D13', 'D11'):
            targets = set()
            for number in range(1, 41):
                rep = self.run_recipe(path, recipe, 0, number)[1]
                targets.add(rep.get('edited_column') or rep['target'])
            with self.subTest(recipe=recipe):
                self.assertGreaterEqual(len(targets), 2)
        wide = self.write('w', rows=[[str(i)] + [str((i * k) % 97) for k in range(1, 10)] for i in range(1, ROWS + 1)], header=[f'c{k}' for k in range(10)])
        targets = {self.run_recipe(wide, 'D1', 0, number)[1]['target'] for number in range(1, 41)}
        self.assertGreaterEqual(len(targets), 5)


class CellRecipes(Base):
    def test_a_cell_recipe_changes_only_its_target_cells_and_records_the_burden_exactly(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        for recipe in CELL_RECIPES:
            for idx in (0, 1, 2):
                with self.subTest(recipe=recipe, idx=idx):
                    out, rep = self.run_recipe(path, recipe, idx)
                    h2, new = self.read_csv(out)
                    self.assertEqual(h2, header)
                    self.assertEqual(len(new), len(orig))
                    diff = [(i, j) for i in range(len(orig)) for j in range(len(header)) if orig[i][j] != new[i][j]]
                    self.assertEqual(len(diff), rep['changed_cells'])
                    self.assertAlmostEqual(rep['burden'], len(diff) / (len(orig) * len(header)))
                    columns = {j for _, j in diff}
                    if recipe in ('D9', 'D10'):
                        self.assertEqual(columns <= ({0, 1, 2, 3, 4} if recipe == 'D9' else {0, 1, 2}), True)
                    elif recipe == 'D6':
                        self.assertEqual(len(columns), 2)
                    else:
                        self.assertEqual(len(columns), 1)
                        self.assertEqual(header[next(iter(columns))], rep['target'])

    def test_d1_empties_round_rate_times_rows_cells_of_one_column(self):
        path = self.write('o')
        for idx, rate in enumerate(tw.RATES):
            _, rep = self.run_recipe(path, 'D1', idx)
            self.assertEqual(rep['changed_cells'], round(rate * ROWS))

    def test_d9_marks_round_rate_times_cells_and_d10_round_rate_times_numeric_cells(self):
        path = self.write('o')
        for idx, rate in enumerate(tw.RATES):
            self.assertEqual(self.run_recipe(path, 'D9', idx)[1]['changed_cells'], round(rate * ROWS * 5))
            self.assertEqual(self.run_recipe(path, 'D10', idx)[1]['changed_cells'], round(rate * ROWS * 3))

    def test_d2_empties_the_target_where_the_second_column_is_largest_and_d3_where_its_own_value_is_largest(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        out, rep = self.run_recipe(path, 'D3', 1)
        _, new = self.read_csv(out)
        j = header.index(rep['target'])
        emptied = [float(orig[i][j]) for i in range(ROWS) if new[i][j] == '']
        kept = [float(orig[i][j]) for i in range(ROWS) if new[i][j] != '']
        self.assertTrue(emptied and min(emptied) >= max(kept))
        out, rep = self.run_recipe(path, 'D2', 1)
        _, new = self.read_csv(out)
        j, k = header.index(rep['target']), header.index(rep['second'])
        self.assertNotEqual(j, k)
        emptied = [float(orig[i][k]) for i in range(ROWS) if new[i][j] == '']
        kept = [float(orig[i][k]) for i in range(ROWS) if new[i][j] != '']
        self.assertTrue(min(emptied) >= max(kept))

    def test_d8_multiplies_by_a_thousand_d13_writes_codes_and_d7_breaks_characters(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        out, rep = self.run_recipe(path, 'D8', 2)
        _, new = self.read_csv(out)
        j = header.index(rep['target'])
        for i in range(ROWS):
            if new[i][j] != orig[i][j]:
                self.assertEqual(float(new[i][j]), float(orig[i][j]) * 1000)
        out, rep = self.run_recipe(path, 'D13', 2)
        _, new = self.read_csv(out)
        j = header.index(rep['target'])
        self.assertNotEqual(header[j], 'id')
        self.assertTrue({new[i][j] for i in range(ROWS) if new[i][j] != orig[i][j]} <= set(tw.CODES))
        out, rep = self.run_recipe(path, 'D7', 2)
        _, new = self.read_csv(out)
        j = header.index(rep['target'])
        changed = [new[i][j] for i in range(ROWS) if new[i][j] != orig[i][j]]
        self.assertTrue(changed and all(c.startswith('�') for c in changed))

    def test_d6_swaps_two_columns_of_the_same_kind_in_the_same_row(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        out, rep = self.run_recipe(path, 'D6', 2)
        _, new = self.read_csv(out)
        j, k = header.index(rep['target']), header.index(rep['second'])
        for i in range(ROWS):
            if new[i][j] != orig[i][j]:
                self.assertEqual((new[i][j], new[i][k]), (orig[i][k], orig[i][j]))


class RowRecipes(Base):
    def test_d4_and_d11_add_round_rate_times_rows_copies_and_leave_the_originals_as_they_were(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        for recipe in ('D4', 'D11'):
            for idx, rate in enumerate(tw.RATES):
                with self.subTest(recipe=recipe, idx=idx):
                    out, rep = self.run_recipe(path, recipe, idx)
                    _, new = self.read_csv(out)
                    self.assertEqual(rep['rows_added'], round(rate * ROWS))
                    self.assertEqual(len(new), ROWS + round(rate * ROWS))
                    self.assertAlmostEqual(rep['burden'], round(rate * ROWS) / ROWS)
                    self.assertGreaterEqual(len([r for r in new if r in orig]), ROWS)
        out, _ = self.run_recipe(path, 'D4', 1)
        _, new = self.read_csv(out)
        self.assertEqual(len(new) - len({tuple(r) for r in new}), round(0.15 * ROWS))
        out, rep = self.run_recipe(path, 'D11', 1)
        _, new = self.read_csv(out)
        j = header.index(rep['edited_column'])
        self.assertEqual(len({tuple(r) for r in new}), len(new))
        self.assertEqual(len({tuple(r[:j] + r[j + 1:]) for r in new}), ROWS)

    def test_d12_repeats_ids_with_the_key_of_another_row(self):
        path = self.write('o')
        header, orig = self.read_csv(path)
        for idx, rate in enumerate(tw.RATES):
            out, rep = self.run_recipe(path, 'D12', idx)
            _, new = self.read_csv(out)
            self.assertIn(rep['target'], ('id', 'name'))
            j = header.index(rep['target'])
            ids = [r[j] for r in new]
            self.assertEqual(len(ids) - len(set(ids)), round(rate * ROWS))
            self.assertEqual(set(ids), {r[j] for r in orig})
            self.assertAlmostEqual(rep['burden'], round(rate * ROWS) / ROWS)

    def test_d5_breaks_rows_in_every_format(self):
        for ext in ('csv', 'tsv', 'json', 'jsonl'):
            with self.subTest(ext=ext):
                path = self.write('o', ext)
                out = os.path.join(self.dir, f'd5.{ext}')
                rep = tw.make(path, 1, 'D5', 1, out)
                self.assertEqual(rep['rows_broken'], round(0.15 * ROWS))
                self.assertAlmostEqual(rep['burden'], round(0.15 * ROWS) / ROWS)
                text = self.slurp(out)
                if ext in ('csv', 'tsv'):
                    sep = ',' if ext == 'csv' else '\t'
                    short = [r for r in csv.reader(io.StringIO(text), delimiter=sep)][1:]
                    self.assertEqual(sum(1 for r in short if len(r) == 4), rep['rows_broken'])
                elif ext == 'jsonl':
                    bad = 0
                    for line in text.splitlines():
                        try:
                            json.loads(line)
                        except ValueError:
                            bad += 1
                    self.assertEqual(bad, rep['rows_broken'])
                else:
                    self.assertEqual(sum(1 for r in json.loads(text) if len(r) == 4), rep['rows_broken'])


class FormatsAndDeterminism(Base):
    def test_json_and_jsonl_variants_keep_the_original_values_of_unchanged_cells(self):
        for ext in ('json', 'jsonl'):
            path = self.write('o', ext)
            out = os.path.join(self.dir, f'v.{ext}')
            tw.make(path, 2, 'D1', 1, out)
            text = self.slurp(out)
            recs = json.loads(text) if ext == 'json' else [json.loads(x) for x in text.splitlines()]
            self.assertEqual(len(recs), ROWS)
            self.assertEqual(recs[0]['id'], 1)
            self.assertTrue(any(v is None for r in recs for v in r.values()))

    def test_the_same_seed_gives_the_same_bytes_and_another_seed_another_variant(self):
        path = self.write('o')
        a, _ = self.run_recipe(path, 'D9', 1, number=4, out=os.path.join(self.dir, 'a.csv'))
        b, _ = self.run_recipe(path, 'D9', 1, number=4, out=os.path.join(self.dir, 'b.csv'))
        c, _ = self.run_recipe(path, 'D9', 1, number=5, out=os.path.join(self.dir, 'c.csv'))
        self.assertEqual(self.raw(a), self.raw(b))
        self.assertNotEqual(self.raw(a), self.raw(c))

    def test_the_bytes_do_not_depend_on_the_interpreters_hash_seed(self):
        path = self.write('o')
        script = os.path.join(HERE, 'twins.py')
        for recipe in ('D6', 'D9', 'D12', 'D13'):
            outs = []
            for hash_seed in ('1', '2'):
                out = os.path.join(self.dir, f'h{hash_seed}-{recipe}.csv')
                env = dict(os.environ, PYTHONHASHSEED=hash_seed)
                subprocess.run([sys.executable, '-I', script, path, '--number', '2', '--recipe', recipe, '--rate-index', '2', '--out', out],
                               check=True, capture_output=True, env=env)
                outs.append(self.raw(out))
            with self.subTest(recipe=recipe):
                self.assertEqual(outs[0], outs[1])

    def test_a_bom_and_a_semicolon_delimiter_are_kept(self):
        path = os.path.join(self.dir, 'bom.csv')
        with open(path, 'wb') as f:
            f.write(b'\xef\xbb\xbf' + (';'.join(HEADER) + '\r\n').encode() + ''.join(';'.join(r) + '\r\n' for r in table_rows()).encode())
        out = os.path.join(self.dir, 'v.csv')
        tw.make(path, 1, 'D9', 0, out)
        raw = self.raw(out)
        self.assertTrue(raw.startswith(b'\xef\xbb\xbf'))
        self.assertIn(b';', raw.split(b'\r\n')[0])
        self.assertIn(b'\r\n', raw)


class Applicability(Base):
    def test_a_recipe_that_does_not_apply_says_so(self):
        text_only = [[f'a{i}', f'b{i % 5}', f'c{i % 3}'] for i in range(300)]
        path = self.write('t', rows=text_only, header=['k', 'b', 'c'])
        for recipe in ('D2', 'D3', 'D8', 'D10', 'D13'):
            with self.subTest(recipe=recipe), self.assertRaises(tw.NotApplicable):
                tw.make(path, 1, recipe, 0, os.path.join(self.dir, 'x.csv'))
        no_key = [[str(i % 10), str(i % 7)] for i in range(300)]
        path = self.write('n', rows=no_key, header=['a', 'b'])
        with self.assertRaises(tw.NotApplicable):
            tw.make(path, 1, 'D12', 0, os.path.join(self.dir, 'x.csv'))
        few = table_rows()[:50]
        path = self.write('f', rows=few)
        with self.assertRaises(tw.NotApplicable):
            tw.make(path, 1, 'D1', 0, os.path.join(self.dir, 'x.csv'))
        for recipe in ('D4', 'D5', 'D9', 'D11'):
            tw.make(path, 1, recipe, 0, os.path.join(self.dir, 'x.csv'))

    def test_the_command_line_runs_under_isolated_mode_and_exits_3_when_a_recipe_does_not_apply(self):
        path = self.write('o')
        out = os.path.join(self.dir, 'cli.csv')
        script = os.path.join(HERE, 'twins.py')
        ok = subprocess.run([sys.executable, '-I', script, path, '--number', '1', '--recipe', 'D4', '--rate-index', '0', '--out', out], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout)['recipe'], 'D4')
        text_only = self.write('t', rows=[[f'a{i}', f'b{i}'] for i in range(300)], header=['k', 'b'])
        bad = subprocess.run([sys.executable, '-I', script, text_only, '--number', '1', '--recipe', 'D3', '--rate-index', '0', '--out', out], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 3)
        self.assertIn('not applicable', bad.stderr)
        worse = subprocess.run([sys.executable, '-I', script, path, '--number', '1', '--recipe', 'D4', '--rate-index', '3', '--out', out], capture_output=True, text=True)
        self.assertNotEqual(worse.returncode, 0)


class Reader(Base):
    """The reader: the header's most frequent delimiter, and Windows-1252 when the bytes are not UTF-8."""

    def write_text(self, name, text, encoding='utf-8'):
        path = os.path.join(self.dir, name)
        with open(path, 'wb') as f:
            f.write(text.encode(encoding))
        return path

    def table_text(self, sep, name_of=lambda i: f'name{i}'):
        lines = [sep.join(HEADER)] + [sep.join([str(i), str(100 + (i * 7) % 90), f'{(i * 3) % 50}.5', name_of(i), f'city{i % 17}']) for i in range(1, ROWS + 1)]
        return '\n'.join(lines) + '\n'

    def test_a_tab_separated_file_named_csv_is_read_and_written_with_tabs(self):
        path = self.write_text('tabs.csv', self.table_text('\t'))
        t = tw.Table(path)
        self.assertEqual((t.sep, t.width, len(t.rows)), ('\t', 5, ROWS))
        out, report = self.run_recipe(path, 'D4')
        first = self.raw(out).split(b'\n', 1)[0]
        self.assertEqual(first, '\t'.join(HEADER).encode())
        self.assertGreater(report['burden'], 0)

    def test_semicolon_and_pipe_files_are_read_by_their_header(self):
        for sep in (';', '|'):
            t = tw.Table(self.write_text(f'sep{ord(sep)}.csv', self.table_text(sep)))
            self.assertEqual((t.sep, t.width), (sep, 5))

    def test_a_windows_1252_file_is_read_and_its_variant_written_in_windows_1252(self):
        path = self.write_text('cp.csv', self.table_text(',', lambda i: f'café {i}'), 'cp1252')
        t = tw.Table(path)
        self.assertEqual(t.encoding, 'cp1252')
        self.assertTrue(t.rows[0][3].startswith('café'))
        out, _ = self.run_recipe(path, 'D1')
        data = self.raw(out)
        self.assertIn('café'.encode('cp1252'), data)
        with self.assertRaises(UnicodeDecodeError):
            data.decode('utf-8')

    def test_d7_does_not_apply_to_a_windows_1252_original(self):
        path = self.write_text('cp7.csv', self.table_text(',', lambda i: f'café {i}'), 'cp1252')
        with self.assertRaises(tw.NotApplicable):
            self.run_recipe(path, 'D7')

    def test_a_utf8_file_keeps_utf8(self):
        path = self.write_text('u.csv', self.table_text(',', lambda i: f'café {i}'))
        self.assertEqual(tw.Table(path).encoding, 'utf-8')
        out, _ = self.run_recipe(path, 'D7')
        self.raw(out).decode('utf-8')


if __name__ == '__main__':
    unittest.main()
