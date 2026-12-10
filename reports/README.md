# 结果报告与复现索引

这里按实验批次查找结果；[分析进展与待办](../docs/research/2026-12-10-analysis-status.md)记录当前结论和下一步。主分支发布的是可公开的报告及数据子集，不包含私有理由、原始响应和完整数据库。

| 批次 | 建议入口 | 如何复现、有什么边界 |
| --- | --- | --- |
| Qwen 退休 N500 / T30 | [报告](2026-10-24-n500-results/README.md) · [数据字典](2026-10-24-n500-results/DATA_DICTIONARY.md) · [文件清单](2026-10-24-n500-results/FILE_MANIFEST.json) | 可用 10 个匹配种子的公开数值表重算；T60 续跑不能算作与原 T30 独立的重复。 |
| Qwen ICA / RQ2 与 RQ3 | [批次总说明](2026-11-01-ica-rq2-rq3-work/README.md) · [RQ2 微观—宏观](2026-11-01-ica-rq2-micro-macro-v1/CORE_FINDINGS.md) · [RQ3 通信结构](2026-11-01-ica-rq3-communication-structure-v1/CORE_FINDINGS.md) | 先读[离线复现范围](../reproduction/qwen-ica-20261101/README.md)。主分支只放公开表图子集；两个批次目录保留内容相同的[数据字典](2026-11-01-ica-rq2-micro-macro-v1/DATA_DICTIONARY.md)，分别随原批次交付，不是两套定义。 |
| Agent-EX 六格第一阶段结果分析（2026-12-10） | [第二轮稳健性核验与理由机制材料](2026-12-10-phase1-round2/README.md) · [指标字典](2026-12-10-phase1-round2/metrics_dictionary.csv) · [覆盖表](2026-12-10-phase1-round2/coverage.csv) · [理由匹配统计](2026-12-10-phase1-round2/reason_matched_run_rates.csv) | 第一、二轮汇总与非原始统计表；不含原始理由、帖子正文、匿名编码卡、事件级索引或完整复现脚本。Piao S14为发表图数字化复算。 |
| Gemma 三议题、跨模型及理由扩样 | [公开进展与证据边界](../docs/research/2026-12-10-analysis-status.md) | 仅汇总上 GitHub，不宣称本仓库可独立重放完整语料或模型部署。 |
| Phase 0A-1 历史校准 | [解析诊断](2026-09-20-phase0a1-preliminary/README.md) · [早期盲判快照](2026-09-21-phase0a1-judge-prefix-preliminary/README.md) | 早期平台和校准诊断快照，不替代后续六格结果，更不是正式十二格主实验。 |

ICA 批次随附的 `task_plan.md`、`progress.md`、`REPRODUCE.md` 原样保留，里面的旧分支名、当时任务状态和机器路径都按历史语境阅读。主分支没有复制含旧机器路径的原始回执；完整同版本材料见[归档标签](../docs/archive-index.md#github-归档标签)。
