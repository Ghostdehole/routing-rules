"""Read a public institutional source over HTTPS, including every redirect."""
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class PublisherRedirects(HTTPRedirectHandler):
    def __init__(self, hosts):
        self.hosts = hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        if target.scheme != "https":
            raise URLError("Publisher redirected away from HTTPS; keeping the verified copy")
        if target.netloc not in self.hosts:
            raise ValueError("Unexpected host in institutional source redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def open_publisher(url):
    origin = urlsplit(url)
    if origin.scheme != "https" or origin.netloc != origin.hostname:
        raise ValueError("Expected an HTTPS publisher URL")
    hosts = {origin.hostname}
    if origin.hostname in {"www.moe.gov.cn", "hudong.moe.gov.cn"}:
        hosts.update({"www.moe.gov.cn", "hudong.moe.gov.cn"})
    request = Request(url, headers={"User-Agent": "routing-rules/1 university-directory"})
    return build_opener(PublisherRedirects(hosts)).open(request, timeout=20)
