"""Converts an ARFF file to CSV for the bench: names from @attribute, rows after @data, % comment lines and blank lines left out.

The engine reads delimited text, JSON and JSONL; an ARFF file is converted here before it is scored, and the conversion is
recorded beside the file in benchmarks/datasets/SOURCES.md. Values are kept as written, `?` included. A sparse data row
(`{index value, ...}`) is refused.

Usage: python3 formula/tabular/harness/arff_to_csv.py <in.arff> <out.csv>
"""
import csv
import sys


def split_fields(text, line_no):
    """Splits one ARFF line on commas; a field may be quoted with ' or " (a doubled or backslash-escaped quote stays)."""
    fields, field, quote, i = [], [], None, 0
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == '\\' and i + 1 < len(text):
                field.append(text[i + 1])
                i += 1
            elif ch == quote:
                quote = None
            else:
                field.append(ch)
        elif ch in '\'"' and not field:
            quote = ch
        elif ch == ',':
            fields.append(''.join(field).strip())
            field = []
        else:
            field.append(ch)
        i += 1
    if quote:
        raise ValueError(f'line {line_no}: unterminated quote')
    fields.append(''.join(field).strip())
    return fields


def attribute_name(line, line_no):
    rest = line.split(None, 1)[1].strip()
    if rest[:1] in ('\'', '"'):
        quote = rest[0]
        end = rest.find(quote, 1)
        while end != -1 and rest[end - 1] == '\\':
            end = rest.find(quote, end + 1)
        if end == -1:
            raise ValueError(f'line {line_no}: unterminated attribute name')
        return rest[1:end]
    return rest.split(None, 1)[0]


def convert(lines):
    """Returns (names, rows) from the lines of an ARFF file."""
    names, rows, in_data = [], [], False
    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith('%'):
            continue
        if in_data:
            if line.startswith('{'):
                raise ValueError(f'line {number}: sparse data rows are not supported')
            row = split_fields(line, number)
            if len(row) != len(names):
                raise ValueError(f'line {number}: {len(row)} fields for {len(names)} attributes')
            rows.append(row)
        elif line[:10].lower() == '@attribute':
            names.append(attribute_name(line, number))
        elif line[:5].lower() == '@data':
            in_data = True
    if not in_data:
        raise ValueError('no @data section')
    return names, rows


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding='utf-8', errors='strict', newline=None) as f:
        names, rows = convert(f.read().splitlines())
    with open(sys.argv[2], 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(names)
        writer.writerows(rows)
    print(f'{len(names)} columns, {len(rows)} rows')


if __name__ == '__main__':
    main()
