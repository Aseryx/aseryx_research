"""Held-out set 15: one step of the catalogue walk. Reads catalogue metadata only: no file and no row of any table.

    python3 -I formula/tabular/corpus/heldout15-tools/walk.py SOURCE "QUERY" --out DIR     a repository's own search
    python3 -I formula/tabular/corpus/heldout15-tools/walk.py SOURCE --listing --out DIR   an agency's table listing

SOURCES holds the five repositories (Harvard Dataverse, Dryad, figshare, PANGAEA, Zenodo) and the four agencies (Eurostat, Statistics
Norway, Statistics Sweden, Statistics Denmark) of HELDOUT15. A repository is searched with each of QUERIES: the first 50 results in the
repository's own order. For Dataverse, Dryad and figshare, whose search results carry no licence and no file list, one record request per
result whose description holds a validation sentence reads the licence and the files; both are metadata. An agency is read as its whole
table listing, in its own order, with the agency's licence from its own metadata (PxWebApi `config`) or its published licence statement,
whose address is kept with the record.

Every request goes to a catalogue host of `benchmarks/heldout/heldout15-storage-hosts.json` (`hosts.py`) and a redirect to any other
host stops the request. The raw records go to DIR/<source>/<query>.json (DIR/<source>/listing.json for an agency); the counts go to
DIR/walk-log.jsonl with the fields source, query, read, with_hit, details, time and, for a refused request, a challenge page or a timeout,
error. A failed step is a result of the walk. Whether a record is read is decided by `pool.py`; whether it qualifies, by reading its quoted
sentence against the labelling rules, not by this script.

The request and response shapes are those of each service's public API documentation. They have not been run against the live services:
a repair of a parser after publication is published as a dated clarification before the reading starts.
"""
import argparse
import datetime
import fcntl
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hosts  # noqa: E402

UA = 'aseryx-benchmarks-heldout15 metadata walk'
LIMIT = 50
QUERIES = ('validated', 'verified', 'quality assured', 'audited', 'curated')
DETAIL_PAUSE = 1.0

SOURCES = {
    'dataverse.harvard.edu': {'kind': 'dataverse', 'role': 'repository', 'base': 'https://dataverse.harvard.edu'},
    'datadryad.org': {'kind': 'dryad', 'role': 'repository', 'base': 'https://datadryad.org'},
    'figshare.com': {'kind': 'figshare', 'role': 'repository', 'base': 'https://api.figshare.com'},
    'pangaea.de': {'kind': 'pangaea', 'role': 'repository', 'base': 'https://ws.pangaea.de'},
    'zenodo.org': {'kind': 'zenodo', 'role': 'repository', 'base': 'https://zenodo.org'},
    'eurostat': {'kind': 'eurostat', 'role': 'agency', 'base': 'https://ec.europa.eu/eurostat/api/dissemination/catalogue/toc/txt?lang=en',
                 'publisher': 'Eurostat', 'licence': 'CC BY 4.0', 'licence_url': 'https://ec.europa.eu/eurostat/about-us/policies/copyright'},
    'ssb.no': {'kind': 'pxweb', 'role': 'agency', 'base': 'https://data.ssb.no/api/pxwebapi/v2', 'publisher': 'Statistics Norway'},
    'scb.se': {'kind': 'pxweb', 'role': 'agency', 'base': 'https://statistikdatabasen.scb.se/api/v2', 'publisher': 'Statistics Sweden'},
    'statbank.dk': {'kind': 'statbank', 'role': 'agency', 'base': 'https://api.statbank.dk/v1', 'publisher': 'Statistics Denmark',
                    'licence': 'CC BY 4.0', 'licence_url': 'https://www.dst.dk/en/OmDS/strategi-og-kvalitet/datadeling'},
}

FILE_FORMATS = {'CSV', 'TSV', 'JSON', 'JSONL', 'NDJSON', 'ARFF'}
EXT = re.compile(r'\.(csv|tsv|json|jsonl|ndjson|arff)(\.gz)?(\?|$)', re.I)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')


class Checked(urllib.request.HTTPRedirectHandler):
    """A redirect of a catalogue request to a host that is not a catalogue host stops the request."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        hosts.check_catalogue(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url, body=None):
    """The JSON answer of a catalogue request (a POST when `body` is given); a request-rate answer is waited out and asked again."""
    hosts.check_catalogue(url)
    data = json.dumps(body).encode() if body is not None else None
    headers = {'User-Agent': UA, 'Accept': 'application/json', **({'Content-Type': 'application/json'} if body is not None else {})}
    opener = urllib.request.build_opener(Checked)
    for wait in (30, 60, 120, None):
        req = urllib.request.Request(url, data=data, headers=headers)
        try:
            with opener.open(req, timeout=60) as r:
                raw = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait is None:
                raise
            time.sleep(wait)
    try:
        return json.loads(raw)
    except ValueError:
        raise ValueError('the answer is not JSON (a challenge or error page): ' + re.sub(r'\s+', ' ', raw[:80].decode('utf-8', 'replace')))


def text_get(url):
    hosts.check_catalogue(url)
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.build_opener(Checked).open(req, timeout=120) as r:
        return r.read().decode('utf-8')


def fmt_of(name, content_type=''):
    m = EXT.search(name or '')
    if m:
        return m.group(1).upper()
    ct = (content_type or '').lower()
    return {'text/csv': 'CSV', 'text/tab-separated-values': 'TSV', 'application/json': 'JSON'}.get(ct, '')


def record(source, **kw):
    base = {'source': source, 'role': SOURCES[source]['role'], 'id': None, 'title': None, 'url': None, 'publisher': None, 'licence': None,
            'columns': None, 'description': '', 'formats': [], 'resources': [], 'detail': False}
    base.update(kw)
    return base


def resource(url, size=None, name=None, fmt=None):
    return {'format': fmt or fmt_of(name or url), 'url': url, 'size': size, 'name': name}


# ---- parsers: one per service, from the JSON the service answers; they read no network ----

def parse_dataverse_search(payload, base):
    out = []
    for r in (payload.get('data') or {}).get('items', []):
        if r.get('type', 'dataset') != 'dataset':
            continue
        out.append(record('dataverse.harvard.edu', id=r.get('global_id'), title=r.get('name'), url=r.get('url'),
                          publisher=r.get('name_of_dataverse') or r.get('publisher'), description=r.get('description') or '',
                          extra={'file_count': r.get('fileCount'), 'published_at': r.get('published_at')}))
    return out


def dataverse_detail_url(rec, base):
    return f"{base}/api/datasets/:persistentId/versions/:latest-published?persistentId={urllib.parse.quote(rec['id'], safe='')}"


def parse_dataverse_detail(payload, rec, base):
    data = payload.get('data') or {}
    lic = data.get('license')
    if isinstance(lic, dict):
        rec['licence'] = ' '.join(x for x in (lic.get('name'), lic.get('uri')) if x) or None
    elif lic:
        rec['licence'] = str(lic)
    elif data.get('termsOfUse'):
        rec['licence'] = re.sub(r'<[^>]+>', ' ', data['termsOfUse']).strip()
    res = []
    for f in data.get('files') or []:
        df = f.get('dataFile') or {}
        name = df.get('filename') or f.get('label')
        if df.get('id') is not None:
            res.append(resource(f"{base}/api/access/datafile/{df['id']}", df.get('filesize'), name, fmt_of(name, df.get('contentType'))))
    rec['resources'], rec['formats'], rec['detail'] = res, sorted({x['format'] for x in res if x['format']}), True


def parse_dryad_search(payload, base):
    out = []
    for r in ((payload.get('_embedded') or {}).get('stash:datasets')) or []:
        links = r.get('_links') or {}
        out.append(record('datadryad.org', id=r.get('identifier'), title=r.get('title'),
                          url=f"https://doi.org/{str(r['identifier']).replace('doi:', '')}" if r.get('identifier') else None,
                          publisher=', '.join(f"{a.get('firstName', '')} {a.get('lastName', '')}".strip() for a in (r.get('authors') or [])[:2]) or None,
                          licence=r.get('license'), description=r.get('abstract') or '',
                          extra={'versions_href': (links.get('stash:versions') or {}).get('href'), 'storage_size': r.get('storageSize')}))
    return out


def dryad_versions_url(rec, base):
    return f"{base}/api/v2/datasets/{urllib.parse.quote(rec['id'], safe='')}/versions"


def dryad_files_url(versions_payload, base):
    versions = ((versions_payload.get('_embedded') or {}).get('stash:versions')) or []
    if not versions:
        return None
    href = ((versions[-1].get('_links') or {}).get('stash:files') or {}).get('href')
    return base + href if href and href.startswith('/') else href


def parse_dryad_files(payload, rec, base):
    res = []
    for f in ((payload.get('_embedded') or {}).get('stash:files')) or []:
        href = ((f.get('_links') or {}).get('stash:download') or {}).get('href')
        if href:
            res.append(resource(base + href if href.startswith('/') else href, f.get('size'), f.get('path'), fmt_of(f.get('path'), f.get('mimeType'))))
    rec['resources'], rec['formats'], rec['detail'] = res, sorted({x['format'] for x in res if x['format']}), True


def parse_figshare_search(payload, base):
    out = []
    for r in payload if isinstance(payload, list) else []:
        out.append(record('figshare.com', id=str(r.get('id')), title=r.get('title'), url=r.get('url_public_html') or r.get('doi'),
                          extra={'doi': r.get('doi'), 'published_date': r.get('published_date')}))
    return out


def figshare_detail_url(rec, base):
    return f"{base}/v2/articles/{rec['id']}"


def parse_figshare_detail(payload, rec, base):
    rec['description'] = payload.get('description') or ''
    lic = payload.get('license') or {}
    rec['licence'] = ' '.join(x for x in (lic.get('name'), lic.get('url')) if x) or None
    rec['publisher'] = ', '.join(a.get('full_name', '') for a in (payload.get('authors') or [])[:2]) or None
    res = [resource(f['download_url'], f.get('size'), f.get('name'), fmt_of(f.get('name'), f.get('mimetype'))) for f in payload.get('files') or [] if f.get('download_url')]
    rec['resources'], rec['formats'], rec['detail'] = res, sorted({x['format'] for x in res if x['format']}), True


def pangaea_query(query):
    return {'query': {'query_string': {'query': query}}, 'from': 0, 'size': LIMIT}


def parse_pangaea_search(payload, base):
    out = []
    first = lambda src, *keys: next((src[k] for k in keys if src.get(k)), None)
    for hit in ((payload.get('hits') or {}).get('hits')) or []:
        src = hit.get('_source') or {}
        uri = first(src, 'URI', 'doi', 'uri') or ''
        doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', uri)
        title = first(src, 'citation_title', 'title')
        text = first(src, 'abstract', 'citation_abstract', 'description') or ''
        if isinstance(text, list):
            text = ' '.join(map(str, text))
        lic = first(src, 'license', 'licence', 'internal-license')
        pid = doi.rsplit('PANGAEA.', 1)[-1] if 'PANGAEA.' in doi else None
        out.append(record('pangaea.de', id=doi or hit.get('_id'), title=title if isinstance(title, str) else None, url=uri or None,
                          publisher=first(src, 'citation_publisher', 'publisher'), licence=str(lic) if lic else None, description=text,
                          formats=['TSV'] if pid else [],
                          resources=[resource(f'https://doi.pangaea.de/10.1594/PANGAEA.{pid}?format=textfile', None, f'PANGAEA.{pid}.tab', 'TSV')] if pid else [],
                          detail=True))
    return out


def parse_zenodo_search(payload, base):
    out = []
    for r in ((payload.get('hits') or {}).get('hits')) or []:
        m = r.get('metadata') or {}
        files = r.get('files') or []
        out.append(record('zenodo.org', id=str(r.get('id')), title=m.get('title'), url=(r.get('links') or {}).get('self_html'),
                          publisher=', '.join(c.get('name', '') for c in (m.get('creators') or [])[:2]) or None,
                          licence=(m.get('license') or {}).get('id'), description=m.get('description') or '',
                          formats=sorted({fmt_of(f.get('key', '')) for f in files if fmt_of(f.get('key', ''))}),
                          resources=[resource((f.get('links') or {}).get('self'), f.get('size'), f.get('key')) for f in files], detail=True))
    return out


def parse_eurostat_listing(text, agency):
    """Eurostat's table of contents: tab separated, title, code, type, dates; a dataset or a table is one record."""
    out = []
    for line in text.splitlines()[1:]:
        cols = [c.strip().strip('"').strip() for c in line.split('\t')]
        if len(cols) > 2 and cols[2] in ('dataset', 'table'):
            code = cols[1]
            out.append(record('eurostat', id=code, title=cols[0], description=cols[0], publisher=agency['publisher'], licence=agency['licence'],
                              url=f'https://ec.europa.eu/eurostat/databrowser/view/{code}/default/table', formats=['TSV'], detail=True,
                              resources=[resource(f'https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/{code}?format=TSV&compressed=true', None, f'{code}.tsv.gz', 'TSV')],
                              extra={'licence_url': agency['licence_url']}))
    return out


def parse_pxweb_listing(payload, source, agency, licence, base):
    out = []
    for t in payload.get('tables') or []:
        tid = t['id']
        out.append(record(source, id=tid, title=t.get('label'), description=t.get('description') or t.get('label') or '', publisher=agency['publisher'],
                          licence=licence, url=f'{base}/tables/{tid}', formats=['CSV'], detail=True,
                          resources=[resource(f'{base}/tables/{tid}/data?lang=en&outputFormat=csv', None, f'{tid}.csv', 'CSV')],
                          extra={'updated': t.get('updated'), 'first_period': t.get('firstPeriod'), 'last_period': t.get('lastPeriod'),
                                 'variables': t.get('variableNames'), 'licence_url': f'{base}/config'}))
    return out


def parse_statbank_listing(payload, agency):
    out = []
    for t in payload if isinstance(payload, list) else []:
        tid = t['id']
        variables = t.get('variables') or []
        query = '&'.join(f'{urllib.parse.quote(str(v))}=*' for v in variables)
        out.append(record('statbank.dk', id=tid, title=t.get('text'), description=t.get('text') or '', publisher=agency['publisher'], licence=agency['licence'],
                          url=f'https://api.statbank.dk/v1/tableinfo/{tid}', formats=['CSV'], detail=True,
                          resources=[resource(f"https://api.statbank.dk/v1/data/{tid}/CSV?lang=en&{query}".rstrip('&'), None, f'{tid}.csv', 'CSV')],
                          extra={'updated': t.get('updated'), 'first_period': t.get('firstPeriod'), 'last_period': t.get('latestPeriod'),
                                 'active': t.get('active'), 'licence_url': agency['licence_url']}))
    return out


# ---- the steps ----

def pxweb_licence(base):
    """The agency's licence as its own PxWebApi `config` states it."""
    try:
        return get(f'{base}/config').get('license')
    except Exception:
        return None


def listing(source):
    agency = SOURCES[source]
    kind, base = agency['kind'], agency['base']
    if kind == 'eurostat':
        return parse_eurostat_listing(text_get(base), agency)
    if kind == 'pxweb':
        licence = pxweb_licence(base)
        out, page = [], 1
        while True:
            payload = get(f'{base}/tables?lang=en&pageSize=1000&pageNumber={page}')
            out += parse_pxweb_listing(payload, source, agency, licence, base)
            if page >= ((payload.get('page') or {}).get('totalPages') or 1):
                return out
            page += 1
    if kind == 'statbank':
        return parse_statbank_listing(get(f'{base}/tables?lang=en&format=JSON'), agency)
    raise ValueError(f'{source} is not an agency')


def search(source, query):
    kind, base = SOURCES[source]['kind'], SOURCES[source]['base']
    q = urllib.parse.quote(query)
    if kind == 'dataverse':
        return parse_dataverse_search(get(f'{base}/api/search?q={q}&type=dataset&per_page={LIMIT}&sort=score&order=desc'), base)
    if kind == 'dryad':
        return parse_dryad_search(get(f'{base}/api/v2/search?q={q}&per_page={LIMIT}'), base)
    if kind == 'figshare':
        return parse_figshare_search(get(f'{base}/v2/articles/search', {'search_for': query, 'item_type': 3, 'page': 1, 'page_size': LIMIT}), base)
    if kind == 'pangaea':
        return parse_pangaea_search(get(f'{base}/es/pangaea/panmd/_search', pangaea_query(query)), base)
    if kind == 'zenodo':
        # the API refuses a page of 50: two pages of 25 are the first 50 results
        hits = []
        for page in (1, 2):
            hits += ((get(f'{base}/api/records?q={q}&size=25&page={page}&type=dataset').get('hits') or {}).get('hits')) or []
        return parse_zenodo_search({'hits': {'hits': hits}}, base)
    raise ValueError(f'{source} is not a repository')


def fill_details(source, rec):
    """The licence and the files of one record, where the search results carry none (one or two metadata requests)."""
    kind, base = SOURCES[source]['kind'], SOURCES[source]['base']
    if kind == 'dataverse':
        parse_dataverse_detail(get(dataverse_detail_url(rec, base)), rec, base)
    elif kind == 'dryad':
        files_url = dryad_files_url(get(dryad_versions_url(rec, base)), base)
        parse_dryad_files(get(files_url) if files_url else {}, rec, base)
    elif kind == 'figshare':
        parse_figshare_detail(get(figshare_detail_url(rec, base)), rec, base)


GOOD = re.compile(r'validat|verif|audit|quality[ -](assur|control)|curated|quality[ -]checked', re.I)
STAT_ERROR = re.compile(r'standard error|margin of error|sampling error|error correction', re.I)


def sentences(text):
    text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', text or ''))
    return [p.strip() for p in re.split(r'(?<=[.!?])\s+', text) if p.strip()]


def good_sentences(text):
    return [s for s in sentences(text) if GOOD.search(s) and not STAT_ERROR.search(s)][:3]


def log(out, entry):
    # flock so parallel per-source walks do not interleave lines
    with open(os.path.join(out, 'walk-log.jsonl'), 'a') as f:
        fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        try:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
            f.flush()
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)


def step(source, query, out):
    """One walk step; returns (records, log entry)."""
    error, results, details = None, [], 0
    try:
        if SOURCES[source]['role'] == 'agency':
            results = listing(source)
        else:
            results = search(source, query)[:LIMIT]
            for rec in results:
                rec['hits'] = good_sentences(rec['description'])
                if rec['hits'] and not rec['detail'] and SOURCES[source]['kind'] in ('dataverse', 'dryad', 'figshare'):
                    time.sleep(DETAIL_PAUSE)
                    try:
                        fill_details(source, rec)
                        details += 1
                    except Exception as e:  # a refused detail request is a result of the walk, kept on the record
                        rec['detail_error'] = f'{type(e).__name__}: {str(e)[:160]}'
    except Exception as e:  # a refused request, a challenge page or a timeout is a result of the walk, logged with its reason
        results, error = [], f'{type(e).__name__}: {str(e)[:160]}'
    for rec in results:
        if SOURCES[source]['role'] == 'agency':
            rec['hits'] = []
        for r in rec['resources']:
            r['host_allowed'] = hosts.file_allowed(r['url']) if r.get('url') else False
    entry = {'source': source, 'query': query, 'read': len(results), 'with_hit': sum(bool(r.get('hits')) for r in results), 'details': details, 'time': now()}
    if error:
        entry['error'] = error
    return results, entry


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', choices=sorted(SOURCES))
    ap.add_argument('query', nargs='?')
    ap.add_argument('--listing', action='store_true')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    agency = SOURCES[a.source]['role'] == 'agency'
    if agency != a.listing or (not agency and not a.query):
        ap.error('an agency is read with --listing and no query; a repository with a query')
    os.makedirs(os.path.join(a.out, a.source), exist_ok=True)
    results, entry = step(a.source, None if agency else a.query, a.out)
    name = 'listing' if agency else re.sub(r'\W+', '_', a.query)
    with open(os.path.join(a.out, a.source, name + '.json'), 'w') as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    log(a.out, entry)
    print(f"{a.source} | {a.query or 'listing'} | read {entry['read']} | with a validation sentence {entry['with_hit']}" + (f" | {entry['error']}" if 'error' in entry else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
