"""Explicit overlay renderer, no in-place edits of core assets or device configuration."""
from routing_rules.extensions.catalog import DECLARATIONS, EXCLUSIVE, PRESETS, COMBINED
from routing_rules.extensions.inputs import LOCK
from routing_rules.clients.feeds import compact, digest, read, write
from routing_rules.policy.slots import indexed, activate, insert, rule
from routing_rules.security.ad_guards import AD_PROFILES, parts, require_guards
from routing_rules.security.web_controls import is_control

EARLY = {'brand-ms-copilot','apple-intelligence','games-steam-download-cn',
         'games-steam-store','games-steam-community',
         'games-steam-login','cn-apple-cdn'}
LATE = {'apple-update'}
# A raw positive list cannot exclude the narrower rule. The renderer and the
# manual import examples share the same boundaries for routing and DNS.
SERVICE_ORDER = {
    'games-steam-download': ('PfSteamDownloadCn', 'PfSteamDownloadWorld'),
    'cn-video': ('PfIqiyiIntl', 'video-cn'),
    'dev-github': ('PfGithubCopilot', 'PfGithub'),
}
# For broad platform names, also preserve the separate existing download
# rule when the user did not select an explicit download override.
GUARD = {'mesh-ddns','bulk-tracker-public','bulk-tracker-private'}
# Preserve service precedence and source order within each tier. Explicit
# security decisions must win even when a host is also on a guarded ad list.
ORDER = [s['id'] for s in DECLARATIONS] + sorted(
    (s['id'] for s in LOCK['blocklists']),key=AD_PROFILES.__contains__) + [COMBINED]
ALIASES = {
    # Full-catalog clients expose PfSignal. This adds no optional router slot.
    'PfSignal':'im-signal',
    'PfNpmjs':'dev-npm','PfPython':'dev-pypi','PfRust':'dev-crates',
    'PfPaypal':'payments-paypal','PfStripe':'payments-stripe','PfWise':'payments-wise',
    'PfIbkr':'broker-ibkr','PfSchwab':'broker-schwab','PfOkx':'crypto-okx','PfBinance':'crypto-binance',
    'PfIeee':'academic-ieee','PfSpringer':'academic-springer','PfElsevier':'academic-elsevier',
    'PfSciencedirect':'academic-sciencedirect','PfIcloudprivaterelay':'apple-private-relay',
    'PfAppleUpdate':'apple-update','PfSpeedtest':'speedtest',
}
REGIONS = {
    'PfTvb':'media-hk','PfViu':'media-hk','PfBahamut':'media-tw','PfHamivideo':'media-tw',
    'PfTver':'media-jp','PfAbema':'media-jp','PfHulu':'media-us','PfBbc':'media-gb',
}


def anchor(key,group):
    if group['part']=='ranges':
        if key=='im-telegram-dc':
            return 'PfTelegram'
        return 'PfDomesticRegion'
    if group['policy']=='reject':
        return 'PfAdsSafe'
    if key in SERVICE_ORDER:
        return SERVICE_ORDER[key][1]
    if key in EARLY:
        return 'PfGoogleConnectivity'
    if key in LATE:
        return 'hong-kong'
    if key in GUARD:
        return 'PfDomesticRegion'
    return 'PfBilibiliIntl'


def slot_map(groups):
    if set(groups)!=set(ORDER) or len(ORDER)!=len(set(ORDER)):
        raise ValueError('Missing or ambiguous pack declarations')
    return [{'id':key,'enabled':False,'choices':g['choices'],'part':g['part'],
             'before':anchor(key,g),'shards':[x['id'] for x in g['shards']]}
            for key in ORDER for g in [groups[key]]]


def choices_for(groups,selected=None,presets=()):
    selected = {} if selected is None else selected
    if not isinstance(selected,dict) or selected.keys()-groups.keys():
        raise ValueError('Unknown extension')
    expanded = {}
    for preset in presets:
        if preset not in PRESETS:
            raise ValueError('Unknown preset')
        for key in PRESETS[preset]:
            expanded[key] = groups[key]['choices'][0]
    expanded.update(selected)
    if any(action not in groups[k]['choices'] for k,action in expanded.items()):
        raise ValueError('Forbidden outbound')
    for exclusive in EXCLUSIVE:
        if len(set(exclusive)&expanded.keys())>1:
            raise ValueError('Choose a single strength: '+str(exclusive))
    return expanded


def overlay(program,groups,selected,prefix='extensions/'):
    # Full catalogs can already have a selected Signal route without a router slot.
    signal = ALIASES['PfSignal']
    if signal in selected and any(row['id']=='PfSignal' and row['part']=='names'
                                  and row['outbound']!=selected[signal] for row in program['order']):
        raise ValueError(f'Conflicting choices for PfSignal and {signal}')
    # Copilot is active by default. Its pack may override that default, but
    # must not hide an explicit core choice on their shared service hosts.
    if 'ai-copilot' in selected and any(
            row['id']=='PfGithubCopilot' and row['part']=='names'
            and row['outbound'] not in ('default',selected['ai-copilot']) for row in program['order']):
        raise ValueError('Conflicting choices for PfGithubCopilot and ai-copilot')
    pending = []
    predicates = require_guards(groups) if AD_PROFILES.intersection(selected) else []
    # A caller can enable the domestic ad filter in the base or insert it as
    # an optional slot later. Both paths must land in the same order.
    ad_anchor = ('ads-cn-extra' if any(r['id']=='ads-cn-extra' for r in program['order'])
                 else 'PfAdsSafe')
    for s in slot_map(groups):
        key = s['id']
        if key not in selected:
            continue
        for p in groups[key]['shards']:
            item=rule(p['id'],p['part'],prefix+p['files']['srs']['path'],selected[key],program)
            if key in AD_PROFILES:
                item['exclude_ad_hosts']={a['id']:prefix+a['files']['srs']['path'] for a in predicates}
            if groups[key].get('segment')=='download-cn':
                item.pop('reject_udp443',None)
            before = ad_anchor if s['before']=='PfAdsSafe' else s['before']
            pending.append(((before,s['part']),item))
    return insert(program,pending)


def slot_overrides(program,groups,picked,slots):
    # A named platform outranks its regional pack. An alias, in contrast,
    # describes the same service and cannot promise two different exits.
    for k,alias in ALIASES.items():
        if k in slots and alias in picked and slots[k]!=picked[alias]:
            raise ValueError(f'Conflicting choices for {k} and {alias}')
    locations={k:groups[v]['shards'][0]['id'] for k,v in REGIONS.items()
               if k in slots and v in picked}
    if any(is_control(k) for k in slots):
        # A user-selected software deny is the first name filter, matching the
        # appliance. Resolve the first shard by policy order, never JSON order.
        filters={p['id'] for k in picked if groups[k]['family']=='filter'
                 for p in groups[k]['shards'] if p['part']=='names'}
        first=next(r['id'] for r in program['order']
                   if r['id'] in filters or r['id'] in ('ads-cn-extra','PfAdsSafe'))
        locations.update((k,first) for k in slots if is_control(k))
    return {**program,'optional_slots':[
        {**s,'before':locations[s['id']]} if s['id'] in locations else s
        for s in program['optional_slots']]}


def render_program(core,groups,selected=None,presets=(),slots=None,strict=False,prefix='extensions/'):
    base = core.strict if strict else core.base
    original = indexed(base,core.groups)
    picked = choices_for(groups,selected,presets)
    merged = overlay(original,groups,picked,prefix)
    return activate(slot_overrides(merged,groups,picked,slots or {}),slots or {})


def refs(groups):
    return [{'id':p['id'],'files':{'sing-box':p['files']['sing-box']['path']}}
            for p in parts(groups)]


def client_templates(dest,groups):
    # Consumers must choose their own proxy group. These snippets do not enable anything.
    snippets,providers,positive = {},{},{}
    predicates = require_guards(groups)
    for a in predicates:
        providers[a['id']]={'type':'file','behavior':'domain','format':'mrs',
                            'path':'./'+a['files']['mrs']['path']}
    for key,g in groups.items():
        action = {'direct':'DIRECT','reject':'REJECT','proxy':'PROXY'}[g['policy']]
        pack = []
        for p in g['shards']:
            name = p['id']
            providers[name] = {'type':'file','behavior':'domain' if p['part']=='names' else 'ipcidr',
                               'format':'mrs','path':'./'+p['files']['mrs']['path']}
            paths = {fmt: item['path'] for fmt, item in p['archive'].items()}
            if key in AD_PROFILES:
                # Match the same positive projection as the rolling subscriptions.
                # Keep the raw MRS providers for the exact AND/NOT policy below.
                paths = positive[name] = {fmt: 'shared/'+path for fmt,path in paths.items()}
            pack.append('RULE-SET,'+paths['classical']+','+action)
        snippets[key]=pack
        caution=('# Uses the protected positive lists. See ad-exceptions.json for suffix losses.\n'
                 '# Use the guarded Mihomo/renderer example for exact ad exceptions.\n'
                 '# Keep PfLocalDirect before ads for file, js, pic3, pic4 and pic5 under 40017.cn.\n'
                 '# Use exact names. Preserve independent threat checks and expiry times.\n'
                 if key in AD_PROFILES else '')
        if key in SERVICE_ORDER:
            after,before=SERVICE_ORDER[key]
            caution=f'# For both routing and DNS, insert after {after} and immediately before {before}.\n'
        write(dest/'examples'/(key+'.conf'),'# Opt-in only. Bind PROXY before use.\n'+caution+'\n'.join(pack)+'\n')
    write(dest/'mrs-providers.yaml',compact({'rule-providers':providers})+'\n')
    # The outer rule is an AND. A guard hit falls through to the user's next
    # rule. No guard may take precedence over explicit security policies.
    exclusions=','.join('(NOT,((RULE-SET,'+g['id']+')))' for g in predicates)
    for k in sorted(AD_PROFILES):
        rules=['AND,((RULE-SET,'+p['id']+'),'+exclusions+'),REJECT' for p in groups[k]['shards']]
        write(dest/'examples'/(k+'.mihomo.yaml'),compact({'rules':rules})+'\n')
    write(dest/'selections.json',compact({'schema':1,'enabled':False,'presets':PRESETS,
           'exclusive':EXCLUSIVE,'snippets':snippets,'positive_ad_files':positive,'order':slot_map(groups),
           'aliases':ALIASES,'platform_before_region':REGIONS})+'\n')


def validate_bound(core,index):
    published = read(core.clients/'index.json')
    binding = index['core']
    if any(binding[k]!=published[k] for k in ('canonical_tag','feed_tag',
             'client_checksums_sha256','data_checksums_sha256')):
        raise ValueError('Extension targets another release')
    if (digest(core.clients/'policy.json')!=binding['policy_sha256']
            or digest(core.clients/'SHA256SUMS')!=binding['client_checksums_sha256']):
        raise ValueError('Stale core file digests')
