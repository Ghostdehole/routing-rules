"""Pre-subtract exact ad exceptions for clients consuming positive lists only."""
from routing_rules.clients.feeds import read, curated_rows, compact, write
from routing_rules.security.ad_guards import AD_PROFILES, require_guards
from routing_rules.security.ad_review import entries
from routing_rules.security.security_match import verified_data
from routing_rules.core.advertising import parents as domain_parents
from routing_rules.core.sources import ROOT


def pro_branches(root,groups,hosts):
    """Index raw PRO children only below Plus suffixes cut by this edition's guards."""
    guarded={p for h in hosts for p in domain_parents(h)}
    index={v:set() for k,v in entries(root,groups['global-pro-plus'])
           if k=='domain_suffix' and v in guarded}
    if index:
        # Read PRO once across all shards. Keep exact names and suffixes distinct.
        tails=tuple('.'+p for p in index)
        for kind,name in entries(root,groups['global-pro']):
            if name.endswith(tails):
                for parent in domain_parents(name):
                    if parent!=name and parent in index:
                        index[parent].add((kind,name))
    return index


def subtract(rows,hosts,threats=(),*,branches=None):
    """Subtract only predicates that actually match a protected host.

    Without a boolean NOT a suffix minus a single label is not a suffix.
    Keep separately listed children, and report the loss of implicit children.
    """
    if any(kind not in ('domain','domain_suffix') for kind,_ in rows):
        raise ValueError('Unreviewed guard projection')
    parents={p for h in hosts for p in domain_parents(h)}
    removed={(k,v) for k,v in rows if v in (hosts if k=='domain' else parents)}
    # When a parent must be omitted, explicitly retain its known ingestion
    # branches. The subset assertion prevents any new blocked destination.
    safe=rows-removed
    # A blocked ads parent can absorb a narrower TIF suffix when the union is
    # minimized. Restore those children from the independent, unmerged input.
    tails=tuple('.'+h for kind,h in removed if kind=='domain_suffix')
    if tails:
        for kind,name in threats:
            if kind!='domain_suffix' or name in parents:
                raise ValueError('Threat incorrectly covered by an exception')
            if name.endswith(tails):
                safe.add((kind,name))
    for kind,name in removed:
        if kind!='domain_suffix':
            continue
        # Exempting docs.vendor.example does not exempt vendor.example.
        # Preserve the apex as an exact predicate when subtracting its subtree.
        if name not in hosts:
            safe.add(('domain',name))
        # A broader Plus suffix can hide individual PRO entries. Restore only
        # strict descendants of this shard's original denial, never a guard.
        for scope,child in (branches or {}).get(name,()):
            if scope not in ('domain','domain_suffix') or not child.endswith('.'+name):
                raise ValueError('PRO child escapes its blocked Plus parent')
            if child not in (hosts if scope=='domain' else parents):
                safe.add((scope,child))
        for child in read(ROOT/'policies/collection-services.json').get(name,{}).get('suffixes',[]):
            if not child.endswith('.'+name) or child in parents:
                raise ValueError('Collection branch escapes its blocked parent or covers a guard')
            safe.add(('domain_suffix',child))
    return safe,removed


def loss_rows(shard,rows,safe,removed):
    """Record only restored terms, keeping literals distinct from suffixes."""
    added=safe-rows
    for kind,name in sorted(removed):
        suffix=kind=='domain_suffix'
        children=[(k,v) for k,v in added if suffix and v.endswith('.'+name)]
        row={'shard':shard,'kind':kind,'value':name,'includes_children':suffix,
             'apex_retained':('domain',name) in safe,
             'preserved_children':sorted(v for k,v in children if k=='domain_suffix')}
        exact=sorted(v for k,v in children if k=='domain')
        if exact:
            row['preserved_exact_children']=exact
        yield row


def protected_deny_lists(root,groups):
    """Return positive, safe file references. Never rewrite the signed raw data."""
    from routing_rules.extensions.build import compile_part
    predicates=require_guards(groups)
    hosts=set()
    for g in predicates:
        values=verified_data(root.resolve(),g['files']['sing-box'])[0]['domain']
        if len(values)!=g['count'] or not hosts.isdisjoint(values):
            raise ValueError('Invalid host guard predicate')
        hosts.update(values)
    threats=set(entries(root,groups['threat-mini']))
    replacements={}
    report={}
    for name in sorted(AD_PROFILES):
        group=groups[name]
        if group['policy']!='reject' or group['family']!='filter':
            raise ValueError('Unexpected ad guard target')
        branches=pro_branches(root,groups,hosts) if name=='global-pro-plus' else None
        edits=[]
        for p in group['shards']:
            rows=curated_rows(read(root/p['files']['sing-box']['path']))
            safe,removed=subtract(rows,hosts,threats if name=='balanced-combined' else (),branches=branches)
            # Keep rolling subscriptions under shared/ even when this shard
            # has no overlap today. Raw paths serve native logical rules.
            if not safe:
                raise ValueError('Empty protected ad shard')
            derived=compile_part((root/'shared',root/'shared',p['id'],safe,'reject'))
            files={k:'shared/'+v['path'] for k,v in {**derived['files'],**derived['archive']}.items()}
            if curated_rows(read(root/files['sing-box']))!=safe or subtract(safe,hosts)[1]:
                raise ValueError('Ad exceptions lost on export')
            replacements[p['id']]=files
            edits.extend(loss_rows(p['id'],rows,safe,removed))
        report[name]={'removed':edits,'suffix_losses':sum(t['includes_children'] for t in edits)}
    write(root/'ad-exceptions.json',compact({'scope':'advertising only','hosts':len(hosts),
          'strategy':'positive lists omit overlapping suffixes; raw logical profiles use exact NOT',
          'profiles':report})+'\n')
    return replacements,report
