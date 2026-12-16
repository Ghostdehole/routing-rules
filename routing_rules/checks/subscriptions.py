"""Reject broken subscription links, direction changes, and incomplete native projections."""
from hashlib import sha256
from pathlib import Path
import tempfile
from routing_rules.clients.feeds import compact, read, write
from routing_rules.clients.native import run
from routing_rules.clients.subscriptions import CLIENTS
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
        cfg=Path(temp)/'rules.json'
        write(cfg,compact({'route':{'rule_set':sets,'rules':[{'rule_set':tags,'action':'reject'}]}}))
        for name in ('sing-box','sing-box-compat'):
            run(tool(name),'check','-c',cfg,cwd=root,timeout=150)
        mm=Path(temp)/'mihomo.yaml'
        write(mm,compact({'mode':'rule','rule-providers':native,
               'rules':['RULE-SET,'+k+',DIRECT' for k in native]+['MATCH,DIRECT']}))
        run(tool('mihomo'),'-t','-d',root/'shared','-f',mm,cwd=root/'shared',timeout=180)
    print('Verified shared SRS + MRS',len(sets),len(native))


if __name__=='__main__':
    import sys
    root=Path(sys.argv[1])
    if verify_catalog(root)['branch']=='feeds':
        verify_shared(root)
