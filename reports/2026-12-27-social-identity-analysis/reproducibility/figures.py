"""All charts are drawn directly from the released tables."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib import font_manager as fm
import numpy as np
import pandas as pd
from check import T,read

F=T.parent/'figures'
F.mkdir(exist_ok=True)
font=next((s for s in ['Microsoft YaHei','Noto Sans CJK SC','Source Han Sans SC','PingFang SC'] if s in fm.get_font_names()),None)
if not font: raise ValueError('Install a Chinese font for rendering')
plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'svg.hashsalt':'identity-v1',
    'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
    'axes.edgecolor':'#A8B8C2','axes.labelcolor':'#254358','text.color':'#132F42',
    'xtick.color':'#38546A','ytick.color':'#38546A','legend.frameon':False,'axes.titlepad':10})
C=['#116E80','#CF592F','#76669C','#859AAA']
models=['Qwen','Gemma']
def panel(title,note,n=2):
    fig,axs=plt.subplots(1,n,figsize=(10.6,5.4),squeeze=False)
    fig.subplots_adjust(left=.09,right=.97,bottom=.2,top=.74,wspace=.27)
    fig.text(.045,.905,title,size=17,weight='bold')
    fig.text(.045,.053,note,size=10,color='#425C70')
    for a in axs[0]:
        a.grid(axis='y',color='#E1E9EE')
        a.set_axisbelow(True)
        a.tick_params(length=0)
    return axs[0]
def save(name):
    plt.savefig(F/(name+'.svg'),metadata={'Date':None})
    svg=F/(name+'.svg')
    svg.write_bytes(('\n'.join(line.rstrip() for line in svg.read_text(encoding='utf-8').splitlines())+'\n').encode('utf-8'))
    plt.savefig(F/(name+'.png'),dpi=170)
    plt.close()

def common(f):return read(f).query('common==1')
def mean(f):return common(f).groupby(['model','network']).mean(numeric_only=True)
def legend(ax,n=2):
    ax.legend(ncol=n,loc='lower center',bbox_to_anchor=(.5,1.01),fontsize=10)
def paired(ax,b,cols,labs,colors=C,zero=True):
    xs=np.arange(len(b))
    for i,(k,l) in enumerate(zip(cols,labs)):
        off=(i-(len(cols)-1)/2)*.28
        y=b[k]*100
        ax.bar(xs+off,y,width=.255,label=l,color=colors[i])
        for x,v in zip(xs+off,y):
            ax.annotate(f'{v:.2f}',(x,v),xytext=(0,4 if v>=0 else -13),textcoords='offset points',ha='center',size=9)
    if zero: ax.axhline(0,color='#92A6B3',lw=1)
    ax.margins(y=.19)
    ax.set_xticks(xs,b.index)
    legend(ax)
def label(a,m):
    a.text(.5,1.25,m,ha='center',transform=a.transAxes,weight='bold')
def main():
    d=common('paired')
    a=panel('01   显示群体标签后，社会网络中的改站减少','共同 R60｜每柱 6 次运行等权；每次 30,000 次成功更新，包含空信息流。B0 无社会输入。')
    for ax,m in zip(a,models):
        paired(ax,d[d.model==m].groupby('network').mean(numeric_only=True),['rate_0','rate_1'],['A0 隐藏','A1 可见'])
        ax.set_ylim(0,3.1)
        ax.set_ylabel(m+'   改站率（%）')
    save('01-rate')
    a=panel('02   改站差异主要出现在前十轮','每点代表一个十轮段内的平均改站率差；虚线为零。每一模型、网络分别包含 3 议题 × 2 种子。')
    p=common('micro_phase')
    for ax,m in zip(a,models):
        for j,n in enumerate(['B1','B2']):
            b=p[(p.network==n)&(p.model==m)].groupby(['phase','A']).rate.mean().unstack()
            ax.plot(b.index,(b[1]-b[0])*100,'o-',color=C[j],label=n)
        ax.axhline(0,ls='--',color=C[3])
        ax.set_xticks(range(1,7),['1–10','11–20','21–30','31–40','41–50','51–60'],fontsize=9)
        ax.set_ylim(-1.45,.25)
        ax.set_ylabel(m+'   A1 − A0（百分点）')
        legend(ax)
    save('02-stage')
    a=panel('03   两类来源的靠近率都可能降低，异组降幅更大','仅同组或仅异组、目标单一且与起点不同。四臂按起点、目标、轮段、消息数和来源数共同加权。')
    s=common('micro_selectivity').query("spec=='profile' and metric=='toward'")
    for ax,m in zip(a,models):
        paired(ax,s[s.model==m].groupby('network').mean(numeric_only=True),['delta_in','delta_out'],['同组','异组'])
        ax.set_ylim(-5,.3)
        ax.set_ylabel(m+'   靠近率差（百分点）')
    save('03-source')

    a=panel('04   组内分散度明显下降，组间距离仍接近随机分组参照','共同面板社会条件等权。参照线为保持初始七档组别平衡的随机划分均值；左右单位不同。')
    g=read('group_round').query('paired_D==1').copy()
    g=g[g.cell_id.str[-1]!='0']
    for j,m in enumerate(models):
        b=g[g.model==m].groupby('sweep').mean(numeric_only=True)
        a[0].plot(b.index,b.within,color=C[j],label=m,lw=2)
        a[1].plot(b.index,b.gap,color=C[j],label=m,lw=1.8)
        a[1].plot(b.index,b.gap_null_mean,color=C[j],ls='--',label=m+' 参照')
    a[0].set_ylabel('组内方差（档²）')
    a[1].set_ylabel('两组均值绝对距离（档）')
    for ax in a:
        ax.set_xlabel('轮次')
        ax.set_ylim(bottom=0)
        legend(ax)
    save('04-group')
    a=panel('05   网络结构改变标签差的幅度，但方向并不固定','标签差 = 可见减隐藏。圆点为配对差，横线为均值。B1 或 B2 扣除 B0；最右列直接比较两种社会网络。')
    t=common('interactions')
    for ax,m in zip(a,models):
        for j,n in enumerate(['B1','B2','B2_minus_B1']):
            y=t[(t.model==m)&(t.network==n)].rate_did*100
            ax.scatter(j+np.linspace(-.13,.13,len(y)),y,c=C[j],s=36)
            ax.hlines(y.mean(),j-.25,j+.25,color='#102C3A',lw=2)
        ax.axhline(0,color=C[3],ls='--')
        ax.set_xticks(range(3),['B1 − B0','B2 − B0','B2 − B1'])
        ax.set_ylim(-.9,.5)
        ax.set_ylabel(m+'   改站率差之差（百分点）')
    save('05-interaction')
    a=panel('06   曝光构成变化抵消了部分条件响应降幅','实点为原始改站率差，等于三项贡献的和。按可观察情境对称分解，不是因果中介估计。')
    t=common('micro_decomposition').query("spec=='profile' and network!='B0'")
    for ax,m in zip(a,models):
        b=t[t.model==m].groupby('network').mean(numeric_only=True)
        for i,(k,l) in enumerate(zip(['composition','response','residual'],['构成','响应','非重叠'])):
            ax.bar(np.arange(2)+(i-1)*.21,b[k]*100,.20,color=C[i],label=l)
        ax.scatter(range(2),b.raw*100,c='#16273A',label='原始差',zorder=5,s=44)
        ax.set_xticks(range(2),b.index)
        ax.axhline(0,color=C[3])
        ax.set_ylim(-.82,.4)
        ax.set_ylabel(m+'   贡献（百分点）')
        legend(ax,4)
    save('06-components')
    a=panel('07   同组优势的均值为正，但至少一半案例没有差异','Qwen 退休单帖基准。每阶段 30 案，接收者从中点出发；同一批案例重复使用。正向门槛为 18 案。')
    t=read('bench_distribution')
    for j,(ax,m) in enumerate(zip(a,['A','B'])):
        b=t[t.stage==m]
        ax.bar(range(len(b)),b.cases,color=[C[3]]+[C[j]]*5)
        ax.set_xticks(range(len(b)),b.effect.map('{:g}'.format))
        ax.set_xlabel('阶段 '+m+'   同组减异组靠近幅度（档）')
        ax.set_ylabel('案例数')
        ax.set_ylim(0,21)
        for i,y in enumerate(b.cases): ax.text(i,y+.35,str(y),ha='center')
    save('07-benchmark')
    a=panel('08   已确认的新命题来自哪些来源？','定向样本｜每个命题只计一次。两图是同一批 39 个命题的不同切分；没有全部候选命题分母。')
    t=read('sem_composition')
    for ax,lev in zip(a,['identity','network']):
        b=t[t.level==lev]
        x=np.zeros(len(b))
        for j,(k,l) in enumerate(zip(['same','other','both'],['仅同组','仅异组','两类都有'])):
            ax.barh(b.key,b[k],left=x,color=C[j],label=l,height=.48)
            for i,y in enumerate(b[k]): ax.text(x[i]+y/2,i,str(y),ha='center',va='center',color='white')
            x+=b[k].values
        ax.set_xlim(0,26)
        ax.set_xlabel('命题数')
        ax.grid(False)
        legend(ax,3)
    save('08-claims')
    a=panel('09   改站减少时，每次改站平均带来的方差收缩反而更大','共同 R60｜两项之和等于身份可见减隐藏的终点方差差。按事件逐次核算，是算术分解而非因果估计。')
    t=common('micro_variance_bridge').query("network!='B0'")
    for ax,m in zip(a,models):
        b=t[t.model==m].groupby('network').mean(numeric_only=True)
        for i,(k,l) in enumerate(zip(['count_component','per_move_component','total'],['次数项','单次项','合计'])):
            vals=b[k].to_numpy()
            xs=np.arange(2)+(i-1)*.26
            ax.bar(xs,vals,width=.245,color=C[i],label=l)
            for x,y in zip(xs,vals):
                ax.annotate(f'{y:+.3f}',(x,y),xytext=(0,4 if y>=0 else -14),textcoords='offset points',ha='center',size=9)
        ax.set_xticks(range(2),b.index)
        ax.axhline(0,color=C[3])
        ax.set_ylim(-.42,.56)
        ax.set_ylabel(m+'   方差差（档²）')
        legend(ax,3)
    save('09-bridge')
if __name__=='__main__':
    main()
