"""Real sing-box, isolated loopback DNS stubs. No recursive resolution or forwarding."""
from pathlib import Path
import secrets
import socket
import socketserver
import struct
import subprocess
import tempfile
import threading
import time

from routing_rules.clients.feeds import compact
from routing_rules.policy.routing import render, fixture
from routing_rules.delivery.toolchain import tool


def query(host):
    name = b''.join(bytes([len(p)])+p.encode('ascii') for p in host.split('.'))+b'\0'
    return secrets.token_bytes(2)+struct.pack('!HHHHH',256,1,0,0,0)+name+b'\x00\x01\x00\x01'


def answer(packet, origin, audit):
    pos = 12
    labels = []
    while packet[pos]:
        length = packet[pos]
        if length > 63:
            raise ValueError('Unexpected compressed question')
        labels.append(packet[pos+1:pos+1+length].decode('ascii'))
        pos += 1+length
    name = '.'.join(labels).lower()
    audit.append((name,origin))
    fail = name.startswith('both-down.') or (name.startswith('retry.') and origin=='alternate')
    header = packet[:2]+struct.pack('!HHHHH',0x8182 if fail else 0x8180,1,0 if fail else 1,0,0)
    record = b'\xc0\x0c'+struct.pack('!HHIH',1,1,30,4)+bytes([192,0,2,{'adg':1,'primary':2,'alternate':3}[origin]])
    return header + packet[12:pos+5] + (b'' if fail else record)


def exact(sock,n):
    data=b''
    while len(data)<n:
        part=sock.recv(n-len(data))
        if not part:
            raise EOFError
        data+=part
    return data


class Local(socketserver.BaseRequestHandler):
    def handle(self):
        query_packet, udp = self.request
        udp.sendto(answer(query_packet,'adg',self.server.audit),self.client_address)


class MockDetour(socketserver.BaseRequestHandler):
    """Only acknowledge two loopback destinations; reply with synthetic test data."""
    def handle(self):
        sock = self.request
        sock.settimeout(4)
        try:
            version, count = exact(sock,2)
            if version != 5 or 0 not in exact(sock,count):
                raise ValueError('A SOCKS5 test connection was expected')
            sock.sendall(b'\x05\x00')
            if exact(sock,8) != b'\x05\x01\x00\x01\x7f\x00\x00\x01':
                raise ValueError('Non-local test destination refused')
            port = int.from_bytes(exact(sock,2),'big')
            origin = {15301:'primary',15302:'alternate'}[port]
            sock.sendall(b'\x05\x00\x00\x01\x7f\x00\x00\x01\x00\x00')
            while True:
                size = int.from_bytes(exact(sock,2),'big')
                result = answer(exact(sock,size),origin,self.server.audit)
                sock.sendall(len(result).to_bytes(2,'big')+result)
        except (OSError,EOFError):
            return


def probe(clients, program, name='sing-box', sentinels=()):
    config = fixture(render(program))
    events=[]
    with socketserver.ThreadingUDPServer(('127.0.0.1',0),Local) as adg, \
            socketserver.ThreadingTCPServer(('127.0.0.1',0),MockDetour) as proxy, \
            tempfile.TemporaryDirectory() as scratch:
        for server in (adg,proxy):
            server.daemon_threads=True
            server.audit=events
            threading.Thread(target=server.serve_forever,kwargs={'poll_interval':.03},daemon=True).start()
        with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as trial:
            trial.bind(('127.0.0.1',0))
            port=trial.getsockname()[1]
        config['inbounds']=[{'type':'direct','tag':'lab','listen':'127.0.0.1','network':'udp','listen_port':port}]
        config['route']['rules'].insert(0,{'inbound':['lab'],'action':'hijack-dns'})
        for resolver in config['dns']['servers']:
            if resolver['tag']=='adg':
                if resolver['server']!='127.0.0.1' or resolver['server_port']!=3053 or 'detour' in resolver:
                    raise ValueError('Unexpected ADG wiring')
                resolver['server_port']=adg.server_address[1]
            else:
                if resolver['type']!='https' or resolver['detour']!='proxy':
                    raise ValueError('Only remote DNS via proxy is valid')
                resolver.update(type='tcp',server='127.0.0.1',server_port=15301 if resolver['tag']=='remote' else 15302)
                resolver.pop('tls')
        for outbound in config['outbounds']:
            if outbound['type']=='socks':
                outbound['server_port']=proxy.server_address[1]
        config['log']={'level':'error'}
        file=Path(scratch)/'config.json'
        file.write_bytes(compact(config).encode())
        with (Path(scratch)/'log').open('w+b') as log:
            process=subprocess.Popen([str(tool(name)),'--disable-color','run','-c',str(file)],
                                     cwd=clients,stdout=log,stderr=subprocess.STDOUT)
            try:
                tests=[
                    ('pay.weixin.qq.com',{'adg'}),('stun.weixin.qq.com',{'adg'}),
                    ('www.12306.cn',{'adg'}),('www.chaoxing.com',{'adg'}),
                    ('api.github.com',{'primary','alternate'}),('connectivitycheck.gstatic.com',{'primary','alternate'}),
                    ('stun.l.google.com',set() if program['options']['reject_foreign_stun'] else {'primary','alternate'}),
                    ('unknown.invalid',{'primary','alternate'}),
                    ('retry.youtube.com',{'primary','alternate'}),('both-down.youtube.com',{'primary','alternate'}),
                    ('retry.invalid',{'primary','alternate'}),('both-down.invalid',{'primary','alternate'}),
                    ('use-application-dns.net',set()),('dns.google',set())]
                if sentinels:
                    expected=dict(tests)
                    if program['options'].get('extra_ads'):
                        from routing_rules.security.ad_guards import BILI_ROLES
                        expected.update({h:set() for h in BILI_ROLES})
                    for case in sentinels:
                        allowed={'adg'} if case['direction']=='direct' else {'primary','alternate'}
                        for host in case['hosts']:
                            if expected.setdefault(host,allowed)!=allowed:
                                raise ValueError('Conflicting loopback expectation '+host)
                    expected['unmapped.routing-rules.invalid']={'primary','alternate'}
                    tests=list(expected.items())
                checks=[]
                for i,(host,allowed) in enumerate(tests):
                    start = time.monotonic()
                    result = b''
                    packet = query(host)
                    while True:
                        if process.poll() is not None:
                            log.seek(0)
                            raise RuntimeError('Loopback core stopped: '+log.read().decode('utf-8','replace')[-550:])
                        try:
                            with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as client:
                                client.settimeout(.15 if i==0 else 5)
                                client.connect(('127.0.0.1',port))
                                client.send(packet)
                                result=client.recv(4096)
                            break
                        except (TimeoutError,ConnectionResetError,ConnectionRefusedError):
                            if i==0 and time.monotonic()-start<10:
                                time.sleep(.04)
                                continue
                            if host.startswith('both-down.'):
                                break
                            raise
                    seen = {origin for q,origin in events if q==host}
                    code = result[3]&15 if result else None
                    if (not seen<=allowed or (allowed and not seen) or (result and result[:2]!=packet[:2])
                            or (not allowed and code!=3)
                            or (host.startswith('both-down.') and (seen!=allowed or code==0))
                            or (host.startswith('retry.') and (seen!=allowed or result[-1:]!=b'\x02'))
                            or (not host.startswith('both-down.') and allowed and (code!=0 or result[-4:-1]!=b'\xc0\x00\x02'))):
                        raise ValueError(f'Unexpected DNS result for {host}: {seen}, rcode {code}')
                    checks.append({'query':host,'responders':sorted(seen),'rcode':code})
                permitted={host for host,allowed in tests if 'adg' in allowed}
                if any(origin=='adg' and host not in permitted for host,origin in events):
                    raise ValueError('Unexpected request sent to ADG')
                return {'compiler':name,'checks':checks,'adg_unexpected':0,
                        'scope':'loopback synthetic DNS answers and proxy transport, no public traffic'}
            finally:
                process.terminate()
                try:
                    process.wait(timeout=4)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                adg.shutdown()
                proxy.shutdown()
