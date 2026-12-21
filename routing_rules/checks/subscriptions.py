"""Reject broken subscription links, direction changes, and incomplete native projections."""
from hashlib import sha256
from pathlib import Path
import tempfile
from routing_rules.clients.feeds import compact, read, write
from routing_rules.clients.native import run
from routing_rules.clients.subscriptions import CLIENTS
from routing_rules.clients.portable import BASE, DEST
from routing_rules.checks.provider_files import check_native_files
from routing_rules.delivery.toolchain import tool


def verify_catalog(root):
    directory=read(root/'subscriptions.json')
    if set(directory['clients'])!=set(CLIENTS):
        raise ValueError('Missing client')
    sums={s.split('  ',1)[1] for s in (root/'SHA256SUMS').read_text(encoding='utf8').splitlines()}
    for fmt,meta in directory['clients'].items():
        data=read(root/meta['index'])
        rows=data['groups']
        sig=sha256(compact([(g['id'],g['label'],g['action'],g['family']) for g in rows]).encode()).hexdigest()
        if (sig!=directory['order_sha256'] or data['order_sha256']!=sig or data['client']!=fmt
                or data['canonical_tag']!=directory['canonical_tag'] or data['base']!=directory['raw']
                or len(rows)!=directory['count'] or len({r['id'] for r in rows})!=len(rows)
                or meta['exact']!=sum(not r['omitted'] for r in rows)):
            raise ValueError('Subscription drift in '+fmt)
        for row in rows:
            if any(not row[k] or not set(row[k])<=sums for k in ('files','common')):
                raise ValueError('Unsealed subscription target '+row['id'])
    print('Checked client directories',len(CLIENTS),'x',directory['count'],sig)
    return directory


def verify_shared(root):
    root=root.resolve()
    gaps=read(root/'parity.json')['groups']
    if not gaps:
        return
    native=read(root/'shared/mrs/rule-providers.yaml')['rule-providers']
    sets=[{'tag':k,'type':'local','format':'binary','path':str(root/'shared/sing-box'/(k+'.srs'))}
          for k in sorted(gaps)]
    tags=[r['tag'] for r in sets]
    with tempfile.TemporaryDirectory() as temp:
        check_native_files(root/'shared',gaps,native,Path(temp))
        cfg=Path(temp)/'rules.json'
        write(cfg,compact({'route':{'rule_set':sets,'rules':[{'rule_set':tags,'action':'reject'}]}}))
        for name in ('sing-box','sing-box-compat'):
            run(tool(name),'check','-c',cfg,cwd=root,timeout=150)
        mm=Path(temp)/'mihomo.yaml'
        write(mm,compact({'mode':'rule','rule-providers':native,
               'rules':['RULE-SET,'+k+',DIRECT' for k in native]+['MATCH,DIRECT']}))
        run(tool('mihomo'),'-t','-d',root/'shared','-f',mm,cwd=root/'shared',timeout=180)
    print('Verified shared SRS + MRS',len(sets),len(native))


def verify_ordered_lists(root):
    """Compare the ordered fragments to each independently emitted subscription."""
    program=read(root/'policy.json')
    dns={'dns-public-cn','dns-public-world'}
    actions={r['id']:r['outbound'] for r in program['order']
             if r['part']=='names' and r['id'] in dns}
    if actions.keys()!=dns:
        raise ValueError('Missing stock public DNS selectors')
    for client in CLIENTS:
        rows=read(root/f'subscriptions/{client}.json')['groups']
        if {r['id']:r['action'] for r in rows if r['id'] in dns}!=actions:
            raise ValueError('Public DNS recommendation differs from stock policy: '+client)
        if client=='surge':
            surge={r['id']:r['files'] for r in rows}
        elif client=='quantumult-x':
            quantum={r['id']:r['files'] for r in rows}
    remote=(root/'quantumult-x/rules.conf').read_text(encoding='utf-8').splitlines()
    ordered=(root/'surge/rules.conf').read_text(encoding='utf-8').splitlines()
    if len(ordered)<3 or ordered[1]!='[Rule]' or ordered[-1]!='FINAL,PROXY':
        raise ValueError('Invalid Surge template')
    rules=iter(ordered[2:-1])
    for item in program['order']:
        key,part=item['id'],item['part']
        if part not in ('names','ranges'):
            continue
        action=DEST[item['outbound']]
        if key in dns:
            policy=action.lower()
            single,=quantum[key]
            path=f'portable/{key}.{part}.qx.list'
            prefix=BASE+path+f', tag={key}-{part}, force-policy={policy},'
            if (actions[key]!=item['outbound'] or sum(line.startswith(prefix) for line in remote)!=1):
                raise ValueError('Quantumult X public DNS template differs from stock policy')
            for destination in (single,path):
                lines=(root/destination).read_text(encoding='utf-8').splitlines()
                if not lines or any(line.rsplit(',',1)[-1]!=policy for line in lines):
                    raise ValueError('Quantumult X public DNS action mismatch: '+destination)
        single,=surge[key]
        wanted={line for line in (root/single).read_text(encoding='utf-8').splitlines()
                if line.startswith(('IP-CIDR,','IP-CIDR6,'))==(part=='ranges')}
        if not wanted:
            continue
        parts=next(rules,'').split(',')
        tail=[action]+(['no-resolve'] if part=='ranges' else [])
        if (len(parts)<3 or parts[0]!='RULE-SET' or parts[2:]!=tail or parts[1] not in (
                BASE+f'classical/{key}.list',BASE+f'portable/{key}.{part}.list',
                BASE+f'portable/{key}.{part}.surge.list')):
            raise ValueError('Surge selector order or action mismatch: '+key)
        linked=root/parts[1].removeprefix(BASE)
        if set(linked.read_text(encoding='utf-8').splitlines())!=wanted:
            raise ValueError('Surge template lost or widened conditions: '+key)
    if next(rules,None) is not None:
        raise ValueError('Unexpected trailing Surge selector')


if __name__=='__main__':
    import sys
    root=Path(sys.argv[1])
    if verify_catalog(root)['branch']=='feeds':
        verify_ordered_lists(root)
        verify_shared(root)
