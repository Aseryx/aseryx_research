# Held-out set 15: storage hosts named before download

Written 2026-12-04, after acceptance of `HELDOUT15.md` and before any set 15 catalogue read or download. A download that lands on a host not named here is excluded, not replaced. **The tools load this list** from `heldout15-storage-hosts.json` (`formula/tabular/corpus/heldout15-tools/hosts.py`): the walk requests only the catalogue hosts, and a file or a redirect that lands on a host that is neither in the file hosts nor matched by a file host pattern is excluded. This markdown and the JSON name the same hosts, and a test checks that they agree.

## Catalogue hosts (the walk and the record details are requested here only)

| Source | Hosts |
|---|---|
| Harvard Dataverse | dataverse.harvard.edu |
| Dryad | datadryad.org |
| figshare | api.figshare.com, figshare.com |
| PANGAEA | www.pangaea.de, ws.pangaea.de, doi.pangaea.de |
| Zenodo | zenodo.org |
| Eurostat | ec.europa.eu |
| Statistics Norway | data.ssb.no |
| Statistics Sweden | statistikdatabasen.scb.se, api.scb.se |
| Statistics Denmark | api.statbank.dk |

## File hosts (exact)

dataverse.harvard.edu, datadryad.org, ndownloader.figshare.com, figshare.com, s3.amazonaws.com, s3-eu-west-1.amazonaws.com, download.pangaea.de, doi.pangaea.de, zenodo.org, ec.europa.eu, data.ssb.no, statistikdatabasen.scb.se, api.scb.se, api.statbank.dk

## File host patterns (redirects to object storage)

- Amazon S3: `*.s3.amazonaws.com`, `*.s3.*.amazonaws.com`, `*.s3-eu-west-1.amazonaws.com` (a trailing `:port` is ignored in the match)
- CERN storage, only when linked from a zenodo.org record: `*.cern.ch`

No other cloud storage host, CDN or mirror is named. A host added after this file is stamped requires a dated clarification before it may be used.
