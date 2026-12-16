"""Independent gate for messaging, mini-programs, calls and payment exemptions."""
import argparse
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from routing_rules.clients.feeds import read, curated_rows
from routing_rules.clients.native import run, WORKERS
from routing_rules.policy.protected_services import wechat
from routing_rules.policy.replay import Matcher, wechat_cases
from routing_rules.delivery.toolchain import tool


def matches(path, value, name='sing-box'):
    msg=run(tool(name),'--disable-color','rule-set','match','-f','binary',path,value).lower()
    if not msg.strip() or 'not match' in msg or 'no rule matched' in msg:
        return False
    if 'match rules.' not in msg:
        raise ValueError('Unexpected native matcher response')
    return True


def check(out):
    clients=out/'clients'
    groups=read(clients/'catalog.json')['groups']
    row=next(g for g in groups if g['id']=='PfWechat')
    if row['outbound']!='direct' or curated_rows(read(clients/row['files']['sing-box']))!=wechat():
        raise ValueError('WeChat exemption differs from reviewed inventory')
    cases=list(wechat_cases())
    # Independent anchors must not disappear if the evidence file changes.
    essential={'long.weixin.qq.com','szlong.weixin.qq.com','short.weixin.qq.com','mmbiz.qpic.cn',
               'mmsns.qpic.cn','servicewechat.com','pay.weixin.qq.com','api.mch.weixin.qq.com',
               'tenpay.com','dns.weixin.qq.com','119.29.29.98','119.29.29.99','119.28.28.98',
               'stun.weixin.qq.com','voip.weixin.qq.com','mp.weixin.qq.com'}
    if essential - {v for _,v,_ in cases}:
        raise ValueError('Missing mandatory WeChat coverage')
    matcher=Matcher(clients,groups)
    for profile in ('policy','strict-policy'):
        program=read(clients/f'{profile}.json')
        for _,host,kind in cases:
            fields={'host':host} if kind=='domain' else {'ip':host}
            for port,udp in ((443,False),(443,True),(3478,True),(5349,True),(8080,False)):
                if matcher.evaluate(program,**fields,port=port,udp=udp,protocol='stun' if udp else '')!=('PfWechat','direct'):
                    raise ValueError('Shadowed WeChat service: '+host)
            if kind=='domain' and matcher.evaluate(program,host=host,dns=True)!=('PfWechat','adg'):
                raise ValueError('WeChat DNS detour changed')
    checks=[]
    for value in sorted({v for _,v,_ in cases}):
        for key,want in (('PfWechat',True),('ads',False),('ads-cn-extra',False),('rtc-world-reject',False)):
            checks.append((key,value,want))
    for value in ('wechat.com.evil.invalid','notweixin.qq.com','x.servicewechat.com.bad.invalid',
                  'stun.cloudflare.com','119.29.29.100','101.32.104.4'):
        checks.append(('PfWechat',value,False))
    def exercise(item):
        key,value,want,engine=item
        if matches(clients/'sing-box'/(key+'.srs'),value,engine)!=want:
            raise ValueError(f'Native WeChat check failed on {engine} {key}: {value}')
    checks=[(*row,engine) for engine in ('sing-box','sing-box-compat') for row in checks]
    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(exercise,checks))
    counts={'profiles':2,'chains':len(set(k for k,_,_ in cases)),'samples':len(cases),
            'native_matches':len(checks),'status':'passed'}
    print(json.dumps(counts),flush=True)
    return counts


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('out',type=Path)
    check(cli.parse_args().out)
