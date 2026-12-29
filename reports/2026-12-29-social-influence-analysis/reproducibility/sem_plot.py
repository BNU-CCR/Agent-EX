"""Public-only checks and figure 6. No external fonts or private inputs required."""
from pathlib import Path
import sys
from xml.etree.ElementTree import fromstring

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT/'tables'


def check():
    d = pd.read_csv(TABLE/'sem_paths.csv')
    d = d[d.subset=='base']
    assert (d.n.sum(), d.shown.sum()) == (1440000, 650484)
    for p in ['support','reverse','limit']:
        counts=d[[p+'_'+k for k in ['up','flat','down']]].sum(axis=1)
        assert counts.equals(d.n if p=='limit' else d.ref)
    assert (d.clean<=d.hit).all() and (d.hit<=d.new).all()
    assert abs(d.G.sum()-163.70224)<1e-8 and abs(d.D.sum()-139.700936)<1e-8
    b=d[d.path=='in']
    assert (b.n.sum(),b.reverse_up.sum(),b.new.sum(),b.hit.sum(),b.clean.sum())==(12757,1518,1640,1210,617)
    assert (b[b.A==1].n.sum(),b[(b.A==1)&(b.C==1)].n.sum())==(8449,8428)
    d=pd.read_csv(TABLE/'sem_sample.csv')
    assert ((d.actual-d.fake-d.delta).abs()<1e-10).all()
    assert ((d.pooled_actual*d.n-d.hits).abs()<1e-8).all()
    assert (d.positive+d.negative+d.tie==d.runs).all()
    z=d.set_index(['target','scope','key','history'],verify_integrity=True)
    for h,hit,gap in [(0,69,.07453869),(1,19,.022395833)]:
        total=z.loc['any','total','all',h]
        assert (total.n,total.groups,total.hits,total.runs,total.relaxed)==(480,9576,hit,48,1)
        assert abs(total.delta-gap)<1e-8
        for t in ['any','reverse','post_side']:
            rows=d[(d.target==t)&(d.history==h)&(d.scope=='path')]
            for k in ['n','hits','new','groups','coexist']:
                assert rows[k].sum()==z.loc[(t,'total','all',h),k]
    for r in pd.read_csv(TABLE/'sem_pairs.csv').itertuples():
        a=z.loc[r.target,'paired',r.scope,r.history]
        s=z.loc[r.target,'paired',r.scope+'_stay',r.history]
        assert a.n==s.n==r.n and abs(a.delta-s.delta-r.delta)<1e-10
    old=pd.read_csv(TABLE/'sem_legacy.csv')
    o=old[(old.axis=='role')&(old.scope=='all')]
    assert (o.n.sum(),o.strict.sum(),o.claims.sum(),o.recovered.sum())==(72,25,39,11)
    return z


def render():
    z=check()
    ink,sub,blue,rust='#122c42','#475d70','#006b75','#b74a1b'
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="758" viewBox="0 0 1260 758">',
         '<title>图6　新增反向命题的真实与未见帖对应率</title>',
         '<rect width="1260" height="758" fill="white"/>',
         '<g font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif">']
    def txt(x,y,t,size=18,color=ink,weight=400,anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{t}</text>')
    def dot(x,y,c,hollow=False):
        fill='white' if hollow else c
        svg.append(f'<circle cx="{x:.3f}" cy="{y}" r="5.7" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
    txt(32,47,'图 6　原侧缓和时，扣除历史后未见新增反向命题的对应优势',30,ink,700)
    txt(32,87,'按有效运行等权，点位与数字为对应率（%）；括号为真实命中事件数。',19,sub)
    dot(903,80,blue)
    txt(919,87,'真实展示',19,blue,600)
    dot(1060,80,rust,True)
    txt(1076,87,'历史未见帖',19,rust,600)
    txt(32,142,'更新路径',19,ink,600)
    txt(166,142,'事件 / 运行',18,sub)
    svg.append('<rect x="20" y="168" width="1215" height="116" fill="#ecf6f6"/>')
    for h,title in enumerate(['前理由未出现','再扣此前写过或见过的内容']):
        x=303+467*h
        txt(x,131,title,21,ink,600)
        for tick in [0,20,40,60]:
            p=x+4*tick
            svg.append(f'<path d="M {p} 168 V 582" stroke="#cbd6de" stroke-dasharray="4 4"/>')
            txt(p,158,str(tick),15,sub,400,'middle')
        for i,(label,scope,key) in enumerate([
                ('原侧缓和','path','in'),('同对维持','paired','B_stay'),('全部维持¹','path','stay'),
                ('原侧强化','path','out'),('到中点','path','to_mid'),
                ('跨侧等距','path','cross_equal'),('跨侧内移','path','cross_in')]):
            r=z.loc['reverse',scope,key,h]
            y=198+59*i
            if not h:
                txt(32,y+6,label,19,ink,600 if i<2 else 400)
                txt(167,y+6,f'{int(r.n)} / {int(r.runs)}',18,sub)
            dot(x+400*r.actual,y-11,blue)
            dot(x+400*r.fake,y+11,rust,True)
            txt(x+267,y-5,f'{r.actual*100:.2f}  ({int(r.hits)})',17,blue,600)
            txt(x+267,y+17,f'{r.fake*100:.2f}',17,rust)
    txt(32,620,'原侧缓和的 3 次真实命中均在 AI 就业题。扣历史后剩 1 次，真实与未见帖均为 2.50%。',20,ink,600)
    txt(32,658,'¹ 全部维持限前档非中点，含同对维持。跨侧外移仅 1 次，未绘；中点出发无方向参照。',17,sub)
    txt(32,690,'未识别新增时两边均记零。规则会漏检，不能据此判定是否首次学习、说服或有意识权衡。',17,sub)
    txt(32,724,'来源：Agent-EX 共同面板独立扩样 240 对、9,576 组历史未见帖；sem_sample.csv。',17,sub)
    svg.append('</g></svg>')
    result='\n'.join(svg)+'\n'
    fromstring(result)
    return result


if __name__=='__main__':
    assert __debug__
    fig=ROOT/'figures'/'fig6.svg'
    text=render()
    if '--write' in sys.argv:
        fig.parent.mkdir(exist_ok=True)
        fig.write_text(text,encoding='utf8',newline='\n')
    assert fig.read_text(encoding='utf8')==text
    print('P1-1 aggregate checks and figure 6 passed.')
