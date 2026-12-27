"""Rebuild or verify aggregate plots, without text-bearing inputs or local fonts."""
from math import ceil, isfinite
from itertools import product
from pathlib import Path
import sys
import pandas as pd

TOPICS = {'retirement':'延迟退休','gm-market-support':'转基因销售','genai-net-job-loss':'AI 就业'}
MODELS = ['Qwen','Gemma']
NET = {'B0':('#465664','仅自身历史'), 'B1':('#007970','固定保度随机'), 'B2':('#bc4d18','固定小世界')}
INK = '#182f48'
GRID = '#dce1e5'
REPORT = Path(__file__).resolve().parents[1]


def label(x,y,value,size=15,anchor='start',color=INK,bold=400):
    return (f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}" font-weight="{bold}">{value}</text>')


def line(x,y,u,v,color=GRID,width=1):
    return f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}"/>'


def header(height,title,note):
    items = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1320" height="{height}" '
             f'viewBox="0 0 1320 {height}" font-family="Microsoft YaHei, PingFang SC, sans-serif">',
             f'<rect width="1320" height="{height}" fill="white"/>',
             label(32,47,title,27,bold=700),label(32,81,note,17)]
    for i,(net,(color,name)) in enumerate(NET.items()):
        items.extend([line(654+i*211,39,686+i*211,39,color,4),
                      label(694+i*211,45,net+' '+name,16,color=color,bold=600)])
    return items


def traces(snap):
    dat = snap[snap.version=='main'].groupby(['model','topic','net','round'])[['variance','j']].mean()
    times = (0,10,30,60)
    s = header(960,'立场与理由的四个时点',
               '每点平均 4 次运行（2 种身份 × 2 个种子）。立场方差降低表示收窄；命题重合度 J 升高表示更相似。')
    for m,model in enumerate(MODELS):
        for a,metric in enumerate(['variance','j']):
            top = 158+m*391+a*176
            scale = 1 if a==0 else 100
            high = max(1,ceil(dat[metric].max()*scale*1.04))
            s.append(label(32,top+45,model,20,bold=700))
            s.append(label(32,top+78,['方差（档²）','J（%）'][a],17))
            for t,(topic,name) in enumerate(TOPICS.items()):
                left = 204+373*t
                if a==0:
                    s.append(label(left+149,top-21,name,19,'middle',bold=700))
                for q in (0,.5,1):
                    y = top+118*(1-q)
                    s.extend([line(left,y,left+298,y),label(left-11,y+5,f'{q*high:g}',14,'end')])
                for r in times:
                    s.append(label(left+298*r/60,top+140,f'R{r}',13,'middle'))
                for net,(color,_) in NET.items():
                    z = [dat.at[(model,topic,net,r),metric] for r in times]
                    xy = [(left+298*r/60,top+118*(1-v*scale/high)) for r,v in zip(times,z)]
                    points = ' '.join(f'{x:.2f},{y:.2f}' for x,y in xy)
                    vals = ' '.join(f'{v:.12g}' for v in z)
                    s.append(f'<polyline stroke="{color}" stroke-width="3" fill="none" '
                             f'points="{points}" data-values="{vals}"/>')
                    for x,y in xy:
                        s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{color}"/>')
    s.append(label(32,936,'私人状态，主版编码。每运行 500 人；J 对不同人取无序对均值，排除双空。连线仅连接观测时点。',16))
    return '\n'.join(s+['</svg>'])


def pairs(changes):
    dat = changes.query("version=='main' and start==0 and end==60")
    dat = dat.set_index(['model','topic','identity','seed','net'],verify_integrity=True)
    cols = ['d_variance','d_j','d_stance_j']
    s = header(1240,'逐运行配对变化｜R60 − R0',
               '同一行共享模型、议题、身份和种子。每组按 B0、B1、B2 从上至下排列；虚线位置为没有变化。')
    for x,name in [(32,'模型'),(116,'议题'),(239,'身份'),(300,'种子')]:
        s.append(label(x,127,name,16,bold=600))
    for c,(metric,title) in enumerate(zip(cols,['方差变化（档²）','命题 J 变化（百分点）','固定档对 J 变化（百分点）'])):
        mid = 505+c*315
        scale = 1 if c==0 else 100
        bound = max(1,ceil(dat[metric].abs().max()*scale))
        s.append(label(mid,127,title,17,'middle',bold=700))
        for q in (-1,0,1):
            x = mid+q*134
            s.append(label(x,151,f'{bound*q:+g}' if q else '0',14,'middle'))
            if q==0:
                s.append(f'<line x1="{x}" y1="158" x2="{x}" y2="1166" stroke="#7890a0" stroke-dasharray="4,3"/>')
            else:
                s.append(line(x,158,x,1166))
        for i,key in enumerate(product(MODELS,TOPICS,['A0','A1'],sorted(set(dat.index.get_level_values('seed'))))):
            model,topic,a,seed = key
            row = 179+42*i
            if c==0:
                s.append(line(32,row-21,1280,row-21,GRID if i%4 else '#8397a8',1))
                if i%4==0:
                    s.extend([label(32,row+5,model,16,bold=600),label(116,row+5,TOPICS[topic],16,bold=600)])
                s.extend([label(244,row+5,a),label(312,row+5,str(seed)[-2:])])
            coords = []
            for n,(net,(color,_)) in enumerate(NET.items()):
                val = dat.at[key+(net,),metric]
                if isfinite(val):
                    coords.append((mid+134*val*scale/bound,row+(n-1)*10,color,val))
            for p,q in zip(coords,coords[1:]):
                s.append(line(*p[:2],*q[:2],'#a6b3ba',1.3))
            for x,y,color,val in coords:
                s.append(f'<circle cx="{x:.2f}" cy="{y}" r="4.4" fill="{color}" data-value="{val:.12g}"/>')
    s.append(label(32,1208,'种子标注末两位。主版编码；固定档对以匹配块 R0 权重比较两端及三网络共同支持，缺值不画。',16))
    return '\n'.join(s+['</svg>'])


def check_report():
    body = (REPORT/'convergence.md').read_text(encoding='utf-8')
    for table in ('contrasts','snapshots','changes'):
        data = pd.read_csv(REPORT/'tables'/f'converge_{table}.csv')
        main = data[data.version=='main']
        expected = []
        if table == 'contrasts':
            for (start,end,contrast),group in main.groupby(['start','end','contrast']):
                b = group.mean(numeric_only=True)
                expected.append(f'| {start}→{end} | {contrast} | {b.d_variance:+.3f} | '
                                f'{b.d_stance_h:+.3f} | {b.d_claim_h:+.3f} | {100*b.d_j:+.3f} | '
                                f'{100*b.d_support_j:+.3f} | {100*b.d_stance_j:+.3f} | '
                                f'{100*b.d_same_j:+.3f} | {100*b.stance_coverage:.1f}% |')
        elif table == 'snapshots':
            for (net,t),group in main.groupby(['net','round']):
                b = group.mean(numeric_only=True)
                label = net if t else '共同'
                expected.append(f'| {label} R{t} | {b.variance:.3f} | {b.stance_h:.3f} | '
                                f'{100*b.j:.2f} | {b.claim_h:.3f} | {100*b.same_diversity:.2f} | '
                                f'{100*b.cross_j:.2f} | {100*b.top3:.2f} |')
        else:
            for (start,end),group in main.groupby(['start','end']):
                counts = group.evidence.value_counts()
                categories = ('concentrate','diverse','disperse','uncertain','not_narrowed')
                values = ' | '.join(str(counts.get(c,0)) for c in categories)
                expected.append(f'| R{start}→{end} | {values} |')
        for row in expected:
            if row not in body:
                raise ValueError(f'Check {table} in convergence.md: {row}')


def main(write=False):
    for name,table,fn in [('pairs','changes',pairs),('trajectories','snapshots',traces)]:
        target = REPORT/'figures'/f'converge_{name}.svg'
        svg = fn(pd.read_csv(REPORT/'tables'/f'converge_{table}.csv'))
        if write:
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(svg,encoding='utf-8',newline='\n')
        elif target.read_text(encoding='utf-8') != svg:
            raise ValueError(f'Regenerate {name} figure')
    if (REPORT/'convergence.md').exists():
        check_report()
        print('Checked snapshot, comparison and evidence tables in convergence.md')
    print('Checked both convergence figures')


if __name__=='__main__':
    main('--write' in sys.argv)
