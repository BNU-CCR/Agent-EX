# 第二轮公开数值与复核入口

这里仅补充按面板、运行条件或轮次汇总的数值，以及 Piao 公版图形的数字化说明。不包含智能体、帖子、原事件索引或文本。此前公布的三张[理由汇总表](../README.md#3-原始理由和匹配材料)保留原版本。

| 问题 | 公开表 |
| --- | --- |
| 跨模型终点、全批次端点与晚期反例 | [共同面板](common_panel_endpoint.csv) · [分组终点](endpoint_synthesis.csv) · [Gemma R30–R60](gemma_r30_r60.csv) |
| 七档形态对阈值是否敏感 | [54 组规则](shape_grid.csv) · [按条件和层次汇总的终点结果](shape_endpoint_group.csv) |
| WS 和随机图的原始与校正差异 | [终点网络配对汇总](network_pair_endpoint_summary.csv) |
| 曝光权重为何改变比较结果 | [运行等权汇总](exposure_equal_run_summary.csv) · [配对 B2−B1](exposure_paired_b2_minus_b1.csv) · [第一、二轮计数对账](exposure_reconciliation.csv) |
| 同一立场起点下实际镜像机会 | [逐运行分母与命中率](mirror_run_summary.csv) |
| 和 Piao 的同口径对照能做到哪一步 | [Figure 1 轨迹](piao_fig1_trajectory.csv) · [S14 矢量数字化表](piao_s14_vector_digitized.csv) · [S14 来源与复算边界](PIAO_S14_AUDIT.md) |

共同面板是原有 Qwen/Gemma 数据的交叠比较，不增加独立重复。Qwen 退休 T30/T60 有共用前缀；时长视图与去重事件不能互换。B0 无社会输入；无可用分母的比率留空，不作零解释。镜像表的合计分子、分母不等于独立样本数。

在此目录运行 `python -B verify_public.py` 可从发布表交叉核对行数、关键比例与分母；此检查不读取本地受控原件，也不重放 297 万次事件。S14 数字化源码 [digitize_piao_s14.py](digitize_piao_s14.py) 只需官方补充 PDF 和 PyMuPDF，输入版本与命令见审计说明。
