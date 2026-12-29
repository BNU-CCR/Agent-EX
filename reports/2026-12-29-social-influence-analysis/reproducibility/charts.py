"""Public aggregate audit & figures 4–5; no access to sealed runs."""
from pathlib import Path
from xml.sax.saxutils import escape
import sys
import pandas as pd
import numpy as np
from core import K,J,T,NEAR,require

def read(name):
    return pd.read_csv(T/(name+'.csv'))

def verify():
    z=read('core_joint')
    mask=read('core_mask')
    require(len(mask)==9*8*9 and not mask.duplicated(J).any())
    require(z.merge(mask,on=J,how='left').possible.eq(1).all() and not z.duplicated(K+['stage']+J).any())
    require(len(z)==48*3*mask.possible.sum())
    a=z.stance.isin(['opposite','two_sides'])
    b=z.path=='in'
    c=z.target.isin(NEAR)
    require(z.n.sum()==1440000 and z.moves.sum()==29137)
    require(z[z.stance!='empty'].n.sum()==650484 and z[z.stance!='empty'].moves.sum()==28689)
    require((z[c].n.sum(),z[a].n.sum(),z[b].n.sum(),z[b&c].n.sum())==(27433,167340,12757,12447))
    require(z[z.path=='out'].n.sum()==3275 and z[(z.path=='out')&c].n.sum()==2600)
    np.testing.assert_allclose(z[['G','E','D']].sum(),[163.70224,24.001304,139.700936],atol=1e-9,rtol=0)
    w=read('compare_runs')
    w=w[(w['view']=='common60')&(w.network!='B0')].set_index(K).sort_index()
    r=read('core_run')
    for key,t in [('all',z),('A',z[a]),('B',z[b]),('AB',z[a&b]),('ABC',z[a&b&c])]:
        y=r[r.part==key].set_index(K).sort_index()
        fields=['n','moves','G','E','D']
        test=t.groupby(K)[fields].sum()
        require(y.index.equals(test.index) and y.index.equals(w.index))
        np.testing.assert_allclose(y[fields],test,atol=1e-9,rtol=0)
        np.testing.assert_allclose(w['g' if key=='all' else key.lower()+'_g'],y.G,atol=1e-8,rtol=0)
    st=read('core_stage')
    by=K+['stage','stance']
    require(np.allclose(st.set_index(by).sort_index().D,z.groupby(by).D.sum()))
    require(st.loc[st.moves==0,'c_move'].isna().all())
    np.testing.assert_allclose((st.n*st.p*st.c_move).fillna(0),st.D,atol=1e-9)
    require(read('core_audit').max_abs_error.max()<1e-8)
    for name in ('core_phase','core_transitions','core_path'):
        np.testing.assert_allclose(read(name).groupby(K).D.sum(),z.groupby(K).D.sum(),atol=1e-9)
    ss=read('core_sym')
    require(ss.groupby(['scope','spec','side']).w.sum().unstack().nunique(axis=1).eq(1).all())
    v=read('core_moments')
    np.testing.assert_allclose(v.variance,v.msd-v.offset_sq,atol=1e-10)
    s=read('sem_paths')
    s=s[s.subset=='base'].copy()
    s['network']=s.cell.str[-2:]
    s['identity']=s.cell.str[1].astype(int)
    s=s.rename(columns={'A':'situation','identity':'A','topic':'topic_key','seed':'matched_seed'})
    for sel,t in [(s,z),(s[(s.situation==1)&(s.C==1)&(s.path=='in')],z[a&b&c])]:
        for col in ['n','G','E']:
            np.testing.assert_allclose(sel.groupby(K)[col].sum(),t.groupby(K)[col].sum(),atol=1e-8)
    print('Aggregate checks passed')

INK='#143146'
OCEAN='#006F70'
RUST='#B34321'
GREY='#506679'

class Canvas:
    def __init__(self,title,subtitle,h):
        self.lines=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="{h}" viewBox="0 0 1120 {h}">',
                    f'<title>{title}</title><desc>{subtitle}</desc>',
                    '<rect width="100%" height="100%" fill="#FAFBFA"/>',
                    '<g font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif">']
        self.t(40,50,title,29,INK,'start',700)
        self.t(40,87,subtitle,18,GREY)
    def t(self,x,y,label,sz=18,color=INK,anchor='start',weight=400):
        self.lines.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(label))}</text>')
    def line(self,x,y,x2,y2,color='#D3DFE3',width=2):
        self.lines.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')
    def dot(self,x,y,col):
        self.lines.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
    def close(self):
        return '\n'.join(self.lines+['</g></svg>',''])

def fig4():
    p=read('perm_summary')
    p=p[(p.scope=='all')&(p.metric=='closer')&(p.weighting=='event')].set_index('variant')
    s=read('core_sym')
    s=s[(s.spec=='uniform')&s.scope.isin(['panel','model+topic_key'])].fillna('all').set_index(['model','topic_key','side'])
    f=Canvas('图 4    改档时更接近哪批帖子？有机会时又向哪边改？','A    有帖且改档为分母，比较最终距离缩短率。重配保持起点与实际改档不变。',820)
    for y,cols in [(130,['展示池或起点','改档数','精确重配','真实','相差 / 点']),(470,['起点 2 或 6','每向权重','外移目标','内移目标','相差 / 点'])]:
        for x,label in zip([38,295,795,913,1070],cols):
            f.t(x,y,label,17,GREY,'end' if x>40 else 'start')
    def pair(y,name,n,x1,x2,scale):
        f.t(38,y,name)
        f.t(295,y,f'{n:,.0f}',18,INK,'end')
        b=335
        f.line(b,y-6,b+345,y-6)
        for i,v in enumerate([x1,x2]):
            color=[RUST,OCEAN][i]
            f.dot(b+345*v/scale,y-10+i*8,color)
            f.t([795,913][i],y,f'{v:.2%}',18,color,'end')
        f.t(1070,y,f'{100*(x2-x1):+.2f}',19,INK,'end',700)
    for i,(k,name) in enumerate(zip(['main','changed','endpoint','nonendpoint','prior'],['全部有帖池','仅改档者池','端点出发','非端点出发','仅更早批次'])):
        row=p.loc[k]
        pair(170+39*i,name,row.n,row.expected,row.actual,1)
    f.t(335,365,'0%',16,GREY)
    f.t(680,365,'100%',16,GREY,'end')
    f.line(40,385,1070,385)
    f.t(40,425,'B    各运行内匹配后，以所有可比展示为分母，比较改档概率。各帖都在同一相邻档。',18,GREY)
    topics={'all':'全体','retirement':'退休','gm-market-support':'转基因','genai-net-job-loss':'AI 就业'}
    for i,(m,t) in enumerate([('all','all')]+[(m,t) for m in ('Qwen','Gemma') for t in list(topics)[1:]]):
        u,v=s.loc[m,t,'outer'],s.loc[m,t,'inner']
        pair(506+i*37,(m+' · ' if m!='all' else '')+topics[t],u.w,u.p_move,v.p_move,.35)
    f.t(335,764,'0%',16,GREY)
    f.t(680,764,'35%',16,GREY,'end')
    f.t(40,798,'来源：共同面板 48 次社会运行，perm_summary / core_sym。橙、青分别对应右侧第一、第二列百分数。',16,GREY)
    return f.close()

def fig5():
    p=read('core_groups')
    p=p[p.scope=='panel'].set_index('part')
    f=Canvas('图 5    哪些更新缩小了群体分歧？','A = 仅见异侧或两侧同现    B = 留在原侧且缓和    C = 最终距所见均值更近',605)
    for x,label in zip([40,315,745,887,1068],['互斥分类','激活次数','收缩 G','扩张 E','净下降 D']):
        f.t(x,141,label,17,GREY,'start' if x==40 else 'end')
    for i,(k,name) in enumerate(zip(['AB','only_A','only_B','neither','all'],['A 与 B 同时发生','仅 A','仅 B','两者皆非','全部社会更新'])):
        z=p.loc[k]
        y=190+i*51
        f.t(40,y,name,20)
        f.t(315,y,f'{z.n:,.0f}',19,INK,'end')
        f.line(380,y-22,380,y+8,INK,1)
        for val,sign,color in [(z.G,1,OCEAN),(z.E,-1,RUST)]:
            f.line(380,y-7,380+sign*val*1.55,y-7,color,18)
        for x,val,color in zip([745,887,1068],[z.G,z.E,z.D],[OCEAN,RUST,INK]):
            f.t(x,y,f'{val:.4f}',20,color,'end')
    f.line(40,419,1070,419)
    for i,(key,name) in enumerate([('AB','A ∩ B'),('ABC','A ∩ B ∩ C')]):
        q=p.loc[key]
        y=463+i*49
        f.t(40,y,name,22,INK,'start',700)
        f.t(218,y,f'{q.n:,.0f} 次',20)
        f.t(405,y,f'占全部 G 的 {q.G_of_all:.2%}',20,OCEAN)
        f.t(725,y,f'占全部 D 的 {q.D_of_all:.2%}',20)
    f.t(40,571,'来源：48 次运行逐事件记账（core_groups）。条长同尺度，零线左侧为扩张，右侧为收缩。下方两行嵌套，不相加。',16,GREY)
    return f.close()

def plots():
    return {'fig4':fig4(),'fig5':fig5()}

if __name__=='__main__':
    verify()
    out=T.parent/'figures'
    for name,svg in plots().items():
        p=out/(name+'.svg')
        if '--write' in sys.argv:
            out.mkdir(exist_ok=True)
            p.write_text(svg,encoding='utf8',newline='\n')
        require(p.read_text(encoding='utf8')==svg)
