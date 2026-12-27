"""RD1: replay sealed proposition chains. All identifiers and evidence remain off-repository."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path
import re
from statistics import mean

REP = Path(__file__).resolve().parents[1]
OLD = REP.parent/"2026-12-27-network-structure-analysis"/"tables"
STATES = ("new","prior","response","rebuttal","uncertain","absent")
KEYS = ("model","topic","seed","identity","network")
CROSS = [f"{place}_{k}" for place in ("inside","outside") for k in ("same","mid","cross")]


def require(test, msg="chain integrity"):
    if not test:
        raise ValueError(msg)


def read(path):
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def store(name, data):
    output=REP/"tables"/f"redisplay_{name}.csv"
    output.parent.mkdir(exist_ok=True)
    with output.open("w",encoding="utf8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(data)


def check_link(run,name,i,p):
    o=p["o"]
    require(name==run["run"] and -1<=o<i<len(run["events"]) and p["u"]!=run["events"][i]["u"])
    if o>=0:
        src=run["events"][o]
        require(src["p"] and (src["u"],src["a"],src["y"])==(p["u"],p["t"],p["x"]))
    else:
        require(run["initial"][p["u"]]==[p["x"],p["t"]])


def side(x,y):
    require(1<=x<=7 and 1<=y<=7)
    diff=(x-4)*(y-4)
    return "cross" if diff<0 else "mid" if not diff else "same"


def slots(seq,comm):
    counts=Counter(dict.fromkeys(CROSS,0))
    for e in seq:
        for p in e["f"]:
            where="inside" if comm[p["u"]]==comm[e["u"]] else "outside"
            counts[where+"_"+side(p["x"],e["x"])]+=1
    return counts


def graph(run,graphs):
    import networkx as nx
    index={u:i for i,u in enumerate(sorted(run["groups"]))}
    edges=sorted(tuple(sorted((index[a],index[b]))) for a,b in run["edges"])
    require(len(index)==500 and len(edges)==len(set(edges))==1000)
    key=(run["seed"],run["cell"][-2:])
    if key not in graphs:
        g=nx.Graph()
        g.add_nodes_from(range(500))
        g.add_edges_from(edges)
        m=nx.community.louvain_communities(g,seed=20261210,resolution=1)
        graphs[key]=(edges,{a:i for i,b in enumerate(m) for a in b})
    expected,partition=graphs[key]
    require(expected==edges)
    actual=set(edges)
    for e in run["events"]:
        for p in e["f"]:
            require(tuple(sorted((index[e["u"]],index[p["u"]]))) in actual)
    return {u:partition[i] for u,i in index.items()}


def levels(rows,fields):
    for level in ("all",*fields):
        groups=defaultdict(list)
        for row in rows:
            groups[row.get(level,"all")].append(row)
        for k,ls in sorted(groups.items()):
            yield level,k,ls


def panel(raw):
    total=[]
    for net in ("B1","B2"):
        for level,k,sub in levels([r for r in raw if r["network"]==net],KEYS[:-1]):
            count={a:sum(r[a] for r in sub) for a in CROSS}
            x=count["inside_cross"]+count["outside_cross"]
            ext=sum(count[a] for a in CROSS if a.startswith("outside"))
            rates=[r["fraction"] for r in sub if r["fraction"]!=""]
            total.append(dict(network=net,level=level,key=k,runs=len(sub),valid=len(rates),
                              slots=sum(count.values()),**count,opposite=x,outside=ext,
                              pooled=count["inside_cross"]/x if x else "",
                              lower_bound=max(0,1-ext/x) if x else "",
                              run_mean=mean(rates) if rates else "",minimum=min(rates,default=""),
                              maximum=max(rates,default=""),over_half=sum(t>.5 for t in rates)))
    return total


def get_run(file):
    with file.open("rb") as f:
        require(hashlib.file_digest(f,"sha256").hexdigest()==
                (file.parent.parent/(file.name.removesuffix(".json.gz")+".sha256")).read_text().strip())
    with gzip.open(file,"rt",encoding="utf8") as f:
        return json.load(f)


def replay(work,cards):
    historic={(r["model"],r["topic_key"],int(r["matched_seed"]),"A"+r["A"],r["network"]):r
              for r in read(OLD/"flow_run.csv") if r["horizon"]=="60" and r["common"]=="1"}
    graphs={}
    runs=set()
    cross=[]
    chains=[]
    delays=[]
    for f in sorted((work/"runs").glob("*-B[12].json.gz")):
        run=get_run(f)
        _,a,b=run["cell"].split("-")
        key=(run["model"],run["topic"],run["seed"],a,b)
        meta=dict(zip(KEYS,key))
        require(run["run"] not in runs and key in historic,"duplicate or missing")
        runs.add(run["run"])
        old=historic.pop(key)
        comm=graph(run,graphs)
        s=slots(run["events"],comm)
        x=s["inside_cross"]+s["outside_cross"]
        require((sum(s.values()),x,s["outside_cross"]+s["outside_mid"]+s["outside_same"],
                 s["inside_same"]+s["outside_same"],sum(p["x"]==4 for e in run["events"] for p in e["f"]))==
                tuple(int(old[k]) for k in ("slots","opp_slots","cross_comm","same_side","mid_slots")), "previous margins")
        cross.append(dict(**meta,slots=sum(s.values()),**s,fraction=s["inside_cross"]/x if x else ""))
        if run["run"] in cards:
            c=cards.pop(run["run"])
            rows,d=trace(run,comm,c,meta)
            chains.extend(rows)
            delays.extend(d)
    require(len(cross)==48 and len(graphs)==4 and not cards,"incomplete panel")
    return cross,chains,delays


def sources(feed,matches):
    return [i for i,p in enumerate(feed,1) if matches(p["t"])]


def status(before,after):
    if after=="rebuttal":
        return "rebuttal"
    if before=="match":
        return "prior"
    if after=="match":
        return "new" if before=="absent" else "uncertain"
    return after


def summarize(rows):
    unique={(r["r"],r["i"],r["claim"]):r for r in rows}
    stats=Counter(r["status"] for r in unique.values())
    new=[r for r in unique.values() if r["status"]=="new"]
    by_run=defaultdict(list)
    for r in unique.values():
        by_run[r["r"]].append(r["status"]=="new")
    rates=[mean(v) for v in by_run.values()]
    return dict(posts=len({(r["r"],r["post"]) for r in rows}),
                claims=len({(r["r"],r["claim"]) for r in rows}),
                slots=len({(r["r"],r["post"],r["i"]) for r in rows}),
                readers=len({(r["r"],r["u"]) for r in rows}),
                events=len({(r["r"],r["i"]) for r in rows}),
                items=len(unique),**{s:stats[s] for s in STATES},
                new_events=len({(r["r"],r["i"]) for r in new}),
                new_claims=len({(r["r"],r["claim"]) for r in new}),
                new_readers=len({(r["r"],r["u"]) for r in new}),
                new_rate=len(new)/len(unique) if unique else "",
                runs=len(rates),run_mean=mean(rates) if rates else "",
                positive_runs=sum(t>0 for t in rates),minimum=min(rates,default=""),maximum=max(rates,default=""),
                exact_only=sum(r.get("rule")=="exact_only" for r in unique.values()),
                exact_only_miss=sum(r.get("rule")=="exact_only" and r["status"]=="absent" for r in unique.values()),
                exact_new=sum(r["exact"] for r in new),multi_new=sum(r["multi"] for r in new),
                now=sum(r["now"] for r in new),later=sum(r["later"] for r in new),
                ever=sum(r["now"] or r["later"] for r in new),
                censored=sum(not r["now"] and not r["opportunities"] for r in new))

# Specific predicate bundles, independent of actor, numeric stance or historic adjudication.
# Match the complete proposition, not an isolated fragment of its audit quote.
MANY="多数|大部分|大多|普遍|过半"
YES="(?<!不)支持|(?<!不)赞同|(?<!不)认可|(?<!不)赞成"
NO="不支持|反对|不认同|不赞成|不赞同"
TAG="标识|标注|标明|标签|标示"
LOSS="减少|流失|下降|缩减"
RISE="提高|上调|延后|延迟|推迟|延长"
RULES={
    "genai-net-job-loss":{
        "poll_net_decline":(MANY,"净",LOSS),
        "net_creation_limit":("新.{0,3}岗位|新增|创造","净","不足|不够|未必|难以|无法",LOSS),
        "lag_productivity":("效率|生产率","适应|调整|转型","时间|周期|过程"),
        "poll_transient":(MANY,"短期|短时间|近期","就业|岗位",LOSS),
        "poll_growth":(MANY,"创造|增加|产生|催生","新.{0,3}岗位|新职业"),
        "mixed_horizon":("短期","长期","替代|取代","创造|催生","新.{0,3}岗位"),
        "net_unknown":("无法|难以|不确定|无法预判","净","就业|岗位"),
        "job_reorg":("岗位|就业","调整|转变|转型","重组|重构"),
    },
    "gm-market-support":{
        "poll_label":(MANY,YES,TAG),
        "choice_right":("消费者|购买者","选择权|自主选择|自由选择","尊重|考虑|保障|维护|保护"),
        "insufficient_rights":(TAG,"不足|无法|难以|不能","保障|保护","消费者","权利|权益"),
        "trustee":("保护","责任|义务","准入"),
        "weak_social_support":(MANY,"不太|未必|不一定","社会","支持|赞成","准入"),
        "safety_concern":(MANY,"安全","担忧|担心|顾虑|忧虑"),
        "informed_choice":("知情权","选择","消费者"),
    },
    "retirement":{
        "poll_against_rise":(MANY,NO,"年龄|退休",RISE),
        "poll_for_rise":(MANY,YES,"年龄|退休",RISE),
        "rigidity":("统一|一刀切","个人|个体","复杂|多样|差异"),
        "flexible_life":("灵活|弹性","生活","政策|制度"),
        "worker_request":("工作","群体","需求|要求","政策"),
        "balanced":("平衡","养老|社保|社会保障",RISE)
    },
}
REFUSE=r"我(?:并)?不认同|我(?:并)?不同意|我不赞同|这种说法不成立|这一说法不成立|反驳|驳斥"
ATTR=r"有人|他人|提到|引用|声称|据说|听说|别人|其他人"
ENDORSE=r"我也|我认为|表示认同|我同意|我认同|我赞同|值得|我支持"
UNCLEAR=r"不意味着|能否|是否|不代表|并非|不是|不等于|不见得|并不能断定"


def judge(topic,detail):
    from claims import extract
    from functools import lru_cache
    q=detail["after_quote"]
    p=detail["proposition"]
    evidence=[s["quote"] for s in detail["sources"]]
    def keys(t):
        return set(extract(topic,t))
    family=RULES[topic]

    def complete(k,s):
        return all(re.search(pattern,s) for pattern in family[k])

    anchored=[k for k in family if complete(k,p+q)]
    # Prefer rules fully recoverable from the audited post-adoption text.
    selected=[k for k in anchored if complete(k,q)] or anchored
    k=selected[0] if len(selected)==1 else None
    common=keys(p)&keys(q)&set.union(set(),*(keys(s) for s in evidence))
    code=next(iter(common)) if len(common)==1 and not k and not re.search(MANY,p+q) else None

    @lru_cache(maxsize=512)
    def classify(t):
        # Quotes are entire audited propositions, not a cut-down common n-gram.
        whole=len(q)>=8 and q in t
        sent=next((s for s in re.split("[。！；？!?;]",t) if k and complete(k,s) and len(s)<=65),None)
        shared=extract(topic,t).get(code) if code else None
        if whole or sent or shared:
            pos=t.index(q) if whole else t.index(sent) if sent else shared["start"]
            length=len(q) if whole else len(sent) if sent else shared["end"]-pos
            before=re.split("[。；！？]",t[:pos])[-1][-10:]
            context=before+t[pos:pos+length]+re.split("[。；！？]",t[pos+length:])[0][:9]
            if re.search(REFUSE,context) or shared and shared["use"]=="rebut":
                return "rebuttal"
            if re.search(ATTR,context) and not re.search(ENDORSE,context) or shared and shared["use"]=="mention":
                return "response"
            if re.search("并非|否认|不承认|不接受|不相信",before):
                return "uncertain"
            if not whole and (re.search(UNCLEAR,context) or
                              k in ("poll_label","poll_for_rise") and re.search(NO,sent or "") or
                              k=="choice_right" and re.search("无法|不足|不能|难以",sent or "")):
                return "uncertain"
            return "match"
        if k:
            # Require a distinctive subject/predicate pair. One topic word does not count.
            for s in re.split("[。；！？]",t):
                score=sum(bool(re.search(part,s)) for part in family[k])
                if score>=max(2,len(family[k])-1):
                    if re.search("然而|但是|不过|尽管|虽然|提到|观点|对此",s) and not re.search(MANY,p+q):
                        return "response"
                    return "uncertain"
        return "absent"
    classify.rule=k or code or "exact_only"
    return classify


def persistence(seq,i,decide):
    pubs=[]
    matches=[]
    continuous=[]
    activations=[]
    keep=True
    for j in range(i+1,len(seq)):
        e=seq[j]
        if e["u"]!=seq[i]["u"]:
            continue
        label=decide(e["a"])
        activations.append((j,label))
        keep &= label=="match"
        if e["p"]:
            pubs.append(j)
            if label=="match":
                matches.append(j)
                if keep:
                    continuous.append(j)
    return dict(activations=activations,pubs=pubs,matches=matches,continuous=continuous)


def trace(run,comm,cards,meta):
    seq=run["events"]
    shown=defaultdict(list)
    groups=run["groups"]
    for i,e in enumerate(seq):
        for j,p in enumerate(e["f"],1):
            if p["o"]>=0:
                shown[p["o"]].append((i,j))
    rows=[]
    delays=[]
    for card in cards:
        root=card["o"]
        event=seq[root]
        require(run["run"]==card["run"] and all(event[k]==card[k] for k in ("u","x","y","a","b")))
        for n,c in enumerate(card["claims"]):
            d=c["detail"]
            require(d["after_quote"] in event["a"])
            decide=judge(run["topic"],d)
            fixed=dict(**meta,r=run["run"],root=root,claim=(root,n),rule=decide.rule)
            if not event["p"]:
                delays.append(dict(**fixed,**persistence(seq,root,decide)))
                continue
            require(shown[root])
            queue=[(root,1)]
            visited=set()
            for post,depth in queue:
                if post in visited:
                    continue
                visited.add(post)
                first=shown[post][0] if shown[post] else None
                outside=lambda i:comm[seq[post]["u"]]!=comm[seq[i]["u"]]
                for i,j in sorted(shown[post],key=lambda ij:not outside(ij[0])):
                    e=seq[i]
                    p=e["f"][j-1]
                    check_link(run,card["run"],i,p)
                    require(p["o"]==post and len({seq[v]["f"][s-1]["id"] for v,s in shown[post]})==1)
                    b,a=decide(e["b"]),decide(e["a"])
                    state=status(b,a)
                    src=sorted(set([j]+sources(e["f"],lambda t:decide(t)=="match")))
                    for slot in src:
                        check_link(run,card["run"],i,e["f"][slot-1])
                    hist=persistence(seq,i,decide) if state=="new" else {}
                    forward=([i] if e["p"] else [])+hist.get("matches",[]) if state=="new" else []
                    queue.extend((v,depth+1) for v in forward)
                    rows.append(dict(**fixed,i=i,u=e["u"],post=post,slot=j,first=(i,j)==first,
                                     depth=depth,community="external" if outside(i) else "internal",
                                     group="same" if groups[p["u"]]==groups[e["u"]] else "different",
                                     side=side(p["x"],e["x"]),motion="stay" if e["x"]==e["y"] else "change",
                                     status=state,before=b,after=a,exact=d["after_quote"] in e["a"],
                                     source_slots=src,multi=len(src)>1,now=i in forward,
                                     later=bool(hist.get("matches")),opportunities=len(hist.get("pubs",[])),
                                     forward=forward,history=hist))
    return rows,delays


def delay_summary(rows):
    def count(ok):
        return len({(r["r"],r["root"]) for r in rows if ok(r)})
    out=dict(cards=count(lambda r:True),claims=len(rows))
    for k,check in [
            ("active",lambda r:r["activations"]),("eligible",lambda r:r["pubs"]),
            ("first",lambda r:r["pubs"] and r["pubs"][0] in r["matches"]),
            ("any",lambda r:r["matches"]),("continuous",lambda r:r["continuous"]),
            ("pending",lambda r:any(i in r["pubs"] and s=="uncertain" for i,s in r["activations"])),
            ("exact_only",lambda r:r.get("rule")=="exact_only")]:
        out[k+"_cards"]=count(check)
        out[k+"_claims"]=sum(bool(check(r)) for r in rows)
    return out


def aggregates(chain,delay):
    first=[r for r in chain if r["depth"]==1]
    other=[r for r in chain if r["depth"]>1]
    summary=[]
    for k,subset in [
            ("first",[r for r in first if r["first"]]),("later",[r for r in first if not r["first"]]),
            ("all",first),("external",[r for r in first if r["community"]=="external"]),
            ("forward",other)]:
        summary.append(dict(level="phase",key=k,**summarize(subset)))
    for prefix,rows in [("",first),("forward_",other),("first_",[r for r in first if r["first"]]),
                        ("later_",[r for r in first if not r["first"]]),
                        ("external_",[r for r in first if r["community"]=="external"])]:
        for level,k,sub in levels(rows,(*KEYS,"group","community","side","motion")):
            if level!="all":
                summary.append(dict(level=prefix+level,key=k,**summarize(sub)))
    for k,sub in [("typed",[r for r in first if r["rule"]!="exact_only"]),
                  ("exact_only",[r for r in first if r["rule"]=="exact_only"])]:
        summary.append(dict(level="coverage",key=k,**summarize(sub)))
    return summary,[dict(level=lev,key=k,**delay_summary(sub)) for lev,k,sub in levels(delay,KEYS)]


def main(work):
    work=work.resolve()
    require(not work.is_relative_to(REP.parents[1]),"controlled replay directory must be outside repository")
    cards=defaultdict(list)
    with (work/"coded.jsonl").open(encoding="utf8") as f:
        for c in map(json.loads,f):
            if c["sample"]=="legacy" and c["claims"]:
                cards[c["run"]].append(c)
    require(len(cards)==25 and sum(len(c["claims"]) for ls in cards.values() for c in ls)==39)
    cross,rows,delay=replay(work,cards)
    summary,deferred=aggregates(rows,delay)
    require([v["slots"] for v in summary[:4]]==[7,15,22,3] and summary[0]["items"]==13)
    require(deferred[0]["cards"]==18 and deferred[0]["claims"]==26)
    with (work/"redisplay_private.json").open("w",encoding="utf8") as fh:
        json.dump(dict(chain=rows,delay=delay),fh,ensure_ascii=False)
    for name,records in (("slots",cross),("panel",panel(cross)),("chain",summary),("delay",deferred)):
        store(name,records)
    figs=REP/"figures"
    figs.mkdir(exist_ok=True)
    (figs/"redisplay.svg").write_text(figure(summary,deferred),encoding="utf8",newline="\n")
    print("Verified 48 social runs; replayed 39 claims.")


def figure(summary,delays):
    total=next(r for r in delays if r["level"]=="all")
    groups={r["key"]:r for r in summary if r["level"]=="phase"}
    doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="512" viewBox="0 0 1050 512">',
         '<rect width="1050" height="512" fill="#f7f8fa"/>',
         '<g font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif" fill="#183043">']
    def label(x,y,text,size=18,weight=400):
        doc.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{text}</text>')
    label(36,47,"展示之后，同一命题还会进入下一份理由吗？",29,700)
    label(36,82,"原 7 帖 · 每格为一项命题在一个接收事件中的判读，非独立样本。跨社群行是后续展示的子集。",18)
    colors=["#00796d","#54739b","#b17a27","#b84949","#c5acdd","#d5dde4"]
    for i,(color,title) in enumerate(zip(colors,["新出现","此前已有","回应","反驳","待核","未检出"])):
        x=36+i*158
        doc.append(f'<rect x="{x}" y="111" width="17" height="17" fill="{color}"/>')
        label(x+25,127,title)
    for h,(key,name) in enumerate([("first","首接"),("later","后续"),("external","其中跨社群"),("forward","下一跳")]):
        g=groups[key]
        y=163+54*h
        label(36,y+20,name,19,600)
        label(172,y+20,f'{g["slots"]} 槽')
        x=254
        for color,state in zip(colors,STATES):
            for _ in range(int(g[state])):
                doc.append(f'<rect x="{x}" y="{y}" width="18" height="26" rx="3" fill="{color}"/>')
                x+=21
        label(911,y+20,f'{g["new"]}/{g["items"]} 新',18,600)
    label(36,401,f'首接新出现的 {groups["first"]["new"]} 项集中在 {groups["first"]["new_events"]} 次事件；当次再发 {groups["first"]["now"]} 项。下一跳与原 7 帖分开计。',19,600)
    n=int(total["cards"])-int(total["eligible_cards"])
    label(36,445,f'另有 {total["cards"]} 卡当次未发布：{total["eligible_cards"]} 卡后有发布机会，其中 {total["any_cards"]} 卡检出至少一项；{n} 卡至 R60 截尾。')
    label(36,480,'RD1 离线规则 · 未检出不排除转述，后理由新增也不能证明具体来源的因果作用。',16)
    return "\n".join(doc+["</g></svg>",""])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("work",type=Path)
    main(parser.parse_args().work)
