"""Replay S35 aggregates; never execute third-party notebook cells."""
from collections import defaultdict
from pathlib import Path
from statistics import mean
import csv
import hashlib
import json
import sys

TOPICS = ('Politics','Gun_Control','Abortion')
SHA = {'SI_codes.ipynb':'ef0eced5c7f793ea09a79b99d0cb71e1d60c8a54bc81a1e8d8e7f04f1e83e4ea',
       'si_argument_popularity_top10.csv':'34849c4b6c54bb0e4cad2d4dbe70b628109e96ef71d88a2db3e3d2f8a6d2e9fb',
       'si_argument_toward_pro_counts.csv':'2fa1710492579e4659e127f99edcbecd1ea3e9f6146493412f17a92242c691e4'}


def counts(diff):
    return tuple(sum((x>0)-(x<0)==s for x in diff) for s in (1,0,-1))


def stats_for(rows):
    from scipy import stats
    before,after = [[int(r['toward_pro_'+t]) for r in rows] for t in ('previous','current')]
    diff = [b-a for a,b in zip(before,after)]
    by_agent = defaultdict(list)
    for r,d in zip(rows,diff):
        by_agent[r['agent_id']].append(d)
    agents = [mean(values) for values in by_agent.values()]
    inc,tie,dec = counts(diff)
    n = len(rows)
    test = stats.ttest_rel(after,before)
    per_agent = stats.ttest_1samp(agents,0)
    return dict(n=n,agents=len(agents),repeats=sum(len(v)>1 for v in by_agent.values()),
                excess=n-len(agents),max_per_agent=max(map(len,by_agent.values())),
                duplicate_agent_epoch=n-len({(r['agent_id'],r['epoch']) for r in rows}),
                before=mean(before),after=mean(after),diff=mean(diff),
                sem_before=stats.sem(before),sem_after=stats.sem(after),
                inc=inc,tie=tie,dec=dec,p_inc=inc/n,p_tie=tie/n,p_dec=dec/n,
                paired_t=test.statistic,paired_p=test.pvalue,agent_diff=mean(agents),
                agent_t=per_agent.statistic,agent_p=per_agent.pvalue)


def main(folder):
    for name,expected in SHA.items():
        assert hashlib.sha256((folder/name).read_bytes()).hexdigest()==expected
    cells = json.loads((folder/'SI_codes.ipynb').read_text(encoding='utf8'))['cells']
    source = ''.join(''.join(c['source']) for c in cells)
    for token in ('stats.sem(','stats.ttest_rel(curr_arr, prev_arr)','toward_pro_previous',
                  'toward_pro_current','relative_frequency'):
        assert token in source
    def load(tag):
        with (folder/('si_argument_'+tag+'.csv')).open(encoding='utf-8-sig') as f:
            return list(csv.DictReader(f))
    inp = load('toward_pro_counts')
    pop = load('popularity_top10')
    assert len(inp)==1500 and len(pop)==30
    out = []
    for topic in TOPICS:
        subset = [r for r in inp if r['topic']==topic]
        rank = sorted([r for r in pop if r['topic']==topic],key=lambda r:int(r['rank']))
        assert len(subset)==500 and [int(r['rank']) for r in rank]==list(range(1,11))
        row = dict(topic=topic,**stats_for(subset),
                   top1=float(rank[0]['relative_frequency']),
                   top10=sum(float(r['relative_frequency']) for r in rank))
        print(row)
        out.append(row)
    assert [sum(r[k] for r in out) for k in ('inc','tie','dec')]==[381,931,188]
    path = Path(__file__).resolve().parents[1]/'tables/piao_source.csv'
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(out)


if __name__=='__main__':
    main(Path(sys.argv[1]))
