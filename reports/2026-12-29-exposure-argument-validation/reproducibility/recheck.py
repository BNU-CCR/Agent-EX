"""Independent count-first check from private numeric cache; no event keys released."""
from collections import defaultdict, Counter
from pathlib import Path
import sys, csv, gzip
import numpy as np
import pandas as pd
from exposure import T, save

def direct(groups,arms):
    if not all(a in groups for a in arms):return {}
    m=min(groups[a][0] for a in arms)
    return {a:[m*n/groups[a][0] for n in groups[a]] for a in arms}

def recount(cache):
    totals=defaultdict(Counter)
    for f in cache.glob('counts*.csv.gz'):
        layers=[defaultdict(lambda:defaultdict(lambda:[0,0,0])) for i in range(5)]
        with gzip.open(f,'rt',encoding='utf8') as o:
            for r in csv.DictReader(o):
                if r['horizon']!='60' or r['x'] not in ['2','6'] or int(r['slots'])<2:continue
                key=(r['x'],r['stage'],r['slots'],r['sources'])
                for i,layer in enumerate(layers):
                    v=layer[key[:i]][r['kind']]
                    v[0]+=1
                    v[1]+=r['path']!='stay'
                    v[2]+=r['path']=='in'
        for i,layer in enumerate(layers):
            for arms in ('TO','TM','OM','TOM'):
                for g in layer.values():
                    counts=direct(g,arms)
                    for a in arms:
                        v=totals[arms,i,a]
                        if a in g:v['raw']+=g[a][0]
                        if a in counts:
                            v['cells']+=1
                            v['overlap']+=g[a][0]
                            v.update(dict(zip(['n','move','in'],counts[a])))
    z=pd.DataFrame([dict(arms=k,depth=i,kind=a,**v) for (k,i,a),v in sorted(totals.items())])
    z['no_partner']=z.raw-z.overlap
    z['downweighted']=z.overlap-z.n
    z['in_k']=1000*z['in']/z.n
    z['in_cond']=z['in']/z.move
    z['move_k']=1000*z.move/z.n
    ix=['arms','kind']
    a=pd.read_csv(T/'exp_rates.csv')
    t=a[(a.starts==26)&(a.panel=='common')&(a.spec=='base')&(a.level=='all')&(a['mode']=='std')]
    cols=['n','move','in','in_k','move_k','in_cond']
    np.testing.assert_allclose(z[z.depth==4].set_index(ix).sort_index()[cols],t.set_index(ix).sort_index()[cols],rtol=1e-9)
    save('loss',z)
if __name__=='__main__':recount(Path(sys.argv[1]))
