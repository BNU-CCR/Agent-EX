# 数据字典｜只读聚合表

比例默认 0–1，空为不适用、未观测或空分母。无某类事件的运行不贡献该类均值。表内重复切片不可相加。model / topic / seed / cell 指模型、议题、图种子、身份 × 网络；run 如以 runs 出现表示实际贡献运行数。axis × value 或 key 是分层变量及取值；all 是总计。legacy = 72 原卡，same30 是其中展示档构成相同的 60 张，fresh = 480 新事件。分期随机、定向及回补见[抽样](../sampling.md)。

| 表（.csv） | 单位与列 |
|---|---|
| coverage、regression | 覆盖与边界；逐项封存数字 baseline 对照 replayed |
| legacy_segments、legacy_unit_agreement | 各编码者的单元数；coexist、connector 为卡数。是否出现该类的二元矩阵 both / a_only / b_only / neither，positive 为阳性一致、agreement 原始一致，κ 见[规则](../codebook.md) |
| sealed39、sealed_check、validation | 审计命题及卡。old_hold 新旧并存，prior/post 对原/后侧方向，overlap 有当前规则对应及定位交叉；验证表 A 为历史，B 为代理 |
| change、change_strata | 事件汇总与分运行角色。slots 实际展示；comparable 前后皆非空码；added/removed/kept 码数；swap 等数换码事件；rephrase_proxy 同码异文；now_cond/hedged 新条件/模态；bridge 连接；retains 至少保留一项；all_old 非空全留；cue 社会支持；dv_positive 方差增加；后缀 run 是运行等权 |
| direction、direction_base | 新增码的方向、功能、来源与事件分母。n 行内命题数或底表事件数，events 是当前格去重事件，跨格不可直接加；multiple 多槽。mid 参照为中点，qualified 零方向；same/opposite 同/反向；unknown 未决 |
| majority、pair_difference | 槽多数与作者等权交叉；old_cue 的 split 在新增样本表示无封存判定，strict 仅旧样本适用。配对 A 改档 B 维持，run_diff 先算运行内两侧差再等权；positive/negative 是差为正/负的运行数 |
| opportunity、opportunity_process、opportunity_within | 候选为展示并集减前码；units 为单元数，slots 为单元×槽数，hits 后文有同码。origin 按帖子方向，prior 按命题方向；group/ community 的 1 同组/内部，0 异组/外部，mixed 两侧均有。assert/qualified/mention/rebut/undetected/unknown 为陈述、限定、提及、反驳、未检出、无可辨后码。within：只在同一事件两种来源都有可比候选时计算 A−B |
| accumulation、population_run、population | 匹配样本、全量运行、全量汇总。in/out 原侧内移/强化，cross_ 前缀跨侧，equal 等距，from/to_mid 中点出发/到达，stay 维持，positive_out / out_pro 高分端强化是重叠子集。prior/post 参照下 pro/con 或 b/a、opp_b/a 为支持和反向之前/后，zero 不定向，limited 限定。run 表为合计，汇总为运行均值；up/flat/down 在 accumulation 是次数，population 是率、_count 是次数，_n 为有效事件数。length 前后长度比限制，covered/both_detected 双非空 |
| focus_run、focus | 仅原侧内移或强化。reverse/support 为反向/同向数量差，share 为双非空反向份额差；run 表合计，汇总等权，pooled 按事件，share_events 为双非空事件数，share_n 在汇总为有效运行数。both_up / replacement / same_support 分别是反向增加时原侧增、减、不变，并非直接检测论据替换 |
| history | basic 原检验，exclude_history 排除较早已见码，positive_context 排除引述及否定疑点，no_old_or_ambiguous 两者同时。real − background = delta。positive/negative 计运行 |
| placebo_support、sample、balance、run、contrast、summary（均带 placebo_ 前缀） | [配额、候选与匹配放宽](../sampling.md)；[各指标、层级、范围与背景分母](../placebo.md)。组是同一次接收事件的替代集合 |
| converge_initial、snapshots、tracking、strata、changes、contrasts、summary（均带 converge_ 前缀） | [快照定义和变化差](../convergence.md)，同一面板两版，轮段和全程重复。H 以 bit，J 为不同人对交并比 |
| redisplay_chain、delay、slots、panel（均带 redisplay_ 前缀） | [逐跳与延迟字典](../redisplay.md)，区分槽、读者、事件和命题次 |
| piao_source | [作者配对资料](../piao_source.md)，以题为行，事件和按 ID 合并两套统计；top1/top10 为频度文件首位及前十之和，不作本研究的命题份额 |
