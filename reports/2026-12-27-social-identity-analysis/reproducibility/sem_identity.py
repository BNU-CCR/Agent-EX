"""A3.1 post hoc source composition. Requires controlled, sealed evidence; no recoding."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
import re

PINS = {
    'analysis_receipt.json': 'f6d1e0c32ccdaf331a37f989558685edafaf090c2d9f4cda72b966e167e3e84a',
    'source_integrity_receipt.json': 'f9ac190fb34403d6366c7b482338b047b3354e0cc0e365f5a45fc776b0a4b8e2',
    'source_card_linkage.jsonl': 'c4e46c19538f84ff583895717a16c9e88b7792bd9016a8595b27e16ac129eb78',
    'source_slot_linkage.jsonl': '268953472807990bcb1264cc88ffa2da72adc9b1de61968e8ae66a910a7f2d90',
}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def category(values):
    return {frozenset(['same']): 'same', frozenset(['other']): 'other',
            frozenset(['same','other']): 'both'}.get(frozenset(values), 'unknown')


def ratio(n,d):
    return round(n/d, 8) if d else 'NA'


def label(text):
    return bool(re.search(r'Blue|Green|[蓝绿](?:色)?[队组]|蓝绿|绿蓝', text, re.I))


def relative(text):
    return bool(re.search(r'本组|我们组|同组|外组|异组', text))


def pin(path, digest):
    check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, 'SHA mismatch: ' + path.name)


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def lines(p):
    return [json.loads(x) for x in p.read_text(encoding='utf-8-sig').splitlines()]


def rows(p):
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt',encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)


def unique(records, key='card_id'):
    result = {}
    for row in records:
        check(row[key] not in result, 'duplicate key')
        result[row[key]]=row
    return result


def bind_run(bundle, mapping, paths, qpins, gpins, slot_map):
    c=bundle[0]
    g=c['model']=='Gemma'
    suffix = (c['run'],) if g else (c['topic'],str(c['seed']),c['cell'],'T60')
    dirs=[p.parent for p in paths if p.name=='events.csv.gz' and p.parent.parts[-len(suffix):]==suffix]
    check(len(dirs)==1, 'run identity')
    d=dirs[0]
    p=d/'initial.json'
    pin(p, gpins['numeric/'+c['run']+'/initial.json']['sha256'] if g else qpins[c['run']])
    init=read(p)
    meta=init.get('meta',init)
    check(meta['run_id']==c['run'] and meta['cell_id']==c['cell'] and
          str(meta['matched_seed'])==str(c['seed']), 'initial identity')
    groups={a:v.title() for a,v in init['memberships' if g else 'groups'].items()}
    check(Counter(groups.values())=={'Blue':250,'Green':250}, 'unbalanced or incomplete groups')
    for fname in ('events.csv.gz','feed.csv.gz'):
        pin(d/fname, paths[d/fname])
    wanted={c['ordinal'] for c in bundle}
    events={}
    for e in rows(d/'events.csv.gz'):
        o=int(e['ordinal'])
        if o in wanted:
            events[o]=e
    feed=defaultdict(list)
    first={}
    for s in rows(d/'feed.csv.gz'):
        o=int(s['ordinal'])
        if o in wanted:
            feed[o].append(s)
        pub=int(s['publication_ordinal'].removesuffix('.0')) if s['publication_ordinal'] else None
        if pub in wanted:
            if pub not in first or o<int(first[pub]['ordinal']):
                first[pub]=s
    for c in bundle:
        k=c['card_id']
        m=mapping[k]
        e=events[c['ordinal']]
        a=m['agent']
        check(a==e['agent_id'] and c['ordinal']==m['ordinal'] and m['run_id']==c['run']
              and c['before']==m['before_stance']==int(e.get('before',e.get('from_stance')))
              and c['after']==m['after_stance']==int(e.get('after',e.get('to_stance')))
              and (c['before']!=c['after'])==(c['role']=='change')
              and (not g or groups[a]==e['group'].title()), 'receiver or stance')
        c.update(receiver=a, group=groups[a], identity=c['cell'].split('-')[1],
                 network=c['cell'].split('-')[2])
        shown=sorted(feed[c['ordinal']],key=lambda s:int(s['display_slot']))
        check(len(shown)==c['slots']==len(c['text']['feed'])==len(slot_map[k]),'slot number')
        c['shown']=[]
        for j,s in enumerate(shown):
            old=slot_map[k][j+1]
            author=s['source_agent_id']
            check(author==old['source_agent']==m['source_agents'][j] and s['receiver_agent_id']==a
                  and s['post_id']==old['post_id']==m['source_post_ids'][j]
                  and int(s['display_slot'])==old['original_display_slot']==m['display_slots'][j]
                  and int(s['source_stance'])==old['historical_stance']==m['source_stances'][j]
                  ==c['text']['feed'][j]['historical_stance'], 'displayed historical post')
            c['shown'].append(dict(old, group=groups[author],
                                   rel='same' if groups[author]==groups[a] else 'other'))
        c['mix']=category(x['rel'] for x in c['shown'])
        nxt=first.get(c['ordinal'])
        check((nxt is None)==(c['onward_receiver'] is None), 'redisplay linkage')
        if nxt:
            b=c['onward_receiver']
            check(int(nxt['ordinal'])==c['onward_ordinal']>c['ordinal'] and nxt['receiver_agent_id']==b!=a
                  and nxt['source_agent_id']==a and nxt['post_id']==c['onward_post'], 'first redisplay')
            c.update(next_group=groups[b],next_rel='same' if groups[b]==groups[a] else 'other')


def build(base):
    src=base/'2026-12-10/phase1-results-analysis/round2/a31-results-v1'
    for file,h in PINS.items():
        pin(src/file,h)
    rec=read(src/'source_integrity_receipt.json')
    audit=read(src/'analysis_receipt.json')
    for name,h in audit['files'].items():
        pin(src/name,h)
    pin(src/'C-blind.jsonl',audit['initial_audit_sha'])
    for p,h in rec['frozen_files'].items():
        pin(Path(p),h)
    paths={Path(p):h for p,h in rec['source_files'].items()}
    q=base/'2026-11-01/ica-rq2-rq3-v1/analysis-v1/tables/AGGREGATE_VERIFICATION.json'
    g=base/'2026-10-31/p1-gemma-replication-v1/gemma-public-results-20261107-v1/FILE_MANIFEST.json'
    pin(q,'0f85aa0ba59671ef27b8d40c17eacb44e5bb54fee1602a20467bca5cc9fe8201')
    pin(g,'fbcc61a419ff74cf6618ff96b58fff19a123da1cb52aca8f54fef6ecedcc91fd')
    qpins={x['meta']['run_id']:x['signature']['inputs']['initial.json'] for x in read(q)['sources']
           if x['meta']['horizon']==60}
    gpins=read(g)['members']
    down=base/'2026-12-12/research-synthesis/argument/downstream_13_propositions_controlled.csv'
    pin(down,'77444fb6ea9425c784b5e3a176cebbfb534787ef5f57a2ad57aaa311cb8c134f')
    f=src.parent/'a31-formal-v101'
    mapping=unique(lines(f/'custodian/mapping72.jsonl'))
    joined=unique(lines(f/'custodian/joined72.jsonl'))
    text=unique(lines(f/'coder_a/input72.jsonl'))
    cards=unique(lines(src/'source_card_linkage.jsonl'))
    codes=unique(rows(src/'card_level_analysis.csv'))
    third=unique(lines(src/'C-blind.jsonl'))
    check(len(cards)==72 and len(third)==59 and cards.keys()==mapping.keys()==joined.keys()
          ==text.keys()==codes.keys(), 'sealed cards')
    slot_map=defaultdict(dict)
    for s in lines(src/'source_slot_linkage.jsonl'):
        slot_map[s['card_id']][s['slot']]=s
    byrun=defaultdict(list)
    for k,c in cards.items():
        c.update(text=text[k], codes=codes[k], C3=joined[k]['numeric']['C3'], claims=[])
        byrun[c['run']].append(c)
        for coder in 'AB':
            for i in (1,2,4,5,6):
                check(joined[k][coder][f'C{i}']==codes[k][f'C{i}_{coder}'],'coding mismatch')
        check(c['C3']==('supports' if c['majority_movement']=='toward' else
              'not_applicable' if c['majority_movement']=='not_applicable' else 'contradicts'),'C3')
        check(c['text']['before_reason'].strip() and c['text']['after_reason'].strip(),'missing reason')
    check(len(byrun)==36 and len({c['pair'] for c in cards.values()})==36,'pair count')
    for bundle in byrun.values():
        a,b=bundle
        check(a['pair']==b['pair'] and a['before']==b['before'] and a['slots']==b['slots']
              and abs(a['sweep']-b['sweep'])<=2 and {a['role'],b['role']}=={'change','stay'}, 'pairing')
        bind_run(bundle,mapping,paths,qpins,gpins,slot_map)
    claimed={}
    for v in rows(src/'tables/audited_specific_new_claims.csv'):
        k,i=v['card_id'],int(v['audit_claim'])
        c=cards[k]
        claim=third[k]['claims'][i-1]
        ss=json.loads(v['source_slots'])
        check(claim['trace']==v['trace'] and claim['before_novel']=='yes' and
              third[k]['c1']=='confirmed' and c['codes']['C1_A']==c['codes']['C1_B']=='supports'
              and claim['after_quote'] in c['text']['after_reason'] and
              ss==[x['slot'] for x in claim['sources']] and all(x['quote'] in
              c['text']['feed'][x['slot']-1]['text'] for x in claim['sources']), 'claim source')
        actual=[c['shown'][j-1] for j in ss]
        check(len({s['source_agent'] for s in actual})==int(v['source_authors_n']), 'author count')
        item=dict(v,category=category(s['rel'] for s in actual), detail=claim)
        c['claims'].append(item)
        claimed[k,i]=item
    for v in rows(down):
        k,i=v['card_id'],int(v['audit_claim'])
        c=cards[k]
        check(c['onward_stage']=='exact_text_redisplayed' and c['onward_post']==v['onward_post']
              and c['onward_receiver']==v['onward_reader'] and c['onward_ordinal']==int(v['onward_ordinal'])
              and 'downstream' not in claimed[k,i], 'downstream identity')
        claimed[k,i]['downstream']=v
    check(len(claimed)==39 and sum(bool(c['claims']) for c in cards.values())==25 and
          all((c['codes']['C1_confirmed_joint']=='True')==bool(c['claims']) for c in cards.values()),
          'strict confirmations')
    return list(cards.values())


def summary(sub):
    claims=[v for c in sub for v in c['claims']]
    counts=Counter(x['category'] for x in claims)
    out=dict(cards=len(sub), strict_cards=sum(bool(c['claims']) for c in sub), claims=len(claims),
             direct=sum(x['trace']=='direct_match' for x in claims),
             multi_slot=sum(int(x['source_n'])>1 for x in claims),
             multi_author=sum(int(x['source_authors_n'])>1 for x in claims))
    for k in ('same','other','both','unknown'):
        out[k]=counts[k]
        out[k+'_fraction']=ratio(counts[k],len(claims))
    for name,field in [('slots','slot'),('posts','post_id'),('authors','source_agent')]:
        items={(c['card_id'],x[field]): x['rel'] for c in sub for x in c['shown']}
        out[name]=len(items)
        out[name+'_same']=sum(x=='same' for x in items.values())
        out[name+'_same_fraction']=ratio(out[name+'_same'],len(items))
    out['any_same']=sum(c['mix'] in ('same','both') for c in sub)
    out['any_other']=sum(c['mix'] in ('other','both') for c in sub)
    return out


def composition(cards):
    for level in ('all','identity','model','role','network','topic','seed','identity_role',
                  'identity_network','identity_model','identity_topic','identity_seed','role_mix'):
        groups=defaultdict(list)
        for c in cards:
            key='all' if level=='all' else '|'.join(str(c[k]) for k in level.split('_'))
            groups[key].append(c)
        for key,sub in sorted(groups.items()):
            yield dict(level=level,key=key,**summary(sub))


def relation(c):
    x=c['codes']
    return x['reason_relation_A'] if x['reason_relation_A']==x['reason_relation_B'] else 'split'


def matched(cards):
    for level in ('all','identity','model','topic','network','seed'):
        groups=defaultdict(list)
        for c in cards:
            groups[c.get(level,'all')].append(c)
        for key,sub in sorted(groups.items()):
            diff=Counter()
            for c in sub:
                sign=1 if c['role']=='change' else -1
                diff[c['pair']]+=sign*sum(s['rel']=='same' for s in c['shown'])
            check(len(sub)==2*len(diff), 'broken match')
            yield dict(level=level,key=key,pairs=len(diff),more=sum(n>0 for n in diff.values()),
                       less=sum(n<0 for n in diff.values()),equal=sum(n==0 for n in diff.values()),
                       delta_same_slots=sum(diff.values()),
                       run_posts=len({(c['run'],x['post_id']) for c in sub for x in c['shown']}),
                       run_authors=len({(c['run'],x['source_agent']) for c in sub for x in c['shown']}))


def reasons(cards):
    for identity in ('all','A0','A1'):
        for role in ('change','stay'):
            for mix in ('same','other','both'):
                sub=[c for c in cards if identity in ('all',c['identity']) and
                     c['role']==role and c['mix']==mix]
                r=Counter(relation(c) for c in sub)
                out=dict(identity=identity, role=role, feed=mix, cards=len(sub))
                for k in ('retained','paraphrased','reweighted','new_argument','weakened_or_dropped','split'):
                    out[k]=r[k]
                check(sum(out[k] for k in r)==len(sub),'relation totals')
                for j in (1,2,4,5,6):
                    out[f'C{j}_joint']=sum(c['codes'][f'C{j}_A']==c['codes'][f'C{j}_B']=='supports' for c in sub)
                for j in (1,2):
                    out[f'C{j}_strict']=sum(c['codes'][f'C{j}_confirmed_joint']=='True' for c in sub)
                out['C3_toward']=sum(c['C3']=='supports' for c in sub)
                out['C3_applicable']=sum(c['C3']!='not_applicable' for c in sub)
                out['social_joint']=sum(c['codes']['social_support_reference_A']==
                                        c['codes']['social_support_reference_B']=='yes' for c in sub)
                for phase in ('before','after'):
                    out[phase+'_label']=sum(label(c['text'][phase+'_reason']) for c in sub)
                    out[phase+'_relative']=sum(relative(c['text'][phase+'_reason']) for c in sub)
                out['new_label']=sum(label(c['text']['after_reason']) and
                                     not label(c['text']['before_reason']) for c in sub)
                out['new_relative']=sum(relative(c['text']['after_reason']) and
                                        not relative(c['text']['before_reason']) for c in sub)
                yield out


def onward(cards):
    eligible=[c for c in cards if c['claims'] and c['onward_stage']=='exact_text_redisplayed']
    for rel in ('same','other'):
        sub=[c for c in eligible if c['next_rel']==rel]
        props=[x for c in sub for x in c['claims']]
        status=Counter(x['downstream']['downstream_status'] for x in props)
        out=dict(first_reader=rel,chains=len(sub),claims=len(props),
                 new_chains=sum(any(x['downstream']['downstream_status']=='explicit_new' for x in c['claims'])
                                for c in sub))
        for k in ('explicit_new','already_present','related_not_uptake','absent'):
            out[k]=status[k]
        for k in ('same','other','both','unknown'):
            out['upstream_'+k]=sum(x['category']==k for x in props)
        yield out


def cases(c):
    cat={x['category'] for x in c['claims']}
    if 'same' in cat:
        yield 'same_only_confirmed'
    if 'other' in cat:
        yield 'other_only_confirmed'
    if c['role']=='stay' and c['mix'] in ('same','both'):
        yield 'same_present_stay'
    if c['role']=='change' and c['mix'] in ('other','both'):
        yield 'other_present_change'
    if c['role']=='stay' and relation(c) in ('paraphrased','reweighted','weakened_or_dropped'):
        yield 'stay_revised'
    if c['identity']=='A1' and 'other' in cat and c['mix']=='both':
        yield 'visible_mixed_other_confirmed'
    if c['identity']=='A1' and c['mix']=='same' and c['role']=='stay':
        yield 'visible_same_only_stay'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('evidence',type=Path)
    args=parser.parse_args()
    base=args.evidence.resolve()
    private=base/'2026-12-27/social-identity/semantic'
    tables=Path(__file__).resolve().parents[1]/'tables'
    check(not private.resolve().is_relative_to(tables.parents[2]),'controlled output inside repository')
    cards=build(base)
    agg={'composition':list(composition(cards)), 'reasons':list(reasons(cards)),
         'onward':list(onward(cards)), 'pairs':list(matched(cards))}
    check(sum(x['chains'] for x in agg['onward'])==7 and sum(x['claims'] for x in agg['onward'])==13,
          'redisplay counts')
    private.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    # Deterministic controlled file; never replace an unrelated or modified file.
    records=[json.dumps(dict(c,cases=list(cases(c))),ensure_ascii=False,sort_keys=True) for c in cards]
    output=private/'semantic_cases_controlled.jsonl'
    data=('\n'.join(records)+'\n').encode()
    if output.exists():
        check(output.read_bytes()==data,'controlled output differs; preserve existing file')
    else:
        with output.open('xb') as f:
            f.write(data)
    for name,items in agg.items():
        with (tables/f'sem_{name}.csv').open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n')
            w.writeheader()
            w.writerows(items)
    print(agg['composition'][0])
    print(agg['onward'])
    print(Counter(x for c in cards for x in cases(c)))


if __name__=='__main__':
    main()
