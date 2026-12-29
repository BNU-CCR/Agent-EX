"""Aggregate controlled sufficient counts and reconcile the historical margins."""
from core import K,J,M,NEAR,OPP,NET,T,SCALE,require,save,support,balance
import numpy as np
import pandas as pd
import sys
from pathlib import Path

def ratios(a,b):
    return a/b.replace(0,np.nan)

def stats(z):
    a=z.copy()
    a['G']=a.pop('g')/SCALE
    a['E']=a.pop('e')/SCALE
    a['D']=a.G-a.E
    a['mean_step']=ratios(a.steps,a.n)
    a['p']=ratios(a.moves,a.n)
    a['c_move']=ratios(a.D,a.moves)
    a['D_1k']=1000*ratios(a.D,a.n)
    require(np.allclose((a.n*a.p*a.c_move).fillna(0),a.D,atol=1e-11))
    return a

def measures(z):
    a=z.stance.isin(OPP)
    b=z.path=='in'
    c=z.target.isin(NEAR)
    m=dict(all=z.x>0,A=a,B=b,C=c,AB=a&b,ABC=a&b&c)
    m.update({'not_'+k:~m[k] for k in ('A','B','C','AB','ABC')})
    m.update(only_A=a&~b,only_B=b&~a,neither=~(a|b),fortify=z.path=='out',
             shown=z.stance!='empty',out_C=(z.path=='out')&c, without_end=~z.x.isin([1,7]))
    for kind in OPP:
        k=z.stance==kind
        m.update({kind:k,kind+'_B':k&b,kind+'_BC':k&b&c})
    return m

def audit(a,b,k,fields):
    a,b=[z.set_index(k)[fields].sort_index() for z in (a,b)]
    require(a.index.is_unique and a.index.equals(b.index))
    err=(a-b).abs()
    require(not err.isna().any().any() and err.to_numpy().max()<1e-8)
    return err.to_numpy().max()

def old(tag):
    a=pd.read_csv(NET/'tables'/('flow_'+tag+'.csv'))
    return a.loc[(a.common==1)&(a.horizon==60)].copy()

def check(z,r):
    errors=[]
    def compare(tag,a,k,fields):
        b=old(tag)
        err=audit(a,b,K+k,fields)
        error=(a.set_index(K+k)[fields]-b.set_index(K+k)[fields]).abs().max(axis=1).groupby(K)
        for group,w in error:
            errors.append([*group,tag,len(w),w.max()])
    compare('round',r,['sweep'],['variance','offset_sq','msd',*[f'n{i}' for i in range(1,8)]])
    z=z.assign(one=z.n,move=z.moves,step=z.steps,contract=z.g/SCALE,expand=z.e/SCALE,
               dv=(z.e-z.g)/SCALE,toward=z.moves*z.target.isin(NEAR),
               away=z.moves*z.target.isin(['away','over_far','depart']))
    common='one move step contract expand dv slots sources toward away'.split()
    for tag,k,v in [('direction',['stance','diversity'],z),('transitions',['x','y'],z[z.moves>0]),
                    ('phase',['phase'],z),('sweep',['sweep'],z)]:
        compare(tag,v.groupby(K+k,as_index=False)[common].sum(),k,common)
    save('audit',pd.DataFrame(errors,columns=K+['reference','rows','max_abs_error']))

def grid(z):
    k=K+['stage']
    a=z.groupby(k+J,as_index=False)[M].sum()
    comb=pd.DataFrame(support(),columns=J)
    mask=pd.MultiIndex.from_product([sorted(comb[c].unique()) for c in J],names=J).to_frame(index=False)
    save('mask',mask.merge(comb.assign(possible=1),how='left').fillna(0))
    b=stats(a[k].drop_duplicates().merge(comb,how='cross').merge(a,how='left').fillna(0))
    require(b.n.sum()==z.n.sum())
    for col in ['n','moves','G','D']:
        b[col+'_share']=ratios(b[col],b.groupby(k)[col].transform('sum'))
    save('joint',b)
    for col in ['stage','phase']:
        base=z[K+[col]].drop_duplicates().merge(comb[['stance']].drop_duplicates(),how='cross')
        q=stats(base.merge(z.groupby(K+[col,'stance'],as_index=False)[M].sum(),how='left').fillna(0))
        save(col,q)
    save('target',stats(z.groupby(K+['target'],as_index=False)[M].sum()))

def pieces(z):
    k=K+['stage','start','stance','path','target']
    a=z.groupby(k,as_index=False)[M].sum()
    a['x']=a.start
    def cut(v,col):
        keys=K+col
        base=v[keys].drop_duplicates()
        out=[]
        for name,f in measures(v).items():
            b=base.merge(v[f].groupby(keys,as_index=False)[M].sum(),how='left').fillna(0)
            out.append(stats(b).assign(part=name))
        q=pd.concat(out,ignore_index=True)
        for ref in ('all','A','B'):
            w=['n','moves','G','D']
            y=q[q.part==ref][keys+w].rename(columns={c:c+'_'+ref for c in w})
            q=q.merge(y,on=keys,validate='many_to_one')
            for c in w:
                q[c+'_of_'+ref]=ratios(q[c],q[c+'_'+ref])
        return q
    full=cut(a,[])
    save('run',full)
    for col in ('stage','start'):
        b=cut(a,[col])
        save(col+'_parts',b[b.part.isin(['all','A','B','AB','ABC','fortify'])])
    save('start_stage',stats(a.groupby(['start','stage','stance','path','target'],as_index=False)[M].sum()))
    bounds=full[full.part=='AB'].copy()
    bounds['lower']=(bounds.G_A+bounds.G_B-bounds.G_all).clip(lower=0)
    bounds['upper']=bounds[['G_A','G_B']].min(axis=1)
    require(((bounds.G>=bounds.lower-1e-10)&(bounds.G<=bounds.upper+1e-10)).all())
    save('bounds',bounds[K+['G_all','G_A','G_B','lower','G','upper']])
    rows=[]
    for dim in [[],['model','topic_key'],['matched_seed'],['A','network'],['model'],['topic_key']]:
        for key,v in full.groupby(['part']+dim):
            row=dict(zip(['part']+dim,key))
            row.update(scope='+'.join(dim) or 'panel',runs=len(v))
            for c in ['n','moves','G','E','D']:
                row[c]=v[c].sum()
            for c in ('G','D','moves','n'):
                for ref in ('all','A','B'):
                    den=v[c+'_'+ref].sum()
                    name=c+'_of_'+ref
                    row[name]=v[c].sum()/den if den else None
                    if c not in ('G','D'): continue
                    x=v[name].dropna()
                    row.update({name+'_'+k:y for k,y in dict(valid=len(x),mean=x.mean(),median=x.median(),
                                lo=x.min(),hi=x.max(),majority=(x>.5).sum()).items()})
            rows.append(row)
    save('groups',pd.DataFrame(rows))
def common_mass(ns):
    return min(ns) if len(ns)==4 else 0

def both_models(v,levels):
    # Post hoc: identical support in both directions and both models.
    axes=K[1:]+levels
    a=v.groupby(axes+['model','side'],as_index=False).agg(n=('c','size'),move=('move','sum'),toward=('toward','sum'))
    a['mass']=a.groupby(axes).n.transform(common_mass)
    a['valid']=(a.mass>0).astype(int)
    for col in ['move','toward']:
        a[col]=a[col]*a.mass/a.n
    parts=[]
    for cols in ([],['topic_key'],['topic_key','x'],['matched_seed'],K[1:]):
        h=a.groupby(['model','side']+cols,as_index=False)[['n','mass','move','toward','valid']].sum()
        for col in ['move','toward']:
            h['p_'+col]=ratios(h[col],h.mass)
        parts.append(h.assign(scope='+'.join(cols) or 'panel'))
    save('both_models',pd.concat(parts,ignore_index=True))

def symmetric(op,z):
    raw=op.copy()
    rows=[]
    contexts=[]
    levels=['stage','x','slots','authors']
    both_models(raw[raw.uniform],levels)
    for spec,extra in [('uniform',[]),('mean',[]),('stable',['stable']),('distance',['distance']),
                       ('room',['room']),('all_three',['stable','distance','room'])]:
        v=raw if spec=='mean' else raw[raw.uniform]
        keys=K+levels+extra
        ns=v.groupby(keys+['side']).size().unstack(fill_value=0)
        ns['mass']=[balance(a,b) for a,b in zip(ns.inner,ns.outer)]
        ns['paired']=ns.mass>0
        for side in ('outer','inner'):
            q=v[v.side==side].merge(ns[[side,'mass']].reset_index(),on=keys,validate='many_to_one')
            q['w']=q.mass/q[side]
            cols=['move','toward','closer','over','step','c','outward','inward']
            for c in cols:
                q[c]*=q.w
            if spec=='uniform':
                for dim in [['x'],['stage'],['matched_seed'],['A','network']]:
                    group=['model','topic_key',*dim]
                    cut=q.groupby(group,as_index=False)[cols+['w']].sum()
                    cut['move_rate']=ratios(cut.move,cut.w)
                    cut['toward_rate']=ratios(cut.toward,cut.w)
                    contexts.append(cut.assign(side=side,axis='+'.join(dim)))
            g=ns.groupby(K)
            cnt=g.size().rename('strata').to_frame()
            cnt['paired']=g.paired.sum()
            cnt['only_here']=ns[(ns[side]>0)&(ns.mass==0)].groupby(K).size()
            cnt['eligible']=g[side].sum()
            cnt['discarded']=cnt.eligible-g.mass.sum()
            cnt=cnt.join(q.groupby(K)[cols+['w']].sum()).fillna(0).reset_index()
            rows.append(cnt.assign(spec=spec,side=side))
    save('sym_splits',pd.concat(contexts,ignore_index=True))
    b=pd.concat(rows,ignore_index=True)
    fields=b.columns.difference(K+['spec','side']).tolist()
    parts=[]
    for cols in (K,[],['model','topic_key'],['matched_seed'],['A','network']):
        t=b.groupby(['spec','side']+cols,as_index=False)[fields].sum()
        t['scope']='run' if cols==K else '+'.join(cols) or 'panel'
        t['coverage']=ratios(t.w,t.eligible)
        for a in ['move','toward','outward','inward']:
            t['p_'+a]=ratios(t[a],t.w)
        for a in ['closer','over','step','c']:
            t[a+'_move']=ratios(t[a],t.move)
        t['net_1k']=1000*ratios(t.c,t.w)
        parts.append(t)
    save('sym',pd.concat(parts,ignore_index=True))
    opp=z[(z.x.isin([2,6]))&(z.stance=='opposite')]
    save('opposite',stats(opp.groupby(K+['x'],as_index=False)[M].sum()))

def main(folder):
    def read(tag,n):
        paths=list(folder.glob(tag+'*.csv'))
        require(len(paths)==n)
        return pd.concat([pd.read_csv(p) for p in sorted(paths)],ignore_index=True)
    r=read('round',72)
    v=read('joint',72)
    save('moments',r[r.sweep.isin(range(0,61,10))])
    print('actors',r.loc[r.sweep>0,'actors'].agg(['min','max','mean']).tolist())
    z=v[v.network!='B0'].copy()
    z['phase']=(z.sweep-1)//10+1
    z['stage']=1+(z.sweep>10).astype(int)+(z.sweep>30).astype(int)
    z['start']=4-(z.x-4).abs()
    require(v.n.sum()==2160000 and z.n.sum()==1440000)
    check(z,r)
    grid(z)
    save('path',stats(z.groupby(K+['path'],as_index=False)[M].sum()))
    save('transitions',stats(z.groupby(K+['x','y'],as_index=False)[M].sum()))
    save('stage_flow',stats(z.groupby(['stage','stance'],as_index=False)[M].sum()))
    pieces(z)
    symmetric(read('op',48),z)

if __name__=='__main__':
    main(Path(sys.argv[1]))
