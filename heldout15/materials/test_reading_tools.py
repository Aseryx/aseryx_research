"""Tests of the set 15 reading tools: the host list, the walk's parsers and checks, the pool and its order, and the reading.

    python3 -I formula/tabular/corpus/heldout15-tools/test_reading_tools.py
"""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hosts  # noqa: E402
import pool  # noqa: E402
import reading  # noqa: E402
import walk  # noqa: E402

REPO = hosts.REPO


class HostList(unittest.TestCase):
    def test_the_list_loads_and_the_markdown_names_every_host_and_pattern(self):
        listed = hosts.load()
        md = open(os.path.join(REPO, 'benchmarks', 'heldout', 'heldout15-storage-hosts.md'), encoding='utf-8').read().lower()
        for key in listed:
            self.assertTrue(listed[key], key)
            for h in listed[key]:
                self.assertIn(h, md, f'{key}: {h} is not in the markdown')

    def test_the_markdown_names_no_host_the_list_does_not(self):
        listed = hosts.load()
        everything = set(listed['catalogue_hosts'] + listed['file_hosts'] + listed['file_host_patterns'])
        md = open(os.path.join(REPO, 'benchmarks', 'heldout', 'heldout15-storage-hosts.md'), encoding='utf-8').read().lower()
        named = set(re.findall(r'[a-z0-9*][a-z0-9*.-]*\.(?:com|org|net|de|no|se|dk|eu|ch)\b', md))
        self.assertEqual(sorted(named - everything), [])

    def test_a_catalogue_host_is_requested_and_any_other_is_refused(self):
        for url in ('https://zenodo.org/api/records', 'https://API.figshare.com:443/v2/articles', 'https://data.ssb.no/api/pxwebapi/v2/tables'):
            self.assertEqual(hosts.check_catalogue(url), url)
        for url in ('https://example.org/x', 'http://zenodo.org/api', 'https://s3.amazonaws.com/x', 'https://zenodo.org.evil.example/x'):
            with self.assertRaises(hosts.HostNotAllowed):
                hosts.check_catalogue(url)

    def test_a_file_must_land_on_a_named_host_or_a_pattern(self):
        for url in ('https://zenodo.org/api/records/1/files/a.csv/content', 'https://ndownloader.figshare.com/files/9',
                    'https://dryad-assetstore-merritt-west.s3.us-west-2.amazonaws.com/a.csv', 'https://bucket.s3.amazonaws.com/a.csv',
                    'https://zenodo-files.web.cern.ch/a', 'https://api.statbank.dk/v1/data/FOLK1A/CSV'):
            self.assertEqual(hosts.check_file(url), url)
        for url in ('https://cdn.example.com/a.csv', 'https://d1234.cloudfront.net/a.csv', 'https://storage.googleapis.com/b/a.csv',
                    'https://huggingface.co/datasets/x', 'http://zenodo.org/a.csv', 'https://evil.amazonaws.com.example.com/a'):
            with self.assertRaises(hosts.HostNotAllowed):
                hosts.check_file(url)

    def test_a_malformed_list_is_refused(self):
        path = os.path.join(tempfile.mkdtemp(), 'h.json')
        json.dump({'catalogue_hosts': 'zenodo.org', 'file_hosts': [], 'file_host_patterns': []}, open(path, 'w'))
        with self.assertRaises(ValueError):
            hosts.load(path)

    def test_a_redirect_of_a_catalogue_request_to_another_host_stops_it(self):
        handler = walk.Checked()
        req = urllib.request.Request('https://zenodo.org/api/records')
        with self.assertRaises(hosts.HostNotAllowed):
            handler.redirect_request(req, None, 302, 'Found', {}, 'https://elsewhere.example.com/x')
        handler.redirect_request(req, None, 302, 'Found', {}, 'https://zenodo.org/api/records?page=2')

    def test_get_refuses_a_host_that_is_not_a_catalogue_host_before_any_request(self):
        with self.assertRaises(hosts.HostNotAllowed):
            walk.get('https://example.org/api')

    def test_every_source_of_the_walk_lives_on_catalogue_hosts(self):
        for name, s in walk.SOURCES.items():
            self.assertTrue(hosts.catalogue_allowed(s['base']), name)


class Parsers(unittest.TestCase):
    def test_dataverse_search_and_detail(self):
        base = walk.SOURCES['dataverse.harvard.edu']['base']
        recs = walk.parse_dataverse_search({'data': {'items': [
            {'type': 'dataset', 'name': 'Wages', 'global_id': 'doi:10.7910/DVN/ABC', 'url': 'https://doi.org/10.7910/DVN/ABC',
             'description': 'The data were validated by the authors.', 'name_of_dataverse': 'Econ', 'fileCount': 2},
            {'type': 'file', 'name': 'x.csv'}]}}, base)
        self.assertEqual([r['id'] for r in recs], ['doi:10.7910/DVN/ABC'])
        self.assertEqual(recs[0]['publisher'], 'Econ')
        self.assertIn('persistentId=doi%3A10.7910%2FDVN%2FABC', walk.dataverse_detail_url(recs[0], base))
        walk.parse_dataverse_detail({'data': {'license': {'name': 'CC0 1.0', 'uri': 'http://creativecommons.org/publicdomain/zero/1.0'},
                                              'files': [{'label': 'wages.csv', 'dataFile': {'id': 5, 'filename': 'wages.csv', 'contentType': 'text/csv', 'filesize': 90000}},
                                                        {'label': 'readme.pdf', 'dataFile': {'id': 6, 'filename': 'readme.pdf', 'contentType': 'application/pdf', 'filesize': 10}}]}}, recs[0], base)
        self.assertIn('CC0 1.0', recs[0]['licence'])
        self.assertEqual(recs[0]['resources'][0], {'format': 'CSV', 'url': f'{base}/api/access/datafile/5', 'size': 90000, 'name': 'wages.csv'})
        self.assertEqual(recs[0]['formats'], ['CSV'])
        self.assertTrue(recs[0]['detail'])

    def test_dryad_search_versions_and_files(self):
        base = walk.SOURCES['datadryad.org']['base']
        recs = walk.parse_dryad_search({'_embedded': {'stash:datasets': [
            {'identifier': 'doi:10.5061/dryad.abc', 'title': 'Trees', 'abstract': '<p>All values were verified in the field.</p>', 'license': 'https://creativecommons.org/publicdomain/zero/1.0/',
             'authors': [{'firstName': 'A', 'lastName': 'B'}], '_links': {'stash:versions': {'href': '/api/v2/datasets/x/versions'}}}]}}, base)
        self.assertEqual(recs[0]['url'], 'https://doi.org/10.5061/dryad.abc')
        self.assertEqual(recs[0]['publisher'], 'A B')
        self.assertEqual(walk.dryad_versions_url(recs[0], base), f'{base}/api/v2/datasets/doi%3A10.5061%2Fdryad.abc/versions')
        files_url = walk.dryad_files_url({'_embedded': {'stash:versions': [{'_links': {}}, {'_links': {'stash:files': {'href': '/api/v2/versions/9/files'}}}]}}, base)
        self.assertEqual(files_url, f'{base}/api/v2/versions/9/files')
        walk.parse_dryad_files({'_embedded': {'stash:files': [{'path': 'trees.tsv', 'size': 5000, 'mimeType': 'text/tab-separated-values',
                                                              '_links': {'stash:download': {'href': '/api/v2/files/3/download'}}}]}}, recs[0], base)
        self.assertEqual(recs[0]['formats'], ['TSV'])
        self.assertEqual(recs[0]['resources'][0]['url'], f'{base}/api/v2/files/3/download')

    def test_figshare_search_and_detail(self):
        base = walk.SOURCES['figshare.com']['base']
        recs = walk.parse_figshare_search([{'id': 77, 'title': 'Soil', 'url_public_html': 'https://figshare.com/articles/dataset/Soil/77', 'doi': '10.6084/m9.figshare.77'}], base)
        self.assertEqual(walk.figshare_detail_url(recs[0], base), f'{base}/v2/articles/77')
        walk.parse_figshare_detail({'description': '<p>Curated by the lab.</p>', 'license': {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/'},
                                    'authors': [{'full_name': 'C D'}], 'files': [{'name': 'soil.csv', 'size': 1000, 'download_url': 'https://ndownloader.figshare.com/files/1', 'mimetype': 'text/csv'}]}, recs[0], base)
        self.assertEqual((recs[0]['licence'].split()[0:2], recs[0]['formats']), (['CC', 'BY'], ['CSV']))
        self.assertEqual(walk.good_sentences(recs[0]['description']), ['Curated by the lab.'])

    def test_pangaea_search(self):
        recs = walk.parse_pangaea_search({'hits': {'hits': [{'_id': '1', '_source': {'URI': 'https://doi.org/10.1594/PANGAEA.123456', 'citation_title': 'Temperature',
                                                                                    'abstract': 'Data were quality checked.', 'license': 'CC-BY-4.0'}}]}}, walk.SOURCES['pangaea.de']['base'])
        self.assertEqual(recs[0]['id'], '10.1594/PANGAEA.123456')
        self.assertEqual(recs[0]['resources'][0]['url'], 'https://doi.pangaea.de/10.1594/PANGAEA.123456?format=textfile')
        self.assertEqual(walk.parse_pangaea_search({'hits': {'hits': [{'_id': 'z', '_source': {}}]}}, '')[0]['resources'], [])

    def test_zenodo_search(self):
        recs = walk.parse_zenodo_search({'hits': {'hits': [{'id': 5, 'links': {'self_html': 'https://zenodo.org/records/5'},
                                                            'metadata': {'title': 'T', 'description': 'Verified data.', 'license': {'id': 'cc-by-4.0'}, 'creators': [{'name': 'N'}]},
                                                            'files': [{'key': 'a.csv', 'size': 10, 'links': {'self': 'https://zenodo.org/api/records/5/files/a.csv/content'}}]}]}}, '')
        self.assertEqual((recs[0]['id'], recs[0]['licence'], recs[0]['formats']), ('5', 'cc-by-4.0', ['CSV']))

    def test_eurostat_pxweb_and_statbank_listings(self):
        eu = walk.parse_eurostat_listing('title\tcode\ttype\n"Population"\tdemo_pjan\tdataset\n"Folder"\tx\tfolder\n', walk.SOURCES['eurostat'])
        self.assertEqual([r['id'] for r in eu], ['demo_pjan'])
        self.assertEqual((eu[0]['licence'], eu[0]['role'], eu[0]['formats']), ('CC BY 4.0', 'agency', ['TSV']))
        ssb = walk.parse_pxweb_listing({'tables': [{'id': '07459', 'label': 'Population', 'updated': '2025-01-01', 'variableNames': ['Region']}]}, 'ssb.no', walk.SOURCES['ssb.no'], 'CC BY 4.0',
                                       walk.SOURCES['ssb.no']['base'])
        self.assertEqual(ssb[0]['resources'][0]['url'], 'https://data.ssb.no/api/pxwebapi/v2/tables/07459/data?lang=en&outputFormat=csv')
        dk = walk.parse_statbank_listing([{'id': 'FOLK1A', 'text': 'Population', 'variables': ['OMRÅDE', 'ALDER']}], walk.SOURCES['statbank.dk'])
        self.assertEqual(dk[0]['resources'][0]['url'], 'https://api.statbank.dk/v1/data/FOLK1A/CSV?lang=en&OMR%C3%85DE=*&ALDER=*')

    def test_every_recorded_file_url_is_checked_against_the_host_list_by_the_step(self):
        recs, entry = [], None
        orig = walk.search
        walk.search = lambda source, query: [walk.record('zenodo.org', id='1', title='t', description='Verified data.',
                                                         resources=[walk.resource('https://zenodo.org/api/records/1/files/a.csv/content', 10, 'a.csv'),
                                                                    walk.resource('https://cdn.example.com/a.csv', 10, 'a.csv')], detail=True)]
        try:
            recs, entry = walk.step('zenodo.org', 'verified', tempfile.mkdtemp())
        finally:
            walk.search = orig
        self.assertEqual([r['host_allowed'] for r in recs[0]['resources']], [True, False])
        self.assertEqual((entry['read'], entry['with_hit'], entry['details']), (1, 1, 0))

    def test_a_failed_step_is_a_result_with_its_reason(self):
        orig = walk.search

        def refuse(source, query):
            raise ValueError('the answer is not JSON (a challenge or error page): <html>')

        walk.search = refuse
        try:
            recs, entry = walk.step('zenodo.org', 'verified', tempfile.mkdtemp())
        finally:
            walk.search = orig
        self.assertEqual((recs, entry['read']), ([], 0))
        self.assertIn('not JSON', entry['error'])

    def test_the_log_line_has_the_defined_fields(self):
        out = tempfile.mkdtemp()
        walk.log(out, {'source': 's', 'query': 'q', 'read': 1, 'with_hit': 0, 'details': 0, 'time': walk.now()})
        line = json.loads(open(os.path.join(out, 'walk-log.jsonl')).read())
        self.assertEqual(sorted(line), ['details', 'query', 'read', 'source', 'time', 'with_hit'])

    def test_the_command_line_refuses_a_listing_for_a_repository_and_a_query_for_an_agency(self):
        for args in (['zenodo.org', '--listing'], ['eurostat', 'validated'], ['zenodo.org']):
            run = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'walk.py'), *args, '--out', tempfile.mkdtemp()], capture_output=True, text=True)
            self.assertEqual(run.returncode, 2, args)


def walk_dir(records):
    d = tempfile.mkdtemp()
    for source, name, recs in records:
        os.makedirs(os.path.join(d, source), exist_ok=True)
        json.dump(recs, open(os.path.join(d, source, name + '.json'), 'w'))
    return d


def rec(source, i, description='The data were validated.', licence='CC BY 4.0', formats=('CSV',), role='repository', **kw):
    return {'source': source, 'role': role, 'id': str(i), 'title': f'Table {i}', 'url': f'https://x/{i}', 'publisher': 'P', 'licence': licence, 'formats': list(formats),
            'description': description, 'resources': [{'format': 'CSV', 'url': f'https://zenodo.org/f/{i}.csv', 'size': 2_000_000, 'name': f'{i}.csv'}], **kw}


class Pool(unittest.TestCase):
    def test_the_licence_bar(self):
        for licence in ('CC BY 4.0', 'cc-by-4.0', 'CC0-1.0', 'https://creativecommons.org/publicdomain/zero/1.0/', 'UK Open Government Licence (OGL)', 'NLOD 2.0',
                        'Open Data Commons Attribution License', 'ODC PDDL', 'Public Domain'):
            self.assertTrue(pool.in_bar(licence), licence)
        for licence in ('cc-by-nc-4.0', 'CC BY-SA 4.0', 'CC BY-NC-ND', 'ODbL', 'Other (Open)', 'Custom License', 'None', None, ''):
            self.assertFalse(pool.in_bar(licence), licence)

    def test_a_repository_record_needs_a_validation_sentence_a_licence_in_the_bar_and_a_tabular_file(self):
        d = walk_dir([('zenodo.org', 'verified', [
            rec('zenodo.org', 1), rec('zenodo.org', 2, description='A survey.'), rec('zenodo.org', 3, licence='cc-by-nc-4.0'),
            rec('zenodo.org', 4, formats=('PDF',)), rec('zenodo.org', 5, description='Standard error is verified.'), rec('zenodo.org', 6, description='Quality assured by staff.')])])
        keys = [r['key'] for r in pool.build(d)[0]]
        self.assertEqual(keys, ['zenodo.org:1', 'zenodo.org:6'])

    def test_an_agency_table_needs_only_the_bar_and_a_tabular_file(self):
        d = walk_dir([('eurostat', 'listing', [rec('eurostat', 'demo_pjan', description='Population', role='agency', extra={'licence_url': 'https://u'})])])
        p = pool.build(d)[0]
        self.assertEqual((p[0]['tags'], p[0]['licence_url'], p[0]['sentences']), (['rule2'], 'https://u', []))

    def test_a_record_found_by_two_queries_is_in_the_pool_once(self):
        d = walk_dir([('zenodo.org', 'verified', [rec('zenodo.org', 1)]), ('zenodo.org', 'curated', [rec('zenodo.org', 1), rec('zenodo.org', 2)])])
        self.assertEqual([r['key'] for r in pool.build(d)[0]], ['zenodo.org:1', 'zenodo.org:2'])

    def test_the_order_is_the_sorted_keys_shuffled_with_random_15(self):
        d = walk_dir([('zenodo.org', 'verified', [rec('zenodo.org', i) for i in range(40)])])
        p, order = pool.build(d)
        keys = sorted(r['key'] for r in p)
        expect = list(keys)
        random.Random(15).shuffle(expect)
        self.assertEqual(order, {'seed': 15, 'pool': 40, 'order': expect})
        self.assertEqual(pool.SEED, 15)
        self.assertNotEqual(order['order'], keys)

    def test_the_command_line_writes_the_order_once_and_check_compares(self):
        d = walk_dir([('zenodo.org', 'verified', [rec('zenodo.org', i) for i in range(10)])])
        out = tempfile.mkdtemp()
        script = os.path.join(HERE, 'pool.py')
        run = lambda *a: subprocess.run([sys.executable, '-I', script, '--walk', d, '--out-dir', out, *a], capture_output=True, text=True)
        self.assertEqual(run().returncode, 0)
        before = open(os.path.join(out, 'heldout15-reading-order.json')).read()
        self.assertEqual(run().returncode, 0)
        self.assertEqual(run('--check').returncode, 0)
        d2 = walk_dir([('zenodo.org', 'verified', [rec('zenodo.org', i) for i in range(11)])])
        other = subprocess.run([sys.executable, '-I', script, '--walk', d2, '--out-dir', out], capture_output=True, text=True)
        self.assertEqual(other.returncode, 2)
        self.assertEqual(open(os.path.join(out, 'heldout15-reading-order.json')).read(), before)
        self.assertEqual(subprocess.run([sys.executable, '-I', script, '--walk', d2, '--out-dir', out, '--check'], capture_output=True, text=True).returncode, 1)


class Files(unittest.TestCase):
    def record(self, resources, sentences=()):
        return {'source': 'zenodo.org', 'id': 'x', 'title': 't', 'sentences': list(sentences), 'resources': resources}

    def test_a_csv_of_enough_bytes_shows_its_rows(self):
        file, why, rows, rows_why, size = reading.file_evidence(self.record([{'format': 'CSV', 'url': 'https://zenodo.org/a.csv', 'size': 5_000_000}]))
        self.assertEqual((file, why, rows_why, size), ('https://zenodo.org/a.csv', None, None, 5_000_000))
        self.assertIn('at least 500 rows', rows)

    def test_a_small_file_passes_unless_the_record_names_a_row_count_outside_500_to_500000(self):
        r = [{'format': 'CSV', 'url': 'https://zenodo.org/a.csv', 'size': 3000}]
        _, why, rows, rows_why, _ = reading.file_evidence(self.record(r))
        self.assertEqual((why, rows_why), (None, None))
        self.assertIn('checked at download', rows)
        self.assertIn('under 500 rows', reading.file_evidence(self.record(r, ['It holds 499 rows.']))[3])
        self.assertIn('over 500000 rows', reading.file_evidence(self.record(r, ['It holds 500,001 records.']))[3])
        self.assertIn('500 rows named', reading.file_evidence(self.record(r, ['It holds 500 rows.']))[2])
        self.assertIn('500000 rows named', reading.file_evidence(self.record(r, ['It holds 500,000 rows.']))[2])

    def test_only_a_plain_or_gzip_table_counts_and_arff_does(self):
        for fmt, url in [('ZIP', 'https://zenodo.org/b.zip'), ('XLSX', 'https://zenodo.org/b.xlsx'), ('HTML', 'https://zenodo.org/page')]:
            file, why, *_ = reading.file_evidence(self.record([{'format': fmt, 'url': url, 'size': 9_000_000}]))
            self.assertIsNone(file)
            self.assertIn('no direct CSV', why)
        for fmt, url in [('', 'https://zenodo.org/b.csv.gz'), ('ARFF', 'https://zenodo.org/b.arff'), ('', 'https://zenodo.org/b.jsonl')]:
            self.assertEqual(reading.file_evidence(self.record([{'format': fmt, 'url': url, 'size': 9_000_000}]))[0], url)

    def test_a_file_over_200_megabytes_fails(self):
        _, why, *_ = reading.file_evidence(self.record([{'format': 'CSV', 'url': 'https://zenodo.org/a.csv', 'size': 201 * 1024 ** 2}]))
        self.assertIn('larger than 200 MB', why)
        self.assertIsNone(reading.file_evidence(self.record([{'format': 'CSV', 'url': 'https://zenodo.org/a.csv', 'size': 200 * 1024 ** 2}]))[1])

    def test_a_file_on_a_host_that_is_not_named_fails_and_a_named_second_file_is_preferred(self):
        _, why, *_ = reading.file_evidence(self.record([{'format': 'CSV', 'url': 'https://cdn.example.com/a.csv', 'size': 9_000_000}]))
        self.assertIn('host that is not named: cdn.example.com', why)
        file, why, *_ = reading.file_evidence(self.record([{'format': 'CSV', 'url': 'https://cdn.example.com/a.csv'}, {'format': 'CSV', 'url': 'https://zenodo.org/b.csv', 'size': 9_000_000}]))
        self.assertEqual((file, why), ('https://zenodo.org/b.csv', None))


class Log(unittest.TestCase):
    def test_each_log_type_has_exactly_its_defined_fields(self):
        self.assertEqual(reading.validate_log_entry({'type': 'not_recorded', 'key': 'k', 'reason': 'r', 'time': 't'}), [])
        self.assertEqual(reading.validate_log_entry({'type': 'recorded', 'key': 'k', 'id': 'O-001', 'rule': 1, 'time': 't'}), [])
        self.assertEqual(reading.validate_log_entry({'type': 'batch', 'start': 'a', 'end': 'b', 'records_decided': 3, 'note': ''}), [])
        self.assertEqual(reading.validate_log_entry({'type': 'stop', 'reason': 'time-box', 'qualified': 4, 'time': 't'}), [])
        self.assertEqual(reading.validate_log_entry({'type': 'not_recorded', 'key': 'k', 'time': 't', 'why': 'x'}), ['missing reason', 'unexpected why'])
        self.assertIn('unknown type', reading.validate_log_entry({'type': 'other'})[0])

    def test_the_module_documents_every_logged_type_and_candidate_field(self):
        for t, fields in reading.LOG_FIELDS.items():
            self.assertIn(t, reading.__doc__)
            self.assertEqual(fields[0], 'type')
        for f in reading.CANDIDATE_FIELDS:
            self.assertIn(f, reading.__doc__)


class Apply(unittest.TestCase):
    """The reading run against a scratch folder: decisions in, candidates and log out."""

    def setUp(self):
        self.out = tempfile.mkdtemp()
        self.saved = reading.OUT
        reading.OUT = self.out
        reading.used_names = lambda: (set(), set(), '')

    def tearDown(self):
        reading.OUT = self.saved

    def write(self, name, data):
        json.dump(data, open(os.path.join(self.out, name), 'w'))

    def setup_pool(self, records):
        self.write('heldout15-reading-pool.json', records)
        self.write('heldout15-reading-order.json', {'seed': 15, 'pool': len(records), 'order': [r['key'] for r in records]})

    def pool_record(self, i, publisher='P', title=None, source='zenodo.org', role='repository', size=2_000_000):
        return {'key': f'{source}:{i}', 'source': source, 'role': role, 'id': str(i), 'title': title or f'Distinct title {chr(97 + i % 26) * 3} {i}', 'url': f'https://x/{i}',
                'publisher': publisher, 'licence': 'CC BY 4.0', 'tags': ['rule1'], 'sentences': ['The data were validated.'], 'licence_url': None,
                'resources': [{'format': 'CSV', 'url': f'https://zenodo.org/f/{i}.csv', 'size': size, 'name': 'a.csv'}]}

    def decide(self, *lines):
        with open(os.path.join(self.out, 'heldout15-reading-decisions.jsonl'), 'a') as f:
            for line in lines:
                f.write(json.dumps(line) + '\n')

    def log(self):
        return [json.loads(x) for x in open(os.path.join(self.out, 'heldout15-reading-log.jsonl'))]

    def test_a_rule_1_decision_becomes_a_candidate_with_its_quoted_sentence(self):
        self.setup_pool([self.pool_record(1)])
        self.decide({'key': 'zenodo.org:1', 'd': 'good', 'rule': 1, 's': 0})
        reading.apply()
        cands = json.load(open(os.path.join(self.out, 'heldout15-candidates.json')))
        self.assertEqual((cands[0]['id'], cands[0]['number'], cands[0]['rule'], cands[0]['evidence_quote']), ('O-001', 1, 1, 'The data were validated.'))
        self.assertEqual(sorted(cands[0]), sorted(reading.CANDIDATE_FIELDS))
        self.assertEqual([e['type'] for e in self.log()], ['recorded'])
        for e in self.log():
            self.assertEqual(reading.validate_log_entry(e), [])

    def test_a_rule_2_decision_needs_the_statement_url(self):
        self.setup_pool([self.pool_record(1, source='eurostat', role='agency'), self.pool_record(2, source='eurostat', role='agency')])
        self.decide({'key': 'eurostat:1', 'd': 'good', 'rule': 2}, {'key': 'eurostat:2', 'd': 'good', 'rule': 2, 'statement_url': 'https://s'})
        reading.apply()
        cands = json.load(open(os.path.join(self.out, 'heldout15-candidates.json')))
        self.assertEqual([(c['id'], c['statement_url'], c['evidence_quote']) for c in cands], [('O-001', 'https://s', None)])
        self.assertIn('does not name its rule', self.log()[0]['reason'])

    def test_a_none_decision_and_an_unqualifying_file_are_logged_with_their_reasons(self):
        self.setup_pool([self.pool_record(1), self.pool_record(2, size=300 * 1024 ** 2)])
        self.decide({'key': 'zenodo.org:1', 'd': 'none', 'n': 'a benchmark suite'}, {'key': 'zenodo.org:2', 'd': 'good', 'rule': 1, 's': 0})
        reading.apply()
        reasons = [e['reason'] for e in self.log()]
        self.assertIn('a benchmark suite', reasons[0])
        self.assertIn('larger than 200 MB', reasons[1])
        self.assertFalse(os.path.getsize(os.path.join(self.out, 'heldout15-candidates.json')) > 3)

    def test_at_most_three_tables_per_family_and_ten_per_publisher(self):
        recs = [self.pool_record(i, title='Same family title') for i in range(1, 5)] + [self.pool_record(10 + i, publisher='Q') for i in range(12)]
        self.setup_pool(recs)
        self.decide(*({'key': r['key'], 'd': 'good', 'rule': 1, 's': 0, 'fam': 'f1' if int(r['id']) < 5 else f"f{r['id']}"} for r in recs))
        reading.apply()
        cands = json.load(open(os.path.join(self.out, 'heldout15-candidates.json')))
        self.assertEqual(sum(c['family'] == 'f1' for c in cands), 3)
        self.assertEqual(sum(c['publisher'] == 'Q' for c in cands), 10)
        reasons = [e['reason'] for e in self.log() if e['type'] == 'not_recorded']
        self.assertEqual(len(reasons), 3)
        self.assertTrue(all(r.startswith('cap: ') for r in reasons))

    def test_reading_stops_at_80_candidates(self):
        recs = [self.pool_record(i, publisher=f'P{i % 9}', title=f'Different table {i}') for i in range(1, 91)]
        reading.PUBLISHER_CAP = 100
        try:
            self.setup_pool(recs)
            self.decide(*({'key': r['key'], 'd': 'good', 'rule': 1, 's': 0, 'fam': f"fam{r['id']}"} for r in recs))
            reading.apply()
        finally:
            reading.PUBLISHER_CAP = 10
        cands = json.load(open(os.path.join(self.out, 'heldout15-candidates.json')))
        self.assertEqual(len(cands), 80)
        self.assertEqual(cands[-1]['number'], 80)
        self.assertIn('stop: 80 originals', [e for e in self.log() if e['type'] == 'not_recorded'][0]['reason'])

    def test_a_record_that_was_used_is_excluded(self):
        reading.used_names = lambda: ({'zenodo.org:1', '1'}, set(), '')
        self.setup_pool([self.pool_record(1)])
        self.decide({'key': 'zenodo.org:1', 'd': 'good', 'rule': 1, 's': 0})
        reading.apply()
        self.assertIn('already used', self.log()[0]['reason'])

    def test_apply_twice_records_each_decision_once(self):
        self.setup_pool([self.pool_record(1)])
        self.decide({'key': 'zenodo.org:1', 'd': 'good', 'rule': 1, 's': 0})
        reading.apply()
        reading.apply()
        self.assertEqual(len(json.load(open(os.path.join(self.out, 'heldout15-candidates.json')))), 1)
        self.assertEqual(len(self.log()), 1)

    def test_batch_and_stop_are_logged_with_their_fields(self):
        self.setup_pool([self.pool_record(1)])
        reading.batch('2026-12-05T09:00', '2026-12-05T10:00', 'first hour')
        reading.stop('time-box')
        self.assertEqual([e['type'] for e in self.log()], ['batch', 'stop'])
        self.assertEqual(self.log()[0]['records_decided'], 0)
        for e in self.log():
            self.assertEqual(reading.validate_log_entry(e), [])


if __name__ == '__main__':
    unittest.main()
