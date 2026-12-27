"""Render with a Chinese font (Microsoft YaHei, Noto Sans CJK SC or Source Han Sans SC)."""
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt,font_manager
import numpy as np
from review import read,T,assemble
F=T.parent/'figures'
F.mkdir(exist_ok=True)
names=font_manager.get_font_names()
font=next(x for x in ['Microsoft YaHei','Noto Sans CJK SC','Source Han Sans SC'] if x in names)
plt.rcParams.update({'font.family':font,'svg.hashsalt':'RQ2','svg.fonttype':'path','font.size':11,
   'axes.unicode_minus':False,'axes.spines.top':False,'axes.spines.right':False,
   'axes.spines.left':False,'axes.edgecolor':'#A0B2C0','text.color':'#152F44',
   'axes.labelcolor':'#25435F','xtick.color':'#334E65','ytick.color':'#334E65',
   'legend.frameon':False})
C=['#838DA6','#007781','#C45522']
def frame(title,note,n=2):
    fig,axes=plt.subplots(1,n,figsize=(11,5.4),squeeze=False)
    fig.subplots_adjust(left=.08,right=.965,bottom=.20,top=.735,wspace=.28)
    fig.text(.04,.91,title,size=17,weight='bold')
    fig.text(.04,.05,note,size=10,color='#425D70')
    for a in axes[0]:
        a.grid(axis='y',color='#E1E9EE')
        a.set_axisbelow(True)
        a.tick_params(length=0)
    return axes[0]
def save(n):
    p=F/(n+'.svg')
    plt.savefig(p,metadata={'Date':None})
    p.write_bytes(('\n'.join(s.rstrip() for s in p.read_text('utf8').splitlines())+'\n').encode('utf8'))
    plt.savefig(F/(n+'.png'),dpi=160)
    plt.close()
def lines(a,z,y,title,f=1):
    for b,t in z.groupby('network'):
        a.plot(t.sweep,f*t[y],lw=2.6,color=C[int(b[-1])],label=b)
    a.set(xlim=(0,60),xlabel='轮次',xticks=range(0,61,10))
    a.set_title(title,pad=10)
    a.legend(ncol=3,loc='best')
def bars(a,df,cols,ticks,title,lim=None):
    for i,(b,r) in enumerate(df.iterrows()):
        pos=np.arange(len(cols))+(i-.5)*.38
        rect=a.bar(pos,r[cols].values,width=.36,color=C[i+1],label=b)
        a.bar_label(rect,fmt='%.1f',size=9,padding=3)
    a.set_xticks(np.arange(len(cols)),ticks)
    a.set_title(title,pad=10)
    if lim:
        a.set_ylim(*lim)
    a.legend(ncol=2,loc='upper right')

def main():
    z=assemble().query('common==1')
    d=z.groupby(['network','sweep']).mean(numeric_only=True).reset_index()
    s=d[d.network!='B0']
    a=frame('01   互动后意见集中，但两套配置的集中位置不同','共同面板 · 每格 12 次运行等权。色深表示该档人数占比；横轴为轮次，纵轴为私人立场。',3)
    fig=plt.gcf()
    for ax,b in zip(a,['B0','B1','B2']):
        arr=[]
        for model in ['Qwen','Gemma']:
            g=z[(z.model==model)&(z.network==b)].groupby('sweep')[[f'n{i}' for i in range(7,0,-1)]].mean()
            arr.extend(g.T.values/5)
            arr.append(np.full(61,np.nan))
        ax.grid(False)
        im=ax.imshow(arr[:-1],aspect='auto',vmin=0,vmax=65,cmap='YlGnBu',interpolation='nearest')
        ax.set(yticks=[0,3,6,8,11,14],yticklabels=['7','Qwen  4','1','7','Gemma  4','1'],xticks=[0,20,40,60],title=b)
        ax.tick_params(labelsize=9)
    fig.subplots_adjust(left=.10,right=.90,wspace=.37)
    fig.colorbar(im,cax=fig.add_axes([.925,.2,.012,.53]),format='%d%%')
    save('01-distribution')

    for name,title,note,x,tx,y,ty,scale in [
        ('02-local','02   两种网络都在收缩，邻居间却越来越相似','共同面板 · B0 无社会输入，B1 固定保度随机图，B2 固定小世界。右图扣除同度数层置换期望。','variance','全局意见方差（档²）','degree_excess','邻居超额同档率（百分点）',100),
        ('03-communities','03   结构社群间的差异在互动前已经存在','共同面板 · 固定 Louvain 分组。比较右图时须看初值；条件校正与交叉投影另见社群附表。','within','加权社群内方差（档²）','between','社群间方差（档²）',1),
        ('04-sides','04   两侧都有人留下，优势一侧扩张速度不同','共同面板 · 每轮按两侧人数排序，中点不入两侧但计入分母。平局取等值，仅描述规模。','larger','较大侧占全体比例（%）','smaller','较小侧占全体比例（%）',100)]:
        a,b=frame(title,note)
        lines(a,d if x=='variance' else s,x,tx,100 if x=='larger' else 1)
        lines(b,s,y,ty,scale)
        save(name)
    a,b=frame('05   全局非占优者在小世界中更常遇到局部多数支持','共同面板 · 左：少数事件为分母，严格过半。右：按当次实际帖子分类，仅计有下次激活者，含当次更新。')
    m=read('minor_run').merge(z[z.sweep==60][['model','topic_key','matched_seed','cell_id','horizon','network']])
    t=m.groupby('network').mean(numeric_only=True)*100
    bars(a,t,['private_support','public_support','slots_support'],['邻居私人','邻居公开','实际帖子'],'支持机会（%）',(0,36))
    bars(b,t,['slots_support_next','slots_oppose_next'],['本侧过半','对侧过半'],'下次激活后仍在原侧（%）',(0,125))
    save('05-support')
    a,b=frame('06   少跨社群，不等于少见对立意见','共同面板 · 左：相邻接收者在同一十轮窗口内的集合交并比。右：历史帖子槽位，以当时接收者私态判定跨侧。')
    u=read('flow_contacts').query('common==1').groupby('network').mean(numeric_only=True)
    bars(a,100*u,['author_edge','post_edge','bin_edge'],['同来源','同一帖','同档位'],'实际接触重叠（%）',(0,80))
    v=read('flow_run').query('common==1')
    v['comm']=v.cross_comm/v.slots
    v['opp']=v.opp_slots/v.slots
    bars(b,100*v.groupby('network').mean(numeric_only=True),['comm','opp'],['跨社群','跨立场两侧'],'展示中所占比例（%）',(0,55))
    save('06-contact')
    a,b=frame('07   混合身份事件贡献较大，匹配后单位差距缩小','共同面板 A1 · 左：按净下降总量归账。右：混合减单类，按运行等权，逐步增加匹配条件；可比样本随之减少。')
    src=read('flow_path').query("common==1 and A==1 and axis=='source'").groupby('category')[['one','dv']].sum().loc[['empty','in','out','both']]
    for j,(c,l) in enumerate(zip(['one','dv'],['事件占比','净下降份额'])):
        a.bar(np.arange(4)+(j-.5)*.4,100*src[c]/src[c].sum(),width=.38,label=l,color=C[j+1])
    a.set_xticks(np.arange(4),['空','仅同组','仅异组','混合'])
    a.set_title('事件数量与方差净下降（%）')
    a.legend()

    v=read('flow_mix').query("common==1 and A==1 and metric=='dv_per_1k' and contrast=='identity_mix'")
    vals=v.groupby('spec').standardized_delta.mean().loc[['nonempty','size','authors','start','profile','phase']]
    b.bar_label(b.bar(np.arange(6),vals,color=C[2]),fmt='%.3f',padding=2,size=9)
    b.set_xticks(np.arange(6),['非空','槽数','作者数','起点','档频','时段'])
    b.set_ylim(0,.31)
    b.set_title('每千事件方差净下降差（档²）')
    save('07-mixed')
    a,b=frame('08   强化事件确实存在，趋向中点的总移动更大','共同面板 · 严格单向展示，不含起点中立。右图包含所有事件，按与中点距离的实际变化计量。')
    path=read('flow_path').query("common==1 and axis=='stance'")
    part=path.groupby('category').sum(numeric_only=True).loc[['stronger','milder','opposite']]
    for j,(c,l) in enumerate(zip(['outer','inner'],['离中点更远','离中点更近'])):
        a.bar(np.arange(3)+(j-.5)*.38,100*part[c]/part.one,width=.36,label=l,color=C[2-j])
    a.set_xticks(np.arange(3),['同侧更极端','同侧更温和','仅异侧'])
    a.set_title('事件比例（%，合并计数）')
    a.set_ylim(0,16)
    a.legend(ncol=2)
    h=path.groupby('network')[['addr','relieve']].sum()/24
    h['net']=h.relieve-h.addr
    bars(b,h*100,['addr','relieve','net'],['外移','内移','净内移'],'每百人累计距离（档）',(0,135))
    save('08-directions')
    a,b=frame('09   更少改站与单次收缩更强，方向相反','共同面板 · B2 减 B1。左右两种恒等分解各自加总，不能把它们再相加。')
    p=read('paired').query('common==1').copy()
    p['offset']=-p.offset_sq
    for ax,cols,ticks,title in [(a,['count_term','unit_term','variance'],['次数项','单次项','总差'],'逐次更新核算（档²）'),
                                (b,['msd','offset','variance'],['距中点平方','减偏移平方','总差'],'终点位置核算（档²）')]:
        vals=p[cols].mean()
        ax.axhline(0,color=C[0])
        ax.bar_label(ax.bar(range(3),vals,color=[C[1],C[2],C[0]],width=.65),fmt='%+.3f',padding=3)
        ax.set_xticks(range(3),ticks)
        ax.set_title(title)
        ax.set_ylim(-.25,.39)
    save('09-bridge')

    a,b=frame('10   分布都变集中，远离还是靠近中点却不同','五档与七档分别归一。Piao Fig.1 三题等权、S14 为图形反读；本研究共同面板。起点、时长和题意不等价。')
    pub=read('piao')
    tracks=[pub[pub.source=='Fig1'].groupby('time').mean(numeric_only=True)]+[pub[pub.series==q] for q in ['static','random']]+[d[d.network==q] for q in ['B0','B1','B2']]
    for ax,c,title in [(a,'entropy','归一化熵'),(b,'ext','平均绝对极端度')]:
        for j,u in enumerate(tracks):
            y=u[c].iloc[[0,-1]]
            ax.plot([j,j],y,color=C[0])
            ax.scatter([j,j],y,color=[C[0],C[2]],s=[38,70],zorder=3)
        ax.set_title(title+'   灰：初态   橙：末帧',size=12)
        ax.set_xticks(range(6),['Fig.1','静态','随机','B0','B1','B2'])
        ax.axvline(2.5,color='#A6B3BC',ls=':')
        ax.set_xlim(-.5,5.5)
        ax.set_ylim(0,1.04)
    save('10-piao')
if __name__=='__main__':
    main()
