"""Extra checks: population-composition null, tie accounting and delayed retention."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import hypergeom

from minor import KEY, ROOT, balance, classify, flows, follow, inputs, local, require


def future(a,x,y):
    r=follow(a,x,y)
    return dict(future_n=r['risk_1'],future_same=r['risk_1']&r['next_same'])


def expected(n,degree,mass):
    return hypergeom.sf(degree//2,n-1,mass-1,degree)


def check(key,snaps,adj,blocks,a,x,y,write,pub,feed):
    init=snaps[0]
    n=len(init)
    s,d=flows(init,a,x,y)
    u,v=np.sign(x-4),np.sign(y-4)
    pre=[]
    post=[]
    for z in [-1,1]:
        delta=(v==z)*1-(u==z)
        post.append((np.sign(init-4)==z).sum()+delta.cumsum())
        pre.append(post[-1]-delta)
    mn=np.minimum(*pre)
    change=np.minimum(*post)-mn
    require(np.array_equal(np.sign(pre[0]-pre[1]),s),'side imbalance')
    tie_term=change[s==0].sum()
    switch_term=change[s!=0].sum()-(d['into_minor']-d['out_minor'])
    require(214+tie_term+d['into_minor']-d['out_minor']+switch_term==np.minimum(*post)[-1],'tie correction')
    risk=(s!=0)&(u==s)
    deg=adj.sum(1)
    grid=np.arange(n+1)
    table=np.zeros((deg.max()+1,n+1))
    for k in np.unique(deg):
        table[k,1:]=expected(n,k,grid[1:])
    null=table[deg[a],mn]
    side=np.sign(init-4)
    support0=(adj@(side[:,None]==np.array([-1,1])).astype(int))>deg[:,None]/2
    initial_support=((support0&(side[:,None]==np.array([-1,1]))).any(1)).sum()/428
    rn=np.flatnonzero(risk)
    now_move=risk&(x!=y)
    counts=key|dict(tie_adjust=tie_term,switch_adjust=switch_term,initial_support=initial_support,
                    initial_null=table[deg[side!=0],214].mean(),expected=null[rn].mean(),
                    risk_n=len(rn),minor_moves=now_move.sum(),minor_move_rate=now_move.sum()/len(rn),
                    exit_given_move=d['out_minor']/now_move.sum())
    active=np.ones(len(a),bool)
    private=local(a,init,y,active,adj)
    # Validate the vectorised as-of join against direct sequential replay at fixed checkpoints.
    state=init.copy()
    for i,b in enumerate(a):
        if i%731==0:
            np.testing.assert_array_equal(private[i],np.bincount(np.sign(state[adj[b]]-4)+1,minlength=3))
        state[b]=y[i]
    followup=future(a,x,y)
    labels=[classify(votes[rn],s[rn],'strict',1) for votes in [private,feed[0]]]
    counts['actual']=(labels[0]==0).mean()
    counts['excess']=counts['actual']-counts['expected']
    t=rn//n
    by=pd.Series(a)
    act=by.groupby(by).cumcount()
    last=act.where(x!=y).groupby(by).shift().groupby(by).ffill().fillna(-1)
    strata=pd.DataFrame(dict(bin=x[rn],phase=t//10,stable=np.digitize((act-last-1).to_numpy()[rn],[1,4,11]),
            acts=np.digitize(act.to_numpy()[rn],[3,10,30,60]),slots=feed[0][rn].sum(1),
            authors=np.rint(feed[1][rn].sum(1)).astype(int)))
    for z,name in zip(labels,['private','slots']):
        valid=followup['future_n'][rn]
        same=followup['future_same'][rn]
        for i,label in enumerate(['support','oppose']):
            counts[name+'_'+label+'_risk']=(valid&(z==i)).sum()
            counts[name+'_'+label+'_retain']=(same&(z==i)).sum()
        result=balance(z[valid],strata.loc[valid].reset_index(drop=True),dict(retain=same[valid].astype(int)))
        counts[name+'_matched']=result['matched']
        counts[name+'_delayed']=result['diff_retain']
    return counts


def main(root,target):
    rows=[check(*row) for row in inputs(root)]
    frame=pd.DataFrame(rows)
    support=pd.read_csv(target/'minor_run.csv')
    m=frame.merge(support,on=KEY,validate='one_to_one')
    require(len(m)==92,'coverage')
    np.testing.assert_allclose(m.actual,m.private_support)
    np.testing.assert_allclose(m.minor_move_rate*m.exit_given_move,m.out_rate)
    frame.to_csv(target/'minor_check.csv',index=False,lineterminator='\n',float_format='%.12g')
    print(len(frame),'checked')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--out',type=Path,default=ROOT/'tables')
    args=p.parse_args()
    main(args.root,args.out)
