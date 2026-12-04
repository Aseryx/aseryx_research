"""Held-out set 15: reading the pool in its seeded order (HELDOUT15, "Originals (good tables)").

    python3 -I reading.py show [--n 20]    print the next records of heldout15-reading-order.json that have no decision yet; a record that
                                           fails the file test or was already used is decided at once, with its reason, and not printed
    python3 -I reading.py apply            turn the decisions into candidates in heldout15-candidates.json and append the log
    python3 -I reading.py batch --start T --end T [--note TEXT]   append a batch's start and end to heldout15-reading-log.jsonl
    python3 -I reading.py stop --reason time-box|qualified   append the stop (the time box ended, or 80 originals qualified)

A decision is one line of heldout15-reading-decisions.jsonl, made in the order of the reading order, none skipped:
  {"key": <pool key>, "d": "good"|"none",
   "rule": 1|2,                       rule 1: the record's own sentence; rule 2: the agency's published quality statement
   "s": <index of the quoted sentence among the record's sentences> or "q": <a verbatim sentence of the description>,   (rule 1)
   "statement_url": <the agency's quality statement that covers the table by name or by series>,                         (rule 2)
   "fam": <the dataset family when the title does not give it>, "n": <why, for a record not recorded, or a note>}
A record becomes a candidate only when its decision names the labelling rules, its metadata offers a direct CSV, TSV, JSON, JSONL or ARFF
file (plain or gzip) on a named file host of at most 200 MB, and the rows the metadata states are 500 to 500,000. A benchmark suite or
generator set is not a good table ("d": "none"). Caps: at most 3 candidates per family and 10 per publisher. Reading stops at 80 candidates.

heldout15-reading-log.jsonl holds one JSON object per line, `type` first, with the fields of LOG_FIELDS:
  not_recorded  key, reason, time        a record read and not recorded, with its reason
  recorded      key, id, rule, time      a record that became candidate `id`
  batch         start, end, records_decided, note
  stop          reason, qualified, time
heldout15-candidates.json lists the candidates, each with the fields of CANDIDATE_FIELDS: id, number, title, publisher, source, cap_group,
family, rule, evidence_quote, evidence_url, statement_url, licence, licence_url, direct_file, file_bytes, rows_evidence, dataset_id,
read_key, found_order, note. `number`, the original's draw position for the twin seed, is the candidate's position in the order of
qualification (1 for O-001).
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hosts  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'benchmarks', 'heldout')
MAX_BYTES = 200 * 1024 ** 2
MIN_ROWS, MAX_ROWS = 500, 500_000
SHOWS_ROWS_BYTES = MIN_ROWS * 2048
MAX_CANDIDATES = 80
FAMILY_CAP, PUBLISHER_CAP = 3, 10
FILE_FORMAT = {'CSV', 'TSV', 'JSON', 'JSONL', 'NDJSON', 'ARFF', 'CSV.GZ', 'TSV.GZ', 'JSON.GZ', 'JSONL.GZ'}
FILE_EXT = re.compile(r'\.(csv|tsv|json|jsonl|ndjson|arff)(\.gz)?(\?|$)', re.I)
LOG_FIELDS = {
    'not_recorded': ('type', 'key', 'reason', 'time'),
    'recorded': ('type', 'key', 'id', 'rule', 'time'),
    'batch': ('type', 'start', 'end', 'records_decided', 'note'),
    'stop': ('type', 'reason', 'qualified', 'time'),
}
CANDIDATE_FIELDS = ('id', 'number', 'title', 'publisher', 'source', 'cap_group', 'family', 'rule', 'evidence_quote', 'evidence_url', 'statement_url',
                    'licence', 'licence_url', 'direct_file', 'file_bytes', 'rows_evidence', 'dataset_id', 'read_key', 'found_order', 'note')


def validate_log_entry(e):
    """The problems of one log entry (an empty list when it has exactly the fields of its type)."""
    want = LOG_FIELDS.get(e.get('type'))
    if want is None:
        return [f"unknown type {e.get('type')!r}"]
    problems = [f'missing {k}' for k in want if k not in e] + [f'unexpected {k}' for k in e if k not in want]
    return problems


def load(name):
    return json.load(open(os.path.join(OUT, name)))


def jsonl(name):
    path = os.path.join(OUT, name)
    return [json.loads(x) for x in open(path)] if os.path.exists(path) else []


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')


def log_append(entry):
    problems = validate_log_entry(entry)
    if problems:
        raise ValueError(f'log entry {entry}: ' + ', '.join(problems))
    with open(os.path.join(OUT, 'heldout15-reading-log.jsonl'), 'a') as f:
        f.write(json.dumps(entry, ensure_ascii=False) + '\n')


def decisions():
    out = {}
    for d in jsonl('heldout15-reading-decisions.jsonl'):
        out[d['key']] = d
    return list(out.values())


def logged_keys():
    return {e['key'] for e in jsonl('heldout15-reading-log.jsonl') if e.get('type') in ('not_recorded', 'recorded')}


def norm(text):
    return re.sub(r'[^a-z0-9]+', ' ', (text or '').lower()).strip()


def family(r):
    t = re.sub(r'[^a-z ]', ' ', re.sub(r'\d+', '', (r['title'] or '').lower()))
    return f"{r['source']}:{' '.join(t.split()[:5])}"


def used_names():
    """Ids and normalised titles of every dataset in the candidate, draw and final lists of sets 1 to 14, the corpus, the stage 4 tables and SOURCES.md."""
    ids, titles, text = set(), set(), ''
    research = os.path.join(ROOT, '..', 'aseryx_research')
    lists = []
    for base in (OUT, os.path.join(research, 'heldout*', 'materials')):
        for kind in ('candidates', 'tables-candidates', 'final', 'draw'):
            lists += glob.glob(os.path.join(base, f'heldout*-{kind}.json'))
    for f in sorted(lists):
        if os.path.basename(f).startswith('heldout15-'):
            continue
        try:
            data = json.load(open(f))
        except ValueError:
            continue
        for c in data if isinstance(data, list) else data.get('candidates', data.get('files', [])):
            if isinstance(c, dict):
                for k in ('dataset_id', 'id', 'read_key'):
                    if c.get(k):
                        ids.add(str(c[k]).lower())
                for k in ('title', 'name'):
                    if c.get(k):
                        titles.add(norm(c[k]))
    for f in glob.glob(os.path.join(ROOT, 'formula', 'tabular', 'corpus', '*.json')) + [os.path.join(ROOT, 'benchmarks', 'datasets', 'SOURCES.md')] \
            + [p for p in glob.glob(os.path.join(OUT, 'HELDOUT*.md')) if not p.endswith('HELDOUT15.md')]:
        try:
            text += open(f).read().lower() + '\n'
        except OSError:
            pass
    return ids, titles, text


def used(r, names):
    ids, titles, text = names
    rid = str(r['id']).lower()
    if rid in ids:
        return 'id in a candidate or draw list'
    if norm(r['title']) in titles and len(norm(r['title'])) > 12:
        return 'title in a candidate or draw list'
    if len(rid) >= 8 and rid in text:
        return 'id named in SOURCES.md, a corpus record or a registration'
    return None


def stated_rows(r):
    m = re.search(r'(\d[\d,\.]*)\s+(rows|records|observations|entries)\b', ' '.join(r.get('sentences') or []), re.I)
    if m:
        try:
            return int(re.sub(r'[,\.]', '', m.group(1)))
        except ValueError:
            return None
    return None


def file_evidence(r):
    """(file url, reason when no file qualifies, rows text, rows reason, size in bytes)."""
    best = None
    for x in r.get('resources') or []:
        fmt = (x.get('format') or '').upper().replace('.', '')
        url, name = x.get('url') or '', x.get('name') or ''
        if (fmt in FILE_FORMAT or FILE_EXT.search(url) or FILE_EXT.search(name)) and url.startswith('https://'):
            best = x
            if hosts.file_allowed(url):
                break
    if not best:
        listed = ', '.join(sorted({(x.get('format') or '?').upper() for x in r.get('resources') or []})) or 'none'
        return None, f'no direct CSV, TSV, JSON, JSONL or ARFF file listed (formats listed: {listed})', None, None, None
    url = best['url']
    if not hosts.file_allowed(url):
        return url, f'the file is on a host that is not named: {hosts.host_of(url)}', None, None, None
    try:
        size = int(best['size']) if best.get('size') not in (None, '') else None
    except (TypeError, ValueError):
        size = None
    if size is not None and size > MAX_BYTES:
        return url, f'the file is larger than 200 MB ({size} bytes)', None, None, size
    rows = stated_rows(r)
    if rows is not None and rows > MAX_ROWS:
        return url, None, None, f'over {MAX_ROWS} rows (the record names {rows})', size
    if rows is not None and rows < MIN_ROWS:
        return url, None, None, f'under {MIN_ROWS} rows (the record names {rows})', size
    if rows is not None:
        return url, None, f'{rows} rows named in the record', None, size
    if size is not None and size >= SHOWS_ROWS_BYTES:
        return url, None, f'{size} bytes show at least {MIN_ROWS} rows', None, size
    return url, None, f'rows not shown; the {MIN_ROWS}-row minimum is checked at download', None, size


def auto_decide(k, reason):
    with open(os.path.join(OUT, 'heldout15-reading-decisions.jsonl'), 'a') as f:
        f.write(json.dumps({'key': k, 'd': 'none', 'auto': reason}) + '\n')


def show(n):
    pool = {r['key']: r for r in load('heldout15-reading-pool.json')}
    order = load('heldout15-reading-order.json')['order']
    done = {d['key'] for d in decisions()}
    names = used_names()
    shown = auto = 0
    for i, k in enumerate(order):
        if k in done:
            continue
        r = pool[k]
        flag = used(r, names)
        file, why, rows, rows_why, _ = file_evidence(r)
        if flag:
            auto_decide(k, f'excluded: already used ({flag})')
            auto += 1
            continue
        if why or rows_why:
            auto_decide(k, why or rows_why)
            auto += 1
            continue
        print(f"[{i}] {k} | {(r['title'] or '')[:70]} | {(r['publisher'] or '')[:28]} | {str(r['licence'])[:30]} | {','.join(r['tags'])}")
        for j, s in enumerate(r['sentences'][:3]):
            print(f'   {j}> {s[:330]}')
        if r['role'] == 'agency':
            print(f"   agency table: read it against the agency's published quality statement (licence evidence: {r.get('licence_url')})")
        print(f"   file: {file}" + (f' | rows: {rows}' if rows else ''))
        shown += 1
        if shown == n:
            break
    print(f'(decided at once by the file test or as used: {auto})')


def apply():
    pool = {r['key']: r for r in load('heldout15-reading-pool.json')}
    path = os.path.join(OUT, 'heldout15-candidates.json')
    cands = json.load(open(path)) if os.path.exists(path) else []
    have = {c['read_key'] for c in cands}
    logged = logged_keys()
    names = used_names()
    position = {k: i for i, k in enumerate(load('heldout15-reading-order.json')['order'])}
    counts = collections.Counter()
    caps = collections.Counter()
    for c in cands:
        counts[c['family']] += 1
        caps[c['cap_group']] += 1
    for d in sorted((d for d in decisions() if d['key'] in position), key=lambda d: position[d['key']]):
        if d['key'] in have or d['key'] in logged:
            continue
        r = pool[d['key']]
        reason = None
        if d.get('auto'):
            reason = d['auto']
        elif d['d'] == 'none':
            reason = 'read against the labelling rules: ' + (d.get('n') or 'no sentence qualifies')
        elif d.get('rule') not in (1, 2) or (d['rule'] == 2 and not d.get('statement_url')) or (d['rule'] == 1 and 's' not in d and 'q' not in d):
            reason = 'the decision does not name its rule, its sentence or its quality statement'
        else:
            file, why, rows, rows_why, size = file_evidence(r)
            fam = d.get('fam') or family(r)
            publisher = r['publisher'] or 'unknown'
            group = f"{r['source']}:{publisher.lower()}"[:80]
            if len(cands) >= MAX_CANDIDATES:
                reason = f'stop: {MAX_CANDIDATES} originals have qualified'
            elif used(r, names):
                reason = f'excluded: already used ({used(r, names)})'
            elif why or rows_why:
                reason = why or rows_why
            elif counts[fam] >= FAMILY_CAP:
                reason = f'cap: {FAMILY_CAP} tables of the family {fam} are already recorded'
            elif caps[group] >= PUBLISHER_CAP:
                reason = f'cap: {PUBLISHER_CAP} tables of the publisher {publisher} are already recorded'
        if reason:
            log_append({'type': 'not_recorded', 'key': d['key'], 'reason': reason, 'time': now()})
            continue
        number = len(cands) + 1
        counts[fam] += 1
        caps[group] += 1
        cands.append({
            'id': f'O-{number:03d}', 'number': number, 'title': r['title'], 'publisher': publisher, 'source': r['source'], 'cap_group': group, 'family': fam,
            'rule': d['rule'], 'evidence_quote': (d['q'] if d.get('q') else r['sentences'][d['s']]) if d['rule'] == 1 else None, 'evidence_url': r['url'],
            'statement_url': d.get('statement_url') if d['rule'] == 2 else None, 'licence': str(r['licence']), 'licence_url': r.get('licence_url'),
            'direct_file': file, 'file_bytes': size, 'rows_evidence': rows, 'dataset_id': r['id'], 'read_key': d['key'], 'found_order': number,
            'note': d.get('n'),
        })
        log_append({'type': 'recorded', 'key': d['key'], 'id': f'O-{number:03d}', 'rule': d['rule'], 'time': now()})
    json.dump(cands, open(path, 'w'), indent=1, ensure_ascii=False)
    open(path, 'a').write('\n')
    print('read', len([d for d in decisions() if d['key'] in position]), '| qualified', len(cands), dict(collections.Counter(c['rule'] for c in cands)))


def batch(start, end, note):
    log_append({'type': 'batch', 'start': start, 'end': end, 'records_decided': len(decisions()), 'note': note or ''})


def stop(reason):
    cands = json.load(open(os.path.join(OUT, 'heldout15-candidates.json'))) if os.path.exists(os.path.join(OUT, 'heldout15-candidates.json')) else []
    log_append({'type': 'stop', 'reason': reason, 'qualified': len(cands), 'time': now()})


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['show', 'apply', 'batch', 'stop'])
    ap.add_argument('--n', type=int, default=20)
    ap.add_argument('--start')
    ap.add_argument('--end')
    ap.add_argument('--note')
    ap.add_argument('--reason', choices=['time-box', 'qualified'])
    a = ap.parse_args()
    if a.cmd == 'stop' and not a.reason:
        ap.error('stop needs --reason')
    if a.cmd == 'show':
        show(a.n)
    elif a.cmd == 'apply':
        apply()
    elif a.cmd == 'batch':
        batch(a.start, a.end, a.note)
    else:
        stop(a.reason)
