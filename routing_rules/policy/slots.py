"""Inactive routing slots. Never append a no-op to the execution array used by LuCI."""
from pathlib import Path

from routing_rules.clients.feeds import read
from routing_rules.security.web_controls import is_control

ROOT = Path(__file__).resolve().parents[2]
SLOTS = read(ROOT / 'policies/extension-slots.json')['slots']
SERVICES = frozenset(s['id'] for s in SLOTS if s['id'].startswith('Pf'))


def indexed(program, groups):
    catalog = {g['id']: g for g in groups}
    if len(SERVICES) != 25 or len(SLOTS) != 27 or {s['id'] for s in SLOTS} != (
            SERVICES | {'ads-cn-extra', 'cn-bgp-agreement'}):
        raise ValueError('Incomplete selector inventory')
    slots = []
    for slot in SLOTS:
        key = slot['id']
        group = catalog[key]
        part = 'ranges' if key == 'cn-bgp-agreement' else 'names'
        actions = (['default','hy2'] if key in SERVICES else
                   ['direct'] if part == 'ranges' else ['reject'])
        if (actions != slot['choices'] or not group.get('has_'+part)
                or group['outbound'] != ('inherit' if key in SERVICES else actions[0])):
            raise ValueError('Review changed selector semantics: '+key)
        anchors = [r['priority'] for r in program['order'] if r['id'] == slot['before'] and r['part'] == part]
        if len(anchors) != 1:
            raise ValueError('Missing or ambiguous insertion point: '+key)
        slots.append({'id':key, 'choices':actions, 'enabled':False, 'part':part,
                      'file':group['files'].get('srs-'+part,group['files']['srs']),
                      'before':slot['before'], 'base_priority':anchors[0]})
    # Selective restrictions are separate from routing choices. Turning an
    # optional reject off resumes the existing policy, including earlier blocks.
    anchor = next((r for r in program['order'] if r['id']=='PfAdsSafe' and r['part']=='names'), None)
    for g in sorted((g for g in groups if is_control(g['id'])), key=lambda g:g['rank']):
        if (not anchor or g['outbound']!='inherit' or not g['has_names'] or g.get('has_ranges')
                or any(r['id']==g['id'] for r in program['order'])):
            raise ValueError('Unsafe or enabled optional control: '+g['id'])
        slots.append({'id':g['id'],'choices':['reject'],'enabled':False,'part':'names',
                      'file':g['files']['srs'],'before':'PfAdsSafe','base_priority':anchor['priority']})
    return {**program, 'optional_slots':slots}


def expected_for(stored, program, groups):
    # An unextended pinned release must remain readable without weakening
    # comparison of its original order, options, DNS or transport fields.
    return indexed(program, groups) if 'optional_slots' in stored else program


def rule(key, part, file, action, program):
    result = {'id':key, 'part':part, 'file':file, 'outbound':action}
    if part == 'names':
        result['dns'] = {'direct':'adg','reject':'reject'}.get(action,'remote')
    if program['options']['block_foreign_quic'] and action in ('default','hy2'):
        result['reject_udp443'] = True
    return result


def insert(program, additions):
    pending = list(additions)
    rows = []
    for row in program['order']:
        for anchor, item in pending[:]:
            if (row['id'],row['part']) == anchor:
                rows.append(item)
                pending.remove((anchor,item))
        rows.append(row)
    if pending:
        raise ValueError('Missing insertion point')
    return {**program, 'order':[dict(r,priority=i) for i,r in enumerate(rows,1)]}


def activate(program, choices):
    slots = {s['id']:s for s in program['optional_slots']}
    if not isinstance(choices,dict) or choices.keys()-slots.keys():
        raise ValueError('Unknown optional service')
    additions = []
    # Multiple slots can share the same anchor. A user deny precedes the
    # domestic advertising toggle regardless of the order of the choices.
    for key in sorted(slots,key=lambda k:not is_control(k)):
        s=slots[key]
        if key not in choices:
            continue
        action = choices[key]
        if action not in s['choices']:
            raise ValueError('Disallowed selection: '+key)
        existing = [r for r in program['order'] if r['id'] == key]
        if existing:
            if len(existing)==1 and existing[0]['outbound']==action:
                continue
            raise ValueError('Cannot override an already selected rule: '+key)
        before=s['before']
        if is_control(key) and before=='PfAdsSafe' and any(r['id']=='ads-cn-extra' for r in program['order']):
            before='ads-cn-extra'
        additions.append(((before, s['part']), rule(key,s['part'],s['file'],action,program)))
    return insert(program, additions)
