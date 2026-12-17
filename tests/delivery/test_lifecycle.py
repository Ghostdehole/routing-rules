import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from routing_rules.checks.lifecycle import inventory, audit, REGISTRY, ROOT


class LifecycleTest(unittest.TestCase):
    def test_real_inventory(self):
        data = inventory(ROOT)
        self.assertTrue({REGISTRY,'policies/precedence.json','sources/allowlists.json',
                         'policies/wechat.json','NOTICES.txt'} <= data.keys())

    def test_mutation_and_traversal(self):
        with TemporaryDirectory() as d:
            root = Path(d)
            record = root / '.cache/fixed.json'
            file = root / REGISTRY
            for name in ('sources','policies','domains','licenses'):
                (root / name).mkdir()
            for name in ('policies/first','domains/direct.txt','licenses/source'):
                (root / name).write_bytes(b'original')
            spec = {'schema':1,'fixed':{'all':['sources','policies','domains/direct.txt','licenses']},
                    'dynamic':['.cache','dist','export'],'publication':['feeds','extensions','release']}
            file.write_text(json.dumps(spec))
            audit('snapshot',record,root)
            (root/'.cache/remote').write_bytes(b'new')
            self.assertEqual(audit('check',record,root),4)
            for name in ('policies/first','policies/new',REGISTRY):
                p = root/name
                before = p.read_bytes() if p.exists() else None
                p.write_bytes((before or b'') + b' ')
                with self.assertRaisesRegex(ValueError,'changed reviewed inputs'):
                    audit('check',record,root)
                if before is None:
                    p.unlink()
                else:
                    p.write_bytes(before)
            for forbidden in ('sources/overlap','../leak','/tmp','C:/tmp','dist'):
                spec['dynamic'] = ['.cache','dist','export',forbidden]
                file.write_text(json.dumps(spec))
                with self.assertRaisesRegex(ValueError,'Unsafe or overlapping'):
                    inventory(root)
