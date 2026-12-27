"""One public release. Stage the whole file set, verify remote digests, then publish."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

from routing_rules.delivery.bundle import budget
from routing_rules.clients.feeds import compact, digest, write
from routing_rules.delivery.feeds_publish import verify


def gh(*args):
    return subprocess.check_output(['gh',*args],text=True).strip()


def asset_name(scope,name):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]+',name):
        raise ValueError('Invalid asset name')
    if scope=='feed' and name in ('SHA256SUMS','NOTICES.txt'):
        return 'feed-'+name
    if scope=='extensions' and name not in ('source.tar.gz','clients.tar.gz'):
        return 'extensions-'+name
    if scope not in ('core','feed','extensions'):
        raise ValueError('Unknown release component')
    return name


def assemble(dest, groups, refs, *, directory=None):
    if set(groups)!={'core','feed','extensions'} or dest.exists():
        raise ValueError('New, complete staging directory required')
    dest.mkdir()
    hashes={}
    paths={}
    for scope,folder in groups.items():
        paths[scope]={}
        for name,value in sorted(verify(folder).items()):
            final=asset_name(scope,name)
            if final=='release.json' or (final in hashes and hashes[final]!=value):
                raise ValueError('Conflicting release asset '+final)
            if final not in hashes:
                shutil.copyfile(folder/name,dest/final)
            hashes[final]=value
            paths[scope][name]=final
    if directory is not None:
        if 'subscriptions.html' in hashes:
            raise ValueError('Reserved subscription filename')
        write(dest/'subscriptions.html',directory)
        hashes['subscriptions.html']=digest(dest/'subscriptions.html')
    write(dest/'release.json',compact({'schema':1,'refs':refs,'files':paths,'sha256':hashes})+'\n')
    hashes['release.json']=digest(dest/'release.json')
    if budget(dest)!=len(hashes):
        raise ValueError('Inconsistent asset budget')
    return hashes


def matches_release(entry, hashes, revision):
    """The target commit and every uploaded asset must match the sealed candidate."""
    return (entry and not entry['prerelease'] and entry.get('target_commitish') == revision
            and len(entry['assets']) == len(hashes)
            and all(a['state'] == 'uploaded' for a in entry['assets'])
            and {a['name']: a['digest'] for a in entry['assets']} ==
                {k: 'sha256:' + v for k, v in hashes.items()})


def release(folder,tag,hashes,guard):
    if (not re.fullmatch('rules-[0-9]{12}-[0-9a-f]{12}',tag)
            or set(p.name for p in folder.iterdir())!=set(hashes)
            or any((folder/n).is_symlink() or digest(folder/n)!=v for n,v in hashes.items())):
        raise ValueError('Release drift')
    repo=os.environ['GITHUB_REPOSITORY']
    def find():
        pages=json.loads(gh('api','--paginate','--slurp',f'repos/{repo}/releases?per_page=100'))
        found=[r for page in pages for r in page if r['tag_name']==tag]
        if len(found)>1:
            raise ValueError('Duplicate release tag')
        return found[0] if found else None

    def matches(r):
        return matches_release(r, hashes, os.environ.get('GITHUB_SHA'))

    def owned_draft(r):
        return (r and r['draft'] and r.get('author',{}).get('login')=='github-actions[bot]'
                and r.get('target_commitish')==os.environ['GITHUB_SHA']
                and not r.get('published_at') and not r.get('prerelease')
                and r.get('immutable') is False)

    def current():
        return gh('api',f'repos/{repo}/releases/latest','--jq','.tag_name')
    guard()
    prior=find()
    if prior is None:
        gh('release','create',tag,'--draft','--target',os.environ['GITHUB_SHA'],'--title',tag,'--notes',
           f'[下载离线订阅目录](https://github.com/{repo}/releases/download/{tag}/subscriptions.html) · '
           f'[基础分组](https://github.com/{repo}/tree/feeds) · [可选扩展](https://github.com/{repo}/tree/extensions)\n\n'
           '请在下载后打开目录，选择客户端和服务。使用多片组时请完整导入，时效包须检查到期时间。'
           '同一次发布的文件和摘要见 release.json，覆盖范围见 coverage.md 和 extensions-coverage.md。'
           '各部分归属见随附的三份 NOTICES。IP Geolocation by [DB-IP](https://db-ip.com).')
    if prior is None or prior['draft']:
        # A retry may encounter an interrupted upload. Never overwrite an
        # unrelated draft, a previously archived edition or a mismatched byte.
        remaining=dict(hashes)
        if prior:
            if not owned_draft(prior):
                raise ValueError('Draft ownership or revision conflict')
            for asset in prior['assets']:
                name=asset['name']
                if (name not in remaining or asset['state']!='uploaded'
                        or asset.get('digest')!='sha256:'+remaining.pop(name)):
                    raise ValueError('Draft asset conflict')
        if remaining:
            guard()
            gh('release','upload',tag,*[str(folder/n) for n in remaining])
        staged=find()
        if (not owned_draft(staged) or not matches(staged)
                or (prior and staged.get('id') != prior.get('id'))):
            raise ValueError('Remote draft verification failed')
        guard()
        gh('release','edit',tag,'--draft=false','--latest')
    else:
        if not matches(prior):
            raise ValueError('Published tag conflict')
        staged=prior
        if current()!=tag:
            guard()
            gh('release','edit',tag,'--latest')
    final=find()
    if (not matches(final) or final['draft'] or final.get('id') != staged.get('id')
            or current()!=tag):
        raise ValueError('Latest release not verified')
    print('Verified release',tag,len(hashes),'files')
