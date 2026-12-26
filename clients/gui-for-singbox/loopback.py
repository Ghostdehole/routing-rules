"""Loopback-only SRS origin, two fake proxy exits and DNS responders for the real cores."""
from contextlib import contextmanager, ExitStack
import copy
import hashlib
from http.server import BaseHTTPRequestHandler
import json
import secrets
import socket
import socketserver
import struct
import subprocess
import threading
import time
from types import SimpleNamespace
from urllib.parse import quote
from urllib.request import Request, build_opener, ProxyHandler

HOST = "127.0.0.1"
LOCAL = "127.0.0.11"
REMOTE = "127.0.0.22"
U16 = struct.Struct("!H")


def take(sock, count):
    body = bytearray()
    while len(body) < count:
        part = sock.recv(count - len(body))
        if not part:
            raise EOFError
        body.extend(part)
    return bytes(body)


def dns_answer(sock, address):
    while True:
        query = take(sock, U16.unpack(take(sock, 2))[0])
        end = query.index(b"\0", 12) + 5
        qtype = U16.unpack(query[end - 4:end - 2])[0]
        if address == REMOTE and query[12:end - 4] == b"\x11rr-remote-failure\x07invalid\x00":
            # Only the remote fixture fails. A fallback to the local fixture
            # would return a positive response and fail the regression.
            answer = query[:2] + bytes.fromhex("81820001000000000000") + query[12:end]
        else:
            result = (socket.inet_pton(socket.AF_INET6, "2001:db8::" + address.split(".")[-1])
                      if qtype == 28 else socket.inet_aton(address))
            answer = (query[:2] + bytes.fromhex("81800001000100000000") + query[12:end]
                      + bytes.fromhex("c00c") + U16.pack(qtype) + bytes.fromhex("000100000001")
                      + U16.pack(len(result)) + result)
        sock.sendall(U16.pack(len(answer)) + answer)


class Origin(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        key = self.path.removeprefix("/")
        data = self.server.env.files.get(key)
        if not data:
            return self.send_error(404)
        self.server.env.loaded.add(key)
        self.send_response(200)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class Stub(socketserver.BaseRequestHandler):
    def handle(self):
        sock, env = self.request, self.server.env
        sock.settimeout(10)
        try:
            if self.server.role == "local":
                return dns_answer(sock, LOCAL)
            # Only reply to the synthetic profile. Never dial the requested destination.
            assert take(sock, 1) == b"\x05"
            methods = take(sock, take(sock, 1)[0])
            identity = self.server.role
            if identity == "witness":
                assert 2 in methods
                sock.sendall(b"\x05\x02")
                assert take(sock, 1) == b"\x01"
                identity = take(sock, take(sock, 1)[0]).decode("ascii")
                assert identity.startswith("Pf") and identity.isalnum()
                assert take(sock, take(sock, 1)[0]) == b"fixture-only"
                sock.sendall(b"\x01\x00")
            else:
                sock.sendall(b"\x05\x00")
            version, command, _, kind = take(sock, 4)
            assert (version, command) == (5, 1)
            if kind == 3:
                host = take(sock, take(sock, 1)[0]).decode()
            else:
                host = socket.inet_ntop(socket.AF_INET if kind == 1 else socket.AF_INET6,
                                        take(sock, 4 if kind == 1 else 16))
            port = U16.unpack(take(sock, 2))[0]
            sock.sendall(bytes.fromhex("050000017f0000010010"))
            if host == HOST and port == env.ports["origin"]:
                return Origin(sock, self.client_address, self.server)
            if host == HOST and port == env.ports["remote"]:
                return dns_answer(sock, REMOTE)
            assert port in (80, 443, 853)
            sock.recv(2048)
            value = (identity + " " + host).encode()
            sock.sendall(b"HTTP/1.0 200 OK\r\n\r\n" + value)
        except (OSError, EOFError):
            pass


class Server(socketserver.ThreadingTCPServer):
    daemon_threads = True
    request_queue_size = 192


@contextmanager
def lab():
    env = SimpleNamespace(ports={"secret": secrets.token_hex(20)}, loaded=set(), files={})
    with ExitStack() as stack:
        for role in ("a", "b", "local", "witness"):
            server = stack.enter_context(Server((HOST, 0), Stub))
            server.role, server.env = role, env
            env.ports[role] = server.server_address[1]
            threading.Thread(target=server.serve_forever, daemon=True).start()
            stack.callback(server.shutdown)
        with ExitStack() as temporary:
            for key in ("control", "mixed", "dns", "remote", "origin"):
                sock = temporary.enter_context(socket.socket())
                sock.bind((HOST, 0))
                env.ports[key] = sock.getsockname()[1]
        yield env


def lookup(ports, domain, expected, qtype=1):
    name = b"".join(bytes([len(x)]) + x.encode() for x in domain.split(".")) + b"\x00"
    query = bytes.fromhex("d00d01000001000000000000") + name + U16.pack(qtype) + U16.pack(1)
    with socket.create_connection((HOST, ports["dns"]), timeout=5) as sock:
        sock.sendall(U16.pack(len(query)) + query)
        answer = take(sock, U16.unpack(take(sock, 2))[0])
    assert answer[:2] == query[:2]
    if expected in ("reject", "failure"):
        assert answer[3] & 15 == (3 if expected == "reject" else 2), (domain, answer.hex())
    elif qtype == 28:
        expected_v6 = "2001:db8::" + expected.split(".")[-1]
        assert answer[3] & 15 == 0 and socket.inet_ntop(socket.AF_INET6, answer[-16:]) == expected_v6, domain
    else:
        assert answer[3] & 15 == 0 and socket.inet_ntoa(answer[-4:]) == expected, (domain, answer.hex())


def probe(ports, domain, exit_name, port=80):
    with socket.create_connection((HOST, ports["mixed"]), timeout=5) as sock:
        host = domain if port == 80 else f"{domain}:{port}"
        sock.sendall(("GET http://" + host + "/ HTTP/1.0\r\nHost: " + host + "\r\n\r\n").encode())
        with sock.makefile("rb") as f:
            data = f.read()
    assert data.endswith((exit_name + " " + domain).encode()), (domain, exit_name, data[-120:])


@contextmanager
def running(exe, cwd, config, ports):
    path = cwd / "isolated.json"
    path.write_text(json.dumps(config, ensure_ascii=False), encoding="utf-8")
    opener = build_opener(ProxyHandler({}))

    def call(key, method="GET", body=None):
        url = f"http://{HOST}:{ports['control']}/" + key
        req = Request(url, method=method, data=None if body is None else json.dumps(body).encode(),
                      headers={"Authorization": "Bearer " + ports["secret"], "Content-Type": "application/json"})
        with opener.open(req, timeout=3) as res:
            return json.loads(res.read() or b"null")

    logs = cwd / "core.log"
    with logs.open("wb") as output:
        proc = subprocess.Popen([exe, "run", "-c", path], cwd=cwd, stdout=output, stderr=subprocess.STDOUT)
        try:
            deadline = time.monotonic() + 50
            while proc.poll() is None and time.monotonic() < deadline:
                try:
                    if call("version"):
                        break
                except OSError:
                    time.sleep(.15)
            else:
                raise RuntimeError("Isolated core failed to start")
            yield call
        except BaseException:
            print(logs.read_text(encoding="utf-8", errors="replace")[-1600:].replace(ports["secret"], "***"))
            raise
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=6)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()



def isolate_native(data, mock, ports):
    """Keep all native selector and policy bindings. Replace only external I/O with test fixtures."""
    config = copy.deepcopy(data)
    config["experimental"] = copy.deepcopy(mock["experimental"])
    config["inbounds"] = copy.deepcopy(mock["inbounds"])
    # Copy the loopback transports, never the mock profile's outbound names.
    # The official generator localizes the selector and its detour together.
    remote = next(s for s in data["dns"]["servers"] if s["tag"] == "Remote-DNS")
    tags = {o["tag"] for o in config["outbounds"] if o["type"] == "selector"}
    assert remote["detour"] in tags, "Native remote DNS must use an existing selector"
    config["dns"]["servers"] = copy.deepcopy(mock["dns"]["servers"])
    for server in config["dns"]["servers"]:
        if server["tag"] == "Remote-DNS":
            server["detour"] = remote["detour"]
    assert all(not s.get("detour") or s["detour"] in tags for s in config["dns"]["servers"])
    config["route"]["default_domain_resolver"] = {"server": "Local-DNS"}
    # The GUI's stock example has its own remote providers. They must never be
    # queried by the loopback run. Preserve their references with inert content.
    for s in config["route"]["rule_set"]:
        if s["tag"].startswith("rrfilter."):
            # Map the immutable extension origin into the same loopback-only
            # namespace as the main feed, without changing the original output.
            s["url"] = s["url"].split("/routing-rules/")[0] + "/routing-rules/feeds/extensions/sing-box/" + s["url"].split("/")[-1]
        elif not s["tag"].startswith("rr."):
            tag = s["tag"]
            s.clear()
            s.update(type="inline", tag=tag, rules=[{"domain": ["unused.invalid"]}])
    for o in config["outbounds"]:
        if o["type"] == "socks":
            assert o["server"] == HOST
            o["server_port"] = ports["b"] if o["tag"] == "候选 1" else ports["a"]
        elif o["type"] == "urltest":
            # Stop the GUI's synthetic health-check group from probing any URL.
            o["type"] = "selector"
            for k in ("url", "interval", "tolerance"):
                o.pop(k, None)
    config["route"]["rules"][:0] = [{"action": "sniff", "timeout": "100ms"},
                                   {"inbound": ["test-dns"], "action": "hijack-dns"}]
    return config


def exercise(exe, cwd, result, env, root, second="测试节点 2"):
    config, labels, ports = copy.deepcopy(result["config"]), result["labels"], env.ports
    env.loaded.clear()
    for entry in config["route"]["rule_set"]:
        if entry["tag"].startswith(("rr.", "rrfilter.")):
            assert entry["url"].startswith(root)
            entry["url"] = f"http://{HOST}:{ports['origin']}/" + entry["url"][len(root):]
    expected = {o["tag"]: o for o in config["outbounds"] if o["tag"] in labels.values()}
    started = time.monotonic()
    with running(exe, cwd, config, ports) as api:
        print(f"Remote cold start (loopback): {len(labels)} selectors, {len(env.loaded)} binaries, "
              f"{time.monotonic() - started:.2f}s", flush=True)
        assert env.loaded == {s["url"][len(root):] for s in result["config"]["route"]["rule_set"]
                              if s["tag"].startswith(("rr.", "rrfilter."))}, "Some SRS files were never requested"
        assert api("configs")["mode"] == "rule"
        groups = api("proxies")["proxies"]
        assert len(expected) == len(labels)
        for label, obj in expected.items():
            item = groups[label]
            assert item["type"] == "Selector" and item["all"] == obj["outbounds"], label
            assert item["now"] == obj["default"], label

        changed = set()

        def switch(key):
            changed.add(labels[key])
            api("proxies/" + quote(labels[key], safe=""), "PUT", {"name": second})

        probe(ports, "www.youtube.com", "a")
        switch("PfYoutube")
        probe(ports, "www.youtube.com", "b")
        probe(ports, "github.com", "a")
        probe(ports, "www.google.com", "a")
        switch("PfGithub")
        probe(ports, "github.com", "b")
        if "PfSteamStore" in labels:
            # A newly published platform must be independently switchable, including after restart.
            probe(ports, "mrbeast.store", "a")
            lookup(ports, "mrbeast.store", REMOTE)
            switch("PfMrbeast")
            probe(ports, "mrbeast.store", "b")
            probe(ports, "feastables.com", "b")
            probe(ports, "www.twitch.tv", "a")
            # Exercise every built-in and pre-existing group individually. The only
            # other controller changes here are intentional per-platform switches.
            target = labels["PfGoogleGmail"]
            choices = [o["tag"] for o in config["outbounds"] if o["type"] in ("selector", "urltest", "block", "direct")
                       and o["tag"] not in expected]
            assert len(choices) == 8
            for option in choices + [expected[target]["default"]]:
                api("proxies/" + quote(target, safe=""), "PUT", {"name": option})
                current = api("proxies")["proxies"]
                assert current[target]["now"] == option
                assert current[labels["PfGoogle"]]["now"] == expected[labels["PfGoogle"]]["default"]
                assert current[labels["PfYoutube"]]["now"] == second
            # A child must win over its family and switching one must not move its sibling.
            switch("PfSteamStore")
            probe(ports, "store.steampowered.com", "b")
            probe(ports, "steamcommunity.com", "a")
            switch("PfSteamCommunity")
            probe(ports, "music.youtube.com", "a")
            switch("PfYoutubeMusic")
            probe(ports, "music.youtube.com", "b")
            probe(ports, "mail.google.com", "a")
            switch("PfGoogleGmail")
            probe(ports, "mail.google.com", "b")
            probe(ports, "www.google.com", "a")
            probe(ports, "drive.google.com", "a")
            switch("PfSignal")
            probe(ports, "signal.org", "b")
        else:
            switch("PfSteam")
        probe(ports, "store.steampowered.com", "b")
        probe(ports, "steamcommunity.com", "b")
        probe(ports, "cdn.steamcontent.com", "a")
        for domain, expected_dns in [
            ("long.weixin.qq.com", LOCAL), ("servicewechat.com", LOCAL),
            ("www.bistu.edu.cn", LOCAL), ("www.chaoxing.com", LOCAL),
            ("alibaba.cdn.steampipe.steamcontent.com", LOCAL), ("cdn.steamcontent.com", REMOTE),
            ("www.youtube.com", REMOTE), ("github.com", REMOTE), ("connectivitycheck.gstatic.com", REMOTE),
            ("rr-no-such-name.invalid", REMOTE), ("use-application-dns.net", "reject"),
            ("googleads.g.doubleclick.net", "reject"), ("www.bilibili.com", LOCAL),
        ]:
            lookup(ports, domain, expected_dns)
        lookup(ports, "rr-no-such-name.invalid", REMOTE, 28)
        for qtype in (1, 28):
            lookup(ports, "rr-remote-failure.invalid", "failure", qtype)
        api("configs", "PATCH", {"mode": "global"})
        probe(ports, "www.youtube.com", "a")
        api("configs", "PATCH", {"mode": "direct"})
        lookup(ports, "github.com", LOCAL)
        api("configs", "PATCH", {"mode": "rule"})
        probe(ports, "www.youtube.com", "b")
    with running(exe, cwd, config, ports) as api:
        groups = api("proxies")["proxies"]
        for label, obj in expected.items():
            assert groups[label]["now"] == (second if label in changed else obj["default"]), label
        probe(ports, "www.youtube.com", "b")
        if "PfGoogleGmail" in labels:
            probe(ports, "mail.google.com", "b")
            probe(ports, "drive.google.com", "a")
            probe(ports, "mrbeast.store", "b")
    print("Loaded all SRS, independent selectors, DNS, modes and restart persistence OK", flush=True)


def check_directory_files(result, root, files):
    """The catalog exercise enables every Pf choice, not native-only protection."""
    expected = {file for _, part, _, file in result["plan"] if part != "protocol"}
    expected.update(f"sing-box/{item[0]}.srs" for item in result["catalog"])
    available = {name for name in files if not name.startswith("extensions/")}
    combined = expected | {"sing-box/ads-cn-extra.srs"}
    if any(row[0].startswith("reviewed-") for row in result["plan"]):
        combined.add("sing-box/reviewed-cn.srs")
    if available != combined:
        raise ValueError(f"Unaccounted desktop binaries: {sorted(available ^ combined)}")
    counts = {}
    for kind in ("custom", "full"):
        entries = [s for s in result[kind]["route"]["rule_set"] if s["tag"].startswith("rr.")]
        urls = {entry["url"] for entry in entries}
        if len(entries) != len(urls) or not all(url.startswith(root) for url in urls):
            raise ValueError(f"Duplicate or foreign directory binary in {kind}")
        actual = {url[len(root):] for url in urls}
        if not actual <= expected or (kind == "full" and actual != expected):
            raise ValueError(f"{kind} catalog binary mismatch: extra {sorted(actual - expected)}, "
                             f"missing {sorted(expected - actual) if kind == 'full' else []}")
        counts[kind] = len(actual)
    return counts


def exercise_directory(exe, folder, result, env, root, assets):
    # Reuse the checked bytes on disk for the compact loader's two catalog tests.
    counts = check_directory_files(result, root, env.files)
    assets.mkdir(exist_ok=True)
    for key, data in env.files.items():
        path = assets / hashlib.sha256(data).hexdigest()
        if not path.exists():
            path.write_bytes(data)
    for kind in ("custom", "full"):
        config = copy.deepcopy(result[kind])
        for entry in config["route"]["rule_set"]:
            if not entry["tag"].startswith("rr."):
                continue
            assert entry["url"].startswith(root)
            file = entry.pop("url")[len(root):]
            entry.pop("update_interval")
            entry.update(type="local", path=str(assets / hashlib.sha256(env.files[file]).hexdigest()))
        cwd = folder / kind
        cwd.mkdir()
        with running(exe, cwd, config, env.ports) as api:
            proxies = api("proxies")["proxies"]
            original_tags = {o["tag"] for o in result["example"]["outbounds"]}
            selectors = [s for s in config["outbounds"] if s["type"] == "selector" and s["tag"] not in original_tags]
            for s in selectors:
                proxy = proxies[s["tag"]]
                assert proxy["now"] == s["default"] and proxy["all"] == s["outbounds"], s["tag"]
            if kind == "custom":
                probe(env.ports, "mail.google.com", "b")
                probe(env.ports, "music.youtube.com", "b")
                probe(env.ports, "www.youtube.com", "a")
                probe(env.ports, "www.google.com", "a")
                probe(env.ports, "steamcommunity.com", "b")
                probe(env.ports, "store.steampowered.com", "a")
                probe(env.ports, "alibaba.cdn.steampipe.steamcontent.com", "a")
                lookup(env.ports, "alibaba.cdn.steampipe.steamcontent.com", REMOTE)
                lookup(env.ports, "www.netflix.com", "reject")
                lookup(env.ports, "browser.360.cn", "reject")
                lookup(env.ports, "signal.org", LOCAL)
                lookup(env.ports, "long.weixin.qq.com", LOCAL)
            else:
                services = sum(row[2] != "PfAdsSafe" for row in result["catalog"])
                assert len(selectors) == len(result["labels"]) + services
                probe(env.ports, "www.youtube.com", "a")
                lookup(env.ports, "long.weixin.qq.com", LOCAL)
                lookup(env.ports, "servicewechat.com", LOCAL)
                lookup(env.ports, "www.chaoxing.com", LOCAL)
                lookup(env.ports, "www.bistu.edu.cn", LOCAL)
                lookup(env.ports, "www.bilibili.com", LOCAL)
                lookup(env.ports, "github.com", REMOTE)
                lookup(env.ports, "connectivitycheck.gstatic.com", REMOTE)
        print(f"{kind}: {counts[kind]} verified SRS, {len(selectors)} live selectors OK", flush=True)
