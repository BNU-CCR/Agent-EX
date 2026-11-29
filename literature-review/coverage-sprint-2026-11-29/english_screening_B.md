# SSCI Communication 英文逐刊公共初筛 B

检索日期：2026-11-29。母表范围为旧 94 刊 `source_sequence 33–63`，共 31 刊；最新 93 刊快照只减少旧 #87，因此本片段不受影响。

## 完成情况与边界

- 31 刊全部执行 A、B 两组基础查询，共 62 条；下文逐刊保留实际查询文本。
- 9 刊有候选，21 刊为“本轮未发现合格线索”，1 刊题录/方法细节待核。
- 保留 11 条分层线索：9 条主库未有、2 条可复用（M049、EN15）。其中包含方法议程与边界案例，**不是 11 篇已纳入核心模拟文献**。
- 仅做题名、摘要和来源页面初筛；没有新增全文精读，没有修改主库或升级 reading_status。
- 日期按实际题录筛 2022 年起，同时记录 online-first 和卷年差异。检索抓取时间不作发表时间。
- 公共搜索初筛不等于 WoS 全量检索；“本轮未发现”不等于证明不存在。
- 两组基础查询同一调用执行，返回 URL 为 pooled results；JSON 不虚构某条结果属于 A 还是 B。

## 优先保留的新增方法线索

| ID | 刊名 | 文献 | 年/日期 | 方法定位 | 主库 |
|---|---|---|---|---|---|
| B34-01 | International Journal of Business Communication | [S(t)imulating Interesting Business Communication Research: An Agent-Based Modeling Primer](https://journals.sagepub.com/doi/10.1177/23294884261496441) | online 2026-10-26; 卷/题录 2026 | direct_simulation_method | 新增候选 |
| B35-01 | International Journal of Communication | [Blame It on the Algorithm? Russian Government-Sponsored Media and Algorithmic Curation of Political Information on Facebook](https://ijoc.org/index.php/ijoc/article/view/18687) | 卷/题录 2023 | boundary_algorithm_audit | 新增候选 |
| B36-01 | INTERNATIONAL JOURNAL OF CONFLICT MANAGEMENT | [Editorial: The future of research on artificial intelligence in conflict management](https://www.emerald.com/ijcma/article/37/1/1/1337847/Editorial-The-future-of-research-on-artificial) | online 2026-01-27; 卷/题录 2026 | methods_agenda_editorial | 新增候选 |
| B38-01 | International Journal of Press-Politics | [Going with the Mainstream: Exploring GPT Representation of Journalistic Culture](https://journals.sagepub.com/doi/10.1177/19401612261442761) | online 2026-05-09; 卷/题录 2026 | synthetic_respondent_representation | 新增候选 |
| B40-01 | Interaction Studies | [Evaluating multi-party interactions with social robots using large language models and multi-modal systems](https://benjamins.com/catalog/is.25014.gar) | online 2026-04-02; 卷/题录 2025 | boundary_human_robot_multi_party | 新增候选 |
| B48-01 | JOURNAL OF COMMUNICATION | [The (in)efficacy of AI personas in deception detection experiments](https://academic.oup.com/joc/article/75/6/459/8248850) | 卷/题录 2025 | synthetic_participant_validity | 复用 M049 |
| B48-02 | JOURNAL OF COMMUNICATION | [Computationally modeling mood management theory: a drift-diffusion model of people’s preferential choice for valence and arousal in media](https://academic.oup.com/joc/article-abstract/73/5/476/7194700) | 卷/题录 2023 | formal_computational_theory | 新增候选 |
| B49-01 | Journal of Computer-Mediated Communication | [It matters how you google it? Using agent-based testing to assess the impact of user choices in search queries and algorithmic personalization on political Google Search results](https://academic.oup.com/jcmc/article/29/6/zmae020/7900879) | 卷/题录 2024 | boundary_algorithm_audit | 复用 EN15 |
| B51-01 | Journal of Information Technology & Politics | [Politicians’ willingness to agree: evidence from the interactions in twitter of Chilean deputies](https://www.tandfonline.com/doi/abs/10.1080/19331681.2022.2056278) | online 2022-03-29; 卷/题录 2023 | formal_network_simulation | 新增候选 |
| B53-01 | JOURNALISM & MASS COMMUNICATION QUARTERLY | [Between Innovation and Standardization: Best Practices and Inclusive Guidelines in Computational Communication Science](https://journals.sagepub.com/doi/10.1177/10776990241301676) | online 2024-12-08; 卷/题录 2025 | methods_agenda_forum | 新增候选 |
| B54-01 | JOURNAL OF MEDIA ECONOMICS | [Unilateral effects in the US video streaming market: a merger simulation of the Netflix-HBO Max and HBO Max-Paramount+ consolidations](https://doi.org/10.1080/08997764.2026.2704867) | online 2026-07-19; 卷/题录 2026 | economic_counterfactual_simulation_pending | 新增候选 |

最值得下一轮优先核读的是 IJBC 的 ABM primer、Press/Politics 的 GPT 调查代表性研究、JoC 的 drift-diffusion 理论模型；JITP 的政治人物网络模拟值得方法筛选。Journal of Media Economics 的合并模拟仅完成官方目录题名/日期确认，DOI 由二级题录补齐，仍待核。

## 需要避免的误计

- IJBC 的 ABM primer 在出版社页面确证为 2026-10-26 的 OnlineFirst，DOI：10.1177/23294884261496441。
- IJCMA 的 AI 编辑文章引用了外部预印本 “Exploring Big Five Personality and AI Capability Effects in LLM-Simulated Negotiation Dialogues”；这篇预印本不得记为 IJCMA 论文。
- IJoC 与 JCMC 的 agent-based algorithm testing/auditing 是方法边界，不自动等于人工社会模拟。JCMC 的 EN15 仍为原库 abstract_read。
- Interaction Studies 条目是多方人类—机器人互动实验（27 对真人），不是 LLM 人工社会；其卷年为 2025、在线发表为 2026-04-02。
- Journal of Applied Communication Research 的 Tall Grass 为现实灾害训练的质性个案；Journalism Practice 的 agent-based empirical evidence 指行动者访谈材料；两者不记作 ABM。
- Advertising 的 agentic advertising 理论、LLM 编码、新闻室工具、口译材料生成、真人 simulated-platform 实验，不能仅因 agent/simulation 字样而纳入。
- JoC 2023 mood-management drift-diffusion 文献只在 #48 保留，避免根组在 Media Psychology 检索时重复计数。

## 逐刊记录

### 33. International Journal of Advertising

**状态：本轮未发现合格线索。** 结果多为外刊广告 AI、征稿启事及心理想象（mental simulation），未确证本刊 2022 年起社会计算模拟论文。

- ISSN：0265-0487；原期刊表匹配 ID：无。
- A：`"International Journal of Advertising" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Advertising" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/00913367.2026.2744238)；[2](https://www.tandfonline.com/doi/abs/10.1080/10641734.2009.10505260)；[3](https://www.tandfonline.com/doi/abs/10.1080/15252019.2025.2557107)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 34. International Journal of Business Communication

**状态：有候选。** 核到 2026 年 ABM 方法 primer，真实组织传播微观互动及涌现；新候选。

- ISSN：2329-4884；原期刊表匹配 ID：无。
- A：`"International Journal of Business Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Business Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/10.1177/23294884261496441)；[2](https://journals.sagepub.com/doi/pdf/10.1177/23294884261496441)；[3](https://journals.sagepub.com/toc/JOB/0/0?pageSize=100&sortBy=relevancy&startPage=0)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B34-01**：ABM 方法示例，以 leader-member exchange、信息质量与数量解释组织传播中的微观互动和涌现。 DOI：10.1177/23294884261496441；主库未见；核验层级：publisher_title_date_abstract。

### 35. International Journal of Communication

**状态：有候选。** 核到 2023 年 agent-based algorithm auditing；属方法边界。2019 年 Bridging the Gaps 为早期地标，超出本轮 2022+ 窗口。

- ISSN：1932-8036；原期刊表匹配 ID：无。
- A：`"International Journal of Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://ijoc.org/index.php/ijoc/article/view/18687)；[2](https://ijoc.org/index.php/ijoc/article/download/10588/2767/40733)；[3](https://ijoc.org/index.php/ijoc/article/viewFile/24/122)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B35-01**：使用 agent-based algorithm auditing；是自动化账号测试和平台审计边界，不是人工社会生成模拟。 DOI：未分配/本轮未见，不猜造；主库未见；核验层级：publisher_title_abstract。

### 36. INTERNATIONAL JOURNAL OF CONFLICT MANAGEMENT

**状态：有候选。** 2026 AI 方法编辑文章可作方法议程；LLM-Simulated Negotiation Dialogues 仅被该刊引用，原文为外部 arXiv，不计本刊。

- ISSN：1044-4068；原期刊表匹配 ID：无。
- A：`"International Journal of Conflict Management" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Conflict Management" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.emerald.com/ijcma/article/37/1/1/1337847/Editorial-The-future-of-research-on-artificial)；[2](https://www.sciencedirect.com/org/science/article/abs/pii/S1044406819000103)；[3](https://doi.org/10.1108/IJCMA-02-2026-423)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B36-01**：区分 ML、GenAI、AI agents、agentic AI、physical AI，并讨论冲突管理研究方法；编辑文章，不计模拟实证。 DOI：10.1108/IJCMA-02-2026-423；主库未见；核验层级：publisher_metadata_selected_intro。

### 37. International Journal of Mobile Communications

**状态：本轮未发现合格线索。** 可见较早移动网络 agent 系统与工程优化线索，尚未确证 2022+ 社会模拟研究。

- ISSN：1470-949X；原期刊表匹配 ID：无。
- A：`"International Journal of Mobile Communications" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Mobile Communications" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.inderscience.com/info/ingeneral/forthcoming.php?jcode=ijmc)；[2](https://www.inderscience.com/mobile/innews/jpress.php?yr=2026)；[3](https://www.inderscience.com/mobile/innews/jpress.php?yr=2020)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 38. International Journal of Press-Politics

**状态：有候选。** 2026 年 GPT-4o 调查回答与真实记者比较，保留合成受访者/模型代表性方法候选。

- ISSN：1940-1612；原期刊表匹配 ID：无。
- A：`"International Journal of Press/Politics" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Press/Politics" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/10.1177/19401612261442761)；[2](https://www.tandfonline.com/doi/full/10.1080/0020174X.2025.2515579)；[3](https://www.tandfonline.com/doi/full/10.1080/21670811.2026.2640421?af=R)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B38-01**：GPT-4o 回答 Worlds of Journalism Study 调查题，与真实记者的角色认知、认识论及伦理取向比较；可用于代表性/效度讨论。 DOI：10.1177/19401612261442761；主库未见；核验层级：publisher_metadata_abstract_repository_abstract。

### 39. INTERNATIONAL JOURNAL OF PUBLIC OPINION RESEARCH

**状态：本轮未发现合格线索。** 检得深伪效果研究及 WAPOR 新闻中对外部 LLM 研究的介绍；本轮未确证本刊 2022+ 合格研究。

- ISSN：0954-2892；原期刊表匹配 ID：无。
- A：`"International Journal of Public Opinion Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"International Journal of Public Opinion Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://academic.oup.com/jamiaopen/article/9/1/ooag016/8496817)；[2](https://academic.oup.com/ehjdh/article/7/Supplement_1/ztaf143.008/8422930)；[3](https://academic.oup.com/jamia/article-abstract/31/6/1217/7676761)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 40. Interaction Studies

**状态：有候选。** 2025 卷 / 2026 在线多方人机互动论文，属 LLM 社交机器人真实人类实验；保留边界线索，不称人工社会模拟。

- ISSN：1572-0373；原期刊表匹配 ID：无。
- A：`"Interaction Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Interaction Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://benjamins.com/catalog/is.25014.gar)；[2](https://www.sciencedirect.com/science/article/abs/pii/S092188902200224X)；[3](https://doi.org/10.1145/3613904.3641904)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B40-01**：多模态 LLM 社交机器人与真人多方互动评价；27 对真人参与者，不是多智能体人工社会。 DOI：10.1075/is.25014.gar；主库未见；核验层级：publisher_metadata_abstract。

### 41. JOURNAL OF ADVERTISING

**状态：本轮未发现合格线索。** 2026 年 ad agents 与 agentic personalization 为广告理论框架；未确证作为研究方法的社会模拟，另有 2018/2020 旧计算模型。

- ISSN：0091-3367；原期刊表匹配 ID：无。
- A：`"Journal of Advertising" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Advertising" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/00913367.2026.2744238)；[2](https://www.tandfonline.com/doi/abs/10.1080/00913367.2026.2717524)；[3](https://journals.sagepub.com/doi/10.1177/002224376800500409)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 42. JOURNAL OF ADVERTISING RESEARCH

**状态：本轮未发现合格线索。** 检得 2024 avatar-shopping 人类实验及 synthetic respondents 征稿线索；不把征稿或虚拟环境实验当社会模拟论文。

- ISSN：0021-8499；原期刊表匹配 ID：无。
- A：`"Journal of Advertising Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Advertising Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1080/00218499.1969.12519996)；[2](https://journals.sagepub.com/doi/10.1177/002224376800500409)；[3](https://www.tandfonline.com/doi/pdf/10.2501/JAR-2024-017)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 43. Journal of African Media Studies

**状态：本轮未发现合格线索。** 本轮结果以期刊主页/目录为主，未发现合格线索。

- ISSN：2040-199X；原期刊表匹配 ID：无。
- A：`"Journal of African Media Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of African Media Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.intellectbooks.com/journal-of-african-media-studies)；[2](https://www.intellectbooks.com/journal-of-african-media-studies-171-is-out-now)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 44. JOURNAL OF APPLIED COMMUNICATION RESEARCH

**状态：本轮未发现合格线索。** Tall Grass 2023/2024 是现实多机构灾害训练的质性个案，非计算社会模拟。

- ISSN：0090-9882；原期刊表匹配 ID：无。
- A：`"Journal of Applied Communication Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Applied Communication Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/full/10.1177/0739456X251372082)；[2](https://www.tandfonline.com/subjects/communication-studies?ContentItemType=research-article&Ppub=%5B20260413+TO+202607132359%5D&content=standard&countTerms=true&dateRange=&pageSize=50&sortBy=downloaded%28y0%29_desc&startPage=3&subjectTitle=&target=default)；[3](https://www.tandfonline.com/doi/full/10.1080/09540091.2025.2587447)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 45. JOURNAL OF BROADCASTING & ELECTRONIC MEDIA

**状态：本轮未发现合格线索。** 2026 provenance/model collapse 为概念性新闻信息验证框架，未确证计算社会模拟方法；初次全文网页 403 后搜索摘要可读，不升级全文。

- ISSN：0883-8151；原期刊表匹配 ID：无。
- A：`"Journal of Broadcasting & Electronic Media" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Broadcasting & Electronic Media" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/08838151.2026.2691175)；[2](https://www.tandfonline.com/doi/abs/10.1080/08838151.2026.2691175)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 46. JOURNAL OF BUSINESS AND TECHNICAL COMMUNICATION

**状态：本轮未发现合格线索。** 2024 LLM qualitative coders 为文本编码用途，非合成社会参与者；旧 pedagogical simulation 超窗口。

- ISSN：1050-6519；原期刊表匹配 ID：无。
- A：`"Journal of Business and Technical Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Business and Technical Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/eprint/Y3IYJ8NIRKRBHFNDQN39/full)；[2](https://journals.sagepub.com/doi/full/10.1177/27523543261470125)；[3](https://journals.sagepub.com/doi/10.1177/27523543261470125)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 47. Journal of Children and Media

**状态：本轮未发现合格线索。** 2026 多智能体儿童学习框架属于 ACM IUI 会议，非本刊；本轮未发现合格线索。

- ISSN：1748-2798；原期刊表匹配 ID：无。
- A：`"Journal of Children and Media" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Children and Media" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1145/3742414.3794776)；[2](https://www.tandfonline.com/doi/pdf/10.1080/17482798.2025.2604937)；[3](https://academic.oup.com/chidev/article/93/2/e149/8255019)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 48. JOURNAL OF COMMUNICATION

**状态：有候选。** 复用 M049，不重新精读；新增 2023 drift-diffusion 形式化传播理论模型，明确并非多智能体模型。

- ISSN：0021-9916；原期刊表匹配 ID：JOC。
- A：`"Journal of Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://academic.oup.com/joc/article/75/6/459/8248850)；[2](https://academic.oup.com/joc/article-abstract/73/5/476/7194700)；[3](https://doi.org/10.1111/JCOM.12117)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B48-01**：主库 M049 可复用，保留原有 fulltext_checked 状态，本轮未重读全文。 DOI：10.1093/joc/jqaf034；原库 M049；核验层级：reuse_existing_master_plus_publisher_metadata。
- **B48-02**：以 drift-diffusion 决策模型形式化心情管理与媒体选择；可借鉴理论—参数—行为的映射，但不是多智能体系统。 DOI：10.1093/joc/jqad020；主库未见；核验层级：publisher_metadata_abstract。

### 49. Journal of Computer-Mediated Communication

**状态：有候选。** 复用 EN15 的 agent-based testing（算法审计边界），其原 reading_status=abstract_read；2026 人类与 AI 去极化实验不自动列作社会模拟。

- ISSN：1083-6101；原期刊表匹配 ID：JCMC。
- A：`"Journal of Computer-Mediated Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Computer-Mediated Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://academic.oup.com/jcmc/article/29/6/zmae020/7900879)；[2](https://academic.oup.com/jcmc/article/5/2/JCMC525/4584203)；[3](https://academic.oup.com/jcmc/article/30/4/zmaf013/8200809)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B49-01**：主库 EN15 可复用；agent-based testing 属算法审计，不直接等于人工社会模拟。原 reading_status=abstract_read。 DOI：10.1093/jcmc/zmae020；原库 EN15；核验层级：reuse_existing_master_plus_search_hit。

### 50. JOURNAL OF HEALTH COMMUNICATION

**状态：本轮未发现合格线索。** TELL ME agent-based health communication 是 2015 旧文；2022 创新健康传播综述属于 IJERPH，非本刊。

- ISSN：1081-0730；原期刊表匹配 ID：无。
- A：`"Journal of Health Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Health Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/full/10.1177/27523543261470125)；[2](https://www.sciencedirect.com/org/science/article/pii/S1438887126006862)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 51. Journal of Information Technology & Politics

**状态：有候选。** 2022 在线 / 2023 卷的政治人物模型含异质真实性参数下的网络模拟，保留；2026 simulated platform 研究是真人实验，另列排除说明。

- ISSN：1933-1681；原期刊表匹配 ID：无。
- A：`"Journal of Information Technology & Politics" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Information Technology & Politics" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/abs/10.1080/19331681.2022.2056278)；[2](https://www.tandfonline.com/doi/pdf/10.1080/19331681.2024.2433760)；[3](https://www.tandfonline.com/doi/pdf/10.1080/19331681.2024.2370815)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B51-01**：政治经济模型及不同政治人物真实性参数下的点赞网络模拟；实证与模型结合，值得方法筛选。 DOI：10.1080/19331681.2022.2056278；主库未见；核验层级：publisher_metadata_abstract_institutional_pdf_excerpt_only。

### 52. JOURNAL OF LANGUAGE AND SOCIAL PSYCHOLOGY

**状态：本轮未发现合格线索。** 结果多为外刊社会身份 ABM、LLM 研究或旧角色扮演实验，未确证本刊 2022+ 合格线索。

- ISSN：0261-927X；原期刊表匹配 ID：无。
- A：`"Journal of Language and Social Psychology" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Language and Social Psychology" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1027/2698-1866/a000114?urlappend=%3Futm_source%3Dresearchgate.net%26utm_medium%3Darticle)；[2](https://jasss.org/26/3/15.html)；[3](https://www.jasss.org/26/2/6/6.pdf)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 53. JOURNALISM & MASS COMMUNICATION QUARTERLY

**状态：有候选。** 2024 在线 / 2025 卷的 CCS 方法标准论坛可作方法议程辅助；非一篇新的社会模拟实证。

- ISSN：1077-6990；原期刊表匹配 ID：无。
- A：`"Journalism & Mass Communication Quarterly" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journalism & Mass Communication Quarterly" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/10.1177/10776990241301676)；[2](https://www.tandfonline.com/doi/full/10.1080/1369118X.2026.2695177)；[3](https://journals.sagepub.com/toc/JMQ/0/0?pageSize=20&startPage=1)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B53-01**：计算传播方法规范、创新与包容性的论坛，可辅助研究设计和报告；不是新的模拟实验。 DOI：10.1177/10776990241301676；主库未见；核验层级：publisher_metadata_institutional_abstract。

### 54. JOURNAL OF MEDIA ECONOMICS

**状态：访问或归属待核。** 期刊官方列表确认 2026 streaming-market merger simulation 题名和日期；DOI 与细节仅由二级题录补齐，保留待核，不判定为 ABM。

- ISSN：0899-7764；原期刊表匹配 ID：无。
- A：`"Journal of Media Economics" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Media Economics" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1080/08997764.2026.2704867)；[2](https://journals.sagepub.com/doi/10.1177/0893318911399447)；[3](https://www.tandfonline.com/hmec)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

- **B54-01**：流媒体市场合并反事实模拟；仅完成题录初筛，未核全文建模方式，不能称 ABM。 DOI：10.1080/08997764.2026.2704867；主库未见；核验层级：publisher_toc_title_date_secondary_doi_pending。

### 55. Journal of Media Ethics

**状态：本轮未发现合格线索。** AI 推荐伦理和新闻教育/叙事模拟线索未达到本轮社会计算模拟要求。

- ISSN：2373-6992；原期刊表匹配 ID：无。
- A：`"Journal of Media Ethics" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Media Ethics" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/pdf/10.1080/23736992.2025.2580662)；[2](https://www.tandfonline.com/doi/full/10.1080/23736992.2025.2584435)；[3](https://doi.org/10.1561/116.00000127)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 56. Journal of Media Psychology-Theories Methods and Applications

**状态：本轮未发现合格线索。** mood-management drift-diffusion 归属 Journal of Communication，由 #48 统一保留；本刊无新增合格线索。

- ISSN：1864-1105；原期刊表匹配 ID：无。
- A：`"Journal of Media Psychology" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Media Psychology" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.61452/ugtr3022)；[2](https://www.sciencedirect.com/author/6701480135/stuart-n-soroka)；[3](https://doi.org/10.1027/1864-1105%2Fa000007)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 57. Journal of Public Relations Research

**状态：本轮未发现合格线索。** ABM crisis communication 搜索命中属于 Annals of Tourism Research / 外刊；本轮未确证本刊合格线索。

- ISSN：1062-726X；原期刊表匹配 ID：无。
- A：`"Journal of Public Relations Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Public Relations Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/1553118X.2025.2483675)；[2](https://www.sciencedirect.com/science/article/pii/S0363811198800180)；[3](https://www.tandfonline.com/openaccess/openselect?alphabetRange=j&pageSize=50&startPage=7&subjectTitle=)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 58. JOURNAL OF SOCIAL AND PERSONAL RELATIONSHIPS

**状态：本轮未发现合格线索。** 多时间尺度关系研究、真人关系研究和旧 dyadic computational model 线索未确证 2022+ 本刊模拟；未把主题相关列成模拟。

- ISSN：0265-4075；原期刊表匹配 ID：无。
- A：`"Journal of Social and Personal Relationships" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journal of Social and Personal Relationships" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://journals.sagepub.com/doi/pdf/10.1177/1059712314547709?download=true)；[2](https://doi.org/10.1080/10447318.2025.2476710)；[3](https://journals.sagepub.com/doi/10.1177/15274764241300436)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 59. JAVNOST-THE PUBLIC

**状态：本轮未发现合格线索。** 规范别名 Javnost 后追加复检；未确证本刊 2022+ 社会计算模拟。

- ISSN：1318-3222；原期刊表匹配 ID：无。
- A：`"Javnost-The Public" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Javnost-The Public" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1007/978-3-032-16800-9_10)；[2](https://www.tandfonline.com/doi/full/10.1080/24750158.2026.2614000?needAccess=true&scroll=top)；[3](https://www.tandfonline.com/subjects/communication-studies?Ppub=%5B20250411+TO+202510112359%5D&content=standard&dateRange=&pageSize=50&sortBy=downloaded%28y0%29_desc&startPage=1&subjectTitle=&target=default)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 60. Journalism Practice

**状态：本轮未发现合格线索。** reconstruction interviews 中的 agent-based empirical evidence 指访谈行动者材料，不是 ABM；GPT Culture 归属 Press/Politics #38。

- ISSN：1751-2786；原期刊表匹配 ID：无。
- A：`"Journalism Practice" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journalism Practice" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://doi.org/10.1145/3774935.3806175)；[2](https://www.tandfonline.com/doi/abs/10.1080/17512786.2025.2480238)；[3](https://journals.sagepub.com/doi/pdf/10.1177/19401612261442761)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 61. Journalism

**状态：本轮未发现合格线索。** 刊名 Journalism 高歧义，追加 SAGE DOI 前缀 14648849 检索；众多 newsroom agents 会议/预印本不归入本刊。

- ISSN：1464-8849；原期刊表匹配 ID：无。
- A：`"Journalism" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journalism" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/1461670X.2019.1702892)；[2](https://doi.org/10.1145/3774935.3806175)；[3](https://journals.sagepub.com/doi/pdf/10.1177/14648849261478427)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 62. Journalism Studies

**状态：本轮未发现合格线索。** Agent-based Testing 为 2019/2020 超窗口；newsgames、VR 的真人质性研究不等于社会计算模拟。

- ISSN：1461-670X；原期刊表匹配 ID：无。
- A：`"Journalism Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Journalism Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/toc/rjos20/21/7)；[2](https://journals.sagepub.com/doi/10.1177/27523543261470125)；[3](https://journals.sagepub.com/doi/abs/10.1177/10776958241296474)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

### 63. LANGUAGE & COMMUNICATION

**状态：本轮未发现合格线索。** 2025 公共服务口译 AI 教学材料及 2024 AI 民族志论文不属于人工社会模拟；真正语言涌现模型命中其他刊，未冒记本刊。

- ISSN：0271-5309；原期刊表匹配 ID：无。
- A：`"Language & Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- B：`"Language & Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`
- 主要结果/核对 URL：[1](https://www.tandfonline.com/doi/full/10.1080/01691864.2026.2661958)；[2](https://doi.org/10.1145/3800956)；[3](https://doi.org/10.1080/01691864.2026.2661958)。这些是检索审计入口，可能属于外刊、旧文或已排除条目；不能将全部 URL 视为合格命中。

## 母表与原 55 行期刊表的关系

保留旧 `ssci_universe.json`（武大 JCR2024/2025 发布，94 SSCI Communication）供稳定分工；最新 `ssci_universe_jcr2025_2026.json` 为政府发布的 JCR2025/2026 年 6 月快照，93 SSCI Communication。两表差异仅旧 #87 Technical Communication，在新快照缺席，不推断移除原因。

与原 `journals_master.csv` 的 55 行比较，**11 个**匹配 SSCI Communication：CMM、CR、CT、DJ、HCR、ICS、JCMC、JOC、NMS、PC、SMS。旧 94 尚缺 83，最新 93 尚缺 82；这是期刊母表覆盖差距，不是已实际检索完成数。CCR 未在该快照中；SSCR、IPM 等不可强行作为 Communication 已覆盖项。

来源：

- [武汉大学图书馆 Communication 目录](https://topj.lib.whu.edu.cn/searchxk1.asp?xk=466)
- [UEFISCDI JCR2025 / June2026 原始 PDF](https://uefiscdi.gov.ro/resource-832709-JCR-2025.iunie-2026.site.pdf)
- [UEFISCDI 发布说明](https://uefiscdi.gov.ro/scientometrie-baze-de-date)

完整原审计保存在 `ssci_universe_audit.md`，未覆盖或替换。

