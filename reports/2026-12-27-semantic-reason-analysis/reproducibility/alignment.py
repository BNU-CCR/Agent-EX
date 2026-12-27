from compare import *

def positions(t,q):
    if not q or q not in t:raise ValueError('unanchored quote')
    return [m.start() for m in re.finditer('(?='+re.escape(q)+')',t)]

def anchor(t,a,b):
    return any(min(i+len(a),j+len(b))-max(i,j)>=max(3,.6*min(len(a),len(b))) for i in positions(t,a) for j in positions(t,b))

def align(w,base):
    root=base/'2026-12-10/phase1-results-analysis/round2/a31-formal-v101'
    ds={e['card']:e for e in map(json.loads,(w/'coded.jsonl').read_bytes().splitlines()) if e.get('codes')}
    hold=set(pd.read_csv(base/'2026-12-12/research-synthesis/argument/claims_39_source_crosswalk_controlled.csv').loc[lambda a:a.jointly_holds_old,'card_id'])
    private=[];rows=[];coef=[]
    for tag in 'AB':
        path=root/('coder_'+tag.lower())/'blind72.jsonl'
        rec=list(map(json.loads,path.read_text(encoding='utf-8-sig').splitlines()))
        assert len(rec)==72 and set(ds)=={e['card_id'] for e in rec}
        for i,r in enumerate(rec):
            e=ds[r['card_id']];t=e['topic'];a=e['a'];rel={v['after_claim_id']:v for v in r['argument_correspondence']}
            assert r['reason_relation']==e['codes']['reason_relation_'+tag]
            role=e['role'];m=move(e['x'],e['y']);c4=all(e['codes']['C4_'+v]=='supports' for v in 'AB')
            counts=Counter();by=[]
            for level in ['before','feed','after']:
                units=r[level+'_argument_units'];counts[level]=len(units)
                for v in units:
                    s=int(v['location'].split(':')[-1])-1 if level=='feed' else None
                    body=e['feed'][s]['t'] if level=='feed' else a if level=='after' else e['b']
                    q=v['quote'];loc=positions(body,q)
                    tags=extract(t,q)
                    link=rel[v['claim_id']] if level=='after' else None
                    if link:counts[link['relation_to_before']]+=1
                    by.append(dict(level=level,offsets=loc,slot=s,unit=v,codes=tags,map=link))
            matched=[v for v in by if v['level']=='after']
            assert len(matched)==len(rel)
            new=[v['unit']['quote'] for v in matched if v['map']['relation_to_before']=='new_argument']
            kept=[v['unit']['quote'] for v in matched if v['map']['relation_to_before'] in ['retained','paraphrased','reweighted']]
            connectors=[]
            for c in e['claims']:
                q=c['detail']['after_quote']
                attached=[r for r in kept if not anchor(a,q,r) and len(positions(a,r))==1 and len(positions(a,q))==1]
                for old in attached:
                    i1,j1=sorted([a.index(old),a.index(q)])
                    gap=a[i1:j1]
                    if bridge(a,i1,j1) and re.search('因此|所以|从而|仍需|权衡|更应|更要|只有|才能|尽管|虽然|前提|但仍|故而|综合|考虑到|意味着|还需|还应|仍然|仍倾向|仍认为',a):
                        connectors.append((i1,j1))
            row=dict(card=r['card_id'],tag=tag,role=role,motion=m,held=int(e['card'] in hold),c4=int(c4),strict=int(bool(e['claims'])),
                     main=r['reason_relation'],coexist=int(bool(new and kept)),connector=int(bool(connectors)),**counts)
            rows.append(row);private.append(dict(meta=row,segments=by,connector_offsets=connectors))
    if not (w/'segments.jsonl').exists():save(w/'segments.jsonl',private)
    d=pd.DataFrame(rows).fillna(0)
    num=['before','feed','after','coexist','connector','new_argument','retained','paraphrased','reweighted','rebutted','weakened_or_dropped']
    cols=[v for v in num if v in d]
    result=[]
    for coder,g in d.groupby('tag'):
        for key,name,h in split(g,['all','held','c4','motion','main','role','strict']):
            result.append(dict(coder=coder,axis=key,value=name,n=len(h),**h[cols].sum().to_dict()))
    export('legacy_segments',result)
    for key in ['coexist','connector','new_argument','retained','paraphrased','reweighted']:
        g=d.pivot(index='card',columns='tag',values=key)
        for scope,sub in [('all',g),('held',g[g.index.isin(hold)])]:
            coef.append(dict(indicator=key,scope=scope,**quality(list((sub.A>0).astype(int)),list((sub.B>0).astype(int)))))
    export('legacy_unit_agreement',coef)

if __name__=='__main__':align(*map(Path,sys.argv[1:]))
