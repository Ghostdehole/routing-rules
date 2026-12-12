"""Promote one checked pair. Stage the immutable client archive before moving Latest."""
import os
from pathlib import Path
import subprocess
import sys

from bundle_v2 import budget
from feeds import read, REPO, verified_release
from feeds_publish import latest, publish, remote_ref, verify
from router_package import verify_combined


def promote():
    if (os.getenv('GITHUB_REPOSITORY')!=REPO or os.getenv('GITHUB_REF')!='refs/heads/main'
            or os.getenv('GITHUB_EVENT_NAME') not in ('schedule','workflow_dispatch','push')):
        raise ValueError('Only a verified main build may publish')
    canonical, export=Path('dist'),Path('export')
    manifest=verify_combined(canonical,export/'clients',export/'data')
    if budget(canonical)!=17 or budget(export/'data')!=manifest['budget']['feed_assets']:
        raise ValueError('Unexpected assets before promotion')
    index=read(export/'clients/index.json')
    tag=verified_release(canonical)[0]
    diff=read(export/'data/diff-v2.json')
    if (tag!=index['canonical_tag'] or tag!=diff['to'] or
            verify(export/'clients',('index.json',))['SHA256SUMS']!=index['client_checksums_sha256']
            or verify(export/'data')['SHA256SUMS']!=index['data_checksums_sha256']):
        raise ValueError('An artifact changed during transfer')

    def guard():
        if remote_ref('refs/heads/main')!=os.environ['GITHUB_SHA'] or latest() not in (diff['from'],tag):
            raise RuntimeError('Superseded build, keeping current subscriptions')

    guard()
    publish(export,stage_only=True)
    guard()
    subprocess.run([sys.executable,'scripts/publish.py'],check=True)
    publish(export)


if __name__=='__main__':
    promote()
