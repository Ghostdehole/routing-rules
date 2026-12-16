"""Compare family-specific interval unions, independent of CIDR compression."""
import hashlib
import ipaddress
import json

from routing_rules.core.supplement import intervals

ENDPOINT='https://core.telegram.org/resources/cidr.txt'
# Reviewed legacy editions did not have a separate proof in manifest.json.
REVIEWED={'source_sha256':'3ecd072cedf72eceee6961b18a51e37f905d5ce4a656a5d24cf5fea63e6ec651',
          'union_sha256':'861904693bfe5acde4696a3dc42dd4c158324225849d18a2f4e94393ee0ad47c',
          'upstream_prefixes':14}


def union_hash(nets):
    raw=json.dumps(intervals(nets),separators=(',',':'),sort_keys=True).encode()
    return hashlib.sha256(raw).hexdigest()


def dc_proof(raw,compiled):
    nets=[ipaddress.ip_network(row) for row in raw.decode('ascii').splitlines()
          if row and not row.startswith('#')]
    if (not 8<=len(nets)<=100 or len(set(nets))!=len(nets) or {n.version for n in nets}!={4,6}
            or any(not n.is_global or n.is_multicast or n.prefixlen < {4:16,6:28}[n.version] for n in nets)):
        raise ValueError('Review changed DC scope')
    digest=union_hash(nets)
    if union_hash(compiled)!=digest:
        raise ValueError('Telegram DC ranges changed in GeoIP')
    return {'source_sha256':hashlib.sha256(raw).hexdigest(),'union_sha256':digest,'upstream_prefixes':len(nets)}
