# 第七轮复算说明

[回到讨论稿](README.md) · [第六轮图表方案](FIGURES.md)

仅用汇总表。已用下列 Python 3 标准库脚本核对 [Agent-EX 78cf93c](https://github.com/BNU-CCR/Agent-EX/tree/78cf93c841923da439f376a8d4870c3067864ff3/reports/2026-12-27-network-structure-analysis/tables) 与 [Piao 等图 3 数据](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/figure3/data/figure3cd_interaction_effects.csv)。运行时将下方脚本保存到临时目录，传入本仓库表目录和外部 CSV 的本地路径。无需执行外部仓库代码。脚本不请求网络，不写入结果。

```bash
python3 -B /tmp/check_round7.py reports/2026-12-27-network-structure-analysis/tables /path/to/figure3cd_interaction_effects.csv
```

- [flow.py](../2026-12-27-network-structure-analysis/reproducibility/flow.py) 定义九类情境和方差分解。[micro.py](../2026-12-27-social-identity-analysis/reproducibility/micro.py) 的 account 计算更新后减更新前总体方差。代码输出 dv 正值为扩张，讨论稿净收缩用相反号。contract 与 expand 分别只累加收缩、扩张的绝对量。
- flow_transitions 仅含改档。flow_direction 含维持与空展示。[channels.py](../2026-12-27-network-structure-analysis/reproducibility/channels.py) 的 slot 使用展示槽均值。三种表不能逐行拼为事件记录。按模型、议题、匹配种子、身份条件和网络核对共 48 条社会轨迹，逐运行比对四份总变化与 R60 减 R0。
- Piao 对照用[绘图代码](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/figure3/figure3_codes.ipynb)对应的 CSV。原作者绘制 change_opinion 的均值。沿原侧强化的次数和与 avg_x_j 的距离变化为本轮附加复算。脚本中 forward 代表沿原侧强化，closer 为最终距参照均值更近。五步窗口不能直接当作一次接触。与 Agent-EX 比较时用同侧更强、同侧更温和、异侧三类，同侧等强另留在原表。
- 断言核对原侧缓和与强化的方差方向、每次运行两类交集的存在、去掉端点出发记账项后的符号，以及两类接触占比。交集界限按每次运行单独求，再合计除以全部总收缩量。没有恢复逐事件的接触与行为交叉表。

```python
import csv, sys
from collections import defaultdict
from math import isclose
from pathlib import Path

root, piao = map(Path, sys.argv[1:3])
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def panel(name):
    data = defaultdict(list)
    for r in read(root / (name + ".csv")):
        if int(r["common"]) and r["network"] != "B0":
            key = tuple(r[k] for k in ("model","topic_key","matched_seed","A","network"))
            data[key].append(r)
    assert len(data) == 48
    return data

def total(rows, key):
    return sum(float(r[key]) for r in rows)

d, t, w, m, p = map(panel, ("flow_direction","flow_transitions","flow_round","signal_m5","flow_phase"))
def flatten(data):
    return [r for rows in data.values() for r in rows]
def stronger(r):
    return int(r["intensify"]) > 0
def inward(r):
    x, y = int(r["x"])-4, int(r["y"])-4
    return x*y > 0 and abs(y) < abs(x)
def select(rows):
    return [r for r in rows if r["stance"] in ("opposite","two_sides")]

ratios = []
lower = upper = 0.0
for k, a in t.items():
    b = {int(z["sweep"]): float(z["variance"]) for z in w[k]}
    for g in [a,d[k],p[k], [z for z in m[k] if z["channel"]=="slot"]]:
        assert isclose(total(g,"dv"), b[60]-b[0], abs_tol=1e-8)
    assert all(int(z["move"]) == int(z["one"]) for z in a)
    i, f = ([z for z in a if rule(z)] for rule in (inward,stronger))
    assert min(total(i,"toward"),total(f,"toward")) > 0
    assert total(i,"expand") == total(f,"contract") == 0
    assert total([z for z in a if int(z["x"]) not in (1,7)],"dv") < 0
    assert total([z for z in a if int(z["x"]) in (2,6)],"dv") < 0
    ca, cb, g = total(i,"contract"),total(select(d[k]),"contract"),total(a,"contract")
    lower += max(0,ca+cb-g)
    upper += min(ca,cb)
    ratios.append(total(i,"contract")/total(a,"contract"))
    for kind in ("stronger","milder","two_sides","opposite"):
        dv = total([z for z in d[k] if z["stance"] == kind],"dv")
        assert dv > 0 if kind == "stronger" else dv < 0
    assert total(select(d[k]),"contract") / total(a,"contract") > .5
    assert total(select(d[k]),"dv") / total(a,"dv") > .5
print("min/max inward share of gross contraction", min(ratios),max(ratios))
T,D,W = map(flatten,(t,d,w))
print("intersection bounds",lower/total(T,"contract"),upper/total(T,"contract"))
for label, part in [("inward",list(filter(inward,T))), ("stronger",list(filter(stronger,T))),
                    ("to4",[r for r in T if int(r["y"])==4]),
                    ("cross_in",[r for r in T if int(r["cross"])*int(r["inner"])])]:
    print(label,[total(part,key) for key in ("move","toward","contract","expand","dv")])
for h in [(1,7),(2,6),(3,5),(4,)]:
    a = [r for r in T if int(r["x"]) in h]
    print(h,total(a,"one"),total(a,"dv"),total(a,"dv")/total(T,"dv"),
          [total(list(filter(fn,a)),"toward") for fn in (inward,stronger)])
shown = [r for r in D if r["stance"]!="empty"]
print("shown",*[total(shown,col) for col in ("one","move","toward")])
for col,den in (("one",shown),("contract",D),("dv",D)):
    print(col,total(select(D),col)/total(den,col))
for kind in ("stronger","milder","two_sides","opposite"):
    a=[r for r in D if r["stance"]==kind]
    print(kind, [total(a,f) for f in ("one","move","toward","dv")])
for kind in ("stronger","milder","other_side"):
    a=[r for r in flatten(m) if r["category"]==kind and r["channel"]=="slot"]
    print("slot",kind,[total(a,f) for f in ("n","moved","forward","back","signed","approach","dv")])
for start,end in [(0,10),(30,60)]:
    def delta(col):
        def avg(j):
            return total([r for r in W if int(r["sweep"])==j],col)/48
        return avg(end)-avg(start)
    print(start,end,delta("variance"),delta("msd"),delta("offset_sq"))
for label,test in [("same stronger", lambda r:r["interaction_type"]=="same" and r["degree_bin_label"]=="More Radical"),
                   ("same milder", lambda r:r["interaction_type"]=="same" and r["degree_bin_label"]=="More Moderate"),
                   ("different", lambda r:r["interaction_type"]=="diff")]:
    a=list(filter(test,read(piao)))
    moved=forward=closer=signed=0
    for r in a:
        x,y,z = (float(r[k]) for k in ("x_i_prior","x_i_post","avg_x_j"))
        u=(y-x)*(1 if x>0 else -1)
        assert x and u==float(r["change_opinion"])
        assert int(r["window_end"])-int(r["window_start"])==5
        moved+=int(x!=y)
        forward+=int(u>0)
        closer+=int(abs(y-z)+1e-10<abs(x-z))
        signed+=u
    print(label,len(a),moved,forward,closer,signed)
```
