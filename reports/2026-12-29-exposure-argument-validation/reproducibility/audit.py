"""Offline controlled validation only. Never export cards or event keys."""
import csv
import gzip
import hashlib
import itertools
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from functools import lru_cache
from argument import kind, move, extract, get_post, ROOT

SEED = 20261230
PATHS = ('stay','in','to_mid','out','cross')
RULES = ('hit','miss','uncoded')
STAGE = {1:'before after changes new keep replace weigh evidence'.split(),
         2:'sources uptake evidence'.split()}
FILES = ('coded.jsonl','segments.jsonl','audit.jsonl','redisplay_private.json')


def lines(p):
    return list(map(json.loads,p.read_text(encoding='utf-8-sig').splitlines()))


def sig(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save(p,rows):
    with p.open('x',encoding='utf8',newline='') as f:
        for row in rows:
            f.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+'\n')


def write(p,rows,private=False):
    with p.open('x' if private else 'w',encoding='utf-8-sig' if private else 'utf8',newline='') as f:
        q=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        q.writeheader()
        q.writerows(rows)


def emit(name,rows):
    write(ROOT/'tables'/('audit_'+name+'.csv'),rows)


def read_csv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def rng(key):
    return random.Random(f'{SEED}:{key}')


class Block:
    """Exact Jaccard filter with a sorted-prefix inverted index."""
    def __init__(self):
        self.index=defaultdict(list)
        self.full=set()

    @staticmethod
    def norm(t):
        return re.sub(r'[\W_]+','',t.casefold())

    @staticmethod
    def grams(s):
        return frozenset(s[i:i+3] for i in range(len(s)-2)) or frozenset([s])

    def add(self,t):
        s=self.norm(t)
        if s in self.full:
            return
        self.full.add(s)
        g=self.grams(s)
        for word in sorted(g)[:len(g)//5+1]:
            self.index[word].append(g)

    def contains(self,t):
        s=self.norm(t)
        if s in self.full:
            return True
        g=self.grams(s)
        seen=set()
        for word in sorted(g)[:len(g)//5+1]:
            for h in self.index.get(word,()):
                if h not in seen and 5*min(len(h),len(g))>=4*max(len(h),len(g)):
                    seen.add(h)
                    if 9*len(g&h)>=4*(len(g)+len(h)):
                        return True
        return False


def rule(b,a,posts):
    return 'hit' if (set(a)-set(b)) & set().union(*posts) else 'miss' if a else 'uncoded'


def locate(a,b,s,t):
    if not a:
        return 'after_span'
    if not a-b:
        return 'subtracted'
    if not (a-b)&s:
        return 'source_code'
    return 'linked' if (a-b)&t else 'source_span'


def validate(data,ids,stage):
    if len(data)!=len(ids) or {r['id'] for r in data}!=ids:
        raise ValueError('Incomplete or duplicated packet')
    for r in data:
        for k in STAGE[stage]:
            if not (r.get(k) or '').strip() or (k in {'new','keep','replace','weigh','uptake'}
                                                   and r[k] not in ('yes','no','?')):
                raise ValueError('Missing decisions or evidence')


def check_old(w):
    d=w/'controlled-review'
    lut=json.loads((d/'custodian.json').read_bytes())
    book={r['index']:r for r in lines(d/'casebook.jsonl')}
    assert len(book)==170
    for tag in 'AB':
        q=d/tag
        cards=lines(q/'blind.jsonl')
        blank=read_csv(q/'empty.csv')
        assert len(cards)==len(blank)==len(lut[tag])==170
        assert set(lut[tag].values())==set(book)
        assert [r['id'] for r in cards]==[r['id'] for r in blank]==list(lut[tag])
        assert all(not v for r in blank for k,v in r.items() if k!='id')
        for r in cards:
            x=book[lut[tag][r['id']]]
            assert all(x[k]==r[k] for k in ['topic','before','after'])
            assert x['feed']==[[s['slot'],s['stance'],s['body']] for s in r['posts']]
    assert list(lut['A'].values())!=list(lut['B'].values())
    if list(d.rglob('returned.csv')) or list(d.rglob('*adjudicate*')):
        raise ValueError('Human returns found: review using original protocol first')
    print('Original packets: 2 x 170 verified, no returns.',flush=True)


def exclusions(w):
    base=w.parents[1]
    dev=defaultdict(set)
    for e in lines(w/'coded.jsonl'):
        dev[e['run']].add(e['o'])
    rd=json.loads((w/'redisplay_private.json').read_bytes())
    for r in rd['chain']+rd['delay']:
        d=dev[r['r']]
        d.add(r['root'])
        if 'i' in r:
            d.add(r['i'])
        d.update(j for j,label in r.get('history',r).get('activations',[]))
    ica=base/'2026-11-01/ica-rq2-rq3-v1/evidence-packages/A/private/A3_text_evidence_casebook.md'
    case=ica.read_text(encoding='utf-8-sig')
    numeric=[json.loads(s.split(': ',1)[1]) for s in case.splitlines() if s.startswith('Numeric provenance')]
    assert len(numeric)==150
    for r in numeric:
        dev['Qwen',r['topic_key'],int(r['matched_seed']),r['cell_id']].add(int(r['ordinal']))
    pilot=base/'2026-12-10/phase1-results-analysis/round2/pilot-v3/restricted-coding/restricted_trace_index.jsonl'
    for r in lines(pilot):
        dev[r['model'],r['topic_key'],int(r['matched_seed']),r['cell_id']].add(int(r['ordinal']))
    gp=base/'2026-10-31/p1-gemma-replication-v1/reason-expansion-20261122-v1'
    gm=read_csv(gp/'CODED_RECORDS.csv')
    assert len(gm)==288
    for r in gm:
        if r['initial_only']=='False':
            dev[r['model'],'gm-market-support',int(r['seed']),f"SIS-A{r['A']}-B{r['B']}"].add(int(r['last_actual_ordinal']))
    raw=gp/'private_cards_v1/ALL_288_BLIND_CARDS.json'
    docs=[r['text'] for r in json.loads(raw.read_text(encoding='utf-8-sig'))]
    assert len(docs)==288
    docs.extend(re.findall(r'[\x60]{3}text\n(.*?)\n[\x60]{3}',case,re.S))
    for x in lines(w/'controlled-review/casebook.jsonl'):
        docs.extend([x['before'],x['after'],*[s[-1] for s in x['feed']]])
    return dev,docs,[ica,pilot,gp/'CODED_RECORDS.csv',raw]


def texts(e):
    return [e['b'],e['a'],*[s['t'] for s in e['f']]]


def path5(x,y):
    path=move(x,y)
    return 'cross' if path.startswith('cross_') else path


def prepare(w,d):
    check_old(w)
    dev,docs,files=exclusions(w)
    incoming=[w/k for k in FILES]+files
    cases=defaultdict(list)
    stats=Counter()
    runs={}
    for p in sorted((w/'runs').glob('*B[12].json.gz')):
        assert sig(p)==(w/(p.name[:-8]+'.sha256')).read_text().strip()
        z=json.load(gzip.open(p))
        run=z['run']
        topic=z['topic']
        model=z['model']
        assert len(z['events'])==30000 and run not in runs
        deny=dev[run]|dev[model,topic,z['seed'],z['cell']]
        runs[run]=p.name
        for j in deny:
            docs.extend(texts(z['events'][j]))
        sets=w/('placebo_sets_'+p.name[:-8]+'.json')
        packet=json.loads(sets.read_bytes())
        assert packet['run']==run
        incoming.append(sets)
        for key,r in packet['rows'].items():
            for pool in ('global','neighbor'):
                for g in r[pool]['bundles']:
                    for s in g:
                        docs.append(get_post(z,tuple(s),z['events'][int(key)]['u'])[1])
        @lru_cache(maxsize=50000)
        def code(s):
            return set(extract(topic,s))
        for j,e in enumerate(z['events']):
            if not e['f']:
                continue
            path=path5(e['x'],e['y'])
            if path not in PATHS:
                continue
            stats['eligible']+=1
            if j in deny:
                stats['excluded']+=1
                continue
            stage=1+(j>=5000)+(j>=15000)
            contact=kind(e['x'],[s['x'] for s in e['f']])
            cases['core',model,topic,stage,path].append((run,j))
            if contact in ('O','T','M'):
                signal=rule(code(e['b']),code(e['a']),[code(s['t']) for s in e['f']])
                cases['extra',path,contact,signal].append((run,j))
        if len(runs)%8==0:
            print('Frame:',len(runs),'runs',flush=True)
    assert len(runs)==48
    for key in itertools.product(['extra'],PATHS,'OTM',RULES):
        cases.setdefault(key,[])
    for key in itertools.product(['core'],['Gemma','Qwen'],['genai-net-job-loss','gm-market-support','retirement'],[1,2,3],PATHS):
        cases.setdefault(key,[])
    assert len(cases)==135
    save(d/'frame.jsonl',({'cell':k,'n':len(v),'pool':rng(k).sample(v,min(128,len(v)))} for k,v in sorted(cases.items())))
    save(d/'block.jsonl',sorted(set(docs)))
    save(d/'counts.jsonl',[dict(stats=stats,runs=runs,hashes=[sig(p) for p in incoming])])
    print('Frame ready.',stats,flush=True)


def blind(e,token,order):
    return (dict(id=token,topic=e['topic'],before=e['b'],after=e['a']),
            dict(id=token,posts=[e['f'][i]['t'] for i in order]))


def spans(body,q):
    if not q or q not in body:
        raise ValueError('Unanchored quote')
    return [(m.start(),m.start()+len(q)) for m in re.finditer('(?='+re.escape(q)+')',body)]


def overlap(mapping,windows):
    return {k for k,v in mapping.items() if any(v['start']<j and v['end']>i for i,j in windows)}


def segment_flags(segments,windows,refs):
    keyed=defaultdict(set)
    for tag,records in segments.items():
        for item in records:
            if item['level']=='before':
                continue
            p=item['unit']['quote']
            targets=windows if item['level']=='after' else refs.get(item['slot'],[])
            if any(min(i+len(p),b)-max(i,a)>=max(3,.6*min(len(p),b-a))
                   for i in item['offsets'] for a,b in targets):
                keyed[tag].add(item['level'])
    return {k:sorted(v) for k,v in keyed.items()}


def claim_record(e,v,segments):
    q=v['detail']
    text=q['after_quote']
    windows=spans(e['a'],text)
    sources=defaultdict(list)
    for s in q['sources']:
        j=s['slot']-1
        assert 0<=j<len(e['feed'])
        sources[j].extend(spans(e['feed'][j]['t'],s['quote']))
    a=overlap(e['after'],windows)
    b=set(e['before'])
    s=set().union(*(e['posts'][j] for j in sources))
    t=set().union(*(overlap(e['posts'][j],u) for j,u in sources.items()))
    first=overlap(e['after'],windows[:1])
    assert sorted((first-b)&s)==sorted(v['codes'])
    step=locate(a,b,s,t)
    flags=segment_flags(segments,windows,sources)
    direction=v['direction']
    supported={e['after'][k]['direction'] for k in a}
    joined=(a-b)&t
    same_code=e['after'].keys()-b
    quote_extract=extract(e['topic'],text)
    cue=re.search
    facts=dict(
        old_slot=v['overlap'],linked=int(bool(joined)),
        two_segments=sum(len(x)==2 for x in flags.values()),
        missing_both=int(not any(len(x)==2 for x in flags.values())),
        paraphrase=int(v['trace']=='clear_paraphrase'),social=v['social'],
        non_social=int(not v['social']),reverse=int(v['prior']=='opposite'),
        no_direction=int(direction is None),dir_conflict=int(bool(direction and supported-{0} and direction not in supported)),
        condition=int(bool(cue('条件|前提|如果|只有|只要|可能|未必|需要|取决',text))),
        negate=int(bool(cue('不|否|无|未|难以',text))),
        quote=int(bool(cue('有人|认为|提到|多数|指出|看来|支持者|反对者',text))),
        concede=int(bool(cue('虽然|尽管|但是|然而|不过|即便|即使',text))),
        recut=int(not a and bool(quote_extract)),
        recut_join=int(not a and bool(extract(e['topic'],re.sub('[，,；;。！？!?、：:]','',text)))),
        other_hit=int(bool(same_code&set().union(*e['posts'])) and not joined),
        finer_than_before=int(bool(a&b)),entity_or_condition_unresolved=int(step in ('subtracted','source_code')),
        other_slot=int(bool((a-b)&set().union(*e['posts'])) and not ((a-b)&s)))
    return dict(step=step,metrics=facts,windows=windows,source_windows=sources,
                segment_coverage=flags,old=v,after_codes=sorted(a),pre_existing=sorted(a&b),
                source_codes=sorted(s),source_span_codes=sorted(t),linked=sorted(joined),
                quote_codes=quote_extract,manual_disposition=None)


def legacy(w,d):
    segments=defaultdict(dict)
    for item in lines(w/'segments.jsonl'):
        meta=item['meta']
        segments[meta['card']][meta['tag']]=item['segments']
    totals=defaultdict(Counter)
    summary=defaultdict(Counter)
    records=[]
    for e,r in zip(lines(w/'coded.jsonl'),lines(w/'audit.jsonl'),strict=True):
        if e['sample']!='legacy':
            continue
        assert (e['run'],e['o'])==(r['summary']['run'],r['summary']['o']) if 'o' in r['summary'] else e['run']==r['summary']['run']
        path=move(e['x'],e['y'])
        split=segments[e['card']]
        assert set(split)=={'A','B'}
        assert [i['detail'] for i in r['audited']]==[i['detail'] for i in e['claims']]
        for items in split.values():
            for item in items:
                body=(e['b'] if item['level']=='before' else e['a'] if item['level']=='after'
                      else e['feed'][item['slot']]['t'])
                assert [i for i,j in spans(body,item['unit']['quote'])]==item['offsets']
        assert e['after']==extract(e['topic'],e['a']) and e['before']==extract(e['topic'],e['b'])
        assert e['posts']==[extract(e['topic'],s['t']) for s in e['feed']]
        claims=[claim_record(e,v,split) for v in r['audited']]
        strict=bool(claims)
        hits=(e['after'].keys()-e['before'].keys())&set().union(*e['posts'])
        assert strict==(e['codes']['C1_confirmed_joint']=='True') and bool(hits)==bool(r['summary']['any_match'])
        values=dict(cards=1,strict=int(strict),claims=len(claims),hit=int(bool(hits)),
                    recovered=int(strict and bool(hits)),missed=int(strict and not hits),
                    rule_only=int(not strict and bool(hits)),negative_both=int(not strict and not hits),
                    source_slot=int(any(v['metrics']['old_slot'] for v in claims)),
                    linked=int(any(v['linked'] for v in claims)),
                    rule_only_nonassert=int(not strict and any(e['after'][k]['use']!='assert' for k in hits)),
                    rule_only_split=int(not strict and bool(hits) and e['codes']['C1_union']=='True'))
        for key in ('all',path):
            totals[key].update(values)
            for v in claims:
                for step in ('all',v['step']):
                    summary[key,step].update(v['metrics'])
                    summary[key,step]['claims']+=1
        records.append(dict(event=e,segments=split,claims=claims,summary=values,
                            hit_codes=sorted(hits),hit_slots={k:[j for j,s in enumerate(e['posts']) if k in s] for k in hits},
                            manual_disposition=None))
    assert [totals['all'][k] for k in ('cards','strict','claims','recovered','rule_only')]==[72,25,39,11,3]
    assert [totals['in'][k] for k in ('cards','strict','claims','recovered')]==[13,8,13,0]
    assert summary['all','all']['old_slot']==9
    save(d/'diagnosis.jsonl',records)
    emit('cards',[dict(path=k,**v) for k,v in sorted(totals.items())])
    emit('claims',[dict(path=k,step=s,**v) for (k,s),v in sorted(summary.items())])


def decoys(e,pool,block):
    rand=rng(('decoy',e.get('run'),e['o']))
    out=[]
    for s in e['f']:
        keys=[k for k in pool if k[0]!=e['u'] and k[1]<e['o'] and pool[k][0]==s['x']]
        rand.shuffle(keys)
        for k in keys:
            text=pool[k][1]
            if not block.contains(text):
                block.add(text)
                out.append(dict(u=k[0],o=k[1],x=s['x'],t=text))
                break
    return out


def sample(w,d):
    from placebo import pools
    meta=lines(d/'counts.jsonl')[0]
    excluded={(e['run'],e['o']) for e in lines(w/'coded.jsonl')}
    assert len(excluded)==552
    frame=lines(d/'frame.jsonl')
    wanted=defaultdict(set)
    for item in frame:
        for run,j in item['pool']:
            wanted[run].add(j)
    blocked=Block()
    for t in lines(d/'block.jsonl'):
        blocked.add(t)
    candidates={}
    originals=defaultdict(list)
    for e in lines(w/'coded.jsonl'):
        originals[e['run']].append(e)
    for run,name in meta['runs'].items():
        z=json.load(gzip.open(w/'runs'/name))
        for e in originals[run]:
            raw=z['events'][e['o']]
            assert all(raw[k]==e[k] for k in ('u','x','y','a','b'))
            assert raw['f']==[{k:v for k,v in s.items() if k not in ('ingroup','inside')} for s in e['feed']]
        for j in wanted[run]:
            assert (run,j) not in excluded
            e=z['events'][j]
            assert all(s['o']<j and s['u']!=e['u'] and
                       get_post(z,(s['u'],s['o']),e['u'])[:2]==(s['x'],s['t']) for s in e['f'])
            candidates[run,j]=dict(e,run=run,o=j,topic=z['topic'],model=z['model'],
                                   seed=z['seed'],cell=z['cell'])
    picked=[]
    counts=[]
    for item in frame:
        cell=item['cell']
        core=cell[0]=='core'
        frame_block=Block()
        clean=[]
        old=internal=0
        for run,j in item['pool']:
            e=candidates[run,j]
            docs=texts(e)
            if any(blocked.contains(s) for s in docs):
                old+=1
                continue
            if any(frame_block.contains(s) for s in docs):
                internal+=1
                continue
            for s in docs:
                frame_block.add(s)
            clean.append(e)
        n=item['n']
        target=1 if core else 3
        chosen=rng(('draw',cell)).sample(clean,min(target,len(clean)))
        count=dict(panel=cell[0],model=cell[1] if core else '',topic=cell[2] if core else '',
                   stage=cell[3] if core else '',path=cell[-1] if core else cell[1],
                   contact='' if core else cell[2],signal='' if core else cell[3],
                   eligible=n,screened=len(item['pool']),blocked=old,internal=internal,
                   available=len(clean),target=target,drawn=len(chosen),short=target-len(chosen),
                   p_screen=len(item['pool'])/n if n else '',p_draw=len(chosen)/len(clean) if clean else '')
        counts.append(count)
        for e in chosen:
            assert not any(blocked.contains(t) for t in texts(e))
            for t in texts(e):
                blocked.add(t)
            picked.append(dict(e,design=count))
    assert len(picked)==len({(e['run'],e['o']) for e in picked})
    for run in sorted({e['run'] for e in picked}):
        z=json.load(gzip.open(w/'runs'/meta['runs'][run]))
        for e in (x for x in picked if x['run']==run):
            pool,_,_=pools(z,e['o'])
            e['decoys']=decoys(e,pool,blocked)
            e['signal']=rule(extract(e['topic'],e['b']),extract(e['topic'],e['a']),
                             [extract(e['topic'],s['t']) for s in e['f']])
            e['contact']=kind(e['x'],[s['x'] for s in e['f']])
            e['path']=move(e['x'],e['y'])
            if e['design']['panel']=='extra':
                assert e['design']['signal']==e['signal'] and e['design']['contact']==e['contact']
    save(d/'selected.jsonl',picked)
    for panel in ('core','extra'):
        save(d/(panel+'.jsonl'),(e for e in picked if e['design']['panel']==panel))
    emit('frame',counts)
    emit('draw',[dict(panel=panel,**meta['stats'],drawn=len(g),old_overlap=sum((e['run'],e['o']) in excluded for e in g),
                      runs=len(set(e['run'] for e in g)),cells=len(set(e['cell'] for e in g)),
                      combinations=len(set((e['model'],e['topic']) for e in g)),
                      real=sum(len(e['f']) for e in g),background=sum(len(e['decoys']) for e in g),
                      **{k:sum(e['signal']==k for e in g) for k in RULES},
                      **{k:sum(e['contact']==k for e in g) for k in 'OTM'})
                 for panel in ['core','extra'] for g in [[e for e in picked if e['design']['panel']==panel]]])
    print('Selected:',len(picked),flush=True)


def agreement(a,b):
    mat=Counter(zip(a,b,strict=True))
    binary=('yes','no')
    n=sum(mat[x,y] for x in binary for y in binary)
    po=(mat['yes','yes']+mat['no','no'])/n if n else None
    p=(mat['yes','yes']+mat['yes','no'])/n if n else 0
    q=(mat['yes','yes']+mat['no','yes'])/n if n else 0
    pe=p*q+(1-p)*(1-q)
    return dict(n=len(a),both=n,agreement=po,
                kappa=(po-pe)/(1-pe) if pe<1 and 0<p<1 and 0<q<1 else None,
                **{x+'_'+y:mat[x,y] for x in (*binary,'?') for y in (*binary,'?')})


GUIDE="""# 受控独立判读｜仅在授权设备内使用

不要查询其他材料或与另一人交换判读。保留原表和顺序；每阶段另存为 returned.csv。
按议题判方向：+ 支持延退、标识后准入或预测净岗位损失；− 反向；0 限定或不明。
每个二元判断用 yes／no／?，不可判填 ? 并说明原因；没有项目填“无”，非空不可省略。

1. 只读前后理由。before 和 after 分别用 B1、B2… 和 A1、A2… 逐项列最小可判断关系：
编号、原文短引、对象、谓词、方向、成立条件、否定范围、自己认可／引述／反驳／不明。
changes 写全 A→B 对应与消失的 B，分保留、同义转述、条件化、权重调整、替代、全新、不明。
new=至少一个新增具体判断，keep=保留至少一个旧依据，replace=有旧有新且旧依据全换，
weigh=明示权衡或条件整合。仅共现、连接词或同主题不算。evidence 逐项给短引与疑点。
独立提交，协调人锁定后才能领取第二阶段。不得回改第一阶段。
2. 对每项新增 A 与每条候选帖（从 1 开始），sources 填 A号×帖号、yes/no/?、原文短引、
直接或明确转述、条件极性是否相同、认可／引述／反驳；候选可为零、一或多来源，均须判。
没有新增也保留该行，sources 注明无新增。uptake=任一新增具体关系对应至少一条候选且被认可，
纯引用或否定不计。evidence 写证据或不可判理由。只判候选；未知是否真实展示，不能推断说服。
"""


def issue(d):
    selected=lines(d/'selected.jsonl')
    lut={}
    for tag in 'AB':
        order=list(range(len(selected)))
        gen=rng(('coder',tag))
        gen.shuffle(order)
        lut[tag]={}
        cards={1:[],2:[]}
        for j in order:
            e=selected[j]
            token=f'{tag}{gen.getrandbits(48):012x}'
            posts=e['f']+e['decoys']
            slots=list(range(len(posts)))
            gen.shuffle(slots)
            lut[tag][token]=dict(index=j,slots=slots)
            one,two=blind(dict(e,f=posts),token,slots)
            cards[1].append(one)
            cards[2].append(two)
        assert len(lut[tag])==len(selected)
        for stage,rows in cards.items():
            p=d/tag/str(stage)
            p.mkdir(parents=True)
            save(p/'cards.jsonl',rows)
            write(p/'blank.csv',[dict(id=r['id'],**dict.fromkeys(STAGE[stage],'')) for r in rows],True)
            (p/'instructions.md').write_text(GUIDE,encoding='utf8')
    assert [v['index'] for v in lut['A'].values()]!=[v['index'] for v in lut['B'].values()]
    save(d/'custodian.jsonl',[lut])
    (d/'README.md').write_text(
        '只向两名独立人员分别提供 A/1、B/1。核实身份与独立性后放回各自 returned.csv，执行 lock；'
        '仅在成功后分别提供 A/2、B/2。收齐再执行 recover，不改原表。所有目录不得上传。'
        '两人交回不是裁决，需人工对齐各项命题、证据与槽位，以密钥表剔除背景后再评估真实展示。'
        'metrics 只统计双人一致性，绝非规则效度；disputes 为分歧清单，逐项内容仍须逐条比对。',
        encoding='utf8')


def recover(d,lock):
    lut=lines(d/'custodian.jsonl')[0]
    data={}
    for stage in ([1] if lock else [1,2]):
        hashes={}
        for tag in 'AB':
            p=d/tag/str(stage)/'returned.csv'
            rows=read_csv(p)
            validate(rows,set(lut[tag]),stage)
            data[tag,stage]={lut[tag][r['id']]['index']:r for r in rows}
            hashes[tag]=sig(p)
        if lock:
            save(d/'locked.jsonl',[hashes])
            return
        if stage==1 and hashes!=lines(d/'locked.jsonl')[0]:
            raise ValueError('First stage changed after lock')
    metrics=[]
    disagreements=[]
    for stage,fields in [(1,['new','keep','replace','weigh']),(2,['uptake'])]:
        a,b=[data[tag,stage] for tag in 'AB']
        assert a.keys()==b.keys()
        for k in fields:
            metrics.append(dict(stage=stage,field=k,**agreement([a[i][k] for i in a],[b[i][k] for i in a])))
            for i in a:
                if a[i][k]!=b[i][k] or a[i][k]=='?':
                    disagreements.append(dict(index=i,stage=stage,field=k,A=a[i],B=b[i],decision='',rationale=''))
    save(d/'metrics.jsonl',metrics)
    save(d/'disputes.jsonl',disagreements)


def reject_shared(dev,groups):
    """Independent all-gram counts; never use the sampler's prefix rejection."""
    index=defaultdict(list)
    sizes=[]
    def grams(s):
        t=re.sub(r'[\W_]+','',s.casefold())
        return set(zip(t,t[1:],t[2:])) or {t}
    def add(t):
        g=grams(t)
        for k in g:
            index[k].append(len(sizes))
        sizes.append(len(g))
    for t in dev:
        add(t)
    for group in groups:
        for t in group:
            g=grams(t)
            for i,n in Counter(i for k in g for i in index[k]).items():
                if n/(sizes[i]+len(g)-n)>=.8:
                    raise ValueError('Near duplicate between audit partitions')
        for t in group:
            add(t)


def verify(w,d):
    check_old(w)
    s=lines(d/'selected.jsonl')
    assert s==lines(d/'core.jsonl')+lines(d/'extra.jsonl')
    assert len(s)==len({(r['run'],r['o']) for r in s})
    seen={(r['run'],r['o']) for r in lines(w/'coded.jsonl')}
    assert not any((r['run'],r['o']) in seen for r in s)
    reject_shared(lines(d/'block.jsonl'),[texts(e)+[v['t'] for v in e['decoys']] for e in s])
    lut=lines(d/'custodian.jsonl')[0]
    for tag in 'AB':
        assert sorted(v['index'] for v in lut[tag].values())==list(range(len(s)))
        for stage in (1,2):
            folder=d/tag/str(stage)
            blank=read_csv(folder/'blank.csv')
            cards=lines(folder/'cards.jsonl')
            assert [q['id'] for q in cards]==[r['id'] for r in blank]
            assert len(cards)==len(lut[tag]) and {q['id'] for q in cards}==set(lut[tag])
            assert all(not v for r in blank for k,v in r.items() if k!='id')
            for card in cards:
                ref=lut[tag][card['id']]
                e=s[ref['index']]
                assert all(v['u']!=e['u'] and v['o']<e['o'] for v in e['decoys'])
                assert [v['x'] for v in e['decoys']]==[v['x'] for v in e['f']]
                assert card==blind(dict(e,f=e['f']+e['decoys']),card['id'],ref['slots'])[stage-1]
            try:
                validate(blank,set(lut[tag]),stage)
            except ValueError:
                pass
            else:
                raise AssertionError('Unfilled packet accepted')
    table=read_csv(ROOT/'tables/audit_frame.csv')
    assert len(table)==135
    assert all(int(r['drawn'])+int(r['short'])==int(r['target']) for r in table)
    assert sum(int(r['drawn']) for r in table)==len(s)
    for panel in ('core','extra'):
        observed=Counter(path5(e['x'],e['y']) for e in s if e['design']['panel']==panel)
        assert set(observed)==set(PATHS)
        for path,n in observed.items():
            assert n==sum(int(r['drawn']) for r in table if r['panel']==panel and r['path']==path)
    cases=lines(d/'diagnosis.jsonl')
    assert len(cases)==72 and sum(len(r['claims']) for r in cases)==39
    for r in read_csv(ROOT/'tables/audit_claims.csv'):
        cells=[c for e in cases if r['path'] in ('all',move(e['event']['x'],e['event']['y']))
               for c in e['claims'] if r['step'] in ('all',c['step'])]
        assert len(cells)==int(r['claims'])
        for k in cells[0]['metrics']:
            assert sum(c['metrics'][k] for c in cells)==int(r[k])
    print('Verified:',len(s),'cards per coder, both stages; no exposure to mapped development texts.')
    print('Source bundle:',hashlib.sha256(''.join(lines(d/'counts.jsonl')[0]['hashes']).encode()).hexdigest())


def private(w):
    d=(w/'r8-audit'/'validated').resolve()
    if d.is_relative_to(ROOT.parents[1]) or not d.is_relative_to(w.resolve()):
        raise ValueError('Refusing to write controlled data inside report repository or outside evidence root')
    return d


if __name__=='__main__':
    assert __debug__
    w=Path(sys.argv[1])
    d=private(w)
    d.mkdir(parents=True,exist_ok=True)
    action=sys.argv[2] if len(sys.argv)>2 else 'build'
    if action=='build':
        if any(d.iterdir()):
            raise FileExistsError('Use a fresh controlled copy; issue and returns are immutable')
        prepare(w,d)
        legacy(w,d)
        sample(w,d)
        issue(d)
    elif action=='issue':
        issue(d)
    elif action=='verify':
        verify(w,d)
    elif action in ('lock','recover'):
        recover(d,action=='lock')
    else:
        raise ValueError('Unknown action')
