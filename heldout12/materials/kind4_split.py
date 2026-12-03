"""Held-out set 12, part B: the registered split of a kind 4 table (HELDOUT12, "Part B: layer 2", kind 4).

Rows in file order are numbered from 0. A row goes to T when sha256("heldout12:" + row number), read as a big-endian integer, leaves
remainder 0, 1 or 2 when divided by 10 (30%); every other row goes to R. The split depends only on the row number, so it is fixed
before any file is read, and R keeps the file order, so the order drop D is defined as in set 11.

    python3 formula/tabular/corpus/heldout12-tools/kind4_split.py <table file> <out dir> --label <column> [--format csv|arff] [--delimiter ,]

Writes <out dir>/R.csv and T.csv with set 11's writer (`heldout11-tools/b_convert.py`: UTF-8, the same header, standard quoting, the
500 MB converted cap) and prints their row counts and SHA-256 as JSON. A CSV is read with the given delimiter; an ARFF (OpenML's data
file) with set 11's reader, which refuses a sparse ARFF.
"""
import argparse
import csv
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'heldout11-tools'))
import b_convert  # noqa: E402

csv.field_size_limit(1 << 30)
PREFIX = b'heldout12:'


def in_test(row_number):
    """Whether row `row_number` (0 for the first data row) goes to T."""
    return int.from_bytes(hashlib.sha256(PREFIX + str(row_number).encode()).digest(), 'big') % 10 in (0, 1, 2)


def split_rows(rows):
    """(R rows, T rows) of the data rows in file order, each list in file order."""
    r, t = [], []
    for i, row in enumerate(rows):
        (t if in_test(i) else r).append(row)
    return r, t


def read_table(path, fmt, delimiter):
    if fmt == 'arff':
        names, rows = b_convert.read_arff(open(path, 'rb'))
        return names, list(rows)
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader = csv.reader(f, delimiter=delimiter)
        header = next(reader)
        return header, [row for row in reader if row and not (len(row) == 1 and row[0].strip() == '')]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('table')
    ap.add_argument('out')
    ap.add_argument('--label', required=True)
    ap.add_argument('--format', choices=['csv', 'arff'], default='csv')
    ap.add_argument('--delimiter', default=',')
    a = ap.parse_args(argv)
    header, rows = read_table(a.table, a.format, a.delimiter)
    r, t = split_rows(rows)
    print(json.dumps(b_convert.write_pair(a.out, header, r, t, a.label)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
