"""Recreate a checked client build directory for the offline profile renderer."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

from routing_rules.clients.feeds import CANONICAL, REPO, read, digest
from routing_rules.core.sources import sha
from routing_rules.delivery.publish import asset_name
from routing_rules.extensions.catalog import Core
from routing_rules.extensions.release import check_core
from routing_rules.mainland.sources import fetch, validate_index, MIB


def plan(meta, receipt):
    tag = meta['tag_name']
    if (not re.fullmatch('rules-[0-9]{12}-[0-9a-f]{12}', tag) or meta['draft'] or meta['prerelease']
            or receipt['schema'] != 1 or receipt['refs']['canonical'] != tag
            or not re.fullmatch('feeds-'+tag[6:]+'-[0-9a-f]{16}',receipt['refs']['feed'])
            or set(receipt['files']['core']) != CANONICAL):
        raise ValueError('Unusable release or client tag')
    hashes = {x['name']:x['digest'] for x in meta['assets']}
    if len(hashes)!=len(meta['assets']) or not len(hashes)<=64:
        raise ValueError('Ambiguous attachment set')
    downloads = []
    for scope,folder in [('core','dist'),('feed','export/data')]:
        for original,published in receipt['files'][scope].items():
            if (asset_name(scope,original)!=published or not re.fullmatch('[a-f0-9]{64}',receipt['sha256'][published])
                    or hashes[published]!='sha256:'+receipt['sha256'][published]):
                raise ValueError('Unexpected release mapping')
            downloads.append((Path(folder)/original,published,receipt['sha256'][published]))
    return downloads


def restore(dest):
    if dest.exists() or dest.is_symlink():
        raise ValueError('Choose a new directory')
    dest.parent.mkdir(exist_ok=True,parents=True)
    repo = 'https://github.com/'+REPO
    meta = json.loads(fetch('https://api.github.com/repos/'+REPO+'/releases/latest',4*MIB))
    tag = meta['tag_name']
    if not re.fullmatch('rules-[0-9]{12}-[0-9a-f]{12}',tag):
        raise ValueError('Unexpected edition')
    base = repo+'/releases/download/'+tag+'/'
    raw = fetch(base+'release.json',MIB)
    receipt = json.loads(raw)
    if [x['digest'] for x in meta['assets'] if x['name']=='release.json']!=['sha256:'+sha(raw)]:
        raise ValueError('Receipt differs from the GitHub digest')
    requests = plan(meta,receipt)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        root = Path(tmp)/'verified'
        clients = root/'export/clients'
        # Check out only the immutable, content-addressed subscription tree.
        subprocess.run(['git','-c','core.autocrlf=false','clone','--depth=1','--single-branch',
                        '--branch',receipt['refs']['feed'],repo+'.git',str(clients)], check=True)
        os.rename(clients/'.git',Path(tmp)/'metadata')
        if any(p.is_symlink() for p in clients.rglob('*')):
            raise ValueError('Unexpected subscription link')
        idx = read(clients/'index.json')
        validate_index(idx)
        if digest(clients/'index.json')!=receipt['refs']['feed_index_sha256'] or idx['feed_tag']!=receipt['refs']['feed']:
            raise ValueError('Subscription pointer changed')
        def obtain(task):
            name,published,expected = task
            blob = fetch(base+published,128*MIB)
            if sha(blob)!=expected:
                raise ValueError('Mismatched attachment '+published)
            (root/name).parent.mkdir(exist_ok=True,parents=True)
            (root/name).write_bytes(blob)
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(obtain,requests))
        check_core(Core(root))
        os.rename(root,dest)
    print('Verified',tag,dest)


if __name__=='__main__':
    import argparse
    cli = argparse.ArgumentParser()
    cli.add_argument('destination',type=Path)
    restore(cli.parse_args().destination)
