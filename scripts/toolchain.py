"""Install the pinned official compilers in an isolated, non-system directory."""
import argparse
import gzip
from hashlib import sha256
from pathlib import Path
import os
import platform
import shutil
import subprocess
import tarfile
import tempfile
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(os.getenv("ROUTING_TOOLS", ROOT / ".cache" / "p2tools"))
GEOIP = "v0.0.0-20261108002638-dcb3001639b4"
VERSIONS = {"sing-box": "1.14.9", "sing-box-compat": "1.14.7",
            "mihomo": "1.19.35", "xray": "26.11.9", "geoip": GEOIP}
SPECS = {
    "sing-box": ("SagerNet/sing-box", "sing-box-1.14.9-windows-amd64.zip",
                 "51fe912f6b357aca1863a747e9e521603c922fdc1557eecbef5f1271186c76f1",
                 "sing-box-1.14.9-linux-amd64.tar.gz",
                 "24cadd90f6907ea0c5786a7dd61a3bfc1aa6b6fd0c4455fcf8737b57f6018f33"),
    "sing-box-compat": ("SagerNet/sing-box", "sing-box-1.14.7-windows-amd64.zip",
                        "61b1041bf371c8c275fca15987419110a1a4f4fae3221d89b40c6b4b84cb9924",
                        "sing-box-1.14.7-linux-amd64.tar.gz",
                        "f75e976ec0159c7d4734708d66247303a3f5c923614aa37c5764bfd82e57b97a"),
    "mihomo": ("MetaCubeX/mihomo", "mihomo-windows-amd64-compatible-v1.19.35.zip",
               "ef7dd4dfd66a3c0f89325b6a69a946ca0962f5419c2e35df70d64647cde5dc6a",
               "mihomo-linux-amd64-compatible-v1.19.35.gz",
               "798912cbd19709af3851cfa774870c60750f6475d78dbf3379b56c68cd81ed6f"),
    "xray": ("XTLS/Xray-core", "Xray-windows-64.zip",
             "1262522266337b824f07beb8e1375786b437683b3890105469088f8e17e0a69d",
             "Xray-linux-64.zip", "b651f7e1d9966ee2c1b1ee1bf8b52c72771824d3065dce96bbc8bcc19ed95f82")
}


def tool(name):
    return TOOLS / (name + (".exe" if platform.system() == "Windows" else ""))


def install(name):
    repo, *files = SPECS[name]
    win = platform.system() == "Windows"
    file, expected = files[:2] if win else files[2:]
    url = f"https://github.com/{repo}/releases/download/v{VERSIONS[name]}/{file}"
    with tempfile.TemporaryDirectory(dir=TOOLS) as tmp:
        tmp = Path(tmp)
        archive, out = tmp / file, tmp / "compiled"
        for attempt in range(3):
            try:
                with urlopen(url, timeout=100) as src, archive.open("wb") as dest:
                    if not src.url.startswith("https://"):
                        raise ValueError("Unexpected download redirect")
                    shutil.copyfileobj(src, dest)
                if sha256(archive.read_bytes()).hexdigest() != expected:
                    raise ValueError("Archive hash mismatch for " + name)
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        exe = ("sing-box" if name.startswith("sing-box") else name) + (".exe" if win else "")
        if file.endswith(".zip"):
            with zipfile.ZipFile(archive) as data:
                member, = [m for m in data.namelist() if Path(m).name == exe or
                           (name == "mihomo" and m.endswith(".exe"))]
                out.write_bytes(data.read(member))
        elif file.endswith(".tar.gz"):
            with tarfile.open(archive) as data:
                member, = [m for m in data if m.isfile() and Path(m.name).name == exe]
                out.write_bytes(data.extractfile(member).read())
        else:
            with gzip.open(archive) as data:
                out.write_bytes(data.read())
        out.chmod(0o755)
        out.replace(tool(name))
        print(name, VERSIONS[name], expected, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-go", action="store_true", help="Use a prebuilt pinned V2Fly geoip CLI")
    parser.add_argument("--only", action="append", choices=sorted(SPECS), help="Install an isolated verifier")
    args = parser.parse_args()
    if platform.system() not in ("Windows", "Linux") or platform.machine().lower() not in ("amd64", "x86_64"):
        raise RuntimeError("Pinned downloads are available for x86_64 Windows and Linux")
    TOOLS.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        pending = [pool.submit(install, name) for name in (args.only or SPECS)]
        if not args.skip_go and not args.only:
            import os
            subprocess.run(["go", "install", "-trimpath", "github.com/v2fly/geoip@" + GEOIP],
                           env={**os.environ, "GOBIN": str(TOOLS), "CGO_ENABLED": "0", "GOTOOLCHAIN": "local"},
                           timeout=480, check=True)
        for job in pending:
            job.result()
    if not args.only and not tool("geoip").is_file():
        raise FileNotFoundError("Missing V2Fly geoip")


if __name__ == "__main__":
    main()
