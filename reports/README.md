# 结果报告与复现索引

这里按实验批次查找结果；[分析进展与待办](../docs/research/2026-12-10-analysis-status.md)记录当前结论和下一步。主分支发布的是可公开的报告及数据子集，不包含私有理由、原始响应和完整数据库。

| 批次 | 建议入口 | 如何复现、有什么边界 |
| --- | --- | --- |
| 12 月 30 日研究汇报 | [Markdown 正文](2026-12-29-report-brief/PROGRESS_REPORT.md) · [第四部分审阅稿](2026-12-29-report-brief/RQ3_DRAFT.md) | [第八轮讨论、两组复算与写作建议](2026-12-29-report-brief/ROUND8_SYNTHESIS.md) · [核验脚本](2026-12-29-report-brief/check_round8.py) |
| 第八轮实算（2026-12-29） | [接触匹配与论据重构](2026-12-29-exposure-argument-validation/README.md) · [提要](2026-12-29-exposure-argument-validation/KEY_FINDINGS.md) | [复算与表字典](2026-12-29-exposure-argument-validation/evidence.md) · [独立盲审](2026-12-29-exposure-argument-validation/audit.md)待回收 |
| 第七轮后续与第八轮任务书（2026-12-29） | [第七轮后续讨论与补充发现](2026-12-29-report-brief/README.md) · [第八轮任务书](2026-12-29-report-brief/ROUND8_CODEX.md) | [聚合复算](2026-12-29-report-brief/check_brief.py) · 保留实算前的讨论背景 |
| 第七轮实算（2026-12-29） | [接触、移动、方差与理由](2026-12-29-social-influence-analysis/README.md) · [讨论提要](2026-12-29-social-influence-analysis/KEY_FINDINGS.md) | [复核与数据字典](2026-12-29-social-influence-analysis/evidence.md) · [Piao 与十种子](2026-12-29-social-influence-analysis/compare.md) |
| 第六、七轮（2026-12-29） | [微观趋近与宏观共识](2026-12-29-social-influence/README.md) · [六图三表](2026-12-29-social-influence/FIGURES.md) | [聚合表与 Piao 图 3 复算](2026-12-29-social-influence/CHECKS.md)，保留当时方案 |
| 第五轮研究综合（2026-12-28） | [论文框架、四项发现与理论贡献](2026-12-28-research-synthesis/README.md) | 附录含九类情境、六组合和最小复算脚本。分清方差总收缩与净下降 |
| 语义理由与共识（2026-12-27） | [专题](2026-12-27-semantic-reason-analysis/README.md) · [提要](2026-12-27-semantic-reason-analysis/KEY_FINDINGS.md) · [Piao 对读](2026-12-27-semantic-reason-analysis/piao_dialogue.md) | RQ4：240 新匹配对、全量方向、传播与理由重合。[复核](2026-12-27-semantic-reason-analysis/evidence.md)。已讨论收口，人工效度待核 |
| 传播网络与意见演化（2026-12-27） | [专题](2026-12-27-network-structure-analysis/README.md) · [提要](2026-12-27-network-structure-analysis/KEY_FINDINGS.md) · [文献对照](2026-12-27-network-structure-analysis/piao_dialogue.md) | RQ2：结构与实际接触、少数留侧、方差贡献及反例。[复核](2026-12-27-network-structure-analysis/evidence.md)；已讨论收口 |
| 群体身份与社会影响（2026-12-27） | [专题](2026-12-27-social-identity-analysis/README.md) · [组会提要](2026-12-27-social-identity-analysis/KEY_FINDINGS.md) | RQ3：改站、同异组响应、组内与组间、校准和论据。[公开复核与受控复算](2026-12-27-social-identity-analysis/evidence.md) |
| 六格研究讨论稿（2026-12-27） | [身份、网络、语义与指标取舍](2026-12-27-six-cell-review/README.md) · [复算脚本](2026-12-27-six-cell-review/check_panel.py) | 用第二轮三张表复核共同面板，按研究问题整理已有发现。未新增模拟或人工编码。 |
| Qwen 退休 N500 / T30 | [报告](2026-10-24-n500-results/README.md) · [数据字典](2026-10-24-n500-results/DATA_DICTIONARY.md) · [文件清单](2026-10-24-n500-results/FILE_MANIFEST.json) | 可用 10 个匹配种子的公开数值表重算；T60 续跑不能算作与原 T30 独立的重复。 |
| Qwen ICA / RQ2 与 RQ3 | [批次总说明](2026-11-01-ica-rq2-rq3-work/README.md) · [RQ2 微观—宏观](2026-11-01-ica-rq2-micro-macro-v1/CORE_FINDINGS.md) · [RQ3 通信结构](2026-11-01-ica-rq3-communication-structure-v1/CORE_FINDINGS.md) | 先读[离线复现范围](../reproduction/qwen-ica-20261101/README.md)。主分支只放公开表图子集；两个批次目录保留内容相同的[数据字典](2026-11-01-ica-rq2-micro-macro-v1/DATA_DICTIONARY.md)，分别随原批次交付，不是两套定义。 |
| Agent-EX 六格第一阶段结果分析（2026-12-10） | [第二轮报告](2026-12-10-phase1-round2/README.md) · [公开汇总表与复核](2026-12-10-phase1-round2/evidence/README.md) · [指标字典](2026-12-10-phase1-round2/metrics_dictionary.csv) · [覆盖表](2026-12-10-phase1-round2/coverage.csv) | 含宏观、网络、曝光、理由及 Piao 图表数值；不含原始文本、编码卡、事件级索引或完整运行数据。人工编码暂缓。 |
| 方向分化的意见集中（2026-12-12 研究综合） | [综合报告](2026-12-12-research-synthesis/README.md) · [证据与图](2026-12-12-research-synthesis/evidence.md) · [文献对照](2026-12-12-research-synthesis/literature_dialogue.md) | 十种子主对照、共同 T60 原事件复算、论据下游核验与论文主线；公开聚合结果。 |
| A3.1 理由变化与微观—宏观结果 | [报告与汇总表](2026-12-10-a31-results/README.md) · [核心图](2026-12-10-a31-results/paired_adoption_and_retention.svg) | 36 对匹配事件、59 张定向盲审；包括论据、实际曝光与再展示的边界，不公开逐案材料。 |
| A3.1 36 对正式双 Agent 编码 | [公开摘要](2026-12-10-a31-formal/README.md) · [冻结手册](2026-12-10-a31-formal/A3.1-v1.0.1.md) · [一致性](2026-12-10-a31-formal/agreement.csv) · [混淆矩阵](2026-12-10-a31-formal/confusion.csv) | 同配置双 Agent 各独立编码 72 张，非人工信度；原始编码和事件材料不进 Git。 |
| Gemma 三议题、跨模型及理由扩样 | [公开进展与证据边界](../docs/research/2026-12-10-analysis-status.md) | 仅汇总上 GitHub，不宣称本仓库可独立重放完整语料或模型部署。 |
| Phase 0A-1 历史校准 | [解析诊断](2026-09-20-phase0a1-preliminary/README.md) · [早期盲判快照](2026-09-21-phase0a1-judge-prefix-preliminary/README.md) | 早期平台和校准诊断快照，不替代后续六格结果，更不是正式十二格主实验。 |

ICA 批次随附的 `task_plan.md`、`progress.md`、`REPRODUCE.md` 原样保留，里面的旧分支名、当时任务状态和机器路径都按历史语境阅读。主分支没有复制含旧机器路径的原始回执；完整同版本材料见[归档标签](../docs/archive-index.md#github-归档标签)。
