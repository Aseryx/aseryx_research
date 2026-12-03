"""HELDOUT14 storage-host allowlist: patterns and exact hosts the fetch tools honour.

Loaded by a_sources (and available to patch fetch.checked) so redirects to CDN/storage
hosts named in benchmarks/heldout/heldout14-storage-hosts.md are kept, not excluded.
"""
from __future__ import annotations

import fnmatch
import os
import re
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
STORAGE_HOSTS_MD = os.path.join(REPO, 'benchmarks', 'heldout', 'heldout14-storage-hosts.md')

# Patterns from HELDOUT14.md / heldout14-storage-hosts.md (fnmatch, case-insensitive host).
PATTERNS = [
    's3.amazonaws.com',
    '*.s3.amazonaws.com',
    '*.s3.*.amazonaws.com',
    '*.cloudfront.net',
    '*.blob.core.windows.net',
    'storage.googleapis.com',
    '*.storage.googleapis.com',
    '*.r2.cloudflarestorage.com',
    '*.eu.r2.cloudflarestorage.com',
    '*.arcgis.com',
    'hub.arcgis.com',
    'opendata.arcgis.com',
    'services*.arcgis.com',
    'cdn-lfs.huggingface.co',
    'huggingface.co',
    'cdn-lfs-us-1.hf.co',
    'cas-bridge.xethub.hf.co',
    'cdn-lfs.hf.co',
    'zenodo.org',
    '*.cern.ch',
]

# Exact hosts restated from set 13 redirect exclusions (stamp covers them by name).
EXACT = {
    'hub.arcgis.com',
    'services1.arcgis.com',
    's3.amazonaws.com',
    '83025b28472d6aa2bf5ae59f3724aa78.r2.cloudflarestorage.com',
    '83025b28472d6aa2bf5ae59f3724aa78.eu.r2.cloudflarestorage.com',
}


def strip_port(host: str) -> str:
    h = (host or '').lower()
    if h.endswith(':443'):
        h = h[:-4]
    elif re.search(r':\d+$', h):
        h = h.rsplit(':', 1)[0]
    return h


def host_allowed(host: str, extra: list[str] | None = None) -> bool:
    h = strip_port(host)
    allowed = set(EXACT)
    if extra:
        allowed.update(strip_port(x) for x in extra)
    if h in allowed:
        return True
    for pat in PATTERNS:
        if fnmatch.fnmatch(h, pat.lower()):
            return True
    return False


def hosts_for(publisher_hosts: list[str]) -> list[str]:
    """Publisher hosts plus every exact allowlisted host (patterns matched at redirect time)."""
    out = []
    seen = set()
    for h in list(publisher_hosts) + sorted(EXACT):
        h = strip_port(h)
        if h and h not in seen:
            seen.add(h)
            out.append(h)
    return out


def patch_fetch(fetch_mod) -> None:
    """Replace fetch.checked so pattern allowlist hosts pass (port stripped)."""
    original = fetch_mod.checked

    def checked(url, hosts):
        host = fetch_mod.host_of(url)
        host = strip_port(host)
        if host in {strip_port(h) for h in hosts} or host_allowed(host, hosts):
            return url
        raise fetch_mod.Excluded(f'redirected to another host: {url}')

    fetch_mod.checked = checked
    fetch_mod._heldout14_checked_original = original


def load_markdown_note() -> str:
    if os.path.isfile(STORAGE_HOSTS_MD):
        return open(STORAGE_HOSTS_MD, encoding='utf-8').read()
    return ''
