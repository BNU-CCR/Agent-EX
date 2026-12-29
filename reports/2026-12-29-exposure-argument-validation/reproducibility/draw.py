"""Rebuild figures using only public aggregates."""
from exposure import HERE,T
from charts import Canvas,INK,OCEAN,RUST,GREY
import pandas as pd

def read(tag):return pd.read_csv(T/(tag+'.csv'))
def sel(tag):
    d=read('exp_'+tag)
    return d[(d.panel=='common')&(d.starts==26)]
def header(f,y,cols):
    for x,s in cols:f.t(x,y,s,17,GREY,'end' if x>50 else 'start',600)
    f.line(40,y+13,1070,y+13)
def signed(v):return f'{v:+.2f}'.replace('-','−')

def fig4():
    f=Canvas('04    改档机会与改档去向给出不同答案','起点 2 或 6，至少两帖。每个区块只比较同一组共同层，柱长表示每千次接触的次数。',695)
    t=sel('rates')
    t=t[(t.level=='all')&(t.spec=='base')&(t['mode']=='std')]
    for i,(arms,desc) in enumerate([('TO','两类主比较'),('TOM','三类共同支持')]):
        b=t[t.arms==arms].set_index('kind')
        y=142+232*i
        header(f,y,[(40,f'{desc}  ·  各 {b.n.iloc[0]:,.0f}'),(633,'改档 / 千次'),(832,'原侧缓和 / 千次'),(1070,'改档中原侧缓和 %')])
        for j,k in enumerate(arms):
            h=y+61+j*65
            row=b.loc[k]
            f.t(40,h,k+'   '+dict(T='两侧同现',O='仅见异侧',M='同侧较温和')[k],20)
            for v,dy,color in [(row.move_k,-14,RUST),(row.in_k,2,OCEAN)]:f.line(235,h+dy,235+v,h+dy,color,10)
            for x,v,color in [(633,row.move_k,RUST),(832,row.in_k,OCEAN),(1070,row.in_cond*100,INK)]:
                f.t(x,h,f'{v:.2f}',21,color,'end',600)
    f.line(40,603,1070,603)
    f.t(40,645,'M 中的 100% 只指发生改档者。三类共同支持仅 47 个运行，权重与上方不同。',18,GREY)
    return f.close()

def fig6():
    f=Canvas('06    旧支持是否还在？新增反向考虑与展示有多大对应？','左：有旧同向支持码的全部更新。右：有合法全网背景的有帖更新，扣历史后运行等权。',766)
    d=read('arg_paths')
    a=d[(d.version=='v1')&(d.reference=='pre')].set_index('path')
    d=read('bg_paths')
    b=d[(d.cohort=='design')&(d.pool=='global')&(d.target=='reverse')&(d.history==1)].set_index('path')
    header(f,146,[(40,'路径'),(241,'有旧支持'),(450,'保留 %'),(586,'有对照'),(685,'运行'),(800,'真实 %'),(932,'背景 %'),(1065,'差 / 点')])
    for i,(k,title) in enumerate(zip(['stay','in','to_mid','out','cross_in','cross_equal','cross_out','from_mid'],
                                       ['维持','原侧缓和','转中','原侧强化','跨侧内移','跨侧等距','跨侧外移 *','从中点离开'])):
        u=a.loc[k]
        v=b.loc[k]
        y=204+59*i
        f.t(40,y,title,19)
        if not u.support_pre:
            f.t(241,y,'无原侧参照，不作方向判读',18,GREY)
            continue
        p=100*u.keep/u.support_pre
        f.line(263,y-6,263+1.16*p,y-6,OCEAN,9)
        for x,s in [(241,f'{u.support_pre:,}'),(450,f'{p:.1f}'),(586,f'{v.n:,.0f}'),(685,int(v.runs)),(800,f'{100*v.actual:.2f}'),(932,f'{100*v.fake:.2f}'),(1065,signed(100*v.delta))]:
            f.t(x,y,s,19,INK if x<1060 else RUST,'end',600 if x>1060 else 400)
    f.line(40,647,1070,647)
    f.t(40,688,'* 跨侧外移仅 4 次。右栏维持为分层设计加权，改档全取。两栏的分母不同，不能相乘。',18,GREY)
    f.t(40,724,'v1 的码对应不等于采纳。先逐事件平均背景，再在运行内求均值，最后运行等权。差按未舍入值计算。',17,GREY)
    return f.close()

def fig5():
    f=Canvas('05    起点与距离限制能改变两侧同现的比较结果','T 减 O 的原侧缓和次数差，每千次机会。横线从零出发；右侧为两侧同现更多。',930)
    z=sel('difference')
    z=z[z.arms=='TO']
    header(f,139,[(40,'比较范围'),(375,'T / O 权重'),(765,'差值 / 千次'),(1060,'改档中比例差 / 点')])
    f.line(565,155,565,585)
    for i,(title,mode,spec,group) in enumerate([
            ('全部合格','raw','base','all'),('共同层原数','overlap','base','all'),
            ('主匹配','std','base','all'),('其中：起点 2','std','base','2'),('其中：起点 6','std','base','6'),
            ('精确对齐带符号位置','std','signed','all'),('半档位置窗','std','signed_bin','all'),
            ('仅两帖','std','two','all'),('同作者跨侧（稀少）','std','mixed','all')]):
        v=z[(z['mode']==mode)&(z.spec==spec)&(z.group==group)&(z.level==('all' if group=='all' else 'x'))].iloc[0]
        y=193+i*47
        f.t(40,y,title)
        f.t(375,y,f'{v.left_n:.0f} / {v.right_n:.0f}',18,GREY,'end')
        col=OCEAN if v.in_k>0 else RUST
        f.line(565,y-6,565+v.in_k*.81,y-6,col,6)
        f.dot(565+v.in_k*.81,y-6,col)
        f.t(765,y,signed(v.in_k),19,col,'end',600)
        f.t(1060,y,signed(100*v.in_cond),19,INK,'end')
    f.line(40,600,1070,600)
    f.t(40,642,'展示均值离起点多远？  2 / 6 档，2–4 帖，按绝对距离画点',21,INK,'start',600)
    d=read('exp_ranges')
    d=d[(d.slots>=2)&d.x.isin([2,6])]
    for i,k in enumerate('MTO'):
        t=d[d.kind==k].groupby(d.s12.abs()).n_obs.sum()
        y=693+i*51
        f.t(40,y,k,20)
        f.line(132,y-7,992,y-7)
        for u,n in t.items():f.dot(132+860*u/60,y-7,OCEAN if n else '#B6C7CF')
    for j in range(6):f.t(132+172*j,836,str(j),17,GREY,'middle')
    f.t(40,887,'绿点有记录，灰点仅理论可行。O 与 M 等距支持为零；有距离交集也未必在同一运行、同层出现。',17,GREY)
    return f.close()

if __name__=='__main__':
    out=HERE/'figures'
    out.mkdir(exist_ok=True)
    for j,fn in enumerate([fig4,fig5,fig6],4):
        (out/f'fig{j}.svg').write_text(fn(),encoding='utf8',newline='\n')
