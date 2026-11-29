# 英文逐刊公开初筛 A 片：第 1–32 刊

检索日：2026-11-29。范围：2022-01-01 起，按首次正式出版日期；卷期年、预印本年与网页抓取时间分别对待。

## 完成情况

完成 **32 / 32 刊、每刊 A/B 两组、共 64 条规定查询**。另有 16 条针对刊名噪声或候选元数据的补查；第 1 批的 4 条查询曾重跑，故实际查询提交共 84 条，不能把重跑或补查当作覆盖了更多期刊。

6 刊发现 8 条队列记录：**5 条主库没有，3 条与现有记录重复**。5 条新记录中，2 条 direct ABM、1 条 validation 方法评议、2 条 method 背景；其中 CSS 偏差综述属于宽泛邻近背景，单列，不能冒充直接社会模拟。26 刊为“本轮未发现合格线索”，含义是两组公共索引查询未给出合格返回，不是零发表。

这是公共搜索索引初筛，**不等于 WoS 授权库全量检索完成**。不将 AI 写作、一般文本分析、人类使用 AI 的实验自动认定为社会模拟，也不把一篇文章的参考文献当作它所在期刊发表了该文。所有发现仅追加队列，主库升格数量为 0。

母表来自共享 ssci_universe.json 的 source_sequence 1–32；新版母表移除 #87 不影响本片。去重与现有 241 条主库按 DOI（不区分大小写）核对。逐批实际查询与全部返回标题/URL 保存在 english_screening_A_search_results.json；工具将每 4 条查询合并返回，因此不虚构逐查询排名。

## 候选队列

| ID | 刊物 / 年 | 候选标题 | 类别 | 主库去重 | DOI |
|---|---|---|---|---|---|
| DISC-ENA-001 | Communication Methods and Measures / 2026 | Get a learner’s permit before you speed on the highway: farewell and a call for a priori model evaluation metrics and guardrails for computational communication research | validation | 未在主库 | [10.1080/19312458.2026.2742796](https://doi.org/10.1080/19312458.2026.2742796) |
| DISC-ENA-002 | Communication Methods and Measures / 2025 | Critical, but constructive: defining, detecting, and addressing bias in Computational Social Science | method（邻近背景） | 未在主库 | [10.1080/19312458.2025.2575468](https://doi.org/10.1080/19312458.2025.2575468) |
| DISC-ENA-003 | Communication Research / 2024 | Expansion and Exploration of the Superdiffuser Model With Agent-Based Modeling | direct | EN09 | [10.1177/00936502241285574](https://doi.org/10.1177/00936502241285574) |
| DISC-ENA-004 | Communication Theory / 2023 | The public sphere as a dynamic network | method | EN14 | [10.1093/ct/qtad003](https://doi.org/10.1093/ct/qtad003) |
| DISC-ENA-005 | Human Communication Research / 2023 | Motivations to use multifunctional public goods in organizations: using agent-based modeling to explore differential uses of enterprise social media | direct | EN08 | [10.1093/hcr/hqad029](https://doi.org/10.1093/hcr/hqad029) |
| DISC-ENA-006 | IEEE Transactions on Professional Communication / 2023 | The Effect of Message Repetition on Information Diffusion on Twitter: An Agent-Based Approach | direct | 未在主库 | [10.1109/TPC.2023.3260449](https://doi.org/10.1109/TPC.2023.3260449) |
| DISC-ENA-007 | Information, Communication & Society / 2026 | The echoes from social media: modeling how filter bubbles and network structure shape echo chamber emergence | direct | 未在主库 | [10.1080/1369118X.2026.2695177](https://doi.org/10.1080/1369118X.2026.2695177) |
| DISC-ENA-008 | Information, Communication & Society / 2026 | Guidance over guidelines? Unpacking the uses and concerns of generative AI in communication science | method | 未在主库 | [10.1080/1369118X.2026.2736810](https://doi.org/10.1080/1369118X.2026.2736810) |

### 优先补看的两篇新直接候选

- **The Effect of Message Repetition on Information Diffusion on Twitter: An Agent-Based Approach**（IEEE Transactions on Professional Communication，2023-05-01 online）。ABM 模拟推文重复、读取、转发与用户厌倦，检验传播策略及扩散机制。 [出版证据](https://ieeexplore.ieee.org/document/10113460/)。本轮核到摘要、刊名、日期与 DOI，未执行全文纳入审计。
- **The echoes from social media: modeling how filter bubbles and network structure shape echo chamber emergence**（Information, Communication & Society，2026-07-27 online）。ABM 分开操纵网络同质性与选择性接触，研究回音室与意见动态，与当前网络设计直接相关。 [出版证据](https://doi.org/10.1080/1369118X.2026.2695177)。本轮核到摘要、刊名、日期与 DOI，未执行全文纳入审计。

### 方法候选的边界

- CMM 2026 的 learner’s permit 是 editorial，关注 synthetic personas 与模型验证，适合补方法论论证，不应称作完成新实证验证的研究。
- CMM 2025 的 Critical, but constructive 是 CSS 偏差特刊引言；模拟只是广义方法生态的一部分，作为 adjacent context 保留。
- ICS 2026 的 Guidance over guidelines? 讨论生成式 AI 的研究使用与规范，涉及合成参与者，但不属于直接 ABM。
- Communication Theory 的动态公共领域网络是理论形式化框架，本轮没有把它编码为已执行模拟。

## 逐刊检索账本

### SSCI-001 · African Journalism Studies

ISSN：2374-3670；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-1-A（实际执行，system2；base-1）：`"African Journalism Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-1-B（实际执行，system2；base-1）：`"African Journalism Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

返回多为名录和泛主题结果；未定位到本刊 2022+ 社会模拟文章。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://library.iitmandi.ac.in/os/onlineresources/A-Z/A.html

### SSCI-002 · Argumentation

ISSN：0920-427X；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-2-A（实际执行，system2；base-1）：`"Argumentation" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-2-B（实际执行，system2；base-1）：`"Argumentation" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

Argumentation 是泛主题词；Topoi 的 Capturing Argument in Agent-Based Models 与 JASSS 的自然语言模拟均非本刊，已剔除；补做 Springer 刊代码限定查询。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://link.springer.com/article/10.1007/s11245-025-10215-2
- https://jasss.soc.surrey.ac.uk/25/1/2.html

### SSCI-003 · Asian Journal of Communication

ISSN：0129-2986；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-3-A（实际执行，system2；base-2）：`"Asian Journal of Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-3-B（实际执行，system2；base-2）：`"Asian Journal of Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

本刊 News audience fragmentation 为 2018 online / 2019 卷期，排除；2026 LLM engagement 线索为 arXiv，不能归入本刊。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/full/10.1080/01292986.2018.1458326
- https://arxiv.org/abs/2603.20911

### SSCI-004 · Chinese Journal of Communication

ISSN：1754-4750；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-4-A（实际执行，system2；base-2）：`"Chinese Journal of Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-4-B（实际执行，system2；base-2）：`"Chinese Journal of Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

Measuring Chinese online populist discourse 为自动文本分析，未据此认定社会模拟；中文《国际新闻界》的英文刊名近似命中也不归本刊。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/full/10.1080/17544750.2024.2420622
- https://cjjc.ruc.edu.cn/EN/Y2024/V46/I5/133

### SSCI-005 · Communication and Critical-Cultural Studies

ISSN：1479-1420；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-5-A（实际执行，system2；base-3）：`"Communication and Critical-Cultural Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-5-B（实际执行，system2；base-3）：`"Communication and Critical-Cultural Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

母表连字符名加官方斜线别名补查；批判 AI、课程和文献引用未提供本刊合格模拟线索。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://wg.criticalcodestudies.com/index.php?p=%2Fdiscussion%2F143%2Fintroduce-yourself-2024

### SSCI-006 · Communication Culture & Critique

ISSN：1753-9129；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-6-A（实际执行，system2；base-3）：`"Communication, Culture & Critique" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-6-B（实际执行，system2；base-3）：`"Communication, Culture & Critique" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

平台空间权力等质性研究及引文命中不计为模拟。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.researchgate.net/publication/370858948_Support_local_Google_Maps%27_local_guides_platform_spatial_power_and_constructions_of_the_local

### SSCI-007 · Communication Methods and Measures

ISSN：1931-2458；旧表映射：CMM。结果：**有2022+候选**。

- EN-A-7-A（实际执行，system2；base-4）：`"Communication Methods and Measures" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-7-B（实际执行，system2；base-4）：`"Communication Methods and Measures" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

发现 validation / method 候选；Worlds of Agents 首次正式出版在 2021 年，已明确排除。

候选：DISC-ENA-001、DISC-ENA-002。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/full/10.1080/19312458.2026.2742796
- https://www.tandfonline.com/toc/hcms20/0/0
- https://www.tandfonline.com/doi/full/10.1080/19312458.2025.2575468

已有主库记录：EN12（candidate）、EN16（excluded）。本次未再命中的已有记录不会被删除。

### SSCI-008 · COMMUNICATION MONOGRAPHS

ISSN：0363-7751；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-8-A（实际执行，system2；base-4）：`"Communication Monographs" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-8-B（实际执行，system2；base-4）：`"Communication Monographs" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

多为泛计算模型、其他刊论文或较早研究；未获得本刊 2022+ 合格线索。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/toc/rcmm19/39/2
- https://link.springer.com/article/10.1007/s44382-025-00014-z

### SSCI-009 · COMMUNICATION RESEARCH

ISSN：0093-6502；旧表映射：CR。结果：**有2022+候选**。

- EN-A-9-A（实际执行，system2；base-5）：`"Communication Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-9-B（实际执行，system2；base-5）：`"Communication Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

Superdiffuser 模型属于本刊并获官方目录确认，系主库 EN09 再发现；主库 EN10 仍保留，本次基础查询未再次定位。

候选：DISC-ENA-003。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://journals.sagepub.com/toc/crx/0/0?pageSize=100
- https://pure.psu.edu/en/publications/expansion-and-exploration-of-the-superdiffuser-model-with-agent-b/

已有主库记录：EN09（candidate）、EN10（candidate）。本次未再命中的已有记录不会被删除。

### SSCI-010 · Communication & Sport

ISSN：2167-4795；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-10-A（实际执行，system2；base-5）：`"Communication & Sport" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-10-B（实际执行，system2；base-5）：`"Communication & Sport" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

体育传播、生成式 AI 和名录命中未证明本刊有目标模拟文章。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://journals.sagepub.com/doi/10.1177/27523543261470125

### SSCI-011 · COMMUNICATION THEORY

ISSN：1050-3293；旧表映射：CT。结果：**有2022+候选**。

- EN-A-11-A（实际执行，system2；base-6）：`"Communication Theory" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-11-B（实际执行，system2；base-6）：`"Communication Theory" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

动态公共领域网络为 2023 年本刊理论与方法候选，已在 EN14；不能称其已执行 ABM。

候选：DISC-ENA-004。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://doi.org/10.1093/ct/qtad003

已有主库记录：EN14（candidate）。本次未再命中的已有记录不会被删除。

### SSCI-012 · Communications-European Journal of Communication Research

ISSN：0341-2059；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-12-A（实际执行，system2；base-6）：`"European Journal of Communication Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-12-B（实际执行，system2；base-6）：`"European Journal of Communication Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

使用完整副题及 Communications + 出版商路径补查，未得到可靠本刊 2022+ 合格线索；刊名通用性仍限制召回。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.degruyterbrill.com/document/doi/10.1515/9783111203577-toc/html

### SSCI-013 · Continuum-Journal of Media & Cultural Studies

ISSN：1030-4312；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-13-A（实际执行，system2；base-7）：`"Continuum: Journal of Media & Cultural Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-13-B（实际执行，system2；base-7）：`"Continuum: Journal of Media & Cultural Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

完整正式刊名检索返回跨刊引用、艺术与旧文；未定位合格本刊文章。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.academia.edu/11618314/Simulation_games_popular_factual_media_and_civic_engagement_an_audience_study_of_Asylum_Exit_Australia

### SSCI-014 · Convergence-The International Journal of Research into New Media Technologies

ISSN：1354-8565；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-14-A（实际执行，system2；base-7）：`"Convergence: The International Journal of Research into New Media Technologies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-14-B（实际执行，system2；base-7）：`"Convergence: The International Journal of Research into New Media Technologies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

虚拟游戏、数据新闻及旧文中出现 simulation，不等于人类社会过程 ABM；本轮未定位合格项。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://journals.sagepub.com/doi/pdf/10.1177/13548565251336307
- https://journals.sagepub.com/doi/pdf/10.1177/1354856519880790

### SSCI-015 · Critical Discourse Studies

ISSN：1740-5904；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-15-A（实际执行，system2；base-8）：`"Critical Discourse Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-15-B（实际执行，system2；base-8）：`"Critical Discourse Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

The rise of large language models: challenges for Critical Discourse Studies 属话语研究方法议论，本轮未证实社会模拟/合成受试者用途，暂不计目标候选。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/pdf/10.1080/17405904.2024.2373733

### SSCI-016 · CRITICAL STUDIES IN MEDIA COMMUNICATION

ISSN：1529-5036；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-16-A（实际执行，system2；base-8）：`"CRITICAL STUDIES IN MEDIA COMMUNICATION" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-16-B（实际执行，system2；base-8）：`"CRITICAL STUDIES IN MEDIA COMMUNICATION" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

虚拟现实、性机器人建构和引文噪声未形成目标模拟候选。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.researchgate.net/publication/233472430_Rethinking_virtual_reality_Simulation_and_the_deconstruction_of_the_image

### SSCI-017 · Cyberpsychology-Journal of Psychosocial Research on Cyberspace

ISSN：1802-7962；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-17-A（实际执行，system2；base-9）：`"Cyberpsychology: Journal of Psychosocial Research on Cyberspace" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-17-B（实际执行，system2；base-9）：`"Cyberpsychology: Journal of Psychosocial Research on Cyberspace" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

AI 心理咨询、算法选择、人类使用实验属邻近研究；未发现模拟人类群体过程的合格线索。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://cyberpsychology.eu/article/view/40142
- https://cyberpsychology.eu/article/view/38282

### SSCI-018 · Digital Journalism

ISSN：2167-0811；旧表映射：DJ。结果：**本轮未发现合格线索**。

- EN-A-18-A（实际执行，system2；base-9）：`"Digital Journalism" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-18-B（实际执行，system2；base-9）：`"Digital Journalism" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

编辑室 AI / multi-agent proofreading 工作流及新闻室认识论研究未等同社会模拟；其他刊综述引用本刊不计命中。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/full/10.1080/21670811.2026.2640421
- https://bpb-us-e1.wpmucdn.com/sites.northwestern.edu/dist/4/9200/files/2026/09/7809-RUIQING-CAO.pdf

### SSCI-019 · Discourse & Communication

ISSN：1750-4813；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-19-A（实际执行，system2；base-10）：`"Discourse & Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-19-B（实际执行，system2；base-10）：`"Discourse & Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

Performance without understanding 等研究人机会话修复，不据 agent/participant 字词认定为多智能体社会模拟。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://journals.sagepub.com/doi/pdf/10.1177/17504813241271492

### SSCI-020 · Discourse Context & Media

ISSN：2211-6958；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-20-A（实际执行，system2；base-10）：`"Discourse, Context & Media" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-20-B（实际执行，system2；base-10）：`"Discourse, Context & Media" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

话语分析、跨刊文献和一般 LLM 综述未提供合格本刊归属。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.sciencedirect.com/science/article/abs/pii/S2772766126000121

### SSCI-021 · DISCOURSE & SOCIETY

ISSN：0957-9265；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-21-A（实际执行，system2；base-11）：`"Discourse & Society" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-21-B（实际执行，system2；base-11）：`"Discourse & Society" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

LLM 话语研究及社会学模拟的跨刊引用已区分；本轮未得到本刊合格线索。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.nature.com/articles/s41599-026-08832-2
- https://eprints.lancs.ac.uk/234778/1/author_accepted_manuscript_-DAS.pdf

### SSCI-022 · DISCOURSE STUDIES

ISSN：1461-4456；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-22-A（实际执行，system2；base-11）：`"Discourse Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-22-B（实际执行，system2；base-11）：`"Discourse Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

2019 discourse complexity 模型及一般会话/语言模型研究不满足当前社会模拟范围。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://publikationen.uni-tuebingen.de/xmlui/handle/10900/99854

### SSCI-023 · Environmental Communication-A Journal of Nature and Culture

ISSN：1752-4032；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-23-A（实际执行，system2；base-12）：`"Environmental Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-23-B（实际执行，system2；base-12）：`"Environmental Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

TELL ME、旧环境 ABM、环境科学综述及地学教育气候角色模拟来自其他刊或早于 2022，未计本刊。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/full/10.1080/10899995.2022.2066927
- https://www.tellmeproject.eu/node/392

### SSCI-024 · EUROPEAN JOURNAL OF COMMUNICATION

ISSN：0267-3231；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-24-A（实际执行，system2；base-12）：`"European Journal of Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-24-B（实际执行，system2；base-12）：`"European Journal of Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

旧 2020 聊天机器人论文与跨刊动态模型不计为 2022+ 本刊社会模拟。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://journals.sagepub.com/doi/pdf/10.1177/0267323120940908

### SSCI-025 · Feminist Media Studies

ISSN：1468-0777；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-25-A（实际执行，system2；base-13）：`"Feminist Media Studies" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-25-B（实际执行，system2；base-13）：`"Feminist Media Studies" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

数字色情化/生成式 AI 表征等邻近问题未证实多智能体或合成人类模拟，未计目标候选。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://blackfeminisms.com/llms-digital-pornotroping/

### SSCI-026 · Games and Culture

ISSN：1555-4120；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-26-A（实际执行，system2；base-13）：`"Games and Culture" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-26-B（实际执行，system2；base-13）：`"Games and Culture" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

较早游戏/文化涌现文、一般智能游戏系统与非本刊 LLM 结果未计本刊命中。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://jasss.soc.surrey.ac.uk/21/4/11.html

### SSCI-027 · HEALTH COMMUNICATION

ISSN：1041-0236；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-27-A（实际执行，system2；base-14）：`"Health Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-27-B（实际执行，system2；base-14）：`"Health Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

TELL ME 案例早于 2022；Frontiers/JMIR 健康生成式 AI 文章与 Health Communication 刊名不同，未混计。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.academia.edu/107967389/Uses_of_Agent_Based_Modeling_for_Health_Communication_the_TELL_ME_Case_Study
- https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2023.1129082/full

### SSCI-028 · HUMAN COMMUNICATION RESEARCH

ISSN：0360-3989；旧表映射：HCR。结果：**有2022+候选**。

- EN-A-28-A（实际执行，system2；base-14）：`"Human Communication Research" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-28-B（实际执行，system2；base-14）：`"Human Communication Research" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

组织社会媒体公共品 ABM 获本刊与作者稿双源确认，为主库 EN08 再发现；对话代理印象管理人类实验不混作社会模拟。

候选：DISC-ENA-005。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://academic.oup.com/hcr/article/50/1/108/7238453
- https://jeremydfoote.com/files/foote_motivations_2023.pdf

已有主库记录：EN08（included）。本次未再命中的已有记录不会被删除。

### SSCI-029 · IEEE TRANSACTIONS ON PROFESSIONAL COMMUNICATION

ISSN：0361-1434；旧表映射：无。结果：**有2022+候选**。

- EN-A-29-A（实际执行，system2；base-15）：`"IEEE Transactions on Professional Communication" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-29-B（实际执行，system2；base-15）：`"IEEE Transactions on Professional Communication" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

发现并核实 2023 Twitter 重复传播 ABM，为新直接候选。

候选：DISC-ENA-006。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://ieeexplore.ieee.org/document/10113460/
- https://pleger.github.io/papers/lopezAl-TPC2023.pdf

### SSCI-030 · Information Communication & Society

ISSN：1369-118X；旧表映射：ICS。结果：**有2022+候选**。

- EN-A-30-A（实际执行，system2；base-15）：`"Information, Communication & Society" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-30-B（实际执行，system2；base-15）：`"Information, Communication & Society" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

发现 2026 回音室 ABM 和生成式 AI 使用规范文章；均有本刊出版元数据，其中 ABM 为新直接候选。

候选：DISC-ENA-007、DISC-ENA-008。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://doi.org/10.1080/1369118X.2026.2695177
- https://durham-repository.worktribe.com/output/5825240
- https://chuecadelc.github.io/publication/echo-chambers
- https://www.tandfonline.com/doi/full/10.1080/1369118X.2026.2736810

### SSCI-031 · INFORMATION SOCIETY

ISSN：0197-2243；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-31-A（实际执行，system2；base-16）：`"The Information Society" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-31-B（实际执行，system2；base-16）：`"The Information Society" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

机器遗忘、AI agency 与跨刊 synthetic participants 综述未提供本刊合格社会模拟证据。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.tandfonline.com/doi/abs/10.1080/01972243.2026.2725353

### SSCI-032 · International Communication Gazette

ISSN：1748-0485；旧表映射：无。结果：**本轮未发现合格线索**。

- EN-A-32-A（实际执行，system2；base-16）：`"International Communication Gazette" ("agent-based" OR "agent based" OR "social simulation" OR "multi-agent" OR multiagent OR "computer simulation" OR "computational model")`
- EN-A-32-B（实际执行，system2；base-16）：`"International Communication Gazette" ("large language model" OR LLM OR "generative agent") (simulation OR synthetic OR participant OR agent)`

检索返回 2020 新闻流文章和跨刊 AI / 模拟论文；不作为本刊 2022+ 命中。

主要核对 URL（包括已剔除的噪声，不全是候选）：

- https://www.odycceus.eu/publications.html

## 证据与停止规则

本片到此冻结：32 刊均已执行两组查询；候选保留出版证据、类型和去重，不再扩展全文审计。4 个文章直接打开遇到 403 或不可访问跳转，已单独记载；这些文章的公开索引摘要或作者稿仍可支撑“候选线索”，不足以声称全文审读。下一阶段的授权数据库导出应另记状态，不能回填本片为 database_complete。

现稿旧 12 格设计与当前 2×3 设计的不一致可作为独立修正项；不让设计/代码审计改变本次逐刊公开 pass 的完成边界。

