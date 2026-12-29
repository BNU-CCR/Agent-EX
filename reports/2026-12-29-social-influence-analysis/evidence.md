# 复核与数据字典

[报告](README.md) · [计算约定及偏离](methods.md) · [复算程序](reproducibility/) · [公开聚合表](tables/)

## 输入与检查链

- 分析起点 [df4b925](https://github.com/BNU-CCR/Agent-EX/commit/df4b925c034e365757959cb18613acba1a65bd34)，Windows，Python 3.14.3，NumPy 2.2.6、pandas 2.3.3、SciPy 1.16.3、NetworkX 3.6.1。数值重配随机种子 20261229，1,000 次；语义抽样与未见帖池沿用先前封存，不再抽样。本目录是对既有运行的离线分析，不是历史十二格正式协议的实施。
- [72 运行指纹](tables/core_input.csv)依次为逐运行语义封存压缩文件、初始材料、数值事件、实际展示四个文件的 SHA-256。读入时分别对照本地收据和[既有清单链](../2026-12-27-social-identity-analysis/reproducibility/group_analysis.py)。[上一轮恢复程序](../2026-12-27-semantic-reason-analysis/reproducibility/restore.py)按实际 display_slot 联结。此次再对所有成功序号检查前后档位、接收人、发布标记、作者邻接、历史内容、发帖时点、每槽帖子键与顺序，拒绝重复槽与重复帖子；允许同作者不同帖子。先聚合为事件再记一次方差。空展示不补造目标。
- [语义输入和前后差集](tables/sem_inputs.csv)及[盲审、抽样和背景指纹](tables/sem_seals.csv)。codes 是各事件前码、后码及新增码排序序列的串流指纹；sets_sorted_sha256 是依文件名排序的背景文件十六进制摘要串再取摘要。外部固定底表见[对读记录](compare.md)；十种子沿用[原运行清单](../2026-12-27-social-identity-analysis/reproducibility/micro.py)与双源校验。
- [回加误差](tables/core_audit.csv)：四千三百二十次轮末全体分布与紧邻 c 之和按整数分子核对；另含 R0 共 4,392 条 flow_round，七档人数、方差、距中点均方和偏移平方均对齐。48 个社会运行回加 flow_direction 794 行、flow_transitions 981 行（仅改档）、flow_phase 288 行、flow_sweep 2,880 行，核对事件数、改档、步长、槽数、来源数、距离缩短/增加及收缩扩张净量，最大绝对误差低于 5×10⁻¹⁶。不同边际在保留足够维度的受控计数上还原，不能单靠删去 x/y 的三维发布表重建具体档位。
- 独立数值档与封存回放按运行对齐 G、A、B、AB、ABC；语义与数值两条路径再逐运行对齐全体和 ABC 的次数、G、E。逐运行精确重配期望另从数值源按频数重算，与主置换的精确解相符。置换七表独立重算字节一致；另在隔离目录重建全量语义两表，字节一致。旧身份 31、网络 43、语义 70 项测试通过，身份测试含另指定历史档的受控回放。新目录 42 项测试通过。SVG 已渲染目检。公开端只可验证聚合守恒与图表，不能独立恢复私有内容或核验人工信度。

## 离线命令

在完整仓库本目录执行，勿加 -O。公开核验无需受控文件：

```text
python -B -m unittest discover -s reproducibility
python -B reproducibility/charts.py
python -B reproducibility/sem_plot.py
python -B reproducibility/compare.py
```

重新生成图 4/5 或 6 分别给 charts.py 或 sem_plot.py 加 --write。测试使用合成记录与已发布表。旧测试在各专题目录执行同一 discover 命令，身份专题增加 -p "*test*.py"，其中 BENCH_EVIDENCE 指向受控 2026-10-21 目录；不提供时该历史核查跳过。

仅授权持有人在**工作副本**重建，避免覆盖已验收的表。以下为 PowerShell，预设 $R 为原证据根、$W 为其下 2026-12-27/semantic-reason、$S 为受控区内全新中间目录、$P 为固定版本作者 CSV。保留原目录层级；脚本不联网。

```powershell
python -B reproducibility/core.py "$W" "$S"
python -B reproducibility/rollup.py "$S"
python -B reproducibility/permutation.py --work "$W"
python -B reproducibility/compare.py "$R" "$P"
python -B reproducibility/sem.py "$W" 4
python -B reproducibility/sem_sample.py "$W"
python -B reproducibility/charts.py --write
python -B reproducibility/sem_plot.py --write
python -B -m unittest discover -s reproducibility
```

## 表头索引

1. core 系列运行键 model / topic_key / matched_seed / A / network；**列 A 是身份 0/1**，正文集合 A 只在 part 或筛选中表示接触。stage=1/2/3 对应三主窗；phase=1…6 为每十轮，sweep 为轮末。start=1/2/3/4 依次合并 1和7、2和6、3和5、4。x、y 为实际单档。n、moves、steps 为激活数、改档数与绝对步长和，mean_step 以全部为分母，p=moves/n，c_move=D/moves，D_1k=1000D/n。sources 是逐事件独立作者数之和，不跨事件去重。率和份额用 0–1 单位，带 pp 的差用百分点。
2. [joint](tables/core_joint.csv) 按运行、stage 填满[逻辑可行的 183 格](tables/core_mask.csv)，其余 465 格不可行；share 在该运行该阶段内求比。stance 按优先顺序为 empty、same、two_sides、neutral_in、start_neutral、opposite、stronger、milder、same_side_mix；分别是空、全同档、两侧同现、其余含中点、本人中点、仅异侧、同侧全更强、同侧全更弱、同侧余类。路径 stay/in/out/to_mid/cross_in/cross_equal/cross_out/from_mid，即维持、原侧缓和/强化、到 4、跨侧内移/等距/外移、从 4 改档。
3. [target](tables/core_target.csv)：empty 无目标；有帖先判 stay；depart 从目标离开，away 反向远离；near 未越过但更近，hit 命中，over_near/equal/far 代表越过后三种距离关系（均有 over_ 前缀）。朝目标为 near、hit 及所有越过；C 只取 near、hit、over_near。[起点阶段交叉](tables/core_start_stage.csv)为有观测格；[路径](tables/core_path.csv)、[前后档](tables/core_transitions.csv)同为有观测格。
4. [run](tables/core_run.csv)、[groups](tables/core_groups.csv)、[分段](tables/core_stage_parts.csv)、[起点](tables/core_start_parts.csv)：part 为集合，not_ 为全体补集，only_A/B 为排除另一项，without_end 不含端点起步；of_ 是比值，带 all/A/B 后缀的同名量是对应分母。mean、median、lo、hi、majority、valid 为逐运行比值的均值、中位、范围、严格过半数和有效数。[矩](tables/core_moments.csv)每十轮列方差、均方、偏移平方、七档人数及界点当轮不同激活人数，R0 未发生激活。
5. [sym](tables/core_sym.csv)：uniform 主分析，mean 均值，stable、distance、room 与 all_three 为加配项。strata 层数、paired 双向层、only_here 仅本向、eligible 原数、w 标准化权重、discarded 未使用权重；move、toward、closer、over、step、c、outward、inward 为加权总量，后两者为原侧强化/缓和。p_ 除以 w，_move 除以加权改档数（p_move 本身除以 w）。[四方](tables/core_both_models.csv) mass 与 valid 是四向共同权重与可比层数。缺分母留空。更多字典：[置换](permutation.md)、[信号](compare.md)、[语义](semantic.md)。
