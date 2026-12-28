"""Independently check positive-only client files against the full logical ad policy."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from routing_rules.checks.provider_files import check_payload
from routing_rules.clients.feeds import FORMATS, compact, curated_rows, read, write
from routing_rules.clients.feeds_egern import FIELDS
from routing_rules.clients.native import run
from routing_rules.clients.subscriptions import CLIENTS, resolve, verify_text
from routing_rules.clients.guarded import subtract
from routing_rules.delivery.toolchain import tool
from routing_rules.extensions.native_check import decode
from routing_rules.extensions.build import file_info
from routing_rules.security.ad_guards import AD_PROFILES, guards
from routing_rules.security.ad_review import entries, predicates
from routing_rules.security.guard_evidence import collectors
from routing_rules.core.advertising import parents


def verify_guarded_text(root, files, exported):
    """Check every positive text format against this shard's protected matchers."""
    prefixes = {'domain': 'full:', 'domain_suffix': 'domain:'}
    if not exported or any(k not in prefixes for k, _ in exported):
        raise ValueError('Empty or unsupported guarded shard: ' + files['sing-box'])
    verify_text(files, root, exported, 'reject')
    check_payload(root / files['classical-yaml'], {FORMATS[k][0]+','+v for k,v in exported})

    # Each Egern field must occur exactly once and consume its own names.
    fields = {}
    for kind, name in exported:
        fields.setdefault(FIELDS[kind]+':', set()).add(name)
    pending = set()
    for line in (root / files['egern']).read_text(encoding='utf-8').splitlines():
        if not pending and line in fields:
            pending = fields.pop(line)
        elif pending and line.startswith('  - "') and (value := json.loads(line[4:])) in pending:
            pending.remove(value)
        else:
            raise ValueError('Unexpected guarded Egern entry: ' + files['egern'])
    if pending or fields:
        raise ValueError('Incomplete guarded Egern file: ' + files['egern'])

    # Compare the entire canonical fragment so duplicate keys, extra rules or
    # an embedded outbound cannot be hidden by flattening the domain array.
    rule = {'type': 'field', 'outboundTag': 'SELECT_OUTBOUND',
            'domain': [prefixes[k]+v for k,v in sorted(exported)]}
    expected = compact({'routing': {'rules': [rule]}}) + '\n'
    if (root / files['v2ray-routing']).read_bytes() != expected.encode('utf-8'):
        raise ValueError('Guarded Xray fragment mismatch: ' + files['v2ray-routing'])


def verify_collector_coverage(raw,exported):
    """Require suffix coverage, including project-specific ingestion subdomains."""
    for name in collectors():
        scope={('domain_suffix',p) for p in parents(name)}
        if not raw.isdisjoint(scope) and exported.isdisjoint(scope):
            raise ValueError('Collector suffix lost from guarded subscription: '+name)


def verify_apex_coverage(raw,exported,hosts):
    """Removing a suffix may exempt only the reviewed apex, not every parent."""
    check=predicates(exported)
    for kind,name in raw-exported:
        if kind=='domain_suffix' and bool(check(name))!=(name not in hosts):
            raise ValueError('Guarded subscription changed the parent decision: '+name)


def verify_pro_branches(source,hosts,changes):
    """Reconcile Plus additions against PRO, independently of the export index."""
    guarded={p for h in hosts for p in parents(h)}
    owners={}
    pending=set()
    for shard,(cuts,added,kept) in changes.items():
        for parent in cuts:
            owners.setdefault(parent,[]).append((shard,kept))
        pending.update((shard,term) for term in added)
    if owners:
        for kind,name in source:
            if kind not in ('domain','domain_suffix'):
                raise ValueError('Unexpected PRO matcher')
            if name in (hosts if kind=='domain' else guarded):
                continue
            # Walk label boundaries, not arbitrary string endings. A PRO
            # literal cannot authorize a suffix in the portable Plus file.
            for parent in parents(name):
                if parent==name:
                    continue
                for shard,kept in owners.get(parent,()):
                    if (kind,name) not in kept:
                        raise ValueError('Guarded Plus lost PRO branch: '+name)
                    pending.discard((shard,(kind,name)))
    if pending:
        raise ValueError('Unverified PRO branch in guarded Plus: '+str(min(pending)))


def check_loss_report(profile, shards):
    """Check the published loss report against differences in the actual files."""
    expected=set()
    for shard,(missing,added,kept_apex) in shards.items():
        for kind,host in missing:
            def children(predicate):
                return tuple(sorted(v for k,v in added if kind=='domain_suffix'
                                    and k==predicate and v.endswith('.'+host)))
            expected.add((shard,kind,host,kind=='domain_suffix',host in kept_apex,
                          children('domain_suffix'),children('domain')))
    rows=profile['removed']
    recorded={(r['shard'],r['kind'],r['value'],r['includes_children'],
               r['apex_retained'],tuple(r['preserved_children']),
               tuple(r.get('preserved_exact_children',()))) for r in rows}
    if (len(rows)!=len(expected) or recorded!=expected or
            profile['suffix_losses']!=sum(row[3] for row in expected)):
        raise ValueError('Advertising exception report does not match the exported shards')


def verify(root):
    root=root.resolve()
    groups=read(root/'index.json')['groups']
    clients={name:{g['id']:g for g in read(root/'subscriptions'/(name+'.json'))['groups']}
             for name in CLIENTS}
    hosts={h for a in guards(groups) for k,h in curated_rows(read(root/a['files']['sing-box']['path']))}
    changes=read(root/'ad-exceptions.json')
    if changes['hosts']!=len(hosts) or set(changes['profiles'])!=AD_PROFILES:
        raise ValueError('Invalid client ad inventory')
    providers={}
    high=0
    threats=set(entries(root,groups['threat-mini']))
    combined_suffixes=set()
    with TemporaryDirectory() as stage:
        tmp=Path(stage)
        for name in sorted(AD_PROFILES):
            expected={n:[] for n in CLIENTS}
            differences={}
            recovery={}
            count=0
            for shard in groups[name]['shards']:
                id_=shard['id']
                files={k:v['path'] for k,v in {**shard['files'],**shard['archive']}.items()}
                raw=curated_rows(read(root/files['sing-box']))
                combo=name=='balanced-combined'
                safe,removed=subtract(raw,hosts,threats if combo else ())
                files={k:'shared/'+path for k,path in files.items()}
                exported=curated_rows(read(root/files['sing-box']))
                # Only Plus may add terms to the ordinary guarded projection.
                # Reconcile every such term with the raw PRO shards below.
                if exported!=safe and (name!='global-pro-plus' or not safe.issubset(exported)):
                    raise ValueError('Client guard projection drift '+id_)
                if name=='global-pro-plus':
                    cuts={h for kind,h in removed if kind=='domain_suffix'}
                    tails=tuple('.'+h for h in cuts)
                    kept={term for term in exported if term[1].endswith(tails)}
                    recovery[id_]=(cuts,exported-safe,kept)
                missing=raw-exported
                differences[id_]=(missing,exported-raw,{v for _,v in missing if ('domain',v) in exported})
                verify_collector_coverage(raw,exported)
                verify_apex_coverage(raw,exported,hosts)
                match=predicates(exported)
                if any(match(h) for h in hosts):
                    raise ValueError('Protected client host denied '+id_)
                verify_guarded_text(root,files,exported)
                part={'id':id_,'files':{n:file_info(root,files[n]) for n in ('srs','sing-box')},
                      'count':len(exported)}
                for engine in ('sing-box','sing-box-compat'):
                    decode(root,part,engine,tmp)
                providers[id_]={'type':'file','behavior':'domain','format':'mrs','path':'./'+files['mrs']}
                count+=sum(k=='domain_suffix' for k,v in removed)
                high+=bool(removed)
                if combo:
                    combined_suffixes.update(h for kind,h in exported if kind=='domain_suffix')
                for client,(_,fmt) in CLIENTS.items():
                    expected[client].extend(resolve(files,fmt))
            if recovery:
                verify_pro_branches(entries(root,groups['global-pro']),hosts,recovery)
            check_loss_report(changes['profiles'][name],differences)
            for client,rows in clients.items():
                item=rows[name]
                if (item['files']!=expected[client] or item['common']!=expected[client]
                        or item['action']!='reject' or item['omitted']!=count
                        or item.get('validity')!=groups[name].get('validity')):
                    raise ValueError('Unsafe ad link or policy '+name+' '+client)
        if not threats or any(kind!='domain_suffix' or
                not any(p in combined_suffixes for p in parents(h)) for kind,h in threats):
            raise ValueError('Advertising exception removed a TIF Mini destination')
        if providers:
            file=tmp/'check.yaml'
            write(file,compact({'mode':'rule','rule-providers':providers,
                  'rules':['RULE-SET,'+k+',REJECT' for k in providers]+['MATCH,DIRECT']}))
            log=run(tool('mihomo'),'-t','-d',root,'-f',file,cwd=tmp,timeout=150).lower()
            if 'successful' not in log or 'level=error' in log:
                raise ValueError('Invalid guarded MRS')
    print('Verified PRO exception handling',len(hosts),'hosts',high,'changed shards',len(CLIENTS),'clients')


if __name__=='__main__':
    import sys
    verify(Path(sys.argv[1]))
