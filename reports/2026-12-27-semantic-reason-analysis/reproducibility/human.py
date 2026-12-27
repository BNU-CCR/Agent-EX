"""Controlled blind packets. Never write human labels automatically."""
from analysis import *
import csv
FIELDS='new uptake competition retain integrate social reject'.split()
def check(rows,ids):
    if not rows or len(rows)!=len(ids) or {x['id'] for x in rows}!=ids:raise ValueError('incomplete blind packet')
    for r in rows:
        if not all(r[k] in ('yes','no','?') for k in FIELDS) or not r['evidence'].strip():raise ValueError('missing decisions/evidence')

def recover(folder):
    lut=json.loads((folder/'custodian.json').read_text(encoding='utf8'))
    coders=[]
    for tag in 'AB':
        p=folder/tag/'returned.csv'
        data=list(csv.DictReader(p.open(encoding='utf-8-sig')))
        check(data,set(lut[tag]))
        coders.append({lut[tag][r['id']]:r for r in data})
    a,b=coders
    assert a.keys()==b.keys()
    quality_rows=[];dis=[]
    for k in FIELDS:
        mat=Counter((a[i][k],b[i][k]) for i in a)
        both=[i for i in a if '?' not in (a[i][k],b[i][k])]
        quality_rows.append(dict(field=k,n_all=len(a),agreed_all=sum(x==y for i in a for x,y in [(a[i][k],b[i][k])]),
            matrix={x+'_'+y:mat[x,y] for x in ('yes','no','?') for y in ('yes','no','?')},
            **quality([int(a[i][k]=='yes') for i in both],[int(b[i][k]=='yes') for i in both])))
        for i in a:
            if a[i][k]!=b[i][k]:dis.append(dict(index=i,field=k,A=a[i],B=b[i],decision='',rationale=''))
    save(folder/'human_metrics.jsonl',quality_rows);save(folder/'adjudicate.jsonl',dis)

def generate(w):
    records=list(map(json.loads,(w/'coded.jsonl').read_bytes().splitlines()))
    notes=list(map(json.loads,(w/'audit.jsonl').read_bytes().splitlines()))
    rd=json.loads((w/'redisplay_private.json').read_text(encoding='utf8'))
    rng=random.Random(20261227);why=defaultdict(list)
    follow=defaultdict(list)
    idx={(e['run'],e['o']):i for i,e in enumerate(records)}
    for typ in ['chain','delay']:
        for r in rd[typ]:follow[idx[r['r'],r['root']]].append(r)
    for i,(r,n) in enumerate(zip(records,notes)):
        x=n['summary']
        for k in ['C2','boundary','old_hold','C4']:
            if x[k]:why[i].append(k)
        if r.get('codes') and not x['strict']:why[i].append('not_strict')
        if i in follow:why[i].append('onward')
        if x['bridge'] or x['mixed_direction']:why[i].append('connection_or_competition')
        if not r.get('codes') and x['any_match'] and x['role']=='stay':why[i].append('stable_match')
    for flag in [0,1]:
        for i in rng.sample([j for j,n in enumerate(notes) if not records[j].get('codes') and n['summary']['any_match']==flag],15):
            why[i].append('random'+str(flag))
    # Include the reading event itself as a separate blind card, not just the parent.
    need={(v['r'],v['i']) for v in rd['chain']}
    for p in sorted((w/'runs').glob('*.json.gz')):
        z=json.load(gzip.open(p))
        for run,o in sorted(need):
            if run!=z['run']:continue
            if (run,o) not in idx:
                idx[run,o]=len(records)
                records.append(dict(z['events'][o],run=run,topic=z['topic'],o=o,feed=z['events'][o]['f']))
            why[idx[run,o]].append('reader')
    folder=w/'controlled-review';folder.mkdir()
    lut={};ids=sorted(why)
    for tag in 'AB':
        d=folder/tag;d.mkdir()
        order=ids[:];rng.shuffle(order)
        lut[tag]={f'{tag}{j:03}':i for j,i in enumerate(order,1)}
        def blind(k,i):
            r=records[i];src={}
            return dict(id=k,topic=r['topic'],before=r['b'],
              posts=[dict(slot=j,author=src.setdefault(s['u'],len(src)+1),stance=s['x'],body=s['t']) for j,s in enumerate(r['feed'],1)],after=r['a'])
        save(d/'blind.jsonl',(blind(k,i) for k,i in lut[tag].items()))
        with (d/'empty.csv').open('x',encoding='utf-8-sig',newline='') as f:
            c=csv.writer(f);c.writerow(['id']+FIELDS+['evidence']);c.writerows([[k]+['']*(len(FIELDS)+1) for k in lut[tag]])
        (d/'instructions.md').write_text('按原顺序独读。七档从反对到支持延退、标识准入，或从不预测到预测净岗位减少。4 不确定。每项 yes/no/?，材料不足用 ?。依次标：后文新具体判断；与展示中具体关系对应且认可；对竞争论据有区别处理；保留主要旧依据；明示取舍或条件整合；援引社会支持；明确反驳。仅同主题或没提及不算。证据栏逐项注明前、槽号、后及短引和限制；不得推断私人档位或说服。另存 returned.csv，独立交回，不覆盖原表。',encoding='utf8')
    (folder/'custodian.json').write_text(json.dumps(lut),encoding='utf8')
    def book():
        for i in ids:
            r=records[i]
            yield dict(index=i,flags=why[i],topic=r['topic'],before=r['b'],feed=[(j,s['x'],s['t']) for j,s in enumerate(r['feed'],1)],
                       after=r['a'],levels=[r['x'],r['y']],notes=notes[i] if i<len(notes) else None,
                       propagation=[dict(v,reader_index=idx[v['r'],v['i']] if 'i' in v else None) for v in follow[i]])
    save(folder/'casebook.jsonl',book())
    print(len(ids),Counter(k for v in why.values() for k in v))
if __name__=='__main__':
    if sys.argv[1]=='return':recover(Path(sys.argv[2]))
    else:generate(Path(sys.argv[1]))
