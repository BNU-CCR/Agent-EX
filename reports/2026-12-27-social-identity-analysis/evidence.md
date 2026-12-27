# 数据、估计与复核索引

本专题是存量六格的二次探索，不修改 [主批判据](../2026-10-24-n500-results/README.md)。设计线索见 [10 月交接](https://github.com/BNU-CCR/Agent-EX/blob/archive-six-cell-2026-11-30/docs/2026-10-01-latest-research-and-code-handoff.md)、[六格规格](https://github.com/BNU-CCR/Agent-EX/blob/archive-six-cell-2026-11-30/docs/superpowers/specs/2026-10-01-identity-network-2x3-design.md)、[初步协议](https://github.com/BNU-CCR/Agent-EX/blob/archive-six-cell-2026-11-30/docs/identity-network-protocol.md)、[单帖方案](https://github.com/BNU-CCR/Agent-EX/blob/archive-six-cell-2026-11-30/docs/superpowers/specs/2026-10-02-manipulation-benchmark-case-design.md)。不包含早期 persona 或十二格。与 [ICA 微观更新](../2026-11-01-ica-rq2-micro-macro-v1/CORE_FINDINGS.md)、[通信结构](../2026-11-01-ica-rq3-communication-structure-v1/B3_FINDINGS.md) 的 RQ 编号按原文追溯。

## 证据链

按模型、议题、种子、时间窗和格子取唯一视图。Qwen 102 视图、Gemma 36 视图，按事件序号逐次还原 324 万行和 1,997,018 个展示槽（均含重叠前缀）。旧库存表和两方数值清单 SHA-256 校验值写入 [micro.py](reproducibility/micro.py)。检查前一私人状态、来源分组、发表成功及先后、发布时的档位、帖子对应、展示序号连续与配对激活。初始帖子按初始公开状态；其他帖子用历史发表事件，不用来源当前意见。另核同配对展示来源、序号和发布时间表一致。复用冻结文本适配器，按视图与事件序号连接前后理由及实际帖子（旧文本清单只做集合核对，顺序按 display_slot）。Gemma 在受控区逐库只读恢复并核验原始哈希。只输出计数。

[文本表](tables/text_audit.csv) 的前理由、后理由、展示正文均无空缺。A0 共 162 万次更新、998,509 个展示槽未检出独立英文 Blue/Green 或蓝绿加组、队、阵营、群体等指定字样；[历史渲染代码](https://github.com/BNU-CCR/Agent-EX/blob/archive-six-cell-2026-11-30/platform/src/agent_ex/identity_network/prompts.py#L110) 只在显著条件加可见字段。A0 分组完整且配对一致，不等于逐字重验每个底层请求或排除所有间接线索。此处全量筛查与 [72 卡相对组称筛查](semantic.md) 词表不同。没有新增语义编码。

[公开检查](reproducibility/check.py)逐一对照 [72 次共同运行的旧理由分母](../2026-12-10-phase1-round2/reason_matched_run_rates.csv)、[共同终点](../2026-12-10-phase1-round2/evidence/common_panel_endpoint.csv)、[51 个 Qwen 标签配对](../2026-11-01-ica-rq3-communication-structure-v1/tables/B3_identity_effects_by_seed.csv.gz)及[51 项交互](../2026-11-01-ica-rq3-communication-structure-v1/tables/B3_identity_network_interactions.csv.gz)。受控额外核对 ICA 的 B3_source_conditional_updating 按 306 个非空运行×来源类别加总的事件和改站次数。独立的按展示表分组、四类交集加权计算也与核心 24 项相符。核验修正：组表槽数为单轮量，已按全窗求和再比对；结果源表未改。

## 表、单位与分母

- [运行](tables/micro_run.csv)、[配对](tables/paired.csv)、[区间和方向](tables/panel_summary.csv)、[交互](tables/interactions.csv) → 图 01、05。common=1 为共同 R60，horizon=30 为主批；Qwen retirement 全 R60 含第三个种子。比例 0–1，率差乘 100 为百分点；pp 已乘 100，relative_percent 为 100×差/隐藏率。交互为两个网络各自标签差再相减，B1、B2 行分别扣 B0。十种子区间为配对差均值 ± t(9,.975)×样本标准差/√10，假定种子差近似独立、无严重偏态，未调多重比较，区间仅供探索。两共同种子只报方向、均值和全距。空分母为空值。
- [各机会](tables/micro_opportunity.csv)、[逐轮](tables/micro_sweep.csv)、[十轮段](tables/micro_phase.csv) → 图 02。改站为后档 y 不等于前档 x；步长 |y−x|，strict_cross 要求严格越过 4。ever、twice 为至少一次、两次的个体比例，extra 是每人首次以外改站数。方向反转忽略中间不动。path 是人均总步长，net 是人均首尾绝对差，backtrack 为两者之差的一半。gap 仅完整相邻变化间隔；spell_act_with_edges 是含首尾截断段的暴露长度（激活总数除以 500 加改站数），不是完整寿命。个人等权率只含有激活者。首次变化按轮或个人激活序号，以未改站者最后观察值右删失，同刻先计变化，乘积限估计 S，限制均值取 S(0) 至 S(H−1) 和，H 为运行轮数或 20 次激活。激活次数可能与个体特征相关，不能外推删失后。

- [曝光分类](tables/micro_exposure.csv)、[来源汇总](tables/micro_source.csv) → 图 03。来源全同组 in、全异组 out、混合 both 或空；再分所有帖子同档 pure 与多档 multiple。kind 依次判定全同接收前档、至少一帖严格跨侧、其余含中点、同侧不同档。混合档的 target 用槽均值；dom 仅有过半同档的事件；source 系列先同作者内平均再事件内等作者加权。gain=|x−目标|−|y−目标|，正为靠近、负为远离；hit 是原来不同、更新后精确相等；均值不必是真实档位，不能将命中均值解释为命中帖子。pure_diff、single_diff 分别限纯异档目标和其中单一作者。年龄为事件序号差/500，初帖用 −1；familiar 为至少一位作者先前出现，repeated 为同一清单内作者重复。
- [四类比较](tables/micro_selectivity.csv) → 图 03。只保留仅同或仅异、纯目标且与起点不同的事件。每一个配对内分四臂 A0同、A0异、A1同、A1异；raw 不分层，profile 按 x、目标档、10 轮段、槽数和不同作者数精确交叉，方向距离隐含固定。history 另加最熟作者既往展示量（0、1–3、≥4）、平均年龄（<1、1–<3、≥3轮）、接收者第几次激活（界点 3、10、30、60）。四臂均非空的层按最小臂数归一加权，did_pooled 改用各层总量。did = (可见同−可见异)−(隐藏同−隐藏异)。profile 共同面板四臂可用数分别 48,491/55,853、45,411/51,954、49,378/58,065、50,293/60,391；共排除 32,690 条，最小臂数合计 32,316，并非等量抽出的样本。[同人同激活](tables/micro_twins.csv)另要求两侧起点、来源、目标都相同；initial_first=1 为其严格子集，空时不估计。
- [构成分解](tables/micro_decomposition.csv) → 图 06。各层全事件份额 p、改站率 r，令 Δ 为 A1−A0，横线代表两侧简单平均。在重叠层求和：构成 ΣΔp·平均r；响应 Σ平均p·Δr；其余为各自独有层的实际改站数/各自所有事件数之差。三项精确相加。标准化差为响应项除以共同层平均总质量；weight0、weight1、overlap 依次改用双方各自、两侧较小份额归一。profile 控制十轮段、起始档、完整展示档位多重集、来源数和同组槽数；broad 控制轮段、起点、槽数、有无不同档与跨侧；history 在 profile 上增加历史三项及当时全体与起点同档人数的百人分箱。共同面板 profile 平均覆盖 A0 94.41%、A1 92.90%；三种替代权重下差 −0.387、−0.625、−0.435 点；broad 与 history 主权重为 −0.571、−0.426 点。history 覆盖降至 75.23%/74.28%。标准化后仅 Qwen 就业 B2 第二种子仍正。
- [组别轨迹](tables/group_trajectory.csv)、[组内组间](tables/group_round.csv)、[对应比较](tables/group_paired.csv)、[社群交叉](tables/group_network.csv) → 图 04，见[方差、边与分层置换细节](group_notes.md)。图 07/08 见[冻结检验](benchmark.md)和[语义追踪](semantic.md)。
- [逐阶段来源账](tables/micro_variance_path.csv)、[方差分解](tables/micro_variance_bridge.csv) → 图 09。对每个串行事件，以全体更新前私人档之和 S、人数 N、变动 d=y−x 计算 ΔV=(y²−x²)/N−(2Sd+d²)/N²。累计精确等于终点减初始总体方差。改站次数 M、改站时平均 ΔV 为 g，则终点身份差=ΔM·平均g+平均M·Δg。后者混合了发生位置、方向、时序与步长；不能当作对相同个体的反事实。

## 复现与公开范围

在本专题目录执行。使用 Python 3.14.3、NumPy 2.2.6、pandas 2.3.3、SciPy 1.16.3、NetworkX 3.6.1、Matplotlib 3.10.9；勿用禁用断言的优化模式。绘图需微软雅黑或脚本列出的中文字体。图名同号，figures 下同时有 SVG 与 PNG。

```text
python -B reproducibility/check.py
python -B reproducibility/group_analysis.py
python -B reproducibility/bench.py
python -B -m unittest discover -s reproducibility -p "*test*.py"
python -B reproducibility/figures.py
```

前四项仅用 GitHub 的公开文件，最后一项会重绘本专题图。受控全量复算需要原有目录布局的证据根 ROOT、另建的私有目录 WORK，按下列顺序在可写副本中执行。数值脚本输出到 tables，个体轨迹统计写入新目录 WORK/actors。text_link 使用受控环境原 12 月 10 日 round2/run_text.py 及同目录依赖，核验脚本哈希，须保持其配置的本地挂载点，原库只读，临时恢复空间另备。各专项重建参见上列三份说明，先重建组表再跑 check。公共读者不能用汇总表重放私人理由和原始请求。

```text
python -B reproducibility/micro.py ROOT WORK/actors tables
python -B reproducibility/text_link.py ROOT WORK Qwen
python -B reproducibility/text_link.py ROOT WORK Gemma
python -B reproducibility/check.py --build --controlled ROOT WORK
```

仅做与三个解释相连的描述分析。文献以 12 月 12 日已核全文及补充材料为底，按作者、标题在 Wiley 与 PubMed 查证三篇经典研究摘要，在 Nature 与 Springer 核对两篇 LLM 论文；属于定向理论对照而非系统综述。不公开事件级索引、编码卡、帖子、原始理由或数据库。
