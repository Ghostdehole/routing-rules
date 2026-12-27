"""Publish one verified release and advance both generated branches atomically."""
import os
from pathlib import Path
import tempfile

from routing_rules.delivery.bundle import budget
from routing_rules.extensions.catalog import Core
from routing_rules.extensions.policy import validate_bound
from routing_rules.extensions.release import verify_package
from routing_rules.clients.feeds import read, digest, REPO, verified_release
from routing_rules.delivery.feeds_publish import latest, publish, publish_tree, remote_ref, run, verify
from routing_rules.delivery.publish import assemble, release
from routing_rules.delivery.retention import retire
from routing_rules.delivery.router_package import verify_combined
from routing_rules.clients.guide import build, html


def guard(revision,*allowed_tags):
    if remote_ref('refs/heads/main')!=revision or latest() not in allowed_tags:
        raise RuntimeError('Superseded build, keeping current subscriptions')


def advance(commits):
    if set(commits)!={'feeds','extensions'}:
        raise ValueError('Both pointers required')
    run('git','push','--atomic','origin',*(c+':refs/heads/'+b for b,c in commits.items()))
    if any(remote_ref('refs/heads/'+b)!=c for b,c in commits.items()):
        raise RuntimeError('Unverified distribution heads')


def activate(target, tag, files, commits, revision, previous):
    before = latest()
    try:
        release(target, tag, files, lambda: guard(revision, previous, tag))
        # A maintainer may have selected the previous edition again since publication.
        guard(revision, tag)
        advance(commits)
    except Exception:
        # Don't undo a successful atomic push if only its acknowledgement was lost.
        if (before == previous and before != tag
                and all(remote_ref('refs/heads/' + b) != c for b, c in commits.items())
                and latest() == tag):
            run('gh', 'release', 'edit', before, '--latest')
            if latest() != before:
                raise RuntimeError('Previous release selection could not be confirmed')
        raise

    def check_active():
        guard(revision, tag)
        if any(remote_ref('refs/heads/' + b) != c for b, c in commits.items()):
            raise RuntimeError('Current edition changed, retaining earlier files')

    retire(tag, files['release.json'], check_active, hashes=files, revision=revision)


def promote(*, preview=False):
    if (os.getenv('GITHUB_REPOSITORY')!=REPO or (not preview and os.getenv('GITHUB_REF')!='refs/heads/main')
            or os.getenv('GITHUB_EVENT_NAME') not in ('schedule','workflow_dispatch','push')):
        raise ValueError('Only a verified main build may publish')
    canonical,export,edition=Path('dist'),Path('export'),Path('.cache/edition')
    manifest=verify_combined(canonical,export/'clients',export/'data')
    if budget(canonical)!=17 or budget(export/'data')!=manifest['budget']['feed_assets']:
        raise ValueError('Unexpected assets before promotion')
    index=read(export/'clients/index.json')
    tag,meta=verified_release(canonical)
    diff=read(export/'data/diff.json')
    extension,checks=verify_package(edition)
    validate_bound(Core(Path('.')),extension)
    revision=os.environ['GITHUB_SHA']
    if (tag!=index['canonical_tag'] or tag!=diff['to'] or revision!=extension['source_commit']
            or meta['build']['commit']!=revision or meta['build']['run']!=os.environ['GITHUB_RUN_ID']
            or verify(export/'clients',('index.json',))['SHA256SUMS']!=index['client_checksums_sha256']
            or verify(export/'data')['SHA256SUMS']!=index['data_checksums_sha256']):
        raise ValueError('An artifact changed during transfer')

    def sealed(*args):
        # Archives are released together after both immutable trees have been checked.
        pass

    if not preview:
        guard(revision,diff['from'],tag)
    with tempfile.TemporaryDirectory() as work:
        target=Path(work)/'release'
        refs={'canonical':tag,'feed':index['feed_tag'],'extensions':extension['tag'],'commit':revision,
              'feed_index_sha256':digest(export/'clients/index.json'),
              'extensions_index_sha256':digest(edition/'direct/index.json')}
        guide=build(export/'clients',edition/'direct',refs)
        files=assemble(target,{'core':canonical,'feed':export/'data','extensions':edition/'data'},
                       refs,directory=html(guide))
        if preview:
            if 'GITHUB_OUTPUT' in os.environ:
                with Path(os.environ['GITHUB_OUTPUT']).open('a',encoding='utf8') as log:
                    print('receipt='+files['release.json'],file=log)
            print('Read-only preview verified',tag,len(files),'files',sum(p.stat().st_size for p in target.iterdir()),'bytes')
            return
        if os.environ.get('VERIFIED_RECEIPT')!=files['release.json']:
            raise ValueError('The staged publication differs from the read-only verification job')
        commits={'feeds':publish(export,sealed,stage_only=True),
                 'extensions':publish_tree('extensions',extension['tag'],(edition/'direct').resolve(),
                         (edition/'data').resolve(),checks,sealed,lambda:True,stage_only=True)}
        activate(target,tag,files,commits,revision,diff['from'])


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--preview',action='store_true')
    promote(preview=parser.parse_args().preview)
