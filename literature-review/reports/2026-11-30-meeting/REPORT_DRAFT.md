# 社会模拟的研究版图与传播学发表路径

## 基于2022年以来文献的梳理

汇报日期：2026年11月30日  
材料更新至：2026年11月29日  
版本：工作稿 v0.4

> 第1节沿用用户定稿；第2节按最新讨论整合进本主稿（可继续细节修订）。下一步进入第3节。[写作与续接指引](CONTINUATION_GUIDE.md)

## 0. 本次汇报要回答的问题

本次汇报围绕社会模拟的方法、研究问题与发表空间展开：社会模拟如何研究个体互动与集体现象，新闻传播学及其他学科怎样使用这些方法，不同发表共同体关注何种研究贡献。通过代表文献的比较，进一步讨论这一方法与当前研究的联系，以及论文定位所需要的理论和经验依据。

## 一、检索范围与材料基础

文献梳理聚焦**2022年以来的社会模拟及相关方法研究**。新闻传播学部分以SSCI／CSSCI期刊名录为框架，包括93本英文期刊和20本中文期刊，围绕社会模拟、基于主体的建模（ABM）、多智能体互动、生成式主体等方法寻找相关研究。在此基础上，沿着方法路线及代表文献的发表场所，向社会学、组织研究、经济与公共政策、计算机与人工智能等领域扩展。

## 二、社会模拟的总体图景

### 2.1 社会模拟的定义与主要建模方式

**社会模拟是通过构建并运行社会系统或社会过程的计算模型，开展虚拟实验与情景分析，以理解社会现象及其可能变化的一类研究方法**（Cioffi-Revilla，2017）。其研究范围涵盖个体、群体、组织与制度等不同层次，既可以模拟社会系统的整体变化，也可以表示行动者的行为与互动（Gilbert & Troitzsch，2005）。

随着计算社会科学的发展，社会模拟成为研究复杂社会系统的重要方法。通过将社会现象转化为可运行的计算模型，研究者能够分析个体行为与社会互动的动态过程、探索群体演化规律，并比较不同环境条件、制度安排与干预措施可能产生的结果（朴景华等，2025）。

**主要建模方式。** Gilbert与Troitzsch（2005）在《Simulation for the Social Scientist》中系统介绍了系统动力学、微观模拟、元胞自动机和多主体模型等方法。结合不同方法的建模特点，可归纳为以下几种常见方式：

| 建模方式 | 基本做法 | 主要适用情形 |
|---|---|---|
| **系统动力学**（System Dynamics，SD） | 通过存量、流量、反馈回路及时间延迟，描述社会系统中变量之间的动态关系 | 研究系统整体变化、反馈机制与长期演化趋势 |
| **基于主体的建模**（Agent-based Modeling，ABM） | 为个体、群体或组织设置异质属性与行为规则，通过主体之间以及主体与环境之间的互动，模拟宏观社会现象的形成 | 研究异质个体行为、社会互动与群体涌现机制 |
| **微观模拟**（Microsimulation） | 以个体或家庭等微观单位为基础，根据状态转移、统计模型或政策规则，推演个体状态及总体分布的变化 | 研究人口与个体状态变化、群体差异及政策的分配影响 |
| **其他模拟方式** | 包括以事件驱动系统状态变化的离散事件模拟、基于局部邻域规则的元胞自动机，以及结合多种方法的混合模拟 | 研究服务流程、空间变化、资源配置和跨系统动态过程 |

上述归纳服务于社会科学方法介绍，方法之间可以交叉、组合，属于**有文献依据的说明性分类**，并非互斥、穷尽的统一标准（Gilbert & Troitzsch，2005；Macal & North，2010）。

**案例：地铁票价上涨如何影响公众意见？** 假设某市拟将地铁起步价由3元上调至4元，引发支持、反对和观望等不同意见。研究者希望了解公众态度及讨论过程如何变化。不同方法可以这样展开：

- **系统动力学（SD）：** 将公众分为支持、反对、观望三类，设置初始比例和态度转变速率，建立媒体报道、公众关注与意见变化之间的反馈关系。模拟政策公布后30天的变化，比较政府及时解释与延迟回应两种情景，**得到不同条件下总体支持率、反对率的变化曲线**。
- **基于主体的建模（ABM）：** 创建1000名具有不同收入、出行频率、初始立场和社交关系的模拟用户，让他们每天接触信息、讨论并更新意见。比较同质群体交流与跨立场交流两种网络条件，**观察个体互动如何形成意见趋同、分化或极化，以及这些群体结果依赖哪些互动机制**。
- **微观模拟（Microsimulation）：** 根据调查数据构建1000名具有不同人口属性的模拟居民，依据各类人群的态度转变概率，推演票价调整或补贴政策后的意见变化，**得到不同收入、年龄和出行群体的支持率及态度转变分布**。
- **其他模拟方式：** 离散事件模拟可模拟公众意见提交、审核和政府回应的工作流程，分析处理时间及资源瓶颈；元胞自动机可将城市划分为空间网格，根据邻近区域意见状态的更新规则，**模拟不同立场在城市空间中的扩散与聚集**。

*注：以上为解释建模差别的假想研究，初始人数、条件与模型规则均为示意，未开展实际模拟。*

社会模拟可用于理论探索、机制解释、经验描述、预测与社会学习等不同目的。模型的构建与评价方式需要与其具体研究目的相匹配（Edmonds等，2019）。

### 2.2 大语言模型对社会模拟方法的拓展

传统社会模拟通常依靠研究者设定的行为规则、参数化模型或统计关系描述个体行为。大语言模型为主体提供了语言理解、角色扮演、情境推理和行为生成能力，使研究者能够模拟不同人群的行为反应，也能够构建具有记忆和持续互动能力的社会智能体（Gao等，2024；朴景华等，2025）。

Mou等（2026）在 *ACM Computing Surveys* 发表的综述 *From Individual to Society: A Survey on Social Simulation Driven by Large Language Model-based Agents* 中，依据模拟对象和研究目标，将LLM驱动的模拟划分为**个体模拟（Individual Simulation）、情境模拟（Scenario Simulation）和社会模拟（Society Simulation）**三个方向。

**主要研究方向与代表文献**

| 研究方向 | 主要做法与研究问题 | 代表研究及具体研究点 |
|---|---|---|
| **个体模拟**（Individual Simulation） | 依照个人画像、人口特征和情境信息生成态度、判断与行为反应，关注合成受访者与真实人类结果的对应关系 | **Argyle等（2023），*Political Analysis***：提出 *Silicon Sampling*，让GPT-3在不同人口背景条件下生成政治态度回答，检验其与真实受访者群体分布的一致性。**Ashokkumar等（2026），*Nature***：整理70项预注册调查实验，用LLM模拟受访者面对实验刺激的反应并预测处理效应，比较其与真实实验结果的对应程度。 |
| **情境模拟**（Scenario Simulation） | 在指定社会或任务情境中组织多个智能体进行角色扮演、协商、合作或竞争，关注交互和任务完成能力 | **Li等（2023），NeurIPS**：提出CAMEL，通过角色扮演与自动对话探索语言智能体的合作及任务完成。**Zhou等（2024），ICLR**：提出SOTOPIA，在多种社交情境中模拟智能体和人类的互动，评价其社会智能、交往表现与目标完成能力。 |
| **社会模拟**（Society Simulation） | 构建具有差异化属性和社会关系的智能体群体，通过持续互动与环境反馈，研究群体行为和社会系统演化 | **Park等（2023），ACM UIST**：提出Generative Agents，将记忆、反思和规划整合进智能体，在25个角色组成的虚拟小镇中模拟日常活动与社交互动。**Ghaffarzadegan等（2024），*System Dynamics Review***：提出生成式主体建模（GABM），通过LLM生成办公室成员对着装的选择，演示群体规范如何扩散。**Chuang等（2024），NAACL Findings**：构建LLM主体网络开展意见演化模拟，发现模型自身的准确性偏好容易推动共识，而引入确认偏误后出现意见分化。 |

*分类来源：Mou等（2026）。合成受访者侧重个体反应，情境模拟侧重具体场景的多主体协作，社会模拟侧重社会互动及群体演化；三类并非严格互斥。*

大模型还可辅助模型开发、规则构建与分析，或与传统模拟方法结合。这些属于**跨越上述研究方向的技术实现方式**，不作为与三种模拟对象并列的第四类（Ghaffarzadegan等，2024）。

**近期研究进一步关注的议题**包括：个体模拟与真实人群反应的一致性、语言智能体的记忆和持续互动能力、群体结果的生成机制，以及提示词、模型固有偏好和实验设定对结果的影响（Argyle等，2023；Park等，2023；Chuang等，2024；Larooij & Törnberg，2025）。

### 2.3 主要学科应用与研究问题

社会模拟具有跨学科的应用基础。经济学、社会学、心理学、公共政策、新闻传播学及计算机科学等领域，围绕各自的理论问题使用计算模拟方法，研究个体行为、群体互动、组织运行与社会系统演化。

| 学科或领域 | 主要关注的问题 | 代表研究与发表场所 |
|---|---|---|
| **经济学与金融学** | 市场运行、宏观经济波动、金融风险，以及异质个体行为产生的经济结果 | **Axtell与Farmer（2025）**综述ABM在经济与金融领域的应用，涵盖市场、劳动力、宏观经济等，发表于 *Journal of Economic Literature*。 |
| **社会学** | 个体行为与社会结构的关系、群体分化、社会不平等的形成和维持 | **Goldhaber等（2023）**通过模拟教师离职、流动和招聘，分析教师质量差距的形成，发表于 *Social Science Research*。 |
| **心理学，尤其社会心理学** | 社会影响、群体决策、集体记忆，以及群体状态的持续与改变 | **Sznajd-Weron等（2024）**利用主体模型讨论社会滞后现象，解释外部条件变化后群体状态为何仍可能持续，发表于 *Perspectives on Psychological Science*。 |
| **公共政策与公共管理** | 政策调整对不同群体的影响、分配后果与方案评估 | **Toder（2024）**梳理微观模拟在美国税收政策制定中的应用，发表于 *International Journal of Microsimulation*。 |
| **新闻传播学** | 意见形成、社会影响、媒介使用、组织传播及传播过程中的集体结果 | **Foote等（2024）**用ABM研究企业社交媒体的使用动机和使用过程，发表于 *Human Communication Research*；**Pogson与Nicholls（2024）**模拟观点多样性、新信息和少数群体对意见形成的影响，发表于 *Computational Communication Research*。 |
| **计算机、人工智能与人机交互** | 智能体架构、记忆与决策、社会交互能力、模拟环境与评测方法 | **Park等（2023）**的Generative Agents发表于ACM UIST；**Zhou等（2024）**的SOTOPIA发表于ICLR。 |

不同学科的研究侧重有所差异：经济学与社会学重视微观行为和宏观结构之间的关系，心理学关注决策与社会影响，公共政策侧重条件情景和分配后果，计算机与人工智能领域则推动行为生成、系统架构和评价工具发展。

**新闻传播学已有明确的社会模拟研究传统。** *Communication Methods and Measures* 在2021年组织了主体建模专题，讨论意义形成、政治讨论、信息扩散、媒介使用与社会影响等问题，强调通过计算模型将传播理论形式化并探索传播现象的生成机制（Waldherr、Hilbert & González-Bailón，2021）。

## 3. 社会模拟在新闻传播研究中的位置

<!-- 待逐节起草。 -->

### 3.1 传播理论与互动机制

### 3.2 经验材料与主体模型的结合

### 3.3 生成式主体、合成参与者与方法评价

### 3.4 中文研究与发表先例

## 4. 发表共同体与期刊定位

<!-- 待逐节起草；官方简介入口与既有期刊表已保存在指引中。 -->

### 4.1 社会模拟与计算方法共同体

### 4.2 新闻传播理论与应用期刊

### 4.3 方法、测量与跨学科期刊

### 4.4 官方定位、发表先例与本研究适配条件

## 5. 核心文献清单与代表研究

<!-- 数量与名单待讨论；约15篇核心、4—6篇重点仅为暂定规划。 -->

### 5.1 核心文献选择标准

### 5.2 按阅读功能组织的核心总表

### 5.3 重点论文导读

### 5.4 文献之间的联系、差异与启发

## 6. 社会模拟中的“人”

<!-- 待结合研究目的与资料角色起草。 -->

### 6.1 真人参与、经验依据与人类研究对象

### 6.2 不同研究主张对应的证据

### 6.3 对当前项目的启示

## 7. 本研究定位与待讨论问题

<!-- 当前主研究：身份显著性2 × 网络结构3。依据真实项目资料起草。 -->

### 7.1 当前研究在方法地图中的位置

### 7.2 目标贡献与现有证据

### 7.3 下一步优先事项

## 附录A：核心文献逐篇阅读卡

<!-- 待随核心清单逐篇填入；模板见指引第5节。 -->

## 附录B：完整期刊定位与投稿评估表

<!-- 待结合官方定位和正式先例整理；收录／分区／院系等级按体系与年份分别登记。 -->

## 附录C：检索记录、覆盖边界与参考来源

### C.1 检索与覆盖材料

- [11月30日检索收尾报告](../../coverage-sprint-2026-11-29/REPORT_FOR_2026-11-30.md)
- [113刊当前分层覆盖表](../../coverage-sprint-2026-11-29/closing/coverage_113_with_tails.csv)
- [中文20刊末端记录](../../coverage-sprint-2026-11-29/closing/tails/chinese_tail_audit.csv)
- [领域代表文献与阅读范围](../../data/social_simulation_field_sources.csv)
- [59项方法证据表](../../coverage-sprint-2026-11-29/closing/method_evidence_59.csv)
- [按用途分组的期刊表](../../coverage-sprint-2026-11-29/closing/journals/JOURNAL_PRIORITIES_BY_USE.md)

### C.2 覆盖边界

<!-- 在需要时从当前收尾材料摘录，保持正文简洁。 -->

### C.3 正文参考文献

**社会模拟定义与方法**

- Cioffi-Revilla, C.（2017）. *Introduction to Computational Social Science: Principles and Applications*. Springer. https://link.springer.com/book/10.1007/978-3-319-50131-4
- Gilbert, N., & Troitzsch, K. G.（2005）. *Simulation for the Social Scientist* (2nd ed.). Open University Press. https://cress.soc.surrey.ac.uk/s4ss/S4SS-sample-chapter.pdf
- Macal, C. M., & North, M. J.（2010）. *Tutorial on Agent-Based Modelling and Simulation*. *Journal of Simulation*. https://doi.org/10.1057/jos.2010.3
- Edmonds, B., et al.（2019）. *Different Modelling Purposes*. *JASSS*, 22(3), 6. https://www.jasss.org/22/3/6.html
- 朴景华等（2025）。《大型社会模拟器：前沿与展望》。《系统仿真学报》，37(7)，1770–1790。DOI：10.16182/j.issn1004731x.joss.25-0135

**大模型与社会模拟**

- Mou, X., et al.（2026）. *From Individual to Society: A Survey on Social Simulation Driven by Large Language Model-based Agents*. *ACM Computing Surveys*. https://doi.org/10.1145/3800683
- Argyle, L. P., et al.（2023）. *Out of One, Many: Using Language Models to Simulate Human Samples*. *Political Analysis*. https://doi.org/10.1017/PAN.2023.2
- Ashokkumar, A., et al.（2026）. *Large Language Models Can Predict the Results of Social Science Experiments*. *Nature*. https://www.nature.com/articles/s41586-026-10742-x
- Li, G., et al.（2023）. *CAMEL: Communicative Agents for “Mind” Exploration of Large Language Model Society*. NeurIPS. https://proceedings.neurips.cc/paper/2023/hash/a3621ee907def47c1b952ade25c67698-Abstract-Conference.html
- Zhou, X., et al.（2024）. *SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents*. ICLR. https://proceedings.iclr.cc/paper_files/paper/2024/hash/b3075b88e583a0e98d8b24338a613060-Abstract-Conference.html
- Park, J. S., et al.（2023）. *Generative Agents: Interactive Simulacra of Human Behavior*. UIST. https://doi.org/10.1145/3586183.3606763
- Ghaffarzadegan, N., et al.（2024）. *Generative Agent-based Modeling: An Introduction and Tutorial*. *System Dynamics Review*. https://doi.org/10.1002/sdr.1761
- Chuang, Y.-S., et al.（2024）. *Simulating Opinion Dynamics with Networks of LLM-based Agents*. Findings of NAACL. https://aclanthology.org/2024.findings-naacl.211/
- Gao, C., et al.（2024）. *Large Language Models Empowered Agent-Based Modeling and Simulation: A Survey and Perspectives*. *Humanities and Social Sciences Communications*. https://www.nature.com/articles/s41599-024-03611-3
- Larooij, M., & Törnberg, P.（2025年在线／2026年卷期）. *Validation is the Central Challenge for Generative Social Simulation*. *Artificial Intelligence Review*. https://doi.org/10.1007/s10462-025-11412-6

**跨学科应用与传播学入口**

- Axtell, R. L., & Farmer, J. D.（2025）. *Agent-Based Modeling in Economics and Finance: Past, Present, and Future*. *Journal of Economic Literature*. https://doi.org/10.1257/jel.20221319
- Goldhaber, D., et al.（2023）. *How Did It Get This Way? Disentangling the Sources of Teacher Quality Gaps Through Agent-Based Modeling*. *Social Science Research*. https://doi.org/10.1016/j.ssresearch.2023.102941
- Sznajd-Weron, K., et al.（2024）. *Toward Understanding of the Social Hysteresis: Insights From Agent-Based Modeling*. *Perspectives on Psychological Science*. https://doi.org/10.1177/17456916231195361
- Toder, E.（2024）. *The Use of Microsimulation Models to Inform US Tax Policymaking*. *International Journal of Microsimulation*. https://microsimulation.pub/articles/00314
- Foote, J., et al.（2024）. *Motivations to Use Multifunctional Public Goods in Organizations*. *Human Communication Research*. https://doi.org/10.1093/hcr/hqad029
- Pogson, M., & Nicholls, T.（2024）. *Agent-Based Modeling of Diversity, New Information and Minority Groups in Opinion Formation*. *Computational Communication Research*. https://doi.org/10.5117/CCR2024.1.3.POGS
- Waldherr, A., Hilbert, M., & González-Bailón, S.（2021）. *Worlds of Agents: Prospects of Agent-Based Modeling for Communication Research*. *Communication Methods and Measures*. https://doi.org/10.1080/19312458.2021.1986478

### C.4 方法论讨论记录

- [涌现、模型设定与理论验证：完整讨论笔记](EMERGENCE_AND_VALIDATION_DISCUSSION_2026-11-29.md)。用于后续第6节的机制解释、条件设定、结果验证与研究证据讨论；与第2节正文分开保存。
