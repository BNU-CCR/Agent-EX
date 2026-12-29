"""Numerical R7 comparison; no access to language or individual outputs."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "tables"
OLD = OUT.parents[1] / "2026-12-27-network-structure-analysis"
KEY = ["model", "topic_key", "matched_seed", "A", "network"]
PIN = "6e775c372819ad9609b3b972994f94439a82f6363a14f73107b6ba353077c093"


def score(x, y, m, h):
    """Inputs centred at zero; counts are additive."""
    x, y, m = map(np.asarray, (x, y, m))
    assert max(abs(x).max(), abs(y).max()) <= h
    s = np.sign(x)*(y-x)
    gain = abs(x-m)-abs(y-m)
    moving = x != y
    eps = 1e-10
    return pd.DataFrame(dict(
        radius=abs(x), n=np.ones(len(x), int), moved=moving*1,
        forward=(s>0)*1, back=(s<0)*1, signed=s,
        approach=(gain>eps)*1, depart=(gain < -eps)*1,
        equal_move=(moving & (abs(gain)<=eps))*1,
        over=((x-m)*(y-m) < -eps)*1,
        hit=(moving & (abs(y-m)<=eps))*1,
        aim=((m-x)*(y-x)>eps)*1))


def windows(e, initial):
    n = len(initial)
    k, remainder = divmod(len(e), n*5)
    assert not remainder
    ix = pd.MultiIndex.from_product([range(k), range(n)])
    part = e.groupby([np.arange(len(e))//(5*n), "i"])
    acts = part.size().reindex(ix, fill_value=0).to_numpy()
    z = part.y.last().reindex(ix).to_numpy().reshape(k,n)
    z = pd.DataFrame(np.vstack([initial,z])).ffill().to_numpy().astype(int)
    slots = part.slots.sum().reindex(ix,fill_value=0).to_numpy()
    sums = part.sums.sum().reindex(ix,fill_value=0).to_numpy()
    return pd.DataFrame(dict(x=z[:-1].ravel(), y=z[1:].ravel(),
                             acts=acts, slots=slots, target=sums/np.where(slots,slots,np.nan)))


def author(f):
    return f.groupby(["ordinal","source_agent_id"]).source_stance.mean().groupby(level=0).mean()


def expected(e):
    f = e[e.slots>0].copy()
    f["stage"] = np.digitize(f.ordinal,[5000,15000])
    by = ["x","stage","slots","sources"]
    pool = f.groupby(by+["target"]).size().rename("n").reset_index()
    pool["p"] = pool.n/pool.groupby(by).n.transform("sum")
    moved = f[f.x!=f.y].groupby(by+["y"]).size().rename("counted").reset_index()
    z = moved.merge(pool,on=by)
    closer = abs(z.x-z.target)>abs(z.y-z.target)+1e-10
    assert abs((z.p*z.counted).sum()-moved.counted.sum()) < 1e-8
    return (z.p*z.counted*closer).sum()


def collapse(frame, category, channel, h):
    a = frame.assign(category=category).groupby(["category","radius"]).sum().reset_index()
    a["channel"] = channel
    a["half"] = h
    a["room"] = h-a.radius
    a["start_norm"] = a.radius/h
    a["shift_norm"] = (a.signed/h/a.n).where(a.radius>0)
    return a


def piao(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==PIN
    p = pd.read_csv(path)
    assert len(p)==18392 and (p.window_end-p.window_start==5).all()
    x,y,m = p.x_i_prior,p.x_i_post,p.avg_x_j
    a = score(x,y,m,2)
    assert (x!=0).all() and (a.signed==p.change_opinion).all()
    groups = p.degree_bin_label.map({"More Radical":"stronger","More Moderate":"milder","Same":"equal"})
    groups = groups.mask(p.interaction_type=="diff","other_side")
    assert np.array_equal(groups, np.select([x*m<0, x==m, abs(x)<abs(m)],
                                            ["other_side","equal","stronger"],"milder"))
    return collapse(a,groups,"piao5",2)


def metrics(e):
    x,y=e.x,e.y
    a=e.stance.isin(["two_sides","opposite"])
    b=((x-4)*(y-4)>0)&(abs(x-4)>abs(y-4))
    c=abs(x-e.target)>abs(y-e.target)+1e-10
    g=-e.dv.clip(upper=0)
    return dict(n=len(e), moved=(x!=y).sum(), shown=(e.slots>0).sum(),
                shown_move=((x!=y)&(e.slots>0)).sum(), closer=c.sum(),
                exact=expected(e) if e.slots.any() else np.nan,
                g=g.sum(), expansion=e.dv.clip(lower=0).sum(), d=-e.dv.sum(),
                ab=(a&b).sum(), abc=(a&b&c).sum(), ab_g=g[a&b].sum(),
                abc_g=g[a&b&c].sum(), a_g=g[a].sum(), b_g=g[b].sum())


def signature(e,f):
    # Only compare within this process. Both prefixes include ordered numeric feed.
    cols=["ordinal","agent_id","x","y","published"]
    digest=hashlib.sha256()
    for frame in (e.loc[e.ordinal<15000,cols],f.loc[f.ordinal<15000]):
        digest.update(frame.to_csv(index=False,lineterminator="\n").encode())
    return digest.digest()


def read(ch, d, pins, horizon, n):
    def pin(name):
        return ch.ga.checked(d/name,pins[name])
    j=json.loads(pin("initial.json").read_bytes())
    initial=j["initial_stances"]
    ix={u:i for i,u in enumerate(sorted(initial))}
    init=np.array([initial[u] for u in ix])
    ed=np.array([(ix[u],ix[v]) for u,v in j.get("edges",j.get("exposure_edges",[]))])
    e=pd.read_csv(pin("events.csv.gz")).rename(columns=dict(
        before="x",after="y",from_stance="x",to_stance="y"))
    f=pd.read_csv(pin("feed.csv.gz")).sort_values(["ordinal","display_slot"])
    assert len(ix)==500 and len(e)==horizon*500 and (e.ordinal==e.index).all()
    assert len(f)==n and (e.x==e.groupby("agent_id").y.shift().fillna(e.agent_id.map(initial))).all()
    e["i"]=e.agent_id.map(ix)
    assert not e.i.isna().any()
    e["dv"]=ch.m.account(e.x.to_numpy(),e.y.to_numpy(),init)
    end=pd.Series(initial)
    end.update(e.groupby("agent_id").y.last())
    assert abs(np.var(init)+e.dv.sum()-np.var(end.to_numpy()))<1e-8
    g=f.groupby("ordinal")
    if n:
        assert (g.cumcount()==f.display_slot).all() and f.display_slot.max()<4
        assert not f.duplicated(["ordinal","post_id"]).any()
        assert (f.receiver_agent_id.to_numpy()==e.agent_id.to_numpy()[f.ordinal]).all()
        assert (f.source_agent_id!=f.receiver_agent_id).all()
        yes=f.publication_ordinal.notna()
        t=f.publication_ordinal[yes].astype(int)
        assert ((t>=0)&(t<f.ordinal[yes])&(t==f.publication_ordinal[yes])).all()
        assert (e.agent_id.to_numpy()[t]==f.source_agent_id[yes].to_numpy()).all()
        assert e.published.to_numpy()[t].all() and (e.y.to_numpy()[t]==f.source_stance[yes].to_numpy()).all()
        pub=j.get("initial_public",initial)
        assert (f.source_agent_id[~yes].map(pub)==f.source_stance[~yes]).all()
    e["slots"]=g.size().reindex(e.index,fill_value=0)
    e["sources"]=g.source_agent_id.nunique().reindex(e.index,fill_value=0)
    e["sums"]=g.source_stance.sum().reindex(e.index,fill_value=0).astype(int)
    e["target"]=e.sums/e.slots.replace(0,np.nan)
    bounds=g.source_stance.agg(["min","max"]).reindex(e.index,fill_value=0)
    e["stance"]=ch.kind(e.x.to_numpy(),*bounds.to_numpy().T)
    return e,f,init,ed


def signals(ch,e,f,init,ed):
    w=windows(e,init)
    assert w.acts.sum()==len(e) and w.slots.sum()==len(f)
    inst=ch.instant(init,ed,e.i.to_numpy(),e.x.to_numpy(),e.y.to_numpy())
    result=[]
    for label,t,m in [("slot",e,e.target),("author",e,author(f).reindex(e.index)),
                      ("private",e,inst),("window5",w,w.target)]:
        m=np.asarray(m)
        z=score(t.x-4,t.y-4,m-4,3)
        category=ch.classify(t.x.to_numpy(),np.round(m,10))
        if label=="window5":
            z["acts"]=t.acts
            z["idle"]=(t.acts==0)*1
            z["multi"]=(t.acts>1)*1
            z["slots"]=t.slots
        else:
            z["dv"]=e.dv
        result.append(collapse(z,category,label,3))
        if label=="slot":
            for name,mask in [("single",e.slots==1),
                              ("strict",e.stance.isin(["stronger","milder","opposite"]))]:
                result.append(collapse(z[mask],category[mask],name,3))
    return pd.concat(result,ignore_index=True)


def build(root,piao_file):
    sys.path.insert(0,str(OLD/"reproducibility"))
    import channels as ch
    reg=ch.m.load(root)[0].set_index(["run_id","horizon"])
    records=[]
    data=[]
    signatures={}
    for d,pins,run,h,n in ch.ga.sources(root):
        b=reg.loc[(run,h)]
        common=bool(b.paired_D)
        retire=b.model=="Qwen" and b.topic_key=="retirement"
        if not (common or retire): continue
        key=dict(model=b.model,topic_key=b.topic_key,matched_seed=b.matched_seed,
                 A=int(b.cell_id[5]),network=b.network)
        e,f,init,ed=read(ch,d,pins,h,n)
        if retire and b.matched_seed<=20261203:
            signatures.setdefault(tuple(key.values()),{})[h]=signature(e,f)
        if common and n:
            data.append(signals(ch,e,f,init,ed).assign(**key))
        for label,end in ([("common60",60),("common30",30)] if common else
                          [("retire30",30)] if h==30 else []):
            records.append(dict(**key,view=label,**metrics(e.iloc[:end*500])))
    assert len(signatures)==18 and all(s[30]==s[60] for s in signatures.values())
    OUT.mkdir(exist_ok=True)
    runs=pd.DataFrame(records)
    for label,frame in [("piao",piao(piao_file)),("signal",pd.concat(data)),("runs",runs),
                        ("summary",summaries(runs))]:
        frame.to_csv(OUT/f"compare_{label}.csv",index=False,lineterminator="\n",float_format="%.14g")


def summary(r):
    assert (r.g>0).all() and (r.shown_move>0).all() and r.exact.notna().all()
    gap=100*(r.closer-r.exact)/r.shown_move
    out=dict(runs=len(r),g=r.g.sum(),shown_move=r.shown_move.sum(),closer=r.closer.sum(),
             exact=r.exact.sum(),actual_rate=r.closer.sum()/r.shown_move.sum(),
             exact_rate=r.exact.sum()/r.shown_move.sum(),
             gap_pool_pp=np.average(gap,weights=r.shown_move),
             gap_equal_pp=gap.mean(),positive_runs=(gap>0).sum(),
             gap_min_pp=gap.min(),gap_max_pp=gap.max())
    for name in ["ab","abc"]:
        z=r[name+"_g"]/r.g
        for tag,value in dict(pool=r[name+"_g"].sum()/r.g.sum(),equal=z.mean(),median=z.median(),
                              minimum=z.min(),maximum=z.max(),majority=(z>.5).sum()).items():
            out[name+"_"+tag]=value
    return out


def summaries(r):
    rows=[]
    for view,t in r[r.network!="B0"].groupby("view"):
        def add(group,label,z):
            rows.append(dict(view=view,group=group,label=label,seeds=z.matched_seed.nunique(),
                             **summary(z)))
        add("all","all",t)
        for group,cols in [("pair",KEY[:2]),("seed",["matched_seed"]),("condition",KEY[3:])]:
            for keys,a in t.groupby(cols):
                add(group,"/".join(map(str,keys)),a)
        if view=="retire30":
            add("overlap","shared",t[t.matched_seed<=20261202])
            add("overlap","other",t[t.matched_seed>20261202])
    return pd.DataFrame(rows)


def same(a,b,keys,cols):
    x,y=[df.groupby(keys)[cols].sum().sort_index() for df in (a,b)]
    assert x.index.equals(y.index)
    np.testing.assert_allclose(x,y,rtol=0,atol=1e-8)


def check():
    def load(name):
        return pd.read_csv(OUT/f"compare_{name}.csv")
    p,s,r=map(load,["piao","signal","runs"])
    pd.testing.assert_frame_equal(summaries(r),load("summary"),check_exact=False,
                                  rtol=1e-10,atol=1e-10)
    assert p.n.sum()==18392
    q=p[p.category=="stronger"]
    assert q[["moved","forward","approach","over"]].sum().tolist()==[653,626,251,538]
    assert not r.duplicated(KEY+["view"]).any()
    assert r.groupby("view").size().to_dict()=={"common60":72,"common30":72,"retire30":60}
    assert (r.loc[r.network=="B0","exact"].isna()).all()
    assert (r.abc<=r.ab).all() and (r.ab_g<=r.b_g+1e-10).all()
    np.testing.assert_allclose(r.d,r.g-r.expansion,atol=1e-9)
    q=r[(r.view=="common30")&(r.model=="Qwen")&(r.topic_key=="retirement")]
    same(q,r[(r.view=="retire30")&(r.matched_seed<=20261202)],KEY,
         [k for k in r if k not in KEY+["view"]])
    assert not s.duplicated(KEY+["channel","category","radius"]).any()
    w=s[s.channel=="window5"]
    assert w.n.sum()==288000 and w.acts.sum()==1440000 and w.slots.sum()==1302348
    for a in [s,p]:
        valid=a[a.category!="empty"]
        assert (valid.approach+valid.depart+valid.equal_move==valid.moved).all()
        assert (valid.over<=valid.aim).all()
        assert ((valid.radius==0)|(valid.forward+valid.back==valid.moved)).all()
    m=pd.read_csv(OLD/"tables/signal_m5.csv")
    same(s[s.channel.isin(["private","author","slot"])],m[m.common==1],
         KEY+["channel","category"],"n moved forward back signed approach depart dv".split())
    d=pd.read_csv(OLD/"tables/flow_direction.csv")
    d=d[(d.common==1)&d.stance.isin(["stronger","milder","opposite"])].copy()
    d["category"]=d.stance.replace({"opposite":"other_side"})
    same(s[s.channel=="strict"],d.rename(columns=dict(one="n",move="moved",toward="approach")),
         KEY+["category"],["n","moved","approach","dv"])
    h=pd.read_csv(OLD/"tables/flow_phase.csv")
    h=h.rename(columns=dict(one="n",move="moved",toward="closer",contract="g"))
    h["d"]=-h.dv
    t=pd.read_csv(OLD/"tables/flow_round.csv")
    for view,end in [("common60",60),("common30",30),("retire30",30)]:
        def sel(z):
            return z[z.common==1] if view!="retire30" else z[z.horizon==30]
        u=r[r.view==view]
        a=sel(h)
        same(u[u.network!="B0"],a[a.phase<=end//10],KEY,["n","moved","closer","g","d"])
        v=sel(t).pivot(index=KEY,columns="sweep",values="variance")
        same(u,(v[0]-v[end]).rename("d").reset_index(),KEY,["d"])
    print("Verified Piao counts, signals, shared summaries, window totals, phase and variance margins.")


if __name__=="__main__":
    if len(sys.argv)==3:
        build(*map(Path,sys.argv[1:]))
    elif len(sys.argv)!=1:
        raise SystemExit("compare.py [evidence_root figure3cd_interaction_effects.csv]")
    check()
