"""Detect writes to reviewed policy/evidence during daily builds."""
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = 'sources/lifecycle.json'


def inventory(root):
    root = Path(root)
    doc = json.loads((root / REGISTRY).read_bytes())
    fixed = [name for group in doc['fixed'].values() for name in group]
    paths = fixed + doc['dynamic']
    if (doc['schema'] != 1 or not {'sources','policies','domains/direct.txt','licenses'} <= set(fixed)
            or not {'.cache', 'dist', 'export'} <= set(doc['dynamic'])
            or doc['publication'] != ['feeds','extensions','release']):
        raise ValueError('Incomplete lifecycle inventory')
    for name in paths:
        if (not name or name.startswith('/') or '\\' in name or ':' in name
                or set(name.split('/')) & {'', '.', '..', '.git'}
                or paths.count(name) != 1 or any(name.startswith(p + '/') for p in paths)):
            raise ValueError('Unsafe or overlapping path: ' + name)
    records = {}
    for name in fixed:
        p = root / name
        if not p.exists() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
            raise ValueError('Missing or redirected fixed input: ' + name)
        count = 0
        for f in ([p] if p.is_file() else p.rglob('*')):
            if f.is_symlink():
                raise ValueError('Redirected input: ' + str(f))
            if f.is_dir() or ('__pycache__' in f.parts and f.suffix == '.pyc'):
                continue
            records[f.relative_to(root).as_posix()] = sha256(f.read_bytes()).hexdigest()
            count += 1
        if not count:
            raise ValueError('Empty fixed input: ' + name)
    return records


def audit(mode, path, root=ROOT):
    data = inventory(root)
    if mode == 'snapshot':
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(json.dumps(data, sort_keys=True), encoding='utf-8')
    elif mode == 'check':
        previous = json.loads(path.read_bytes())
        changed = sorted(p for p in data.keys() | previous.keys() if data.get(p) != previous.get(p))
        if changed:
            raise ValueError('Daily build changed reviewed inputs: ' + ', '.join(changed[:20]))
    else:
        raise ValueError('Unknown action')
    return len(data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('snapshot','check'))
    parser.add_argument('record', type=Path)
    args = parser.parse_args()
    print(f'Fixed inputs {args.mode}: {audit(args.mode, args.record)} files')
