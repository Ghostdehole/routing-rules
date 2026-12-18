"""Compare the lookup index with independent ipaddress membership checks."""
import ipaddress
import random
import unittest

from routing_rules.core.address_space import AddressSpace


class AddressIndex(unittest.TestCase):
    def test_stream_of_both_families_and_inclusive_endpoints(self):
        rng=random.Random(17)
        networks=[]
        queries=[]
        for cls,bits in [(ipaddress.IPv4Address,32),(ipaddress.IPv6Address,128)]:
            for _ in range(48):
                address=cls(rng.getrandbits(bits))
                net=ipaddress.ip_network((address,rng.randint(7,bits)),strict=False)
                networks.extend([net,net,ipaddress.ip_network(address)])
                for endpoint in (net.network_address,net.broadcast_address):
                    queries.extend(cls(int(endpoint)+delta) for delta in (-1,0,1)
                                   if 0<=int(endpoint)+delta<2**bits)
            queries.extend(cls(ip) for ip in (0,2**bits-1))
        rng.shuffle(networks)
        index=AddressSpace(iter(networks))
        for ip in queries:
            self.assertEqual(index.covers(ip),any(ip in n for n in networks),str(ip))

    def test_merged_neighbors_holes_and_separate_address_families(self):
        net=ipaddress.ip_network
        ip=ipaddress.ip_address
        index=AddressSpace(map(net,['0.0.0.0/1','128.0.0.0/1','::1/128','::3/128']))
        self.assertTrue(index.contains(net('0.0.0.0/0')))
        self.assertTrue(index.covers(ip('255.255.255.255')))
        self.assertTrue(index.overlaps(net('::/126')))
        self.assertFalse(index.contains(net('::/126')))
        self.assertFalse(index.covers(ip('::2')))
        self.assertFalse(index.overlaps(net('::2/128')))
        self.assertFalse(AddressSpace(iter(())).covers(ip('0.0.0.0')))
