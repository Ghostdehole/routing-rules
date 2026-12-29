"""Regional public OSS bucket hosts. Keep this distinct from exact application pins."""
# 2026-12-29. Use the region column, never a guessed region string, an internal
# endpoint, a transfer accelerator, a tenant CNAME, an IP or the entire service.
REGIONS = "https://help.aliyun.com/zh/oss/user-guide/regions-and-endpoints"
BUCKETS = "https://help.aliyun.com/zh/oss/user-guide/access-oss-via-bucket-domain-name"
ENDPOINTS = ("cn-hongkong.oss.aliyuncs.com", "eu-central-1.oss.aliyuncs.com")
CHILD, PARENT = "PfAliyunIntl", "PfAlibabaIntl"


def bind(rows):
    """Append to the two existing choices after ranking, retaining their GeoSite sources."""
    owners = [r for r in rows if r["id"] in {CHILD, PARENT}]
    if ([r["id"] for r in owners] != [CHILD, PARENT]
            or owners[0]["rank"] >= owners[1]["rank"]
            or [r["outbound"] for r in owners] != ["inherit", "default"]
            or any(r["position"] != "before_world" for r in owners)):
        raise ValueError("Review OSS region selector order")
    terms = ["domain:" + host for host in ENDPOINTS]
    for row, tag in zip(owners, ("aliyun@!cn", "alibaba@!cn")):
        names = row["domains"]
        if names[:1] != ["geosite:" + tag] or any(not name.startswith("full:") for name in names[1:]):
            raise ValueError("Review OSS selector scope: " + row["id"])
    for row in owners:
        row["domains"].extend(terms)


def witnesses():
    for endpoint in ENDPOINTS:
        yield endpoint
        yield "rr-oss-witness." + endpoint


def check_owner(verdict, selected=False):
    expected = CHILD if selected else PARENT
    for host in witnesses():
        owner, action = verdict(host)
        if (owner, action) != (expected, "proxy"):
            raise ValueError(f"OSS first hit for {host} was {owner}/{action}, expected {expected}/proxy")
