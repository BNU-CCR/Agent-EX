from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]
def render():
    e=pd.read_csv(R/'tables/change.csv')
    d=pd.read_csv(R/'tables/direction.csv')
    e=e[(e['sample']=='fresh')&(e.axis=='motion')].set_index('value')
    d=d[d['sample']=='fresh'].groupby(['motion','prior']).n.sum()
    a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 594" width="1000" height="594"><rect width="100%" height="100%" fill="#f6f7f4"/><g font-family="Microsoft YaHei, sans-serif" fill="#18304a">']
    def label(x,y,s,n=16):a.append(f'<text x="{x}" y="{y}" font-size="{n}">{s}</text>')
    label(38,46,'识别出的新增命题：跨侧时多反向，原侧强化时多同向',26)
    label(38,80,'独立匹配样本  ·  只按可识别的新增命题计方向，不用帖子立场代替论据方向',17)
    for x,t in [(38,'更新方式'),(164,'事件'),(242,'新增命题：相对原立场的方向'),(652,'项数'),(731,'新旧并存'),(863,'有连接线索')]:label(x,129,t)
    colors=['#107268','#c75135','#8795aa']
    for j,(key,name) in enumerate(zip(['out','in','to_mid','cross_in','cross_equal','cross_out','from_mid','stay'],['原侧强化','原侧内移','落到中点','跨侧内移','跨侧等距','跨侧外移','中点出发','维持'])):
        y=169+j*43;r=e.loc[key];x=242
        label(38,y,name);label(164,y,r.events)
        for i,group in enumerate([['same'],['opposite'],['qualified','mid']]):
            v=sum(d.get((key,k),0) for k in group)
            if v:
                size=368*v/r.added
                a.append(f'<rect x="{x:.2f}" y="{y-19}" width="{size:.2f}" height="24" fill="{colors[i]}"/>')
                if size>=22:a.append(f'<text x="{x+size/2:.2f}" y="{y-1}" text-anchor="middle" fill="white">{v}</text>')
                x+=size
        label(652,y,r.added);label(750,y,r.coexist);label(895,y,r.bridge)
    for j,t in enumerate(['同向','反向','限定、双向或原立场为中点']):
        x=242+j*110
        a.append(f'<rect x="{x}" y="513" width="16" height="16" fill="{colors[j]}"/>')
        label(x+24,527,t)
    label(38,565,'条长按行归一，极小分段不标数。右两列按事件计；连接词不等于完成整合。跨侧外移仅一例。')
    return ''.join(a)+'</g></svg>'
if __name__=='__main__':(R/'figures/direction.svg').write_text(render(),encoding='utf8')
