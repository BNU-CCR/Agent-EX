from compare import *

def checks(e,h):
    p=e.pivot(index='pair',columns='role')
    q=p.profile.change==p.profile.stay
    same=p.person.change==p.person.stay
    v=e[(e.majority=='toward') & (e.old_cue=='no')]
    obs=[len(p),len(e),e.slots.sum(),q.sum(),same.sum(),e.audit.sum(),sum(p.C1.change>p.C1.stay),sum(p.C1.change*p.C1.stay),sum(p.strict.change>p.strict.stay),sum((p.strict.change+p.strict.stay)==0),len(h),sum(h.trace=='direct_match'),sum(h.trace=='clear_paraphrase'),h.multi.sum(),h.authors.sum(),e.old_hold.sum(),e.C2.sum(),e.C2confirmed.sum(),e.C4.sum(),len(v),v.strict.sum(),sum((e.role=='stay')&(e.old_cue=='yes')),e.boundary.sum()]
    target=[36,72,178,30,3,59,29,1,25,11,39,23,16,11,5,13,6,2,8,8,5,10,3]
    export('regression',[dict(item=n,baseline=i,replayed=j) for n,i,j in zip('pairs cards slots equal_profile same_user audited joint_change joint_both strict_change strict_neither units direct paraphrase multislot authors held C2 C2confirmed C4 toward_no toward_no_strict stay_yes boundary'.split(),target,obs)])
    assert obs==target
    return e[e.pair.isin(q[q].index)]

def cross(dims,df,cols):
    g=df.groupby(dims)
    return pd.concat([g.event.nunique().rename('events'),g.run.nunique().rename('runs'),g.size().rename('n'),g[cols].sum()],axis=1).reset_index()

def opportunities(op,e):
    out=[];within=[]
    for sample,df in op.groupby('sample'):
        for key,value,g in split(df,['all','role','motion','model','topic','seed','cell','history','origin','group','community','prior','repetition','function']):
            grouped=g.groupby(['run','event']).match.mean()
            runs=grouped.groupby(level=0).mean()
            out.append(dict(sample=sample,axis=key,value=value,events=len(grouped),runs=len(runs),units=len(g),
                            slots=g.slots.sum(),multi=sum(g.slots>1),multi_author=sum(g.authors>1),hits=g.match.sum(),unit_rate=g.match.mean(),
                            event_rate=grouped.mean(),run_rate=runs.mean(),min_run=runs.min(),max_run=runs.max(),
                            **{v:sum(g.use==v) for v in ['assert','qualified','mention','rebut','undetected','unknown']}))
        for key,a,b in [('origin','same','opposite'),('prior','same','opposite'),('group',1,0),('community',1,0),('repetition','multi','single'),('repetition','repeat','single')]:
            for axis,value,g in split(df,['all','role','cell']):
                scores=g.groupby(['run','event',key]).match.mean().unstack().reindex(columns=[a,b])
                both=scores.dropna();diff=both[a]-both[b]
                run=diff.groupby(level=0).mean()
                within.append(dict(sample=sample,key=key,A=a,B=b,axis=axis,value=value,A_only=int(scores[a].count()-len(both)),
                                   B_only=int(scores[b].count()-len(both)),both=len(both),runs=len(run),A_rate=both[a].mean(),B_rate=both[b].mean(),
                                   event_diff=diff.mean(),run_diff=run.mean(),positive=sum(run>0),negative=sum(run<0)))
    export('opportunity',out);export('opportunity_within',within)
    export('opportunity_process',cross(['sample','role','prior','use'],op,['slots','authors','match','asserted']))

def shifts(e):
    out=[];acc=[];pairs=[]
    for sample,d in e.groupby('sample'):
        for key,value,g in split(d,['all','motion','role','stratum','time','model','topic','seed','cell','majority','author_majority','mixed_direction','old_hold','C4']):
            if sample=='fresh' and key in ['old_hold','C4']:continue
            if sample=='legacy' and key=='time':continue
            r=g.groupby('run')
            row=dict(sample=sample,axis=key,value=value,events=len(g),runs=r.ngroups)
            for c in 'slots dv_positive comparable added removed kept swap same_text rephrase_proxy reweight_cue now_cond now_hedged bridge coexist retains all_old candidates no_op matched any_match asserted unseen mixed_direction cue C1 strict C2 C2confirmed C4 old_hold'.split():
                row[c]=g[c].sum() if sample!='fresh' or c not in ['C1','strict','C2','C2confirmed','C4','old_hold'] else None
            for c in ['any_match','asserted','retains','cue','bridge','unseen']:
                row[c+'_run']=r[c].mean().mean()
            out.append(row)
        for key,value,g in split(d,['motion','out_pro']):
            if key=='out_pro' and not value:continue
            for limit,h in [('all',g),('length',g[g.similar==1]),('both_detected',g[g.comparable==1])]:
                for ref in ['prior','post']:
                    this=dict(sample=sample,axis=key,value=value,subset=limit,reference=ref,events=len(h),runs=h.run.nunique(),added=h.added.sum(),removed=h.removed.sum(),kept=h.kept.sum(),swap=h.swap.sum(),unchanged=sum(h.before_n==h.after_n))
                    for k in ['total','pro','con','zero','limited']:
                        b=ref+'_before_'+k;a=ref+'_after_'+k
                        v=h[[a,b,'run']].dropna();z=v[a]-v[b];m=v.groupby('run')[[a,b]].mean()
                        this.update({k+'_n':len(v),k+'_before':m[b].mean(),k+'_after':m[a].mean(),k+'_up':sum(z>0),k+'_flat':sum(z==0),k+'_down':sum(z<0)})
                    acc.append(this)
        p=d.pivot(index=['run','pair'],columns='role')
        for k in ['any_match','retains','bridge','cue','unseen','strict','C1']:
            if sample=='fresh' and k in ['strict','C1']:continue
            x=p[k].change.astype(int);y=p[k].stay.astype(int)
            for name,mask in [('all',x.notna()),('profile',p.profile.change==p.profile.stay),('random',p.time.change=='random')]:
                if not mask.any():continue
                diff=(x-y)[mask].groupby(level=0).mean()
                pairs.append(dict(sample=sample,metric=k,subset=name,n=mask.sum(),runs=len(diff),positive=sum(diff>0),negative=sum(diff<0),run_diff=diff.mean(),**{k2:v for k2,v in quality(list(x[mask]),list(y[mask])).items() if k2 in ['both','a_only','b_only','neither']}))
    export('change',out);export('accumulation',acc);export('pair_difference',pairs)
    export('majority',cross(['sample','role','majority','author_majority','old_cue','cue'],e,['any_match','strict']))
    export('direction_base',cross(['sample','motion','relation'],e,['added','matched','comparable','kept','removed']))
    export('change_strata',cross(['sample','model','topic','seed','cell','role'],e,['added','matched','any_match','retains','bridge','no_op','cue','unseen']))

def run(w,root):
    (e,o,d,h),p=material(w,root)
    a=e[e['sample']=='legacy']
    s=checks(a,h)
    for df in [e,o,d]:
        sub=df[df.event.isin(s.event)].copy();sub['sample']='same30'
        if df is e:ee=pd.concat([df,sub])
        elif df is o:oo=pd.concat([df,sub])
        else:dd=pd.concat([df,sub])
    opportunities(oo,ee);shifts(ee)
    export('direction',cross(['sample','motion','relation','prior','post','use','function'],dd,['matched','multiple']))
    export('sealed39',cross(['motion','old_hold','prior','post','trace','use'],h,['multi','authors','overlap','social']))
    export('sealed_check',cross(['motion','old_hold','C4','strict','relation'],a,['matched','kept','bridge']))
    val=[]
    for g,c in [(a,'strict'),(a,'C1'),(a[a.role=='change'],'C4'),(a[a.old_cue!='split'],'old_cue')]:
        k={'strict':'any_match','C1':'any_match','C4':'all_old','old_cue':'cue'}[c]
        val.append(dict(reference=c,proxy=k,**quality(list((g[c]=='yes').astype(int) if c=='old_cue' else g[c]),list(g[k]))))
    export('validation',val)
    if not (w/'audit.jsonl').exists():save(w/'audit.jsonl',p)
    else:assert p==[dict(r,summary=dict(r['summary'],profile=tuple(r['summary']['profile']))) for r in map(json.loads,(w/'audit.jsonl').read_bytes().splitlines())]
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
