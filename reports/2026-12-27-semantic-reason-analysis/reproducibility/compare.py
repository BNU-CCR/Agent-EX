"""Offline linkage of frozen vocabulary and legacy audit. No text exports to T."""
from analysis import *
from redisplay import judge

def side(d,x):
    if d is None:return 'unknown'
    if not d:return 'qualified'
    if x==4:return 'mid'
    return 'same' if d*(x-4)>0 else 'opposite'

def bridge(t,i,j):
    return bool(re.search('但|然而|不过|因此|所以|从而|前提|仍需|权衡|更应|更要|只有|才能|尽管|同时也要|还需|意味着',t[min(i,j):max(i,j)]))

def treatment(m):
    if not m:return 'undetected'
    if m['use']!='assert':return m['use']
    if m['conditional'] or m['hedged']:return 'qualified'
    return 'assert'

def export(key,rows):
    pd.DataFrame(rows).to_csv(T/(key+'.csv'),index=False,lineterminator='\n',float_format='%.8g')

def split(df,keys):
    for key in keys:
        if key=='all':yield key,'all',df
        else:
            for v,g in df.groupby(key):yield key,v,g

def pool(xs):
    return next(iter(set(xs))) if len(set(xs))==1 else 'mixed'

def classify_old(t,v):
    q=v['detail'];quote=q['after_quote'];p=q['proposition']
    tag=judge(t,q).rule
    d=None
    if tag in ('poll_net_decline','poll_for_rise','informed_choice','choice_right','balanced','net_creation_limit'):d=1
    if tag in ('poll_against_rise','poll_growth','weak_social_support','insufficient_rights','safety_concern'):d=-1
    if tag in ('mixed_horizon','rigidity','flexible_life','worker_request','job_reorg','net_unknown','poll_transient','lag_productivity','trustee'):d=0
    if tag=='poll_label' and not re.search('反对|并不|不足|不支持|不能|不应',p+quote):d=1
    if d is None:
        ds={x['direction'] for s in [p,quote] for x in extract(t,s).values()}
        if len(ds)==1:d=ds.pop()
    return tag,d

def material(w,base):
    d=list(map(json.loads,(w/'coded.jsonl').read_bytes().splitlines()))
    prior=pd.read_csv(base/'2026-12-12/research-synthesis/argument/claims_39_source_crosswalk_controlled.csv')
    hold=set(prior.loc[prior.jointly_holds_old,'card_id']);assert len(hold)==13
    tags={(e['card'],int(v['audit_claim'])):classify_old(e['topic'],v) for e in d for v in e.get('claims',[])}
    assert set(tags)==set(zip(prior.card_id,prior.n))
    catalog={t:{k:(p,f) for k,p,f,_ in rules} for t,rules in BOOK.items()}
    rows=[];op=[];dirs=[];old=[];private=[]
    for i,e in enumerate(d):
        x,y=e['x'],e['y'];t=e['topic'];feed=e['feed'];f=e['posts']
        m=move(x,y);a=e['after'];b=e['before'];new=a.keys()-b.keys();drop=b.keys()-a.keys();keep=b.keys()&a.keys()
        hit=candidates(b,f);matches=new&hit.keys()
        auth=Counter(s['u'] for s in feed);lv=[s['x'] for s in feed]
        majority=major(lv,x,y);ma=major(lv,x,y,[1/auth[s['u']] for s in feed])
        def turn(k):return a[k]['start']
        link=any(bridge(e['a'],turn(k),turn(j)) for k in keep for j in new)
        rel=('bridge' if link else 'parallel') if keep and new else ('replace' if b else 'new_only') if new else ('partial_loss' if drop else 'retained') if keep else 'loss_only' if b else 'unread'
        c=e.get('codes',{})
        cue=bool(SOC.search(e['a']))
        def yes(k):return int(c.get(k)=='True')
        def both(k,s):return all(c.get(k+'_'+j)==s for j in 'AB')
        st='yes' if both('social_support_reference','yes') else 'no' if both('social_support_reference','no') else 'split'
        baseinfo=dict(sample=e['sample'],run=e['run'],model=e['model'],topic=t,seed=e['seed'],cell=e['cell'][4:],role=e['role'],motion=m,event=i)
        xx=dict(baseinfo,pair=e['pair'],stratum=e['stratum'],time='random' if e['stratum'] in ['early','middle','late'] else 'target',profile=tuple(sorted(lv)),person=e['u'],majority=majority,author_majority=ma,old_cue=st,relation=rel,cue=int(cue),
                origin='positive' if x>4 else 'negative' if x<4 else 'mid',out_pro=int(x>4 and y>x),
                distance=abs(y-4)-abs(x-4),dv_positive=int(e['dv']>1e-10),before_n=len(b),after_n=len(a),
                comparable=int(bool(a and b)),similar=int(.8<=len(e['a'])/max(1,len(e['b']))<=1.2),
                added=len(new),removed=len(drop),kept=len(keep),swap=int(len(a)==len(b) and bool(new)),
                same_text=int(e['a']==e['b']),rephrase_proxy=int(bool(keep) and not new and not drop and e['a']!=e['b']),
                reweight_cue=int(bool(keep) and bool(re.search('更重要|权衡|更倾向|更加重视|优先考虑|相比之下|重新考虑',e['a']))),
                now_cond=int(any(not b[k]['conditional'] and a[k]['conditional'] for k in keep)),
                now_hedged=int(any(not b[k]['hedged'] and a[k]['hedged'] for k in keep)),
                bridge=int(link),coexist=int(bool(new and keep)),retains=int(bool(keep)),all_old=int(bool(b) and not drop),
                candidates=len(hit),no_op=int(not hit),matched=len(matches),any_match=int(bool(matches)),
                asserted=int(any(treatment(a[k]) in ('qualified','assert') for k in matches)),
                unseen=int(bool(matches-set(e['prior']))),mixed_direction=int({-1,1}<={catalog[t][k][0] for k in hit}),
                C1=yes('C1_joint'),strict=yes('C1_confirmed_joint'),C2=yes('C2_joint'),C2confirmed=yes('C2_confirmed_joint'),
                C4=int(both('C4','supports')),old_hold=int(e['card'] in hold),audit=yes('C_audited'),
                boundary=int(e['role']=='stay' and yes('C1_union') and c.get('C1_C')=='suggestive'),slots=len(feed))
        for ref,r in [('prior',x),('post',y)]:
            for name,units in [('before',b),('after',a)]:
                for j,n in enumerate(['pro','con','zero','total']):
                    xx[ref+'_'+name+'_'+n]=motion_count(units,r)[j] if r!=4 or j==3 else None
                xx[ref+'_'+name+'_limited']=sum(v['conditional'] or v['hedged'] or not v['direction'] for v in units.values())
        rows.append(xx)
        for k in sorted(new):
            v=a[k]
            dirs.append(dict(baseinfo,relation=rel,prior=side(v['direction'],x),post=side(v['direction'],y),use=treatment(v),function=v['function'],matched=int(k in matches),multiple=int(len(hit.get(k,[]))>1)))
        opts=[]
        for k,ss in hit.items():
            src=[feed[j] for j in ss];n=len(set(s['u'] for s in src));fun=catalog[t][k]
            how=treatment(a.get(k)) if a else 'unknown'
            rec=dict(baseinfo,code=k,prior=side(fun[0],x),function=fun[1],slots=len(ss),authors=n,
                     origin=pool([side(s['x']-4,x) if s['x']!=4 else 'mid' for s in src]),
                     group=pool([int(s['ingroup']) for s in src]),community=pool([int(s['inside']) for s in src]),
                     repetition='multi' if n>1 else 'repeat' if len(ss)>1 else 'single',
                     history='seen' if k in e['prior'] else 'new',use=how,match=int(k in matches),asserted=int(how in ['assert','qualified']))
            opts.append(dict(rec,positions=ss));op.append(rec)
        audited=[]
        for v in e.get('claims',[]):
            claim=v['detail'];q=claim['after_quote'];tag,pol=tags[e['card'],int(v['audit_claim'])]
            pos=e['a'].index(q);ss=[s['slot']-1 for s in claim['sources']]
            assert all(s['quote'] in feed[s['slot']-1]['t'] for s in claim['sources'])
            ks=[k for k in sorted(matches) if a[k]['start']<pos+len(q) and pos<a[k]['end'] and any(j in hit[k] for j in ss)]
            use='rebut' if re.search('不赞同|不同意|不认同|反驳',q) else 'qualified' if re.search('如果|只要|前提|但|虽然|尽管|可能|未必',q) else 'mention' if re.search('认为|有人|提到|多数',q) else 'assert_proxy'
            rec=dict(baseinfo,old_hold=xx['old_hold'],prior=side(pol,x),post=side(pol,y),trace=claim['trace'],use=use,
                     multi=int(len(ss)>1),authors=int(int(v['source_authors_n'])>1),overlap=int(bool(ks)),social=int('social_consensus' in claim['functions']))
            old.append(rec);audited.append(dict(rec,tag=tag,direction=pol,sources=ss,levels=[lv[j] for j in ss],start=pos,end=pos+len(q),codes=ks,detail=claim))
        private.append(dict(index=i,summary=xx,options=opts,audited=audited))
    return [pd.DataFrame(z) for z in (rows,op,dirs,old)],private
