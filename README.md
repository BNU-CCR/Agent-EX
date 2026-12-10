# Agent-EX

Agent-EX 研究大语言模型智能体在多轮讨论中如何更新私人意见、给出理由并公开表达，以及实际接触到的信息如何与这些变化关联。研究对象是模拟网络，不是真人平台上的社会效应。

> **用网页 GPT 阅读，或另开对话接着做？** 先发 [Agent 交接指南](docs/research/AGENT_HANDOFF.md)，再说这次希望它做什么。指南给出了阅读顺序、不同环境下能核验的材料，以及可直接粘贴的开场提示。新对话不需要依赖旧聊天记忆，也不会仅凭旧记录自动继续实验。

## 从这里开始

| 想了解什么 | 阅读入口 |
| --- | --- |
| 最新发现、证据边界和下一步 | [分析进展与待办](docs/research/2026-12-10-analysis-status.md) |
| 各批次的结果、表格和复现方式 | [报告索引](reports/README.md) |
| 项目范围、代码和资料的摆放方式 | [项目总览](docs/project-overview.md) · [研究与文件导航](docs/research/README.md) |
| 正式研究的设计与决策 | [Paper 1 协议](docs/paper1-protocol.md) · [未决问题](docs/research-qa.md) · [已确认决策](docs/decisions.md) |
| 接手实现或维护仓库 | [协作规则](AGENTS.md) · [复现约定](docs/reproducibility.md) |
| 网页 GPT 只读审阅或新对话接续 | [Agent 交接指南](docs/research/AGENT_HANDOFF.md) |
| 查旧版本与早期记录 | [历史归档索引](docs/archive-index.md) |

## 当前研究

- **已经完成**：Qwen 退休议题主批、Gemma 三议题 36 个运行、共同两种子的跨模型分析，以及转基因议题 288 条理由的探索性编码。
- **接下来做**：对齐网络与消息同质化指标，抽样核对改站事件的理由和实际曝光，完善与 Piao 等的对照及论文初稿。
- **证据边界**：已完成的是六格研究及其后续分析，不是原定 N=1000、T=50 的十二格正式主实验。两个设计、不同观察时点和不同数据分母不能混用。

`main` 是唯一长期维护分支。历史版本通过归档标签查找；通用实现放在 `platform/`，批次结果在 `reports/`，可单独运行的离线复现材料在 `reproduction/`。GitHub 不存原始回复、大型数据库或凭据。
