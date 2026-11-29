# 社会模拟的研究版图与传播学发表路径

## 基于2022年以来文献的梳理

汇报日期：2026年11月30日  
材料更新至：2026年11月29日  
版本：工作稿 v0.7.3（5.1四篇完整英文摘要及中文全文翻译；第三节精简与完整文献索引）

> 第1节沿用用户定稿；第2节保留既有文字并加入概念图；第3节为四类研究进展与20篇代表研究，完整136篇文献清单另见四类子页，第5节为24篇LLM多智能体逐篇讨论，5.1已结合精读更新为展示稿。第7节沿用实际发布N500结果。[写作与续接指引](CONTINUATION_GUIDE.md)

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

![不同建模传统的典型认识路径](figures/simulation_method_comparison.svg)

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

![LLM相关社会模拟的三个层次](figures/llm_simulation_levels.svg)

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

## 三、2022—2026年社会模拟研究的主要进展

依据研究目的与知识贡献，将社会模拟研究划分为四类。经过文献检索、筛选与分类，纳入136篇主体研究。

![社会模拟研究的总体框架](figures/social_simulation_framework.svg)

四类研究分别纳入50、24、17和45篇主体文献，基于464条工作记录形成。完整分类及证据见[四类逐篇分类总表](SCREENING_FOUR_PATHS_2026-11-29.csv)。以下每类选取五篇代表研究，完整清单另见各类文献索引。第五节专题展开24篇LLM多智能体研究。

### 3.1 社会现象的理论建模与机制解释

**50篇主体文献**

社会模拟通过将社会理论转化为可运行的模型，考察不同社会机制及其作用条件，解释社会现象的形成与变化。近年来的研究主要体现出三个方面的进展：

- **从单一机制走向竞争性机制解释。** 研究者比较社会认同、网络结构、选择性接触、意见表达等机制及其交互作用，考察相同社会现象背后的不同形成路径。
- **模拟与经验研究相互推进。** 利用真人实验、访谈等经验资料构建和检验理论模型，同时通过模拟发现新的理论命题与经验研究问题。
- **从规则主体走向生成式主体。** 大语言模型将自然语言表达、记忆、情境理解和行为决策纳入社会互动过程，拓展了意见演化、社会规范与集体行为研究。

**代表性研究**

| 论文 | 发表载体 | 研究方法 | 核心发现与贡献 |
|---|---|---|---|
| [Steiglechner等（2023）](https://doi.org/10.1098/rsif.2023.0372)：社会认同偏向与网络聚类 | Journal of the Royal Society Interface | ABM、贝叶斯意见更新 | 社会认同偏向在随机网络中阻碍共识，在高聚类网络中却可能促进共识，揭示理论机制的结构条件 |
| [Deffuant（2023）](https://doi.org/10.18564/jasss.5196)：意见动力学与认知偏误 | JASSS | 意见动力学、数学推导、真人实验 | 通过模拟发现自我评价与他人评价中的认知偏向，并进一步开展经验检验 |
| [Foote等（2024）](https://doi.org/10.1093/hcr/hqad029)：企业社交媒体使用 | Human Communication Research | 访谈、公共品理论、ABM | 将组织传播理论转化为行为规则，解释不同媒介功能的互补性及集体使用机制 |
| [Sohn（2025）](https://doi.org/10.1177/00936502251362278)：无说服条件下的意见极化 | Communication Research | 态度形成与沉默螺旋ABM | 公开意见可以发生明显分化，而私人态度仍保持相对温和，揭示极化的替代性解释 |
| [Ashery等（2025）](https://doi.org/10.1126/sciadv.adu9368)：LLM群体的社会规范与集体偏向 | Science Advances | LLM多智能体协调博弈 | 局部社会互动可以形成集体规范与偏向，即使孤立主体未表现出显著偏向 |

**核心问题：社会现象为什么发生？社会模拟如何帮助研究者发现、比较和发展理论机制？**

[完整文献索引：理论建模与机制解释（50篇）](literature_index/01_THEORY_AND_MECHANISM.md)

LLM多智能体互动与群体演化研究将在第五节作为专题进一步展开。

---

### 3.2 社会系统的动态模拟与政策评估

**24篇主体文献**

社会模拟被广泛用于描述具体社会系统的运行过程、预测不同情景下的发展趋势，以及比较制度安排和政策干预的潜在后果。

这一方向涉及系统动力学、微观模拟、离散事件模拟、主体建模等不同方法，主要形成三个研究重点：

- **社会系统的描述与重现。** 利用现实资料构建人口、组织、城市及社会系统模型，理解其动态变化。
- **情景推演与政策评估。** 比较不同政策、资源配置与外部冲击条件下的社会后果，识别反馈机制与非线性效应。
- **参与式建模与社会学习。** 将社会模拟作为利益相关者共同认识复杂问题、讨论治理方案和形成决策的工具。

**代表性研究**

| 论文 | 发表载体 | 研究方法 | 核心发现与贡献 |
|---|---|---|---|
| [Marçal等（2023）](https://doi.org/10.1002/sdr.1746)：低收入住房市场的动态反馈 | System Dynamics Review | 系统动力学 | 将租金支付、驱逐、住房流动与无家可归过程纳入反馈系统，用于比较疫情期间的住房政策 |
| [Singham等（2023）](https://doi.org/10.1371/journal.pone.0284336)：无家可归人口的住房援助 | PLOS ONE | 离散事件模拟 | 比较住房资源配置方案，揭示长期住房投资与初期庇护供给的作用 |
| [赵汗青等（2024）](https://cjjc.ruc.edu.cn/CN/Y2024/V46/I5/133)：疫情信息怎样影响疫情演化 | 国际新闻界 | 人工社会、计算实验 | 揭示疫情信息传播与医疗资源、防控措施之间的交互及非线性效应 |
| [Propp等（2025）](https://doi.org/10.18564/jasss.5591)：健康、收入与就业的动态模拟 | JASSS | 动态微观模拟 | 通过逐年追踪个体健康、就业和经济状态，分析医疗融资政策的长期后果 |
| [Biré等（2025）](https://doi.org/10.18564/jasss.5617)：灌溉系统废物治理 | JASSS | ABM、参与式模拟游戏 | 将计算模型转化为农民和村庄管理者共同讨论公共资源治理的工具 |

**核心问题：社会系统如何运行和演化？不同政策或干预条件会产生怎样的社会后果？**

[完整文献索引：社会系统动态模拟与政策评估（24篇）](literature_index/02_SYSTEM_AND_POLICY.md)

---

### 3.3 人类行为与社会情境模拟

**17篇主体文献**

生成式人工智能拓展了计算模型对人类态度、判断、选择及社会交往行为的模拟能力。相关研究逐渐从考察模型回答是否与人类相似，转向研究模型能否再现群体差异、统计关系、社会科学实验效应及具体互动过程。

主要包括：

- **个体态度与行为模拟。** 考察计算主体对人类判断、价值观、态度与行为选择的表征能力。
- **社会调查与实验模拟。** 利用合成受访者开展民意模拟、问卷调查、实验复现及处理效应预测。
- **人际互动与社会情境模拟。** 在具体社会情境中模拟信任、说服、合作与协商等人际交往过程。

**代表性研究**

| 论文 | 发表载体 | 研究方法 | 核心发现与贡献 |
|---|---|---|---|
| [Argyle等（2023）](https://doi.org/10.1017/pan.2023.2)：硅基样本 | Political Analysis | LLM人口属性条件化、真人调查比较 | 提出硅基抽样与算法保真度，探索利用LLM模拟不同人口群体的政治态度 |
| [Bisbee等（2024）](https://doi.org/10.1017/pan.2024.5)：合成调查的统计推断风险 | Political Analysis | 合成受访者与真实调查比较 | 合成样本的均值可能接近真人样本，但方差、变量关系及跨时间稳定性仍存在差异 |
| [Xie等（2024）](https://proceedings.neurips.cc/paper_files/paper/2024/hash/1cb57fcf7ff3f6d37eebae5becc9ea6d-Abstract-Conference.html)：LLM能否模拟人类信任行为 | NeurIPS | 信任博弈、真人实验比较 | LLM能够复现部分人类信任行为的方向性规律，但行为效应幅度存在差异 |
| [Markowitz与Levine（2025）](https://doi.org/10.1093/joc/jqaf034)：AI角色的欺骗判断 | Journal of Communication | 12项研究、AI persona、历史真人实验比较 | AI角色在不同情境中表现出真假判断偏向，揭示总体准确率与条件化行为之间的差别 |
| [Ashokkumar等（2026）](https://doi.org/10.1038/s41586-026-10742-x)：LLM预测社会科学实验结果 | Nature | 70项调查实验、469个处理效应比较 | LLM能够预测部分社会科学实验效应，但系统性高估效应大小 |

**核心问题：计算主体能够在多大程度上模拟人类行为？这种模拟可以承担哪些社会科学研究任务？**

[完整文献索引：人类行为与社会情境模拟（17篇）](literature_index/03_HUMAN_BEHAVIOR.md)

---

### 3.4 社会模拟的建模方法与有效性

**45篇主体文献**

随着社会模拟的应用范围不断扩大，研究者开始更加系统地关注理论如何转化为计算模型、经验资料如何约束模拟过程，以及模拟结果能够支持怎样的科学解释。

相关研究主要围绕四个方面展开：

- **理论转译与模型构建：** 社会理论如何转化为主体行为规则、互动机制与系统结构。
- **经验驱动与参数校准：** 如何利用实际资料确定模型构件、估计行为参数及比较竞争性模型。
- **模型检验与经验效度：** 如何评价微观行为、互动过程及宏观结果与真实社会的对应关系。
- **可复现性与研究规范：** 如何完整报告模型设定、实验条件、数据来源及验证过程。

**代表性研究**

| 论文 | 发表载体 | 研究方法 | 核心发现与贡献 |
|---|---|---|---|
| [Epstein（2023）](https://doi.org/10.18564/jasss.5083)：逆向生成式社会科学 | JASSS | 逆向建模、进化计算 | 从待解释的宏观现象出发，搜索能够生成该现象的不同微观行为规则 |
| [Banisch与Shamon（2024）](https://doi.org/10.18564/jasss.5305)：利用调查实验验证意见动力学 | JASSS | 调查实验、ABM、微观与宏观比较 | 将真人论据接触后的意见变化与群体分布共同纳入模型校准和检验 |
| [Wijermans等（2026）](https://doi.org/10.18564/jasss.6211)：THEMP建模方法 | JASSS | 理论与经验结合的建模框架 | 区分经验资料在模型构件选择与参数赋值中的作用，建立更系统的理论建模流程 |
| [Renzini（2026）](https://doi.org/10.18564/jasss.6393)：ABM参数可识别性 | JASSS | 贝叶斯推断、合成数据实验 | 即使模型能够较好拟合观测轨迹，部分参数仍可能难以准确识别，揭示拟合与机制识别的区别 |
| [Tomašević等（2026）](https://doi.org/10.1140/epjds/s13688-026-00674-x)：生成式论坛的经验验证 | EPJ Data Science | LLM多智能体、真实论坛数据比较 | 模拟论坛与真实论坛在总体活动规模上可能接近，但在参与集中度、网络结构和内容特征上存在差异 |

**核心问题：社会模拟如何获得可信的理论解释力与经验有效性？**

[完整文献索引：建模方法与有效性（45篇）](literature_index/04_METHOD_AND_VALIDATION.md)

---

### 3.5 小结：社会模拟的四种研究目的

| 研究方向 | 主要解决的问题 | 社会模拟承担的角色 |
|---|---|---|
| 理论建模与机制解释 | 社会现象为什么发生？ | 理论探索与机制解释工具 |
| 社会系统动态模拟与政策评估 | 社会系统如何变化？干预会带来什么后果？ | 系统认识与决策支持工具 |
| 人类行为与社会情境模拟 | 计算主体能够模拟哪些人类行为？ | 行为表征与社会科学实验工具 |
| 建模方法与有效性 | 如何建立可信的社会模拟？ | 方法论研究对象 |

生成式人工智能的引入，使社会模拟能够更加丰富地表示人类语言、认知决策与社会交往行为，也推动研究者重新思考理论机制、经验有效性与模型设定之间的关系。

其中，**LLM多智能体互动与群体演化**尤其值得关注：它延续了传统社会模拟对于社会影响、群体行为和宏观演化的研究，同时将信息生成、传播内容、意见表达与社会关系纳入更加具体的互动过程。

## 四、不同发表共同体关注怎样的研究贡献？

同一种计算模拟方法能够进入不同学科，但各学科关注的核心问题、研究证据和理论贡献有所区别。现有正式发表先例表明，社会模拟既可以服务于传播理论研究，也可以作为社会系统、行为表征与方法有效性的研究对象。

| 发表共同体与代表期刊／会议 | 主要关注的贡献 | 已有研究先例与研究问题 |
|---|---|---|
| **社会模拟与计算社会科学**：*Journal of Artificial Societies and Social Simulation*（JASSS）、*Computational and Mathematical Organization Theory*（CMOT） | 将社会理论转化为可运行的行为与互动机制，解释集体现象形成的条件；关注参数、模型结构与验证 | Betz（2022）用自然语言多主体模型研究论辩中的意见演变；GPLab（2026）将生成式主体与政策模拟子系统结合；THEMP（2026）讨论理论与经验资料如何进入模拟建构 |
| **传播理论与传播过程**：*Communication Research*、*Human Communication Research*、*Journal of Communication* | 推进传播学问题的解释：社会影响、信息扩散、媒介使用、私人态度与公开表达等 | Foote等（2024，HCR）以ABM考察企业社交媒体功能与持续使用；*Communication Research*（2025）模拟私人态度与公开意见的分化；*Journal of Communication*（2023）比较广播与网络同伴扩散 |
| **计算传播研究**：*Computational Communication Research*（CCR）、*Information, Communication & Society*、*Media and Communication* | 利用计算模型研究意见形成、信息传播、社会网络及平台环境中的传播机制 | Pogson与Nicholls（2024，CCR）考察新信息、意见多样性与少数群体；*Information, Communication & Society*（2026）讨论过滤机制与网络结构对回音室形成的影响；*Media and Communication*（2025）结合推文分析与反事实ABM |
| **研究方法与行为效度**：*Political Analysis*、*Communication Methods and Measures*、*EPJ Data Science* | 合成行为与真人资料如何对应；模型评价、测量、复现及经验比较能支持何种结论 | Bisbee等（2024，*Political Analysis*）比较硅基调查与真人调查；Tomašević等（2026，*EPJ Data Science*）比较模拟论坛与真实社区的活动、网络和内容分布 |
| **人工智能、NLP与跨学科研究**：UIST、NAACL、ICLR、*Nature Communications* | 智能体架构、语言互动与群体行为的生成机制；受控实验如何分离模型偏向及互动效应 | Park等（2023，UIST）提出Generative Agents；Chuang等（2024，NAACL）研究意见演化中的确认偏误；Brockers等（2026，*Nature Communications*）区分模型自身偏向与交互效应 |
| **中文新闻传播学**：《国际新闻界》《新闻界》《新闻与传播评论》等 | 将计算实验、传播理论与中国媒介环境或具体传播问题联系起来 | 《国际新闻界》（2024）用计算实验讨论疫情信息与疫情过程；《新闻界》（2022）综述计算传播学仿真范式；《新闻与传播评论》（2026）研究竞争传播环境和意见互动阈值下的集体把关 |

*说明：上述表格是根据既有正式发表先例与期刊定位归纳的**贡献路径**，不是期刊之间的水平排序、录用概率或统一投稿规范。部分2025—2026年传播学实例当前只取得摘要或方法概览，具体机制细节待全文核对。*

### 4.1 对新闻传播学而言，怎样形成理论贡献？

同样研究意见演化，计算机研究可以重点评价语言智能体的交互能力；社会模拟研究可以重点解释哪一种微观机制生成宏观意见结构；传播学研究进一步要求明确传播对象与理论关系，例如**信息如何接触、主体如何回应、哪些意见获得表达与可见性，以及这些过程怎样影响群体讨论**。

传播学既有先例展示了不同路径：Foote等（2024）将组织传播问题转化为主体行为规则；*Communication Research*（2025）将私人态度与公开表达加以区分；*Journal of Communication*（2023）把传播扩散机制与真实平台资料联系起来。它们体现出从传播概念、互动规则到社会结果的解释链条。

### 4.2 真实资料在模拟研究中承担不同任务

| 资料用途 | 研究者怎样使用 | 这种证据能够支持什么 |
|---|---|---|
| **理论与规则建构** | 访谈、既有研究或行为实验帮助确定主体规则和模型构件 | 说明模型假设具有理论或经验来源，例如Foote等（2024）使用组织访谈辅助构模 |
| **主体初始化与参数校准** | 使用人口资料、调查、平台记录确定初态、异质性或行为参数 | 建立与特定研究对象的对应关系；例如GPLab（2026）使用CGSS资料初始化部分主体 |
| **模型结果比较** | 把模拟活动、态度分布、网络特征或文本输出与现实材料逐项对照 | 识别哪些维度匹配、哪些维度偏离；例如Tomašević等（2026）的论坛比较 |
| **独立机制与预测检验** | 使用未参与构模或校准的任务、时段、人群或外部实验评估特定主张 | 提高模型对于相应真实行为或社会过程的证据力度，具体取决于评价目标和资料独立性 |

研究者应当清楚交代数据发挥的具体作用。模型与既有资料吻合能够提供证据，但机制在现实中是否成立，需要根据研究目的进一步评价。

### 4.3 对当前研究的期刊定位

- **JASSS**：适合围绕社会模拟的理论假设、微观规则、受控条件与群体结果组织解释。
- **CCR**：适合突出传播过程，包括信息曝光、私人意见更新、公开表达与传播网络的作用。
- **Communication Research / HCR / JoC**：适合以明确的传播理论问题为中心，提出能够检验的机制判断。
- **CMM / EPJ Data Science 等**：若主要贡献是方法评价、测量有效性或现实系统对照，需要单独提供对应的评价证据。

详细期刊依据：[13本期刊按用途分组及证据](../../coverage-sprint-2026-11-29/closing/journals/JOURNAL_PRIORITIES_BY_USE.md)。现有先例只证明相应研究路径曾得到发表，具体选刊还取决于研究的理论贡献与证据范围。

## 五、LLM多智能体互动与群体演化：24篇重点研究

重点对读：主体行为如何生成、互动如何组织、群体结果如何演化、模型偏向如何与社会影响区分、模拟过程如何与经验资料建立联系。以下是逐篇讨论材料，按贡献主题排序，非引用网络或唯一历史分期。

### 5.1 生成式主体与人工社会

LLM进入社会模拟，首先改变了主体行为的表示方式：主体可以生成自然语言表达，并根据角色、情境、既有经历和社会反馈作出行动。以下四篇研究分别从社区原型、意见动力学、智能体架构和生成式ABM展开。

<details>

<summary><strong>01｜Park 等（2022）· Social Simulacra｜UIST</strong></summary>

**[Social Simulacra: Creating Populated Prototypes for Social Computing Systems](https://doi.org/10.1145/3526113.3545616)** · UIST 2022

| 文章信息 | 内容 |
|---|---|
| **作者** | Joon Sung Park; Lindsay Popowski; Carrie J. Cai; Meredith Ringel Morris; Percy Liang; Michael S. Bernstein |
| **发表年份** | 2022 |
| **发表期刊／会议** | Proceedings of the 35th Annual ACM Symposium on User Interface Software and Technology |
| **卷期／页码** | Pages 1-18 |
| **发表日期** | published-online: 2022-10-28; published-print: 2022-10-29 |
| **DOI** | [10.1145/3526113.3545616](https://doi.org/10.1145/3526113.3545616) |
| **摘要版本** | 正式出版版本（Stanford 托管的 UIST 正式 PDF） |
| **摘要来源** | [https://hci.stanford.edu/publications/2022/Park_SocialSimulacra_UIST22.pdf](https://hci.stanford.edu/publications/2022/Park_SocialSimulacra_UIST22.pdf) |

**Abstract（英文原文）**

Social computing prototypes probe the social behaviors that may arise in an envisioned system design. This prototyping practice is currently limited to recruiting small groups of people. Unfortunately, many challenges do not arise until a system is populated at a larger scale. Can a designer understand how a social system might behave when populated, and make adjustments to the design before the system falls prey to such challenges? We introduce social simulacra, a prototyping technique that generates a breadth of realistic social interactions that may emerge when a social computing system is populated. Social simulacra take as input the designer’s description of a community’s design—goal, rules, and member personas—and produce as output an instance of that design with simulated behavior, including posts, replies, and anti-social behaviors. We demonstrate that social simulacra shift the behaviors that they generate appropriately in response to design changes, and that they enable exploration of “what if?” scenarios where community members or moderators intervene. To power social simulacra, we contribute techniques for prompting a large language model to generate thousands of distinct community members and their social interactions with each other; these techniques are enabled by the observation that large language models’ training data already includes a wide variety of positive and negative behavior on social media platforms. In evaluations, we show that participants are often unable to distinguish social simulacra from actual community behavior and that social computing designers successfully refine their social computing designs when using social simulacra.

**摘要（中文全文翻译）**

社会计算系统的原型旨在探索预期系统设计中可能出现的社会行为。目前，这种原型设计实践仅限于招募小规模人群。然而，许多挑战只有在系统拥有较大规模的用户群体之后才会出现。设计者能否了解一个社会系统在有用户参与时可能如何运行，并在系统陷入这些困境之前调整设计？我们提出社会拟像（social simulacra），这是一种原型设计技术，能够生成社会计算系统有用户参与后可能涌现的多种逼真的社会互动。社会拟像以设计者对社区设计的描述——目标、规则和成员画像——为输入，输出包含模拟行为的该设计的具体实例，其中包括帖子、回复和反社会行为。我们证明，社会拟像能够根据设计变化恰当地调整其生成的行为，并支持探索社区成员或版主采取干预措施的“如果……会怎样？”（what if?）情景。为了实现社会拟像，我们提出了通过提示大语言模型生成数千名不同的社区成员及其相互间社会互动的技术；这些技术之所以可行，是因为我们观察到，大语言模型的训练数据已经包含社交媒体平台上多种多样的积极与消极行为。在评估中，我们发现参与者往往无法区分社会拟像与真实社区行为，社会计算系统的设计者也能够借助社会拟像成功改进其系统设计。

**研究问题：** 社交平台上线之前，设计者能否借助生成式模型观察社区可能出现的讨论、规范冲突与不良互动？

**研究设计：**

- 根据社区描述、规则与虚构用户画像，生成社区帖子及回复。
- **WhatIf**：改变一项社区条件，重新生成可能的讨论；**Multiverse**：生成同一情境下的不同可能结果。
- 真实性评价：50个真实Reddit社区、200位评价者，四组各50人，完成真假讨论的辨别任务；另邀请16位社区设计者进行使用研究。

![SimReddit生成讨论的真实性评价](figures/sec5_1_social_simulacra.svg)

**核心发现：** 完整模型生成的讨论被误认成真实讨论的比例为41%，众包写作为32%；移除社区描述后为21%。使用研究中，16位社区设计者有15位修改了原设计。

**学术贡献：** 将生成式模型用于社会计算系统的设计与情景探索。研究者可以在平台正式运行之前，考察社区规则、角色与互动方式可能带来的社会后果。

**讨论：** 生成讨论的可置信性与真实社会过程的预测准确性是两种评价目标。

原文图表：[Fig.4–5（WhatIf / Multiverse）、Table 1、§6 使用研究](https://hci.stanford.edu/publications/2022/Park_SocialSimulacra_UIST22.pdf)。Table 1的无persona组为34%，正文写33%，图按表格重绘；误认率不是预测准确率。

</details>

<details>

<summary><strong>02｜Betz（2022）· 自然语言多主体意见动力学｜JASSS</strong></summary>

**[Natural-Language Multi-Agent Simulations of Argumentative Opinion Dynamics](https://www.jasss.org/25/1/2.html)** · JASSS

| 文章信息 | 内容 |
|---|---|
| **作者** | Gregor Betz |
| **发表年份** | 2022 |
| **发表期刊／会议** | Journal of Artificial Societies and Social Simulation |
| **卷期／页码** | Volume 25; Issue 1; Article 2 |
| **发表日期** | Published: 2022-01-31 |
| **DOI** | [10.18564/jasss.4725](https://doi.org/10.18564/jasss.4725) |
| **摘要版本** | 正式出版版本（JASSS 正文页面） |
| **摘要来源** | [https://www.jasss.org/25/1/2.html](https://www.jasss.org/25/1/2.html) |

**Abstract（英文原文）**

This paper develops a natural-language agent-based model of argumentation (ABMA). Its artificial deliberative agents (ADAs) are constructed with the help of so-called neural language models recently developed in AI and computational linguistics. ADAs are equipped with a minimalist belief system and may generate and submit novel contributions to a conversation. The natural-language ABMA allows us to simulate collective deliberation in English, i.e. with arguments, reasons, and claims themselves — rather than with their mathematical representations (as in symbolic models). This paper uses the natural-language ABMA to test the robustness of symbolic reason-balancing models of argumentation (Mäs & Flache 2013; Singer et al. 2019): First of all, as long as ADAs remain passive, confirmation bias and homophily updating trigger polarization, which is consistent with results from symbolic models. However, once ADAs start to actively generate new contributions, the evolution of a conversation is dominated by properties of the agents as authors. This suggests that the creation of new arguments, reasons, and claims critically affects a conversation and is of pivotal importance for understanding the dynamics of collective deliberation. The paper closes by pointing out further fruitful applications of the model and challenges for future research.

**摘要（中文全文翻译）**

本文构建了一种基于主体的自然语言论辩模型（ABMA）。其中的人工审议主体（ADAs）借助人工智能和计算语言学领域近年来发展的神经语言模型构建。人工审议主体具有一个极简的信念系统，能够生成新的论辩内容并将其加入对话。自然语言ABMA使我们能够直接使用英语模拟集体审议过程，即直接使用论据、理由和主张，而无须像符号模型那样使用它们的数学表征。本文利用自然语言ABMA检验符号化论辩理由权衡模型（Mäs & Flache 2013；Singer et al. 2019）的稳健性。首先，只要人工审议主体保持被动，确认偏误与同质性更新就会引发极化，这与符号模型的结果一致。然而，一旦人工审议主体开始主动生成新的论辩内容，对话的演化便主要由主体作为内容创作者的特性所决定。这表明，新论据、新理由和新主张的生成对对话产生关键影响，对于理解集体审议的动力学过程至关重要。文章最后指出了该模型其他具有潜力的应用方向，以及未来研究面临的挑战。

**研究问题：** 传统意见动力学通常交换数值意见；如果主体能够生成新论据，原有社会影响机制还会产生相同的群体结果吗？

**研究设计：**

- 以Kialo的660条真实论据初始化讨论，其中442条支持研究命题；利用GPT-2生成自然语言论据。
- 个体持有有限的观点集合，根据立场条件下的语言困惑度度量意见；明确规定同伴选择和意见更新机制。
- 4种更新机制（随机、有界信心、确认偏误、同质性）× 3种主体类型（被动、窄生成、创意生成），每组合150次模拟。
- 比较意见分散、簇数、共识和双峰分布。

![自然语言论据生成与群体意见演化](figures/sec5_1_betz_argument_generation.svg)

**核心发现：**

- 被动交换既有论据时，同质互动可产生明显聚类，平均簇数约1.65。
- 窄生成条件下，超过70%的讨论形成共识，分散程度降低。
- 创意生成条件呈现不同演化结果；语言生成方式的影响可以超过部分经典更新规则之间的差异。

**学术贡献：** 将传播内容本身引入意见动力学。主体生成的论据会改变社会互动中可供交换的信息，进而改变意见演化结果。

**讨论：** 当社会影响规则保持相近，而语言生成策略改变时，宏观结果可能发生变化。生成式社会模拟需要同时研究传播内容的生成与社会互动机制。

原文图表：[Figs.3–5、Experiments / Global consensus](https://www.jasss.org/25/1/2.html)。图为作者结果的简化归纳，不是原始模拟轨迹。

</details>

<details>

<summary><strong>03｜Park 等（2023）· Generative Agents｜UIST</strong></summary>

**[Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/html/2304.03442v2)** · UIST 2023

| 文章信息 | 内容 |
|---|---|
| **作者** | Joon Sung Park; Joseph O'Brien; Carrie Jun Cai; Meredith Ringel Morris; Percy Liang; Michael S. Bernstein |
| **发表年份** | 2023 |
| **发表期刊／会议** | Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology |
| **卷期／页码** | Pages 1-22 |
| **发表日期** | published-online: 2023-10-29; published-print: 2023-10-29 |
| **DOI** | [10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763) |
| **摘要版本** | 作者公开版本 arXiv:2304.03442v2（2023-08-06）；正式 UIST 摘要未取得 |
| **摘要来源** | [https://arxiv.org/abs/2304.03442v2](https://arxiv.org/abs/2304.03442v2) |

**Abstract（英文原文）**

Believable proxies of human behavior can empower interactive applications ranging from immersive environments to rehearsal spaces for interpersonal communication to prototyping tools. In this paper, we introduce generative agents--computational software agents that simulate believable human behavior. Generative agents wake up, cook breakfast, and head to work; artists paint, while authors write; they form opinions, notice each other, and initiate conversations; they remember and reflect on days past as they plan the next day. To enable generative agents, we describe an architecture that extends a large language model to store a complete record of the agent's experiences using natural language, synthesize those memories over time into higher-level reflections, and retrieve them dynamically to plan behavior. We instantiate generative agents to populate an interactive sandbox environment inspired by The Sims, where end users can interact with a small town of twenty five agents using natural language. In an evaluation, these generative agents produce believable individual and emergent social behaviors: for example, starting with only a single user-specified notion that one agent wants to throw a Valentine's Day party, the agents autonomously spread invitations to the party over the next two days, make new acquaintances, ask each other out on dates to the party, and coordinate to show up for the party together at the right time. We demonstrate through ablation that the components of our agent architecture--observation, planning, and reflection--each contribute critically to the believability of agent behavior. By fusing large language models with computational, interactive agents, this work introduces architectural and interaction patterns for enabling believable simulations of human behavior.

**摘要（中文全文翻译）**

可信的人类行为模拟体能够为多种交互式应用提供支持，从沉浸式环境、人际沟通演练空间到原型设计工具。本文提出生成式智能体（generative agents），即能够模拟可信人类行为的计算软件智能体。生成式智能体会起床、做早餐并前往工作场所；艺术家绘画，作家写作；它们形成意见、留意彼此并主动发起对话；它们在规划次日活动的同时，记忆并反思过去的经历。为了实现生成式智能体，我们描述了一种扩展大语言模型的架构，使其能够以自然语言存储智能体经历的完整记录，随着时间推移将这些记忆综合为更高层次的反思，并动态检索这些记忆以规划行为。我们在一个受到《模拟人生》（The Sims）启发的交互式沙盒环境中部署生成式智能体，最终用户可以通过自然语言与一个由25名智能体组成的小镇互动。在评估中，这些生成式智能体表现出可信的个体行为及涌现的社会行为。例如，研究者仅由用户指定一名智能体想要举办情人节聚会的初始意图，智能体便在随后两天自主传播聚会邀请、结识新朋友、相互发出约会邀请以结伴参加聚会，并协调彼此在适当的时间共同到场。我们通过消融实验表明，智能体架构的各个组成部分——观察、规划和反思——都对智能体行为的可信度作出了关键贡献。通过将大语言模型与计算式、可交互的智能体相融合，本研究提出了实现可信人类行为模拟的架构与交互模式。

**研究问题：** 如何使语言主体在持续的社会活动中记住既有经历、理解情境，并形成相互协调的行动？

**研究设计：** 25个智能体生活在Smallville虚拟小镇中，持续运行两个游戏日。智能体通过观察环境获得信息，检索相关记忆，形成反思和计划，再根据环境约束采取行动。

![Generative Agents主体架构及消融评价](figures/sec5_1_generative_agents.svg)

**核心发现：**

- 小镇示例出现信息扩散、关系记忆及聚会协调：研究者为一个主体设定举办情人节聚会的初始意图，其他主体随后通过交流获知活动并参与协调。
- 100位评价者比较不同架构及众包真人代答。完整架构的TrueSkill评分为29.89，移除反思后为26.88，再移除规划后为25.64。
- 记忆、反思、规划有助于提升回答的情境一致性和可信度，但主体仍存在记忆遗漏及错误补充经历的情况。

**学术贡献：** 将记忆、反思与规划组织为支持持续社会互动的可执行架构，使生成式主体能够在动态环境中积累经历、维持角色和协调行为。

**讨论：** 论文的架构消融采用同一段已经生成的历史，比较访谈回答的可信度。它与分别运行不同架构、观察长期群体结果的实验属于不同设计。

原文图表：[Fig.5 主体架构、Fig.8 架构评价、§7 Emergent Social Behaviors](https://arxiv.org/html/2304.03442v2)；本节使用作者v2正文，正式会议DOI为[10.1145/3586183.3606763](https://doi.org/10.1145/3586183.3606763)。TrueSkill μ为排序模型参数，非行为预测准确率。

</details>

<details>

<summary><strong>04｜Ghaffarzadegan 等（2024）· 生成式主体建模（GABM）｜System Dynamics Review</strong></summary>

**[Generative agent-based modeling: an introduction and tutorial](https://doi.org/10.1002/sdr.1761)** · System Dynamics Review

| 文章信息 | 内容 |
|---|---|
| **作者** | Navid Ghaffarzadegan; Aritra Majumdar; Ross Williams; Niyousha Hosseinichimeh |
| **发表年份** | 2024 |
| **发表期刊／会议** | System Dynamics Review |
| **卷期／页码** | Volume 40; Issue 1; Article e1761 |
| **发表日期** | published-online: 2024-01-10; published-print: 2024-01 |
| **DOI** | [10.1002/sdr.1761](https://doi.org/10.1002/sdr.1761) |
| **摘要版本** | 正式出版记录的完整出版商登记摘要（Crossref） |
| **摘要来源** | [https://api.crossref.org/works/10.1002/sdr.1761](https://api.crossref.org/works/10.1002/sdr.1761) |

**Abstract（英文原文）**

We discuss the emerging new opportunity for building feedback‐rich computational models of social systems using generative artificial intelligence. Referred to as generative agent‐based models (GABMs), such individual‐level models utilize large language models to represent human decision‐making in social settings. We provide a GABM case in which human behavior can be incorporated into simulation models by coupling a mechanistic model of human interactions with a pre‐trained large language model. This is achieved by introducing a simple GABM of social norm diffusion in an organization. For educational purposes, the model is intentionally kept simple. We examine a wide range of scenarios and the sensitivity of the results to several changes in the prompt. We hope the article and the model serve as a guide for building useful dynamic models of various social systems that include realistic human reasoning and decision‐making.

**摘要（中文全文翻译）**

我们讨论了利用生成式人工智能构建具有丰富反馈机制的社会系统计算模型这一新兴机遇。这类个体层面的模型被称为生成式主体模型（generative agent-based models，GABMs），它们利用大语言模型表征社会情境中的人类决策。我们提供了一个GABM案例，通过将人类互动的机制模型与预训练大语言模型耦合，把人类行为纳入模拟模型。具体而言，我们构建了一个描述组织内部社会规范扩散的简单GABM。出于教学目的，该模型有意保持简洁。我们考察了多种情景，以及模拟结果对提示词若干变化的敏感性。我们希望本文及其模型能够为构建各种具有实际用途、包含贴近现实的人类推理与决策的社会系统动态模型提供指导。

**研究问题：** 怎样将LLM生成的个体决策嵌入传统ABM的社会反馈结构？

**研究设计：** 20位办公室成员每天选择穿蓝色或绿色衬衫。每个主体具有不同的个性，能够获知前一天同事的着装人数，并生成当天的选择及理由。所有选择汇总为下一天的社会信息。

![生成式ABM的反馈结构与办公室着装规范](figures/sec5_1_gabm_norms.svg)

**核心发现：**

- 原论文Table 1的一次运行中，蓝色衬衫人数从11人增加至18人；部分主体持续选择绿色，群体规范形成与个体差异并存。
- 作者通过12组配置、每组100次模拟开展系统性试验，比较提示、初态、温度等条件；规范演化对部分措辞和信息安排敏感。
- 研究者规定社会反馈、时间更新、可见信息及行动空间，LLM在这些条件下生成个体选择。

**学术贡献：** 明确提出生成式主体建模（GABM）的基本实现方式，将传统ABM的显式社会结构与生成式人工智能的情境化行为决策结合起来。

**讨论：** 研究者对社会反馈的设定与语言模型的生成倾向共同塑造群体演化。将行为规则交给LLM，依然需要说明模型中的理论假设和环境机制。

原文图表：[Fig.1、Table 1、Figs.3–4、Table 2及Appendix A](https://onlinelibrary.wiley.com/doi/full/10.1002/sdr.1761)。图中着装矩阵为原表单次运行的重绘，不是100次运行的平均结果。

</details>

#### 小结：从生成社会行为到研究社会互动机制

| 研究 | 核心增量 |
|---|---|
| Social Simulacra（2022） | 通过生成社区行为，探索规则与设计的社会后果 |
| Betz（2022） | 将论据生成纳入意见动力学，比较传播内容与互动规则的作用 |
| Generative Agents（2023） | 通过记忆、反思和规划构建持续互动的生成式主体 |
| GABM（2024） | 将LLM决策嵌入可控制、可运行的显式社会反馈结构 |

**生成式主体拓展了社会模拟的行为表示与互动方式，也使语言生成本身成为影响群体演化的研究变量。** 接下来的研究开始进一步考察：群体共识、意见分化等结果，究竟来自社会互动、模型自身的生成倾向，还是两者共同作用？

[完整精读及引用笔记：24篇专题研究](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md) · [英文摘要与书目核验来源](LLM_MULTIAGENT_ABSTRACTS_2026-11-29.md)

### 5.2 意见演化、说服与模型偏向

#### 5. Yun-Shiuan Chuang等（2024）｜Findings of NAACL

**[Simulating Opinion Dynamics with Networks of LLM-based Agents](https://doi.org/10.18653/v1/2024.findings-naacl.211)**（R001）

- **研究问题：**无互动时也会移动的意见，怎样与确认偏误及互动作用分开？
- **研究设计：**网络主体自然语言论辩，比较无互动、互动及确认偏误条件；记录连续意见变化与分布。无互动基线可观察模型本身漂移。
- **主要发现：**基线也朝模型偏好移动；注入确认偏差后分散增加，未直接识别RLHF因果作用。
- **学术贡献与讨论：**无互动控制对于分辨生成倾向和社会影响具有直接价值。
- **证据：**既有全文卡；existing_fulltext_card_reused

#### 6. Erica Cau等（2025）｜EPJ Data Science

**[Selective agreement, not sycophancy: investigating opinion dynamics in LLM interactions](https://doi.org/10.1140/epjds/s13688-025-00579-1)**（R002）

- **研究问题：**趋同来自无差别迎合，还是方向性采纳？
- **研究设计：**随机配对讨论与随机更新参照，比较正反哲学命题框架、模型和初态；将采纳/拒绝的方向性与方差分开。
- **主要发现：**§2/§4与Fig5报告分散度下降但采纳拒绝方向不对称，反对无差别迎合解释。
- **学术贡献与讨论：**用具体采纳过程解释趋同，不能仅凭方差下降命名为迎合。
- **证据：**既有全文卡；existing_fulltext_card_reused

#### 7. Vincent C. Brockers等（2026）｜Nature Communications

**[Disentangling interaction and bias effects in opinion dynamics of large language models](https://doi.org/10.1038/s41467-026-77340-3)**（R004）

- **研究问题：**怎样分解话题、锚定、赞同偏向及互动影响？
- **研究设计：**6模型、12题、双人5轮、5×5初态组合；以期望token响应表示立场，熵表示不确定性，层级贝叶斯分解topic/anchoring/agreement等项。
- **主要发现：**话题项解释主导结构，互动等项仍提供模型差异信息；不能简化为互动无作用。
- **学术贡献与讨论：**话题偏向与互动效应可在同一统计模型中比较；双人立场响应并不等于大网络轨迹。
- **证据：**已有全文证据/新核；本轮直接复查既有阅读卡 reading-cards/R004.md，Results/Fig6、Methods、Discussion

#### 8. Erica Coppolillo等（2026）｜PLOS ONE

**[Unmasking conversational bias in AI multiagent systems](https://doi.org/10.1371/journal.pone.0355458)**（R014）

- **研究问题：**互动会否暴露孤立问卷漏检的偏向？
- **研究设计：**同立场双主体，20公开消息，8议题、9模型；单次探测与对话漂移比较；五档分类写回system prompt，因此测量参与下一轮生成。
- **主要发现：**对话比单次探测出现更多操作定义的偏离；但单次均值与对话最大偏离的观察机会不同。分类器macro-F1=.84与另一分类器84%对话判定一致率均非真人行为效度。
- **学术贡献与讨论：**对话最大偏离与单次平均偏离统计机会不同；读出写回可能影响生成过程。
- **证据：**既有全文卡；arXiv:2501.14844 v1 2025-01-24; formal PLOS ONE primary；existing_fulltext_card_reused

### 5.3 动态网络、表达与传播演化

#### 9. Bailu Jin等（2025）｜JASSS

**[Synthetic Social Media Influence Experimentation Via an Agentic Reinforcement Learning Large Language Model Bot](https://doi.org/10.18564/jasss.5726)**（R003）

- **研究问题：**生成和影响力策略怎样改变意见及关系？
- **研究设计：**普通主体根据既有帖子及关注者帖子发帖，困惑度读出立场后按类别一致性重连；N20/50步生成条件比较，另有RL奖励情景。
- **主要发现：**既有卡Figs4–7：生成设置关联分散差异，限制动作和自观察有助RL训练稳定。
- **学术贡献与讨论：**公开帖派生意见与独立私人状态不同，动态重连与固定网络也支持不同推断。
- **证据：**既有全文卡；existing_fulltext_card_reused

#### 10. Chenhao Gu等（2025）｜arXiv

**[Large Language Model Driven Agents for Simulating Echo Chamber Formation](https://arxiv.org/abs/2502.18138)**（R018）

- **研究问题：**意见和关注关系怎样共同形成回音室？
- **研究设计：**LLM生成观点并更新关注网络，以真实Twitter资料比较模拟；当前仅据预印本摘要，具体规模及误差待核。
- **主要发现：**作者摘要：与真实Twitter资料作比较，模拟呈现意见聚类的结构和语义维度；具体量化结果待正文。
- **学术贡献与讨论：**模型内回音室与现实平台预测必须分别评价。
- **证据：**摘要/片段核验；目前仅核实2025 arXiv及CoRR；按预印本使用。；arXiv摘要及DBLP CoRR记录；https://arxiv.org/abs/2502.18138

#### 11. Ming Huang等（2026）｜Computational Communication Research

**[Influence in Motion: Tracing Persuasive Dynamics via Multi‐Agent Networks](https://doi.org/10.5117/CCR2026.2.9.HUAN)**（EN03）

- **研究问题：**说服互动和网络演化怎样关联群体意见？
- **研究设计：**认知—情感主体在小世界网络中自然语言讨论，并根据主体状态重连；分析群落、意见方差和影响力。正式摘要证据。
- **主要发现：**作者摘要：自然语言讨论与主体驱动重连共同演化；群落与方差分析呈现动荡、聚合、巩固阶段，影响力与接近中心性关系异质。
- **学术贡献与讨论：**动态关系使网络结构从外生处理转成内生结果，影响力也可能与结构共同演化。
- **证据：**摘要/片段核验；OJS正式Published2026-04-21；AUP Sep2026及2026-09-14不是更早首发。作者代码README称示例run，仅代码说明已读，不能等同全文验证。 Crossref直接核查无published-online字段；published-print为卷期日期，created只是DOI登记时间，不能作正式首发。具体见crossref_metadata_checks.json。；正式期刊摘要（2026）；https://www.aup-online.com/content/journals/10.5117/CCR2026.2.9.HUAN

#### 12. Jinghua Piao等（2026）｜Nature Communications

**[Emergence of polarization in networks of large language model agents](https://doi.org/10.1038/s41467-026-78228-y)**（R013）

- **研究问题：**内生关系形成如何与极化、同质聚集联动？
- **研究设计：**GPT-3.5为主要模型，N1000自由形成关系，N100机制实验；比较初态、网络、干预及其他模型；极化主要使用距中立点平均绝对距离。
- **主要发现：**形成极化与同质聚集；模型先验也可产生立场自我不一致。
- **学术贡献与讨论：**区分平均绝对立场极端度、意见方差与双峰；固定图和自由建连是不同设计。
- **证据：**既有全文卡；2026-10-08 Article in Press; Version of Record 2026-11-06; one work；existing_fulltext_card_reused

#### 13. Bowen Zhang等（2025）｜EMNLP

**[SPARK: Simulating the Co-evolution of Stance and Topic Dynamics in Online Discourse with LLM-based Agents](https://doi.org/10.18653/v1/2025.emnlp-main.1176)**（R020）

- **研究问题：**议题变化如何与立场动态共同建模？
- **研究设计：**人口、心理特征persona，记忆与反思；每日讨论生成子话题及立场变化，在五个现实领域进行比较。正式摘要证据。
- **主要发现：**作者摘要：五个现实领域比较，呈现领域特定的议题创新和极化，个人特征影响立场与子话题演化。
- **学术贡献与讨论：**议题本身也能在互动中变化，不一定是固定外生刺激。
- **证据：**摘要/片段核验；ACL页面有v1/v2；当前依据正式摘要，未核正文差异。；ACL Anthology正式摘要与版本记录；https://aclanthology.org/2025.emnlp-main.1176/

#### 14. Gian Marco Orlando等（2026）｜Information Processing & Management

**[Validating generative agent-Based modeling in social media simulations through the lens of the friendship paradox](https://doi.org/10.1016/j.ipm.2026.104636)**（R012）

- **研究问题：**GABM能否再现友谊悖论？
- **研究设计：**生成式社交平台中关注、转发、评论等行为；比较三Twitter数据集、模型及推荐策略下的网络统计。以2026期刊版为计数单位，2025 WebSci/作者版M051为同研究谱系。
- **主要发现：**正式版作者报告三Twitter数据集、不同LLM与推荐策略下，友谊悖论及活动、传播力、易感性等广义悖论出现；不直接验证观点更新。
- **学术贡献与讨论：**经验网络规律的复现是网络层评价，不替代个体态度和互动机制检验。
- **证据：**摘要/片段核验；2025 WebSci/作者稿M051与2026 IPM同研究谱系；期刊版扩展到三数据集及模型/推荐比较；两条原记录保留，主题只计R012。；2026 IPM正式摘要及方法片段；2025 arXiv摘要、WebSci会议书目10.1145/3717867.3717895；https://www.sciencedirect.com/science/article/pii/S0306457326000282

#### 15. Xinyi Li等（2026）｜Computational Communication Research

**[Large Language Model-driven Multi-Agent Simulation for Fake News Diffusion Under Different Network Structures](https://doi.org/10.5117/CCR2026.2.8.LI)**（EN04）

- **研究问题：**人格、拓扑与干预如何改变模拟转发和到达？
- **研究设计：**作者v1：随机/高经纪N300、无标度N288、T7天，最高度节点发起，主体根据persona与新闻决定是否转发；比较人格、拓扑、准确性提示与阻断。
- **主要发现：**作者v1报告人格/拓扑条件差异；准确性提示和阻断效果依网络及转发/到达指标不同。
- **学术贡献与讨论：**转发行为不等于私人态度；作者v1密度报告和源启动条件需注意，正式版是否修正待核。
- **证据：**既有全文卡；预印本arXiv:2410.13909，题名含news而正式题名为fake news；同研究版本合并，不能两个独立研究计数。 Crossref直接核查无published-online字段；published-print为卷期日期，created只是DOI登记时间，不能作正式首发。具体见crossref_metadata_checks.json。 | BW:actualread_arXiv2410.13909v1_2024-10-16_8pp;formalbody_notobtained;Higgs_and_rulebaseline_fromformalabstract_notv1evidence；existing_fulltext_card_reused

### 5.4 规范、合作与复杂社会系统

#### 16. Giorgio Piatti等（2024）｜Advances in Neural Information Processing Systems 37

**[Cooperate or Collapse: Emergence of Sustainable Cooperation in a Society of LLM Agents](https://doi.org/10.52202/079017-3548)**（SEED-20261129-05）

- **研究问题：**LLM主体在共同资源困境中何时形成可持续合作？
- **研究设计：**GovSim共同资源环境；不同LLM参与资源利用与沟通；比较交流消融及universalization推理干预。正式摘要证据。
- **主要发现：**正式摘要称多数模型无法维持资源可持续均衡，沟通在成功合作中关键，universalization推理改善可持续性；未由此验证真人共同资源治理。
- **学术贡献与讨论：**交流与长期推理可被操纵，但模拟资源治理效果不是独立真人效度。
- **证据：**摘要/片段；arXiv:2404.16698仅作为早稿别名，正式proceedings为主。；publisher_abstract_read;formal_metadata_checked

#### 17. Ariel Flint Ashery等（2025）｜Science Advances

**[Emergent social conventions and collective bias in LLM populations](https://doi.org/10.1126/sciadv.adu9368)**（R009）

- **研究问题：**孤立首轮无显著偏好能否仍出现集体偏向？
- **研究设计：**随机配对命名博弈，固定奖惩；四模型同质群体，主例N24/W10/H5、40次实验；比较初始个体偏好、最终规范及承诺少数。
- **主要发现：**全文卡Figs1–3：共同规范出现，首轮无显著偏好亦有集体偏向；翻转阈值依模型和规范。
- **学术贡献与讨论：**群体反馈可产生无法由首轮孤立偏好完全解释的结果；研究对象为AI群体自身。
- **证据：**既有全文卡；existing_fulltext_card_reused

#### 18. Nian Li等（2024）｜ACL2024 Long Papers:15523–15536

**[EconAgent: Large Language Model-Empowered Agents for Simulating Macroeconomic Activities](https://doi.org/10.18653/v1/2024.acl-long.829)**（SEED-20261129-06）

- **研究问题：**LLM主体能否比固定规则或学习型主体更灵活地表示异质性与宏观反馈？
- **研究设计：**LLM主体感知/记忆、工作与消费决策、内生市场反馈；比较规则及学习型主体。正式摘要证据。
- **主要发现：**作者摘要称相对既有主体产生更合理的决策和宏观现象；摘要没有建立严格持出宏观预测或每个微观行为机制的真人效度。
- **学术贡献与讨论：**语言决策嵌入显式经济反馈，宏观现象逼真与微观机制验证需分开。
- **证据：**摘要/片段；不另计综述提及的早稿。；publisher_abstract_read;formal_metadata_checked

#### 19. Xinyi Mou等（2024）｜Findings of ACL2024:4789–4809

**[Unveiling the Truth and Facilitating Change: Towards Agent-based Large-scale Social Movement Simulation](https://doi.org/10.18653/v1/2024.findings-acl.285)**（SEED-20261129-07）

- **研究问题：**如何在可扩展模拟中同时表示社会运动参与者行为与事件后的传播响应？
- **研究设计：**LLM核心参与者与演绎规则普通主体结合，模拟触发事件后的社交媒体社会运动；以真实数据集与SoMoSiMu-Bench评价。正式摘要证据。
- **主要发现：**正式摘要报告混合框架并称在真实数据集上的评价支持有效性与灵活性；具体误差、跨事件泛化和独立持出程度需正文，不能把摘要主张写成已核预测能力。
- **学术贡献与讨论：**混合主体设计处理行为细节与规模成本，真实数据比较应说明是否独立。
- **证据：**摘要/片段；arXiv:2402.16333是同作早稿，不与正式版重复计数。；publisher_abstract_read;formal_metadata_checked

#### 20. Shuhan Zhang等（2026）｜JASSS

**[GPLab: A Generative Agent-Based Framework for Policy Simulation and Evaluation](https://doi.org/10.18564/jasss.5933)**（M052）

- **研究问题：**人口初始化和模块化环境能支持怎样的政策过程比较？
- **研究设计：**模块化政策子系统，异质主体与政策强度条件，两个案例及五场景评价。部分合理性评估依靠LLM评分。
- **主要发现：**作者报告两个政策案例中的强度效应、行为异质性、情感变化与五场景合理性评估；既有卡指出部分评价使用LLM评分，不构成现实政策效果检验。
- **学术贡献与讨论：**政策情景中的行为异质与合理性评分不能充当实际政策效果。
- **证据：**已有全文证据/新核；official publisher HTML acquired; abstract/metadata only read in CU; PDF not acquired; no author-version equivalence claim；JASSS正式摘要及既有阅读卡；https://www.jasss.org/29/1/6.html

### 5.5 互动过程与经验验证

#### 21. Logan Cross等（2025）｜arXiv

**[Validating Generative Agent-Based Models of Social Norm Enforcement: From Replication to Novel Predictions](https://doi.org/10.48550/arXiv.2507.22049)**（M005）

- **研究问题：**哪些认知组件能复现规范效应并产生新预测？
- **研究设计：**Concordia/GPT-4o，第三方惩罚与信任、公共品和gossip/ostracism两任务；比较base、social、strategic、emotion组件及既有真人实验效应。
- **主要发现：**既有卡social架构仅复现3/6效应，strategic改善但非全部，emotion有失败/反向；新预测待真人验证。
- **学术贡献与讨论：**保留未复现及反向效应，并在新预测后开展独立真人检验；当前为作者预印本。
- **证据：**既有全文卡；Author lab explicitly labels same-title work CogSci25 and links arXiv;officialprogram poster association;UC item same-title. Formal proceedings first-date/pages/text stillunverified.；existing_fulltext_card_reused

#### 22. Aleksandar Tomašević等（2026）｜EPJ Data Science

**[Towards operational validation of LLM-agent social simulations: a replicated study of a Reddit-like technology forum](https://doi.org/10.1140/epjds/s13688-026-00674-x)**（M006）

- **研究问题：**论坛模拟在哪些维度接近真实小社区？
- **研究设计：**低流量Reddit-like技术论坛，10个30日经验窗口校准；30次30日模拟与30经验窗口比较活动、网络、毒性、主题和文体。窗口独立性仍待核。
- **主要发现：**30模拟与30经验窗口部分规模接近，但集中度和主帖/评论毒性分配明显偏离。
- **学术贡献与讨论：**规模相似与网络/内容失配并存，不能以单一总体匹配率代替多层验证。
- **证据：**已有全文证据/新核；本轮直接复查既有阅读卡 reading-cards/M006.md，主文§1–5；真实论坛窗口与30模拟比较

#### 23. Elisa Composta等（2026）｜Proceedings of the International AAAI Conference on Web and Social Media

**[Simulating Online Social Media Conversations on Controversial Topics Using AI Agents Calibrated on Real-World Data](https://doi.org/10.1609/icwsm.v20i1.42655)**（M021）

- **研究问题：**初始化资料能否帮助再现互动毒性与意见？
- **研究设计：**两Llama模型×2初图×2推荐，100主体、21虚拟日、每条件名义10次；以真实意大利政治讨论资料初始化联盟、活跃度和毒性，比较互动与意见。
- **主要发现：**已有正式全文支持经验比较和负面相关证据，不能称整体保真；制品与论文run对应未认证。
- **学术贡献与讨论：**初始化和评价资料角色、实际曝光、运行分母与意见测量分别说明；大量相关不显著也是结果。
- **证据：**既有全文卡；arXiv:2509.18985 (author preprint); formal version relationship not text-compared | FC:formalICWSM20(1)2026pp578-594 DOIverified;institution17pPDFacquired;notyetbodycomparedtoauthorv2 | FD:formalmethods/results/appendices targetedread;authorv2 PDF17p acquired;selectedprompt/resourceblocks equal normalized,designblock differsfolio580only;notentiretextcollation；existing_fulltext_card_reused

#### 24. Hanzhong Zhang等（2026）｜ACM Transactions on Social Computing

**[Computational Multi-Agent Society Experiments: Social Modeling Framework Based on Generative Agents](https://doi.org/10.1145/3860291)**（M022）

- **研究问题：**在场渠道和注入信念是否产生相同过程/宏观表现？
- **研究设计：**比较研究者在场投递与外部直接注入主体信念，观察宏观合作结果、事件日志及事后访谈。内容依据作者v3，正式版仅核题录。
- **主要发现：**本设置宏观合作效果相近但过程记录不同；访谈可能重构不存在的面对面劝说。
- **学术贡献与讨论：**相似的宏观结果不意味着互动经历相同；主体自述必须与真实事件日志区分。
- **证据：**既有全文卡；v1 Aug24,2025;v3 Oct15,2026;authorcommentacceptedTSC;placeholderDOI in HTML | FG:ACMformal title Multi-Agent(singular) DOI10.1145/3860291 publishedNov5;arXiv2508.17366v3Oct15 remainsactualread;formalabstractconsistentinbroadobjectnotfulltextidentity；existing_fulltext_card_reused

### 5.6 研究之间的关键对话

|问题|对读论文|主要差异|
|---|---|---|
|语言生成怎样改变规则模拟？|R006 × R008 × R016|生成论据、显式反馈与持续记忆的不同作用。|
|趋同来自互动还是模型偏向？|R001 × R002 × R004 × R014|无互动基线、选择性采纳、参数分解与偏差测量。|
|网络与意见如何共同演化？|R003 × R013 × EN03 × R020|发帖与关系更新、内生网络、议题变化；不同极化指标需区分。|
|个体偏向是否必然决定群体偏向？|R009 × R001 × SEED-05|协调博弈与意见任务的群体反馈、通信与规范机制。|
|模型结果如何与现实建立联系？|M005 × M006 × M021 × R012|真人实验效应、社区多维特征、经验平台资料与网络统计是不同效标。|
|相同结果是否意味着相同过程？|M022 × M006 × R014|事件记录、主体自述、输出分类与状态回写的不同证据角色。|

## 六、涌现、研究中的“人”与模拟结果的有效性

### 6.1 社会模拟的涌现建立在设定条件之上

Schelling（1971）的居住隔离模型说明，研究者可以设定个体的局部居住偏好与搬迁规则，而大范围的隔离格局在个体反复调整中形成。此类微观行为到宏观现象的生成关系，是ABM长期关注的问题。Epstein（1999）的生成式社会科学进一步将“局部互动如何产生宏观社会规律”作为一种解释路径。

传统ABM和LLM社会模拟都依赖模型设定。研究者规定初始分布、网络、互动程序、行为范围及评价指标；LLM又将训练语料、模型版本和提示设计带来的生成倾向引入模型行为。**宏观结果虽未被直接写入程序，却可能对这些条件高度敏感。**

因此，一项模拟研究的解释力，可以从三个层次考察：

| 研究层次 | 主要问题 | 可支持的认识 |
|---|---|---|
| **生成** | 在给定规则与互动条件下，微观行为能否形成某种群体模式？ | 提出可能的生成机制或解释假说 |
| **区分** | 改变或移除某项机制后，结果如何变化？其他设定是否产生相同模式？ | 判断模型内部的机制作用与边界条件 |
| **连接现实** | 模型的主体反应、互动过程与宏观结果在哪些维度对应真实社会？ | 对特定现实群体或传播过程提出有范围的经验解释 |

尤其要区分**模型内部机制与现实社会机制**。同一种群体结果可以由不同微观规则、网络条件或LLM生成偏好产生；对竞争性解释进行比较，比单独展示一条“成功”的模拟轨迹更能推进理论认识。

### 6.2 社会模拟中的“人”究竟在哪里？

社会模拟以人类社会过程为研究对象，但研究活动中人的参与形式不同：真人可以直接提供实验或调查数据；既有经验材料可以进入模型规则和校准；理论模型也可以在明确抽象条件下检验一种可能机制。

| 研究目的 | 模拟中的“人”如何进入研究 | 最值得检验的证据 |
|---|---|---|
| **理论探索** | 通过已有社会理论、行为机制或经验规律表示主体 | 模型逻辑、关键机制、条件比较与替代解释 |
| **人类行为表征** | 用人口画像、问卷、实验材料等模拟不同受访者的选择与表达 | 与真人数据的均值、差异、条件关系及跨任务表现 |
| **社会互动与群体演化** | 构造主体关系、社会信息接触、意见更新和重复互动 | 微观互动规则、真实接触与可见信息、群体轨迹及结果敏感性 |
| **具体社会系统的经验模拟** | 将平台、组织、调查或社会环境资料纳入构模和评价 | 参数来源、独立比较资料、真实情境中的相似与偏差 |
| **研究AI主体本身** | 将生成式模型群体作为人工社会的观察对象 | 实验条件可比性、模型偏向、互动效应和独立重复 |

这一框架能够回答组会可能提出的疑问：**没有新招募真人的模拟研究，依然可以探索微观—宏观生成机制；若希望将模型结论解释为现实人群的行为规律，就需要说明相应的经验依据。** 不同研究目的对应不同验证任务（Edmonds等，2019；Larooij与Törnberg，2025）。

### 6.3 LLM模拟的一个关键争议：互动效应还是模型偏向？

Chuang等（2024）研究语言主体的意见演化，指出模型自身的生成倾向与提示中的确认偏误会影响趋同或分化。Brockers等（2026）进一步通过多议题、多模型和受控对话，区分话题偏向、赞同偏向、锚定偏向与互动作用。Piao等（2026）则在更大规模的智能体网络中研究关系形成和群体极化。

将这些研究放在一起，核心问题是：**观察到群体趋同或分化后，如何解释它究竟来自社会互动、网络结构、身份线索，还是模型原有偏向？**

这也是社会模拟从展示宏观现象走向机制解释的关键步骤。

### 6.4 值得在组会上讨论的标准

一项好的社会模拟研究，应当将**研究目的、主体及其行为表示、互动机制、群体结果和评价证据**联系起来。模型的复杂度、主体数量、语言自然度或宏观图形的逼真程度，都需要放在具体理论问题和研究目的下理解。

建议讨论的核心问题：**我们究竟是在解释一个人工社会如何演化，还是希望借助人工社会解释现实社会？两种研究主张分别需要什么证据？**

完整方法论笔记：[涌现、模型设定与理论验证](EMERGENCE_AND_VALIDATION_DISCUSSION_2026-11-29.md)。

## 七、从文献讨论回到Agent-EX

### 7.1 当前研究的实验对象与设计

Agent-EX以**群体身份显著性 × 社会网络结构**为核心实验设计。在同一匹配种子下，六个条件共享合成人口、初始私人立场和主要随机输入，比较群体标签是否可见，以及社会输入来自何种网络。

| 身份条件 | B0：无社会输入 | B1：保度随机网络 | B2：WS网络 |
|---|---|---|---|
| **A0：隐藏群体标签** | A0-B0 | A0-B1 | A0-B2 |
| **A1：显示中性Blue/Green标签** | A1-B0 | A1-B1 | A1-B2 |

2026年10月24日发布的N500数字结果包记录了**500名合成主体、30个sweep、6个条件、10组matched seeds，共60个完整run和90万研究事件**。议题为逐步提高法定退休年龄的政策态度，底层模型为Qwen3-8B；主要观察量为第30个sweep的**私人意见方差**，主要配对比较为相同身份条件下B1−B0及B2−B0。

这批实际执行的数据及其指标定义见[结果包README](../../../reports/2026-10-24-n500-results/README.md)和[数据字典](../../../reports/2026-10-24-n500-results/DATA_DICTIONARY.md)。同seed的run才是主要独立重复单位；90万事件不等于90万独立样本。

### 7.2 已观察到什么？

| 结果层次 | 当前结果所支持的观察 | 解释边界 |
|---|---|---|
| **社会输入与意见分布** | 四项预设的网络条件相对同身份B0，终点私人意见方差平均下降约46.75%—51.42%；四项比较在各自10组seed中均为负 | 是当前模拟配置下的描述性条件比较；尚未在该结果包中报告新的显著性检验 |
| **群体意见的具体形态** | 网络条件的意见主要集中在3分和5分，合计约77.62%—82.60%；中立4分占比约2.36%—4.30% | 方差下降不等于中立共识，也不自动等于经典极端双峰极化 |
| **身份标签与网络差异** | 身份标签的次要对比幅度较小、方向并不完全一致；WS与保度随机网络也有一定差异 | Stage-A/B身份操纵检验均未通过预定的联合准入标准，不能将标签效应解释为已经验证的社会认同心理机制 |
| **私人意见与公开表达** | 网络条件下私人状态与最近公开帖之间的平均绝对差约0.23—0.26，高于无社会输入条件约0.03 | 公开帖由外生发布安排决定且可能滞后；差异本身不能证明策略性表达、隐瞒或不真诚 |

上述表格转述已发布结果包的汇总，**本次汇报整理没有重新运行实验或复算逐seed原始CSV**。已观察结果来自当前模型、议题、合成人口与实验条件；对真实公众的机制解释和跨模型推广需要额外证据。

### 7.3 由此可以提出什么学术问题？

现有结果最值得结合文献讨论的是三组关系：

1. **社会信息接触与意见分布：** 社会输入条件下的方差下降，是怎样由主体对实际可见信息的反应逐步形成的？网络结构在哪些条件下改变演化路径？
2. **私人与公开状态：** 个体私人意见与公开可见信息之间的差异，会怎样影响我们对群体共识、分化与把关过程的判断？
3. **研究者设定与模型生成偏向：** 随机化网络、身份标签、议题、记忆和Qwen3模型自身的行为倾向，分别对结果解释施加了哪些条件？

这一阶段的研究定位可以表述为：**在受控的LLM主体网络中，观察社会信息接触与群体意见演化的条件性关系，进一步分析网络结构、身份线索与私人—公开信息过程对群体结果的影响。**

下一步值得优先讨论的是测量与解释：如何更准确地描述意见分布，如何区分社会输入与网络拓扑的作用，如何依据已记录的真实曝光和私人—公开过程提出传播理论问题。

组会讨论可集中在两个问题：**这样的模拟证据能够形成什么层次的理论贡献？若进一步研究真实人类传播过程，最需要补上哪一种经验参照？**


## 附录A：核心文献逐篇阅读卡

完整文献清单见第三节及[四类分类总表](SCREENING_FOUR_PATHS_2026-11-29.csv)。24篇专题逐篇材料已列第五节；较详全文阅读卡保留在[原阅读卡目录](../../reading-cards/)。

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

当前464条工作记录、136篇主体、115补充、59待核、88背景、66排除。原457记录不删不覆盖；补回的7条含既有领域地图锚点4、Toder原主稿参考1、定向补查SD/DES各1。主体优先级依据研究贡献而非全文获取状态；JASSS及ABM仍占较大比例，其他方法采用代表性覆盖。R012/M051按同一研究谱系只计期刊版；R018及M005等按实际作者稿身份使用。新增SD只核书目和模型结构，DES与新增动态网络研究主要依据摘要。未重新复跑代码、未全文重读136篇。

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
