"""Unpublish older machine editions only after verifying the active one.

Tags, commits, generated branches and the files of each draft remain intact.
"""
import json
import re
import time

from routing_rules.clients.feeds import REPO
from routing_rules.delivery.publish import gh

ROOT = f'repos/{REPO}/releases'
CURRENT = re.compile(r'rules-\d{12}-[a-f0-9]{12}')
SIDECAR = re.compile(r'(?:extensions|feeds)-(?:v[0-9]+-)?\d{12}-[a-f0-9]{12}-[a-f0-9]{16}')


def generated(entry):
    tag = entry['tag_name']
    # Exclude user releases, nonfinal uploads, manual previews and immutable releases.
    if (entry.get('author', {}).get('login') != 'github-actions[bot]'
            or entry.get('immutable') is not False or entry['draft']
            or type(entry['id']) is not int or not entry.get('published_at')):
        return False
    if not ((CURRENT.fullmatch(tag) and not entry['prerelease'])
            or (SIDECAR.fullmatch(tag) and entry['prerelease'])):
        return False
    assets = entry['assets']
    return (any(item['name'] == 'SHA256SUMS' for item in assets)
            and all(item['state'] == 'uploaded' for item in assets))


def inventory():
    rows = json.loads(gh('api', '--paginate', '--slurp', ROOT+'?per_page=100'))
    return [entry for page in rows for entry in page]


def plan(rows, tag, digest):
    active, = [r for r in rows if r['tag_name'] == tag]
    if (not CURRENT.fullmatch(tag) or not generated(active)
            or not re.fullmatch('[a-f0-9]{64}', digest)
            or [a['digest'] for a in active['assets'] if a['name'] == 'release.json'] != ['sha256:'+digest]):
        raise ValueError('Cannot confirm the verified release, keep all editions')
    return sorted(r['id'] for r in rows if generated(r) and r['id'] < active['id']
                  and r['published_at'] < active['published_at'])


def retire(tag, digest, guard):
    # Never delete a release, tag or file. On interruption, resume at the next publication.
    guard()
    ids = plan(inventory(), tag, digest)
    for identifier in ids:
        if gh('api', ROOT+'/latest', '--jq', '.tag_name') != tag:
            raise ValueError('Current release changed during cleanup')
        updated = json.loads(gh('api', '--method', 'PATCH', ROOT+'/'+str(identifier),
                                '-F', 'draft=true'))
        if updated['id'] != identifier or not updated['draft']:
            raise ValueError('Unconfirmed edition archival')
        time.sleep(1)
    guard()
    if plan(inventory(), tag, digest):
        raise ValueError('Some older machine editions are still published')
    print('Verified public edition', tag, 'returned to drafts', len(ids))
