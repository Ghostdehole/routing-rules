"""Inclusive IPv4 and IPv6 interval unions for offline policy checks."""
from bisect import bisect_right


def intervals(networks):
    by_family={4:[],6:[]}
    for net in networks:
        by_family[net.version].append((int(net.network_address),int(net.broadcast_address)))
    for version,rows in by_family.items():
        merged=[]
        for low,high in sorted(rows):
            if merged and low<=merged[-1][1]+1:
                merged[-1]=(merged[-1][0],max(high,merged[-1][1]))
            else:
                merged.append((low,high))
        by_family[version]=merged
    return by_family


def subtract(left, right):
    """Subtract ordered inclusive intervals from one address family."""
    j = 0
    for start, end in left:
        while j < len(right) and right[j][1] < start:
            j += 1
        k = j
        while k < len(right) and right[k][0] <= end:
            cut, through = right[k]
            if start < cut:
                yield start, cut - 1
            start = max(start, through + 1)
            if start > end:
                break
            k += 1
        if start <= end:
            yield start, end


class AddressSpace:
    """Index the union within one rule only. Never merge across policy priorities."""

    def __init__(self, networks):
        self.bounds = {
            version: ([lo for lo, _ in rows], [hi for _, hi in rows])
            for version, rows in intervals(networks).items()
        }

    def covers(self, ip):
        starts, ends = self.bounds[ip.version]
        value = int(ip)
        i = bisect_right(starts, value) - 1
        return i >= 0 and ends[i] >= value

    def contains(self, net):
        starts, ends = self.bounds[net.version]
        i = bisect_right(starts, int(net.network_address)) - 1
        return i >= 0 and ends[i] >= int(net.broadcast_address)

    def overlaps(self, net):
        starts, ends = self.bounds[net.version]
        i = bisect_right(starts, int(net.broadcast_address)) - 1
        return i >= 0 and ends[i] >= int(net.network_address)
