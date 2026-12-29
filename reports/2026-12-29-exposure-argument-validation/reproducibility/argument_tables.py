"""RQ4 aggregates. Controlled run files are read only, grouped locally."""
from pathlib import Path
import sys
from hashlib import sha256

import numpy as np
import pandas as pd
import argument as a

OUT = a.ROOT / "tables"
OLD = a.OLD / "tables"
GROUP = ["version","reference","path"]
KEY = ["model","topic","seed","cell"]
COLUMNS = ("n ref shown covered coded_feed candidate opportunity support_pre keep new hit clean "
           "new_keep with_keep clean_keep turn turn_hit turn_clean retain replace flat_swap "
           "limit_new reverse_up").split()


def emit(df, name):
    OUT.mkdir(exist_ok=True)
    df.to_csv(OUT / ("arg_"+name+".csv"), index=False, lineterminator="\n", float_format="%.12g")


def check(d):
    assert (d.n == d.neither + d.pre + d.post - d.covered).all()
    assert (d.covered == d.retain + d["replace"]).all()
    assert (d.pre_codes == d.kept_codes + d.lost_codes).all()
    assert (d.post_codes == d.kept_codes + d.added_codes).all()
    for prefix in ["", "any_"]:
        assert (d[prefix+"match_codes"] == sum(d[prefix+i] for i in
                ["seen_only","wrote_only","both","unseen"])).all()
    for keys in ["clean_keep with_keep new_keep keep support_pre ref", "turn_clean turn_hit turn new",
                 "clean hit opportunity shown_ref ref", "reverse_up new ref", "any_clean any_hit candidate coded_feed shown"]:
        fields = keys.split()
        for l,r in zip(fields,fields[1:]):
            assert (d[l]<=d[r]).all()


def balance(d, keys, axis, groups, columns):
    z = d[d[axis].isin(groups)].groupby(keys+[axis])[columns].sum().reset_index()
    g = z.groupby(keys)
    z["w"] = g.n.transform("min").where(g.n.transform("size")==len(groups), 0)/z.n
    out = {}
    for value in groups:
        all_z = z[z[axis]==value]
        sub = all_z[all_z.w>0]
        metrics = sub[columns].mul(sub.w,axis=0).sum().to_dict()
        mass = round(metrics["n"])
        assert abs(metrics["n"]-mass)<1e-7
        if not mass:
            metrics = {k:np.nan for k in columns}
        metrics["n"] = mass
        out[value] = dict(raw=all_z.n.sum(), overlap=sub.n.sum(), strata=len(sub),
                          ess=mass**2/(sub.n*sub.w**2).sum() if mass else np.nan, **metrics)
    assert len(set(t["n"] for t in out.values()))==1
    return out


def frames(w):
    digest = sha256(Path(a.__file__).read_bytes()).hexdigest()
    inputs = pd.read_csv(OLD/"sem_inputs.csv")
    assert len(inputs)==inputs.sealed.nunique()==48 and not inputs.duplicated(KEY).any()
    for r in inputs.itertuples():
        with np.load(w/"r8-arg"/(r.sealed+".npz")) as src:
            assert src["digest"].item()==digest and src["schema"].tolist()==a.META+a.METRICS
            d = pd.DataFrame(src["data"], columns=a.META+a.METRICS)
        assert (d.groupby(["version","reference"]).size().unstack()[0]==30000).all()
        for col, labels in zip(a.META, [a.MODES,a.REFS,a.PATHS,a.KINDS]):
            d[col] = d[col].map(dict(enumerate(labels)))
        for key in KEY:
            d[key] = getattr(r,key)
        yield d


def summary(w):
    blocks, strata, controls = [], [], []
    for d in frames(w):
        blocks.append(d.groupby(KEY+GROUP+["contact"])[a.METRICS].sum().reset_index())
        b = d[(d.reference=="pre") & (d.slots>0)]
        strata.append(b.groupby(KEY+["version","path","contact","x","stage","slots","authors","length"])
                      [COLUMNS].sum().reset_index())
        for col in ["x","stage","slots","length","ratio"]:
            part = d[(d.reference=="pre") & (d.version=="v1")].groupby(["path",col])[COLUMNS].sum()
            controls.append(part.reset_index().rename(columns={col:"key"}).assign(axis=col))
    totals = pd.concat(blocks,ignore_index=True)
    check(totals)
    paths = totals.groupby(GROUP)[a.METRICS].sum().reset_index()
    v = totals[(totals.reference=="pre") & (totals.version=="v1")]
    old = pd.read_csv(OLD/"sem_paths.csv")
    for mode,ref,subset in [("v1","pre","base"), ("v1","post","post_side"),
                            ("strict","pre","strict"), ("context","pre","context")]:
        new = totals[(totals.reference==ref)&(totals.version==mode)]
        if mode!="v1":
            new = new[new.path=="in"]
        cols = sorted(set(a.METRICS)&set(old.columns))
        k = KEY+["path"]
        pd.testing.assert_frame_equal(new.groupby(k)[cols].sum(), old[old.subset==subset].groupby(k)[cols].sum(),
                                      check_dtype=False, check_exact=True)
    core = pd.read_csv(OLD/"core_joint.csv")
    core["contact"] = core.stance.replace({"two_sides":"T","opposite":"O","milder":"M"})
    pd.testing.assert_series_equal(v.groupby(["path","contact"]).n.sum(),
                                   core[core.n>0].groupby(["path","contact"]).n.sum(),check_dtype=False)
    assert v.n.sum()==1440000 and v.shown.sum()==650484
    assert v[v.path=="in"][["reverse_up","new","hit","clean","clean_keep"]].sum().tolist()==[1518,1640,1210,617,149]
    emit(paths,"paths")
    emit(totals[totals.reference=="pre"].groupby(["version","contact","path"])[a.METRICS].sum().reset_index(),"contact")
    emit(totals[totals.reference=="pre"].groupby(["version","model","topic","path"])[COLUMNS].sum().reset_index(),"six")
    emit(pd.concat(controls).groupby(["axis","key","path"])[COLUMNS].sum().reset_index(),"controls")
    return pd.concat(strata,ignore_index=True)


def comparisons(d, length, six=False):
    keys = KEY+["x","stage","slots","authors"]+(["length"] if length else [])
    crosses = d[d.path.str.startswith("cross")].assign(path="cross")
    d = pd.concat([d, crosses], ignore_index=True)

    def compare(data, axis, fixed, pool):
        results = balance(data, keys+(["contact"] if axis=="path" else []),
                          axis, pool.split("-"), COLUMNS)
        for key, vals in results.items():
            yield dict(axis=axis, fixed=fixed, pool=pool, arm=key, **vals)

    for contact in (["all"] if six else ["all","T","O","M"]):
        by = d if contact=="all" else d[d.contact==contact]
        for path in (["cross","stay"] if six else ["stay","to_mid","out","cross","cross_in","cross_equal","cross_out"]):
            yield from compare(by, "path", contact, "in-"+path)
    if not six:
        small = d[d.x.isin([2,6]) & (d.slots>=2)]
        for path in a.PATHS+["cross"]:
            by = small[small.path==path]
            for pool in ["T-O","T-M","O-M","T-O-M"]:
                yield from compare(by, "contact", path, pool)


def matches(strata):
    out, split = [], []
    for version,d in strata.groupby("version"):
        for length in [False,True]:
            out.extend(dict(version=version,length_match=int(length),**row)
                       for row in comparisons(d,length))
        for (model,topic),sub in d.groupby(["model","topic"]):
            split.extend(dict(version=version,model=model,topic=topic,**row)
                         for row in comparisons(sub,False,True))
    emit(pd.DataFrame(out), "matched")
    emit(pd.DataFrame(split), "matched_six")


def audit():
    """Cross-foot the public CSVs, including all four crossing references."""
    def read(tag):
        return pd.read_csv(OUT/("arg_"+tag+".csv"))
    d = read("paths")
    check(d)
    pre = d[d.reference=="pre"]
    assert pre.groupby("version").n.sum().eq(1440000).all()
    assert pre[pre.path=="from_mid"].ref.eq(0).all()
    for _,g in d[d.path.str.startswith("cross")].groupby(["version","path"]):
        h = g.set_index("reference")[a.METRICS]
        assert set(h.index)==set(a.REFS)
        assert (h.loc["pre"]+h.loc["post"] == h.loc["low"]+h.loc["high"]).all()
        assert h[["n","covered","replace","any_hit","any_clean","added_codes"]].nunique().eq(1).all()
    for name,cols in [("contact",a.METRICS), ("six",COLUMNS)]:
        by = ["version","path"]
        pd.testing.assert_frame_equal(read(name).groupby(by)[cols].sum(),pre.groupby(by)[cols].sum())
    for _,g in read("controls").groupby("axis"):
        pd.testing.assert_frame_equal(g.groupby("path")[COLUMNS].sum(),
                                      pre[pre.version=="v1"].groupby("path")[COLUMNS].sum())
    main = read("matched")
    assert main.groupby(["version","length_match","fixed","pool"]).n.nunique().eq(1).all()
    assert main[main.n==0][COLUMNS[1:]].isna().all().all()
    assert ((main.raw>=main.overlap)&(main.overlap>=main.n)).all()
    cols = ["raw","overlap","strata"]+COLUMNS
    by = ["version","pool","arm"]
    base = main[(main.fixed=="all")&(main.length_match==0)&main.pool.isin(["in-stay","in-cross"])]
    pd.testing.assert_frame_equal(base.groupby(by)[cols].sum(),read("matched_six").groupby(by)[cols].sum(),
                                  check_exact=False,rtol=1e-9)


if __name__=="__main__":
    assert __debug__
    matches(summary(Path(sys.argv[1])))
    audit()
