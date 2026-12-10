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

以下入口固定在已有公开研究快照，不依赖分支日后是否改名：

- [Qwen 退休 N500 结果](https://github.com/BNU-CCR/Agent-EX/tree/8e3e92723afbf3be1d7a23e0bfa66277a12fb30c/reports/2026-10-24-n500-results)
- [Qwen ICA：RQ2 微观—宏观分析](https://github.com/BNU-CCR/Agent-EX/tree/8e3e92723afbf3be1d7a23e0bfa66277a12fb30c/reports/2026-11-01-ica-rq2-micro-macro-v1)
- [Qwen ICA：RQ3 通信结构分析](https://github.com/BNU-CCR/Agent-EX/tree/8e3e92723afbf3be1d7a23e0bfa66277a12fb30c/reports/2026-11-01-ica-rq3-communication-structure-v1)
- Gemma 独立复算、共同面板和理由扩样的公开摘要见[当前进展](2026-12-10-analysis-status.md)。本页不暗示原始材料或本地成果整包已上传。

## 分支和文件的放置原则

- `main`：当前项目入口、通用平台、已确认的公开进展。一般进展更新集中在本目录，不为每次更新新建长期分支。
- `codex/social-identity-network-2x3`：六格探索性研究的独有代码和结果。它不是十二格正式方案的替代版本，不整批合入主分支。
- `codex/legacy-experiment-20261001`：[独立快照](https://github.com/BNU-CCR/Agent-EX/tree/91661b418e1782172e6a4fd07f8080595c067b6f)，保留旧实验源码与交接，不作为当前实施入口。
- 原始模型回答、大规模数据库、受控归档和凭据不进入 Git；只同步经过检查的公开汇总、制品清单和校验信息。
