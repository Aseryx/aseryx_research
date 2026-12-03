# Held-out set 14: storage hosts named before download

Written 2026-12-03, after acceptance of `HELDOUT14.md` and before any set-14 download. A download that lands on a host not named here is excluded, not replaced. **The fetch tools load this allowlist** (exact hosts and patterns); markdown alone is not the gate.

## Publisher / catalog hosts (walk sources)

data.cityofnewyork.us, data.ny.gov, open.canada.ca, data.gov.uk, data.gov.ie, data.virginia.gov, data.gouv.fr, opendata.dk, zenodo.org, www.kaggle.com, huggingface.co, data.gov.au, data.sfgov.org, data.sf.gov (successor host for data.sfgov.org), data.cdc.gov, data.cms.gov, data.ca.gov, data.wa.gov, data.texas.gov, data.cityofchicago.org, data.seattle.gov, data.lacity.org, opendata.swiss, data.gov.sg, openml.org, archive.ics.uci.edu

Skipped (logged, not queried): catalog.data.gov, data.govt.nz.

## Direct-file and redirect hosts (allowlist patterns)

- Amazon S3 and CloudFront: `s3.amazonaws.com`, `*.s3.amazonaws.com`, `*.s3.*.amazonaws.com`, `*.cloudfront.net` (match ignores a trailing `:port`)
- Azure Blob: `*.blob.core.windows.net`
- Google Cloud Storage: `storage.googleapis.com`, `*.storage.googleapis.com`
- Cloudflare R2: `*.r2.cloudflarestorage.com` (including regional prefixes such as `*.eu.r2.cloudflarestorage.com`)
- ArcGIS / Esri: `*.arcgis.com`, `hub.arcgis.com`, `opendata.arcgis.com`, `services*.arcgis.com`
- data.gov CKAN resource stores and Socrata export endpoints on the same publisher host (`/api/views/`, `/api/v3/views/`, `/datastore/dump/`)
- Hugging Face content CDN: `cdn-lfs.huggingface.co`, `huggingface.co`, `cdn-lfs-us-1.hf.co`, `cas-bridge.xethub.hf.co`, `cdn-lfs.hf.co`
- Zenodo records and files: `zenodo.org`, `*.cern.ch` when linked from a zenodo.org record
- UK / CA / AU government CDN hostnames linked from the catalog record of the portals above

## Concrete hosts that set 13 excluded as redirects (restated so the stamp covers them by name)

hub.arcgis.com, services1.arcgis.com, s3.amazonaws.com, 83025b28472d6aa2bf5ae59f3724aa78.r2.cloudflarestorage.com, 83025b28472d6aa2bf5ae59f3724aa78.eu.r2.cloudflarestorage.com

Hosts added after this file is stamped require a dated clarification before they may be used.
