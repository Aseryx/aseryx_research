"""Held-out set 15, matched pairs: the variants of an original with one recipe, D1 to D13, at one rate.

    python3 -I formula/tabular/corpus/heldout15-tools/twins.py ORIGINAL --number N --recipe D1..D13 --rate-index 0|1|2 --out VARIANT
        [--report REPORT.json]

Standard library only. A table is read from CSV, TSV, JSON (an array of flat objects) or JSONL and written in the same format.

Seed and nesting. The seed is `number * 100 + recipe * 10`; the rate does not enter it. For one original and one recipe the
generator draws one target column and one order of cells (or rows), sized for the highest rate, and a rate takes the first
`round(rate * n)` entries of that order. Every other random choice (the partner row of a D12 repeat, the code of a D13 cell) is
drawn once per entry of the order. So a variant at a higher rate holds every change of the variant at a lower rate, with the same
value in the same place, and adds more. The target column is the same at every rate.

Reader and writer. A CSV file's delimiter is the one of comma, semicolon, tab and pipe that occurs most often in its header line
(a tab-separated file named .csv is read as one); a file that is not valid UTF-8 is read as Windows-1252. A variant is written in its
original's delimiter, encoding, byte order mark and line ending. D7 writes U+FFFD, which Windows-1252 cannot hold, so it does not
apply to a Windows-1252 original.

Report. Alongside each variant the generator reports the seed, the recipe, the rate, the target columns, the cells and rows it
changed and the burden: the share of cells that differ from the original, or the share of rows added (D4, D11, D12) or broken (D5).
A recipe that does not apply to the original exits with status 3 and says why. Deterministic: the same original, number, recipe
and rate index give the same bytes.
"""
import argparse
import csv
import io
import json
import random
import re
import sys
from decimal import Decimal, InvalidOperation

RATES = (0.05, 0.15, 0.30)
RECIPES = tuple(f'D{i}' for i in range(1, 14))
CODES = ('n/a', '-', '..', 'x', 'suppressed')
MIN_NONBLANK = 100
SEPARATORS = (',', ';', '\t', '|')
csv.field_size_limit(1 << 30)


class NotApplicable(Exception):
    pass


def seed_of(number, recipe):
    return number * 100 + int(recipe[1:]) * 10


def count(rate, n):
    return round(rate * n)


def number_of(text):
    t = text.strip()
    if not t:
        return None
    try:
        x = Decimal(t)
    except InvalidOperation:
        return None
    return x if x.is_finite() else None


class Table:
    """The cells of a table as text, and the way to write them back in the original's format."""

    def __init__(self, path):
        with open(path, 'rb') as f:
            raw = f.read()
        self.ext = path.rsplit('.', 1)[-1].lower()
        self.bom = raw.startswith(b'\xef\xbb\xbf')
        try:
            text = raw.decode('utf-8-sig')
            self.encoding = 'utf-8'
        except UnicodeDecodeError:
            text = raw.decode('cp1252')
            self.encoding = 'cp1252'
        self.newline = '\r\n' if '\r\n' in text[:5000] else '\n'
        self.source_values = None
        if self.ext in ('json', 'jsonl'):
            records = json.loads(text) if self.ext == 'json' else [json.loads(x) for x in text.splitlines() if x.strip()]
            self.columns = list(records[0].keys())
            if any(list(r.keys()) != self.columns for r in records):
                raise ValueError('records differ in keys')
            self.source_values = [[r[c] for c in self.columns] for r in records]
            self.rows = [[self.to_text(v) for v in row] for row in self.source_values]
        else:
            first = text.split('\n', 1)[0]
            self.sep = '\t' if self.ext == 'tsv' else max(SEPARATORS, key=lambda sep: (first.count(sep), -SEPARATORS.index(sep)))
            parsed = list(csv.reader(io.StringIO(text, newline=''), delimiter=self.sep))
            self.columns = parsed[0]
            self.rows = [r for r in parsed[1:] if r and not (len(r) == 1 and r[0].strip() == '')]
            if any(len(r) != len(self.columns) for r in self.rows):
                raise ValueError('rows differ in field count')
        self.width = len(self.columns)
        self._numeric = {}

    @staticmethod
    def to_text(v):
        if v is None:
            return ''
        if isinstance(v, bool):
            return 'true' if v else 'false'
        if isinstance(v, (int, float)):
            return repr(v) if isinstance(v, float) else str(v)
        if isinstance(v, str):
            return v
        raise ValueError('nested value: variants are made from flat tables only')

    def column(self, j):
        return [r[j] for r in self.rows]

    def nonblank(self, j):
        return [i for i, r in enumerate(self.rows) if r[j].strip() != '']

    def is_numeric(self, j):
        if j not in self._numeric:
            idx = self.nonblank(j)
            self._numeric[j] = bool(idx) and all(number_of(self.rows[i][j]) is not None for i in idx)
        return self._numeric[j]

    def is_key(self, j):
        col = self.column(j)
        return all(v.strip() != '' for v in col) and len(set(col)) == len(col)

    def json_value(self, text, original):
        if text == original[0]:
            return original[1]
        if text == '':
            return None
        if re.fullmatch(r'-?(0|[1-9][0-9]{0,14})', text):
            return int(text)
        d = number_of(text)
        if d is not None and repr(float(d)) == text:
            return float(d)
        return text

    def write(self, path, rows, broken):
        """`rows` is a list of (cells, source_index); `broken` maps an output position to 'drop_last' or 'cut'."""
        out = []
        if self.ext in ('json', 'jsonl'):
            for pos, (cells, src) in enumerate(rows):
                vals = [self.json_value(cells[j], (self.rows[src][j], self.source_values[src][j])) for j in range(len(cells))]
                rec = dict(zip(self.columns, vals))
                mode = broken.get(pos)
                if mode == 'cut':
                    line = json.dumps(rec, ensure_ascii=False)
                    out.append(line[: len(line) // 2])
                elif mode == 'drop_last':
                    rec.pop(self.columns[-1])
                    out.append(json.dumps(rec, ensure_ascii=False))
                else:
                    out.append(json.dumps(rec, ensure_ascii=False))
            data = ('[' + ',\n'.join(out) + ']\n') if self.ext == 'json' else (self.newline.join(out) + self.newline)
        else:
            buf = io.StringIO(newline='')
            w = csv.writer(buf, delimiter=self.sep, lineterminator=self.newline)
            w.writerow(self.columns)
            for pos, (cells, _src) in enumerate(rows):
                w.writerow(cells[:-1] if broken.get(pos) else cells)
            data = buf.getvalue()
        with open(path, 'wb') as f:
            f.write((b'\xef\xbb\xbf' if self.bom else b'') + data.encode(self.encoding))


def eligible_columns(t, recipe):
    """The columns a column recipe can take as target, in file order."""
    cols = range(t.width)
    if recipe == 'D1':
        return [j for j in cols if len(t.nonblank(j)) >= MIN_NONBLANK]
    if recipe in ('D2', 'D6'):
        numeric = [j for j in cols if t.is_numeric(j)]
        text = [j for j in cols if not t.is_numeric(j) and t.nonblank(j)]
        if recipe == 'D2':
            return numeric if len(numeric) >= 2 else []
        return [j for j in cols if (j in numeric and len(numeric) >= 2) or (j in text and len(text) >= 2)]
    if recipe in ('D3', 'D8'):
        return [j for j in cols if t.is_numeric(j)]
    if recipe == 'D7':
        if t.encoding != 'utf-8':
            raise NotApplicable('D7: a Windows-1252 original cannot hold U+FFFD')
        return [j for j in cols if not t.is_numeric(j) and len(t.nonblank(j)) >= MIN_NONBLANK]
    if recipe == 'D12':
        return [j for j in cols if t.is_key(j)]
    if recipe == 'D13':
        return [j for j in cols if t.is_numeric(j) and not t.is_key(j)]
    return []


def pick(columns, rng, recipe):
    """The target column: the first eligible column of a seeded order of the columns."""
    if not columns:
        raise NotApplicable(f'{recipe}: no column it applies to')
    order = list(columns)
    rng.shuffle(order)
    return order[0]


def draw(rng, population, n):
    """The order of entries for every rate: a seeded sample sized for the highest rate. A rate takes a prefix of it."""
    return rng.sample(population, min(count(max(RATES), n), len(population)))


def next_in(columns, j):
    after = [c for c in columns if c > j]
    return after[0] if after else [c for c in columns if c != j][0]


def times_thousand(text):
    d = Decimal(text.strip()) * 1000
    s = format(d, 'f')
    return s.rstrip('0').rstrip('.') if '.' in s else s


def plus_one(text):
    d = Decimal(text.strip()) + 1
    s = format(d, 'f')
    return s.rstrip('0').rstrip('.') if '.' in s else s


def build(t, recipe, rate, seed):
    """Returns (rows, broken, report, touched): rows are (cells, source index) in output order.

    `touched` is the set of (row, column) cells a cell recipe changed, or the set of source rows a row recipe copied or broke.
    """
    rng = random.Random(seed)
    n_rows = len(t.rows)
    cells = [list(r) for r in t.rows]
    changed = set()
    touched = changed
    report = {'recipe': recipe, 'rate': rate, 'seed': seed, 'target': None, 'second': None}
    rows_added = rows_broken = 0
    broken = {}
    extra = {}

    def take(order, n=n_rows):
        return order[: min(count(rate, n), len(order))]

    j = None
    if recipe in ('D1', 'D2', 'D3', 'D6', 'D7', 'D8', 'D12', 'D13'):
        j = pick(eligible_columns(t, recipe), rng, recipe)
        report['target'] = t.columns[j]
    if recipe == 'D1':
        for i in take(draw(rng, t.nonblank(j), n_rows)):
            cells[i][j] = ''
            changed.add((i, j))
    elif recipe in ('D2', 'D3'):
        k = next_in(eligible_columns(t, 'D2'), j) if recipe == 'D2' else j
        if recipe == 'D2':
            report['second'] = t.columns[k]
        key = lambda i: (number_of(t.rows[i][k]) is None, -(number_of(t.rows[i][k]) or 0), i)
        ranked = [i for i in sorted(range(n_rows), key=key) if t.rows[i][j].strip() != '']
        for i in take(ranked):
            cells[i][j] = ''
            changed.add((i, j))
    elif recipe == 'D4':
        picked = take(draw(rng, range(n_rows), n_rows))
        for i in sorted(picked):
            extra[i] = [list(t.rows[i])]
        rows_added = len(picked)
        touched = set(picked)
    elif recipe == 'D5':
        picked = sorted(take(draw(rng, range(n_rows), n_rows)))
        rows_broken = len(picked)
        out = [(cells[i], i) for i in range(n_rows)]
        mode = 'cut' if t.ext == 'jsonl' else 'drop_last'
        broken = {pos: mode for pos in picked}
        report.update(rows_broken=rows_broken, burden=rows_broken / n_rows if n_rows else 0.0, changed_cells=0, rows_added=0)
        return out, broken, report, set(picked)
    elif recipe == 'D6':
        same = [c for c in eligible_columns(t, 'D6') if t.is_numeric(c) == t.is_numeric(j)]
        k = next_in(same, j)
        report['second'] = t.columns[k]
        for i in take(draw(rng, range(n_rows), n_rows)):
            if cells[i][j] != cells[i][k]:
                cells[i][j], cells[i][k] = cells[i][k], cells[i][j]
                changed.update({(i, j), (i, k)})
    elif recipe == 'D7':
        cand = [i for i in t.nonblank(j) if len(t.rows[i][j]) >= 2]
        for i in take(draw(rng, cand, n_rows)):
            v = t.rows[i][j]
            cells[i][j] = '�' + v[1:-1] + v[-1].encode('utf-8').decode('latin-1')
            changed.add((i, j))
    elif recipe == 'D8':
        for i in take(draw(rng, t.nonblank(j), n_rows)):
            new = times_thousand(t.rows[i][j])
            if new != cells[i][j]:
                cells[i][j] = new
                changed.add((i, j))
    elif recipe == 'D9':
        total = n_rows * t.width
        for x in take(draw(rng, range(total), total), total):
            i, jj = divmod(x, t.width)
            if cells[i][jj] != '?':
                cells[i][jj] = '?'
                changed.add((i, jj))
    elif recipe == 'D10':
        numeric = [jj for jj in range(t.width) if t.is_numeric(jj)]
        if not numeric:
            raise NotApplicable('D10: no numeric column')
        total = n_rows * len(numeric)
        for x in take(draw(rng, range(total), total), total):
            jj, i = numeric[x // n_rows], x % n_rows
            if cells[i][jj] != 'n/a':
                cells[i][jj] = 'n/a'
                changed.add((i, jj))
    elif recipe == 'D11':
        if t.width < 2:
            raise NotApplicable('D11: fewer than 2 columns')
        col = pick(range(t.width), rng, recipe)
        picked = take(draw(rng, range(n_rows), n_rows))
        for i in sorted(picked):
            row = list(t.rows[i])
            row[col] = plus_one(row[col]) if number_of(row[col]) is not None else row[col] + 'x'
            extra[i] = [row]
        rows_added = len(picked)
        touched = set(picked)
        report['edited_column'] = t.columns[col]
    elif recipe == 'D12':
        if n_rows < 2:
            raise NotApplicable('D12: fewer than 2 rows')
        order = draw(rng, range(n_rows), n_rows)
        partners = []
        for i in order:
            p = rng.randrange(n_rows - 1)
            partners.append(p + (p >= i))
        k = len(take(order))
        for i, p in zip(order[:k], partners[:k]):
            row = list(t.rows[i])
            row[j] = t.rows[p][j]
            extra.setdefault(p, []).append(row)
        rows_added = k
        touched = set(order[:k])
    elif recipe == 'D13':
        order = draw(rng, range(n_rows), n_rows)
        codes = [rng.choice(CODES) for _ in order]
        for i, code in zip(take(order), codes):
            if cells[i][j] != code:
                cells[i][j] = code
                changed.add((i, j))
    else:
        raise ValueError(f'unknown recipe {recipe}')
    out = []
    for i in range(n_rows):
        out.append((cells[i], i))
        for row in extra.get(i, []):
            out.append((row, i))
    row_recipe = recipe in ('D4', 'D11', 'D12')
    cell_total = n_rows * t.width
    report.update(changed_cells=len(changed) if not row_recipe else 0, rows_added=rows_added, rows_broken=rows_broken,
                  burden=(rows_added / n_rows if row_recipe else len(changed) / cell_total) if n_rows else 0.0)
    return out, broken, report, touched


def make(original, number, recipe, rate_index, out_path, report_path=None):
    t = Table(original)
    seed = seed_of(number, recipe)
    rows, broken, report, _touched = build(t, recipe, RATES[rate_index], seed)
    t.write(out_path, rows, broken)
    report.update(original=original, number=number, rate_index=rate_index, original_rows=len(t.rows), rows=len(rows))
    if report_path:
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=1)
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('original')
    ap.add_argument('--number', type=int, required=True)
    ap.add_argument('--recipe', required=True, choices=RECIPES)
    ap.add_argument('--rate-index', type=int, required=True, choices=range(len(RATES)))
    ap.add_argument('--out', required=True)
    ap.add_argument('--report')
    a = ap.parse_args()
    try:
        r = make(a.original, a.number, a.recipe, a.rate_index, a.out, a.report)
    except NotApplicable as e:
        print(f'not applicable: {e}', file=sys.stderr)
        return 3
    print(json.dumps({k: r[k] for k in ('recipe', 'rate', 'seed', 'burden', 'changed_cells', 'rows_added', 'rows_broken')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
