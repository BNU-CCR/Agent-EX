# Agent-EX 研究与文件导航

更新：2026-12-10。默认从 `main` 进入。这里索引的是证据与文档，不把不同版本的实验条件或源码混为一套。

| 想找什么 | 从哪里读 |
|---|---|
| 最新宏观结果、会前工作、尚未跑完的分析 | [2026-12-10 分析进展](2026-12-10-analysis-status.md) |
| 项目范围、历史与研究边界 | [项目总览](../project-overview.md) |
| 正式设计、参数、已确认选择 | [人类协议](../paper1-protocol.md) · [未决问题](../research-qa.md) · [决策记录](../decisions.md) |
| 平台代码及历史技术说明 | [平台](../../platform/) · [接续规则](../../AGENTS.md) · [历史日志](../../logs/) |
| 历史 pilot 与公开诊断 | [历史归档索引](../archive-index.md) · [主分支报告](../../reports/) |
| 文献及与其他社会模拟工作的比较 | [社会模拟研究资源库](https://github.com/BNU-CCR/Social-Simulation) |

## 已发布的六格研究材料

以下批次可直接在 `main` 浏览，不需要切换分支：

| 批次 | 主分支入口与边界 |
|---|---|
| Qwen 退休 N500 / T30 | [结果报告](../../reports/2026-10-24-n500-results/README.md) · [数据字典](../../reports/2026-10-24-n500-results/DATA_DICTIONARY.md) · [文件清单](../../reports/2026-10-24-n500-results/FILE_MANIFEST.json)。10 个匹配种子，不与后续 T60 续跑混作独立重复。 |
| Qwen ICA / RQ2 与 RQ3 | [联合批次入口](../../reports/2026-11-01-ica-rq2-rq3-work/README.md) · [RQ2 微观—宏观](../../reports/2026-11-01-ica-rq2-micro-macro-v1/CORE_FINDINGS.md) · [RQ3 通信结构](../../reports/2026-11-01-ica-rq3-communication-structure-v1/CORE_FINDINGS.md) · [离线复现范围](../../reproduction/qwen-ica-20261101/README.md)。包含已公开的表图子集；不是完整原始资料包。 |
| Gemma 三议题、共同面板与理由扩样 | [已核实结果和会前待办](2026-12-10-analysis-status.md)。这里只同步公开摘要，原分析整包与私有理由留在受控存储。 |

[移入清单](2026-12-10-six-cell-import.json)记录原提交、原路径、主分支路径及校验值。Qwen ICA 的部分原回执、主机相关清单与完整分析代码仍可从下方标签找回，不是主分支结果缺失或新增验收。

## 历史快照

- [archive-six-cell-2026-11-30](https://github.com/BNU-CCR/Agent-EX/tree/archive-six-cell-2026-11-30)：原六格实验分支的完整提交历史，包含实验专用平台、早期诊断、完整复现说明和未迁入的文献工作记录。
- [legacy-2x2x3-2026-10-01](https://github.com/BNU-CCR/Agent-EX/tree/legacy-2x2x3-2026-10-01)：旧实验独立快照，含旧源码与交接，不作为当前实施入口。

`main` 是唯一长期维护分支。普通研究进展更新放在本目录，历史版本用标签。原始模型回答、大规模数据库、受控归档和凭据不进入 Git。
