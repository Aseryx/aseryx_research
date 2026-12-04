"""Held-out set 15 storage hosts: the list the tools load, and the checks made against it.

The list is `benchmarks/heldout/heldout15-storage-hosts.json` (named in `heldout15-storage-hosts.md`). A request goes only to a
catalogue host; a file, or a redirect of a file request, must land on a file host or match a file host pattern. Any other host is
excluded, not replaced. A trailing `:port` and the case of the host are ignored. Standard library only.
"""
import fnmatch
import json
import os
import re
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
LIST_PATH = os.path.join(REPO, 'benchmarks', 'heldout', 'heldout15-storage-hosts.json')


class HostNotAllowed(Exception):
    pass


def load(path=LIST_PATH):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    for key in ('catalogue_hosts', 'file_hosts', 'file_host_patterns'):
        if not isinstance(data.get(key), list) or not all(isinstance(x, str) for x in data[key]):
            raise ValueError(f'{path}: {key} must be a list of strings')
    return {key: [x.lower() for x in data[key]] for key in ('catalogue_hosts', 'file_hosts', 'file_host_patterns')}


def host_of(url_or_host):
    text = url_or_host.strip()
    host = urlparse(text).hostname if '://' in text else text.split('/')[0]
    host = (host or '').lower().rstrip('.')
    return re.sub(r':\d+$', '', host)


def catalogue_allowed(url_or_host, hosts=None):
    hosts = hosts or load()
    return host_of(url_or_host) in hosts['catalogue_hosts']


def file_allowed(url_or_host, hosts=None):
    hosts = hosts or load()
    host = host_of(url_or_host)
    return bool(host) and (host in hosts['file_hosts'] or any(fnmatch.fnmatchcase(host, p) for p in hosts['file_host_patterns']))


def check_catalogue(url, hosts=None):
    """The url, when its host is a catalogue host and the scheme is https; otherwise HostNotAllowed."""
    if not url.startswith('https://') or not catalogue_allowed(url, hosts):
        raise HostNotAllowed(f'not a catalogue host: {url}')
    return url


def check_file(url, hosts=None):
    """The url, when its host is a file host or matches a file host pattern and the scheme is https; otherwise HostNotAllowed."""
    if not url.startswith('https://') or not file_allowed(url, hosts):
        raise HostNotAllowed(f'redirected to a host that is not named: {url}')
    return url
