"""End-device policies stay outside router builds and web blocking lists."""
from collections import Counter
import json
from pathlib import Path
import tempfile
import shutil

from routing_rules.clients.native import compile_file,run
from routing_rules.delivery.toolchain import tool
from routing_rules.security.miit import BASE, encode, records_at, summary, terminal


def groups(data):
    yield 'miit-fraud-android','package_name',terminal(data)
    yield 'hp-media-windows','process_name',['HPMediaNetwork.exe']


def audit_index(data):
    counts = Counter(r['kind'] for notice in data['notices'] for r in notice['rows'])
    return {'schema':1,'date':data['as_of'],'default_enabled':False,'router':False,
            'notice_rows':counts,'catalog':'../miit/records.json','groups':[
                {'id':name,'field':field,'members':len(members),
                 'source':'../miit/records.json' if field=='package_name' else
                 'https://www.windowsdigitals.com/turn-off-hp-sponsored-ad-notifications/',
                 'files':[name+suffix for suffix in ('.json','.srs','.yaml','.list')]}
                for name,field,members in groups(data)]}


def payload(field, members):
    # An empty list must not become an empty rule, which matches everything.
    source = {'version':3,'rules':[{field:members}] if members else []}
    lines = ['PROCESS-NAME,'+name for name in members]
    return {'.json':encode(source),'.list':''.join(s+'\n' for s in lines),
            '.yaml':('payload:\n'+''.join('  - '+s+'\n' for s in lines)) if lines else 'payload: []\n'}


def export(clients,sing_box,ledger=None):
    data = records_at(ledger)
    notices,root = clients/'security/miit',clients/'security/terminal'
    for folder in (notices,root):
        folder.mkdir(exist_ok=True,parents=True)
    (notices/'records.json').write_bytes(encode(data).encode())
    report = summary(data)+'\n[逐项记录和原文索引](records.json) · [终端规则使用说明](../terminal/README.md)\n'
    (notices/'README.md').write_bytes(report.encode())
    (root/'index.json').write_bytes(encode(audit_index(data)).encode())
    lines = ['# 本机应用联网控制','','仅供运行代理的设备选用。默认关闭，路由器不能从转发数据中识别手机包名或电脑进程。','',
             '| 设备与选择 | 条数 | sing-box | Mihomo |','| --- | ---: | --- | --- |']
    for name,field,members in groups(data):
        for ext,body in payload(field,members).items():
            (root/(name+ext)).write_bytes(body.encode())
        compile_file(sing_box,'srs',(root/(name+'.json')).read_bytes(),root/(name+'.srs'))
        label = 'Android · 工信部涉诈情况通报' if field=='package_name' else 'Windows · HP 推广通知进程'
        lines.append(f'| {label} | {len(members)} | [SRS]({name}.srs) · [JSON]({name}.json) | '
                     f'[classical YAML]({name}.yaml) · [文本]({name}.list) |')
    lines += ['', '在本机客户端启用应用识别后，可把选中的规则集放在常规分流前，先记录匹配，再按需拒绝。'
              '未授权应用识别时无法保证命中。Mihomo 需支持进程识别，采用 classical，不使用仅能表达域名或 IP 的 MRS。',
              '', 'Android 包名只来自[工信部原件](../miit/README.md)。通报不能证明每个版本都有问题。'
              '记录缺少包名、仅有商店 ID 或只有用户权益问题时不生成终端拒绝项。',
              '', 'Windows 仅匹配 [HP 推广通知进程](https://www.windowsdigitals.com/turn-off-hp-sponsored-ad-notifications/)。'
              '不会屏蔽 HP、Microsoft 或 Windows Update 的域名。进程名不代表数字签名或恶意判定。','']
    (root/'README.md').write_bytes('\n'.join(lines).encode())


def check(clients):
    root = clients/'security/terminal'
    data = records_at(clients/'security/miit/records.json')
    if json.loads((root/'index.json').read_bytes()) != audit_index(data):
        raise ValueError('Terminal policy summary mismatch')
    actual = {x['sha256'] for x in data['notices']}
    if any(x['sha256'] not in actual for x in json.loads(BASE.read_bytes())):
        raise ValueError('Missing reviewed MIIT snapshot')
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        for name,field,members in groups(data):
            for ext,body in payload(field,members).items():
                if (root/(name+ext)).read_bytes()!=body.encode():
                    raise ValueError('Terminal policy drift')
            for key in ('sing-box','sing-box-compat'):
                path = (root/(name+'.srs')).resolve()
                run(tool(key),'rule-set','decompile','--output',tmp/'decoded.json',path)
                decoded = json.loads((tmp/'decoded.json').read_bytes()).get('rules',[])
                if (not members and decoded) or (members and
                        (len(decoded)!=1 or set(decoded[0])!={field}
                         or (decoded[0][field] != members and
                             (len(members)!=1 or decoded[0][field]!=members[0])))):
                    raise ValueError('Terminal binary changes application identities')
                obj = {'route':{'rule_set':[{'type':'local','tag':'app','format':'binary','path':str(path)}],
                                'rules':[{'rule_set':'app','action':'reject'}]}}
                (tmp/'check.json').write_bytes(encode(obj).encode())
                run(tool(key),'check','-c',tmp/'check.json')
            shutil.copyfile(root/(name+'.yaml'),tmp/'apps.yaml')
            config = ('mode: rule\nrule-providers:\n  apps:\n    type: file\n    behavior: classical\n'
                      '    path: ./apps.yaml\nrules:\n  - RULE-SET,apps,REJECT\n  - MATCH,DIRECT\n')
            (tmp/'config.yaml').write_bytes(config.encode())
            run(tool('mihomo'),'-d',tmp,'-t','-f',tmp/'config.yaml')
    print(summary(data))


if __name__ == '__main__':
    import sys
    check(Path(sys.argv[1]))
