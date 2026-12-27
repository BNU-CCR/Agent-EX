# 证据、分母和复算说明

[正文](README.md) · [指标取舍](metrics_selection.md) · [汇总表目录](tables/) · [代码与测试](reproducibility/)

## 1. 范围与来源

本轮只读原有成功记录，使用[身份专题读取器](../2026-12-27-social-identity-analysis/reproducibility/)的材料登记、摘要和公开表，沿用[第二轮网络、理由、Piao 核验](../2026-12-10-phase1-round2/README.md)。初始档、图、激活次序、外生发布及每条历史展示必须可回放；帖子以发布时档位为准，不使用作者现在的私人意见。原始事件与理由不随仓库发布。

| 窗口 | 六格运行视图 | B2−B1 对 | 图对数 | 用途 |
|---|---:|---:|---:|---|
| 退休 Qwen R30 | 60 | 20 | 10 | 原主批，不因延长改换主终点 |
| 退休 Qwen R60 | 18 | 6 | 3 | 三个前缀的六格延长，含共同两种子 |
| 三题×两模型共同 R60 | 72 | 24 | 2 | 20261201、20261202，含上行 12 个视图 |
| 按视图去重 | 138 | 46 | 10 | 23 个六格块，共 20 张非空图 |

视图 Qwen 102、Gemma 36。每个轮次 500 次依次成功激活，允许同人多次或未被激活。含 R0 共 6,618 个轮界，社会条件 4,412 个。扣除重复前缀后 120 条谱系、297 万次成功更新，社会部分 80 条、198 万次。共同面板社会条件 48×30,000=144 万次。未将 138 个窗直接合并估计。A 是身份标签可见性（0 隐藏，1 显示）。B0 没有社会网络输入，不能把社群、接触特征记作 0。

配对键为模型、议题、种子、时长、A；先在运行内计算，再按键对比。除明示合计的事件负担外，运行等权。表中比例为 0–1，差乘 100 为百分点。方向统计容差 1e−9，平局不归正负。[summary](tables/summary.csv) 含均差、中位、极值和方向数。仅十种子按种子内两身份平均、成块有放回抽 10 个种子 10,000 次，随机种子 20261227，取 2.5%、97.5% 分位；[社群](communities.md)与[少数](minority.md)另列 t 区间。前者要求种子近似可交换，后者还假设种子均值近似正态。不是模型总体区间或多重检验。模型、议题和条件复用同图；事件、边、主体、帖子、社群和命题均不是独立重复。

## 2. 从分布到事件

- [flow_round](tables/flow_round.csv)：档频 n1–n7。原档 S=1…7，position、variance、extremity、entropy_nat 分别为均值、总体方差、E|S−4|、自然对数熵。msd=E[(S−4)²]，offset_sq=(E[S]−4)²。**mean、var、ext、entropy** 分别基于 (S−4)/3 和除 ln7 的熵，不要混列。低、高侧不含中点，gap 是人数差绝对值除 500，较大侧不一定过半。端点 end 为 1、7 档合计。[macro](tables/macro.csv) 给归一化前后和条件差；[piao](tables/piao.csv) 五档以 2 为尺度，[来源与限制](piao_dialogue.md)。
- 原始同档率为同档边数/1,000。excess 扣除 Σnⱼ(nⱼ−1)/(500×499)。degree_excess 对每条端点度为 a、b 的边扣除 Σnₐⱼ(nᵦⱼ−I)/(Nₐ(Nᵦ−I)) 再平均，I=1[a=b]，是固定度层边际后交换意见的精确期望。不是重连。社群、身份校正另用初始档×度层。
- 接收者从 x 到 y，事件前均值 μ，N=500。dv=(y²−x²)/N−2μ(y−x)/N−((y−x)/N)²。contract=max(−dv,0)，expand=max(dv,0)，净收缩=contract−expand。dmean、dext、dend 分别为档位、绝对距中点、是否端点的前后差除 N。事件表 gap 是**更新后绝对侧差减更新前绝对侧差**，不是终点水平。每条路径各自加总要恢复终点。真正进入或退出哪一侧另按事件前身份核算。
- [paired](tables/paired.csv)：B2−B1 终点 V 差同时等于 Δmsd−Δoffset_sq、Δ组内+Δ组间、Δ次数×两网平均单位变化+Δ单位变化×两网平均次数。次数为改档数，单位变化为 Σdv/改档数，初态相同，负号表示收缩。下面是前两个矩的差与后两项的对照（档²，先逐对再平均）：

| 分层 | Δmsd | Δoffset_sq | 次数项 | 单位项 |
|---|---:|---:|---:|---:|
| Gemma 就业 | −.1610 | −.1428 | .6665 | −.6847 |
| Gemma 转基因 | −.0045 | −.0433 | .0784 | −.0396 |
| Gemma 退休 | .0565 | −.0181 | .1667 | −.0920 |
| Qwen 就业 | .0185 | −.1362 | .3229 | −.1682 |
| Qwen 转基因 | .2760 | −.1867 | .3173 | .1454 |
| Qwen 退休 | −.0455 | −.1384 | .2631 | −.1702 |
| Gemma 01 / 02 | −.0907 / .0180 | −.0749 / −.0612 | .3697 / .2380 | −.3854 / −.1588 |
| Qwen 01 / 02 | .0303 / .1357 | −.1443 / −.1632 | .2914 / .3107 | −.1168 / −.0119 |

例如 Qwen 转基因的次数项与单位项同向，Gemma 就业的单位项反而抵消并逆转次数项。平均结果不能替代各题的路径。

## 3. 实际展示与更新分母

[flow_run](tables/flow_run.csv)、[flow_sweep](tables/flow_sweep.csv)、[flow_phase](tables/flow_phase.csv) 分别按运行、单轮、固定十轮段。one 为全部成功激活，active 为非空，dissent 为至少一条异档，opposite 为至少一条异侧。slots 为展示次数，sources 是每事件不同作者数的和。same_side、opp_slots 要求前档与帖子分别同处或分处中点两侧；有一方中立时均不算，分母仍为所有槽。mid_slots 仅帖子为 4。equal_slots 含中立同档。cross_comm 用固定结构划分。repeat 为一事件多帖同源，familiar 为该接收者以前见过至少一名作者，不把同批重复视为以前见过。

事件内按各作者槽份额 p 计算 HHI=Σp²、H=−Σp ln p；age=(当前提交序号−发帖序号)/500，初始帖序号 −1。mean_distance 是各槽距前档的绝对差取均值，再对非空事件平均。事件年龄 B1/B2 为 .722/.718 轮。[flow_contacts](tables/flow_contacts.csv) 在各十轮段分别取每个接收者见过的作者、帖子、档位集合；边两端交集大小除并集大小，双空不计，先平均边再平均轮段。每图按匹配种子不放回抽 1,000 条非边，帖子交并比 B1/B2 仅 .224%/.101%，不用非边替代同度置换。

[flow_path](tables/flow_path.csv) 的 axis 为平行划分，**不能跨轴相加**。来源相对接收者区分同组、异组、混合、空，隐藏组别时仍可按原分配计量。展示档位按以下优先次序互斥：空、均与本人同档、两侧并存、含中点、本人中点、全异侧、全同侧更强、全同侧更弱、其他同侧。另有独立含中点指示、单档/多档、来源新旧、单/多作者、作者最大历史接触次数、步长、社群内外。overlap_bin 的 high 表示至少一半槽来自与接收者有共同邻居的作者。

[flow_direction](tables/flow_direction.csv) 按上述档位类别×作者数分层；[flow_transitions](tables/flow_transitions.csv) 仅计改档。toward/away 以对槽均值的绝对距离严格变小/大为准；exact_any 为改至展示某档，compromise 是改到最小与最大之间，二者可重合。outer/inner 为离中点更远/近，intensify 为沿原侧强化。addr/relieve 是正负极端度变化的绝对贡献。另附 [signal_bins](tables/signal_bins.csv) 前档、[signal_jumps](tables/signal_jumps.csv) 首十轮与以后按步长≥2 分层、[signal_m5](tables/signal_m5.csv) 三种参照（每种独立覆盖全部事件）。邻居私态在每次激活前计算。

### 条件比较与非共同部分

[flow_split](tables/flow_split.csv) 比 B2−B1。core 同前档、轮段、槽数、作者数及七档完整频数（Σ8^(档−1)，至多四槽，不编码顺序）；broad 不限档频；history 加历史最大接触（切点 1、4）、平均帖龄（1、3）、激活次数（3、10、30、60）、此前改站次数（0、1、2+）、事件内重复作者与当下同档邻居至少一半。不是随机分组，部分为互动后的变量。

设共同层内两臂原分母占比 p、q，结果均值 r、s。构成项 Σ(q−p)(s+r)/2，响应项 Σ(q+p)(s−r)/2，余项为双方非共同层的原权重结果之差。三项恢复原均差。标准化差用 p+q 在共同层重新归一后加权 s−r，另列 p、q、min(p,q) 权重；无共同层则留空。覆盖为保留量/原臂总量。dv_per_1k 为 −1000×dv，正号表收缩；不能将匹配后的单位差当成总体份额。

[flow_mix](tables/flow_mix.csv) 只在非空事件内比较混合减单一，[flow_composition](tables/flow_composition.csv) 给出各类按期总量。三种混合分别指兼有同异身份、兼有社群内外、至少两档，不要求跨侧。后一种不能匹配完整档频；[signal_matched](tables/signal_matched.csv) 改用均值，另查全同侧且均值更强时多作者与单作者强化率差。[flow_identity](tables/flow_identity.csv) 限单一展示档且与本人不同，按轮段、前档、展示档、槽数、作者数比较标签隐藏与显示下同/异身份的靠近差；local、history 逐步增加局部状态和过去经历。

### 稀疏性与权重敏感性

共同 R60 每对各 30,000 次激活。下列为每对先计算再平均，覆盖为 B1/B2 原样本百分比，改档率差为百分点。三列权重依次按共同层原 B1、原 B2、两者重叠量归一。

| 分层 | 共同层数范围 | 平均覆盖% | B1 权重 | B2 权重 | 重叠权重 | 非共同项 |
|---|---:|---:|---:|---:|---:|---:|
| 不限目标档频 | 290–380 | 99.87/99.77 | −.239 | −.357 | −.265 | −.002 |
| 完整档频 | 965–1,661 | 94.50/94.32 | −.118 | −.193 | −.151 | −.038 |
| 再加历史 | 1,976–2,732 | 78.64/77.48 | −.033 | −.143 | −.080 | −.142 |

三种权重的平均方向一致，效应大小随目标分布变化。历史层最差覆盖 75.26%/74.38%，此时约四分之一事件没有对照，不能将配平结果外推给其余事件。身份显示、模型、议题、种子按设计配对固定，消息来源的组别构成另由身份交互表检验；没有把不同作者或内容当成相同信息。

另核对共同面板 B1/B2：既往作者槽 91.73%/91.74%，同档槽 43.24%/44.62%，同侧槽 45.80%/46.32%，中立槽 20.13%/20.56%。至少有一条异档的机会占全部激活 28.85%/28.20%，跨中点改站占全部激活 .290%/.235%。这些不是同一个分母，同档与同侧也并非互斥。

## 4. 三组专题表

- [社群说明](communities.md)：comm_network、comm_partition 记录图和划分；comm_round、comm_local 分解轨迹和局部关联；comm_stability、comm_sensitivity、comm_summary 给持续性、算法、跨图投影与汇总。每种划分单独检验组内+组间=总体；不得按社群个数加权跨图比较。
- [少数说明](minority.md)：minor_round、minor_flows、minor_local 为轮末存量、事件流和局部机会；minor_support、minor_match、minor_check 核当次、随后、局部支持基准与幸存者；minor_run、minor_pair 为运行和差。以更新前全局侧别定风险集，平局不指定优势方，终点不参与回填。严格多数须超过半数。
- [语义说明](semantic.md)：sem_sources、sem_panel、sem_chains、sem_redisplay 区分可见来源、匹配事件、命题及再展示。只对接既有封存编码与汇总，未新增判读。文本重复、命题承接和再传播没有共同分母。

## 5. 怎样复核

以下从本专题目录运行，保留相邻报告及代码相对路径。实测 Python 3.14.3、NumPy 2.2.6、pandas 2.3.3、NetworkX 3.6.1、SciPy 1.16.3；制图 Matplotlib 3.10.9 加微软雅黑或 Noto Sans CJK SC、Source Han Sans SC。勿使用会关闭断言的优化模式。

**公开只读检查**，不需模型、账户或私有输入：

```text
python -B reproducibility/review.py
python -B -m unittest discover -s reproducibility -p "test*.py"
```

入口复算配对、轨迹、汇总、原文图频数导出指标及三种分解，与前轮私态方差、同档率、改站及覆盖交叉核对。单测另查边界、分类、分层期望、风险集及语义聚合。公开表不能证明每条原始记录无误。

**受控复算**：在可写的仓库副本中执行（会重建同名聚合表与图），将 ROOT 替换为已授权证据根路径。必须有身份专题原读取清单与对应位置上的历史归档、第一阶段全量结果和第二轮网络表、两模型逐运行初态与事件及展示数值文件、原作者 Fig.1 频数、封存语义映射。不要将挂载目录置于 Git 内。

```text
python -B reproducibility/flow.py "ROOT"
python -B reproducibility/channels.py "ROOT"
python -B reproducibility/comm_analysis.py --root "ROOT"
python -B reproducibility/minor.py "ROOT"
python -B reproducibility/minor_summary.py
python -B reproducibility/minor_check.py "ROOT"
python -B reproducibility/sem_network.py "ROOT"
python -B reproducibility/review.py --build --root "ROOT"
python -B reproducibility/review.py --root "ROOT"
python -B -m unittest discover -s reproducibility -p "test*.py"
python -B reproducibility/plots.py
```

**复核记录**：基线 161a2f9。主回放 23/23 块；三参照 92 个社会视图；8 种社群划分 35,296 行；核对作者 615 条档频即 123 个时点，S14 两条件 40 个时点沿用出版图重建而非模拟。区别于初步线索：聚类系数均值需分十图对和两图对；全网与度层超额分列；R30 后均值偏移绝对值增大为 B1 24 次、B2 23 次；严格全槽更强与匹配用的均值更强分列。所有修订止于本轮报告，未改旧数据。
