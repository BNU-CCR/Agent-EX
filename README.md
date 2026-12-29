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

- **12 月 30 日汇报**　[写作交接](docs/research/AGENT_HANDOFF.md) · [补充发现与汇报框架](reports/2026-12-29-report-brief/README.md) · [第八轮本地任务书](reports/2026-12-29-report-brief/ROUND8_CODEX.md)
- **第八轮实算｜信息接触与论据重构**　[两问与三图](reports/2026-12-29-exposure-argument-validation/README.md) · [一页结论](reports/2026-12-29-exposure-argument-validation/KEY_FINDINGS.md) · [复核与数据字典](reports/2026-12-29-exposure-argument-validation/evidence.md)。离线计算已完成，人工验证待回收。
- **第七轮实算｜保留立场方向时，分歧怎样缩小？**　[三问与图 4–6](reports/2026-12-29-social-influence-analysis/README.md) · [一页提要](reports/2026-12-29-social-influence-analysis/KEY_FINDINGS.md) · [复核与字典](reports/2026-12-29-social-influence-analysis/evidence.md) · [讨论原稿](reports/2026-12-29-social-influence/README.md)。
- **第五轮综合｜选择性社会影响何以形成群体共识？——大语言模型智能体意见演化的多智能体实验**　[综合稿与复算](reports/2026-12-28-research-synthesis/README.md)
- **第四轮已讨论｜立场与理由是否一起趋同**　[报告](reports/2026-12-27-semantic-reason-analysis/README.md) · [提要](reports/2026-12-27-semantic-reason-analysis/KEY_FINDINGS.md) · [实际与虚拟展示](reports/2026-12-27-semantic-reason-analysis/placebo.md)。新增理由与实际接触有额外对应；不能从立场收窄直接推出共享论证基础。
- **第三轮已讨论｜传播网络与意见演化**　[中文报告](reports/2026-12-27-network-structure-analysis/README.md) · [组会提要](reports/2026-12-27-network-structure-analysis/KEY_FINDINGS.md) · [Piao 对照](reports/2026-12-27-network-structure-analysis/piao_dialogue.md) · [复核](reports/2026-12-27-network-structure-analysis/evidence.md)。小世界网络中，邻居读过的帖子更相似，但跨侧接触降幅有限。较小一侧主要是少流失，是否意味着局部支持能长期维持少数意见，仍有识别限制。
- **第二轮已认可｜群体身份与社会影响**　[综合报告](reports/2026-12-27-social-identity-analysis/README.md) · [核心发现](reports/2026-12-27-social-identity-analysis/KEY_FINDINGS.md) · [复算](reports/2026-12-27-social-identity-analysis/evidence.md)。群体身份使社会影响呈现来源选择性，却未进一步形成稳定的身份群体意见分化。

- **12.27 汇报讨论**　[六格研究讨论稿](reports/2026-12-27-six-cell-review/README.md)按社会输入、群体身份线索、网络结构和语义论据整理共同发现与反例，附 33 个指标族取舍、配对复算及 Piao 对照。模型配置用于检查结论的适用范围。
- **接续讨论**　先看[进展与下一项未决问题](docs/research/2026-12-10-analysis-status.md)，新对话使用[交接提示](docs/research/AGENT_HANDOFF.md)。原 12.19 会议计划保留在进展页。
- **数据与证据**　[12.12 数值与下游证据](reports/2026-12-12-research-synthesis/evidence.md) · [五篇文献对照](reports/2026-12-12-research-synthesis/literature_dialogue.md) · [第一阶段任务书](docs/research/2026-12-10-phase1-results-analysis.md)。已完成的是六格探索研究，原定 N=1000、T=50 十二格正式协议未变。人工双标和下游因果识别尚未完成。

`main` 是唯一长期维护分支。历史版本通过归档标签查找；通用实现放在 `platform/`，批次结果在 `reports/`，可单独运行的离线复现材料在 `reproduction/`。GitHub 不存原始回复、大型数据库或凭据。
