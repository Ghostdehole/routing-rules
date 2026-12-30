"""Resolve upstream category relationships without changing default routes."""
from collections import defaultdict


# Keep aggregate evidence in GeoSite without creating an early, selectable
# platform that shadows the actual services. GreatFire itself is a service.
# https://github.com/Loyalsoldier/v2ray-rules-dat#geositedat
EXCLUDE = {'gfw', 'greatfire-analyzer', 'cn', 'china-list', 'private', 'test',
           'connectivity-check', 'win-extra', 'win-spy', 'win-update', 'easylist',
           'rsshub-3rd', 'anime', 'sci', 'x'}


def collection(tag):
    return tag.startswith(('category-', 'tld-', 'geolocation-')) or tag in EXCLUDE


def mainland_only(entries, cn_marked, regional, cn, abroad):
    # The regional rule includes every non-collection @cn matcher. A compiler
    # can remove exact names from the broad cn set if a suffix covers them.
    # Full coverage is required. A partial @cn attribute is not a country vote.
    return (entries <= cn_marked or entries <= regional or
            (entries <= cn and entries.isdisjoint(abroad)))


def sort_platforms(rows, positions):
    """Keep GitHub after same-weight peers such as Gemini within its own slot."""
    rows.sort(key=lambda r: (positions[r['position']], r['rank'], r['id'] == 'PfGithub', r['id']))


def order_children(rows, index, includes, late):
    """Preserve the base order except for explicitly included optional children."""
    positions = {r['id']: i for i, r in enumerate(rows)}
    services = {r['id'] for r in rows if r['position'] == 'before_proxyfront'}
    optional = {r['id'] for r in rows if r['outbound'] == 'inherit'} - set(late)
    children = defaultdict(set)
    for tag, parent in index.items():
        if parent not in services:
            continue
        for name, attrs in includes(tag):
            child = index.get(name)
            # Filtered includes are not evidence for moving the entire child.
            # Multiple upstream names with one fingerprint have one selector.
            if not attrs and child != parent and child in services and child in optional:
                children[parent].add(child)

    ordered, emitted, visiting = [], set(), set()

    def emit(key):
        if key in emitted:
            return
        if key in visiting:
            raise ValueError('Cyclic platform inclusion: ' + key)
        visiting.add(key)
        for child in sorted(children.get(key, ()), key=positions.get):
            emit(child)
        visiting.remove(key)
        ordered.append(rows[positions[key]])
        emitted.add(key)

    if len(positions) != len(rows):
        raise ValueError('Duplicate platform IDs before ordering')
    for row in rows:
        emit(row['id'])
    return ordered
