# 社会模拟的研究版图与传播学发表路径

## 基于2022年以来文献的梳理

汇报日期：2026年11月30日  
材料更新至：2026年11月29日  
版本：工作稿 v0.8（第五节24篇折叠展示卡片及综合讨论完成；23篇双语摘要，R012正式摘要待补）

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

## 四、社会模拟研究的主要发表载体与选题分布

### 4.1 整体发表分布

统计范围为主体文献与补充参考文献，合并R012与M051后共250篇。

| 发表类型 | 数量 | 占比 |
|---|---:|---:|
| 期刊 | 213 | 85.2% |
| 会议 | 29 | 11.6% |
| 预印本及其他 | 8 | 3.2% |

专业期刊集中、跨学科期刊分散。JASSS共120篇；CCR和JoC各5篇。频数反映本次专项检索所得，不代表全领域发文份额。

### 4.2 社会模拟研究的主要发表期刊

<details>
<summary>展开期刊总表（67种，213篇）</summary>

| 期刊 | 所属领域 | 收录与分区 | 频数 | 相关研究关注 |
|---|---|---|---:|---|
| Journal of Artificial Societies and Social Simulation | 社会模拟、计算社会科学 | SSCI Q1（沿用前稿） | 120 | 意见动力学、社会规范、集体行为、政策模拟、建模与验证 |
| Computational Communication Research | 传播学及相邻领域 | SJR Q1（JCR待核） | 5 | 少数协调、新信息及长期意见分布；沟通声誉、欺骗与群体冻结；LLM说服网络；不同网络中的假新闻转发与干预；计算传播论文的材料可得与结果重现 |
| Journal Of Communication | 传播学及相邻领域 | SSCI Q1 | 5 | AI角色对真人材料的真假判断；广播与同伴扩散的公共话语整合；情绪管理与媒体选择；媒体与公众政治极化的双向适应；Bilibili国家内容的推荐转移与自强化 |
| Media and Communication | 传播学及相邻领域 | SSCI Q1 | 3 | 南非疫苗话语、媒体退出与信息空缺；韩国劳动政策偏好；在线社区的系统研究和跨层机制 |
| System Dynamics Review | 系统动力学 | 待核 | 3 | 办公室服饰规范的扩散；系统动力学；演练；健康；低收入家庭、房东与租赁住房市场 |
| Communication Research | 传播学及相邻领域 | SSCI Q1 | 2 | superdiffuser特征与行为扩散；私人态度与公开意见解耦 |
| Computational and Mathematical Organization Theory | 交叉学科 | 待核 | 2 | ABM参数及非参数程序敏感性；组织管理ABM实践 |
| Ecological Modelling | 交叉学科 | 待核 | 2 | LLM依据ODD实现规则模型的忠实性；非原作者重建ABM与复制结果 |
| EPJ Data Science | 计算社会科学、复杂系统 | 待核 | 2 | 哲学命题上的AI群体意见变化；低流量技术论坛的活动/网络/内容 |
| Human Communication Research | 传播学及相邻领域 | SSCI Q1 | 2 | 组织企业社交媒体的参与和维持；学习、探索/利用和信息觅食中的顺序媒体选择 |
| Humanities and Social Sciences Communications | 交叉学科 | 待核 | 2 | 社会科学多主体LLM系统的架构与推断主张；LLM赋能ABMS的构件、应用与评价 |
| Information Processing & Management | 人工智能、信息科学 | 待核 | 2 | 大规模社会传播中的角色异质性；GABM网络友谊悖论 |
| Interaction Studies | 传播学及相邻领域 | SSCI Q3 | 2 | 多群体信念、转组与心智推理；人机团队中人类信任的数字孪生表示 |
| Nature Communications | 综合科学 | 待核 | 2 | LLM双人讨论中的立场变化；AI关系网络与政治立场共演 |
| npj Complexity | 计算社会科学、复杂系统 | 待核 | 2 | 随机模拟分布的复现；城市；活动；经验比较 |
| Plos One | 综合科学 | 待核 | 2 | 同立场LLM双人回音室与会话偏向；无家可归人口进入和离开住房援助体系 |
| Political Analysis | 政治学、研究方法 | 待核 | 2 | ChatGPT合成政治调查回答；由真实美国调查人口背景条件化的GPT-3合成受访者 |
| 国际新闻界 | 新闻传播学 | CSSCI | 2 | 互联网广告市场中的流量欺诈与治理；疫情信息、病毒和防控干预共同演化 |
| 新闻与传播评论 | 新闻传播学 | CSSCI | 2 | 集体把关与竞争传播；LLM虚拟被试与传播实验复刻 |
| 新闻大学 | 新闻传播学 | CSSCI | 2 | 双重意见气候、社交机器人与沉默螺旋；pending：民意合成及思维链任务待正式摘要确认 |
| ACM Computing Surveys | 人工智能、信息科学 | 待核 | 1 | LLM驱动个体、情境和社会层次模拟的文献、构件与评价方法 |
| ACM Transactions on Intelligent Systems and Technology | 人工智能、信息科学 | 待核 | 1 | 个人日常活动序列生成 |
| ACM Transactions on Social Computing | 计算社会科学、复杂系统 | 待核 | 1 | 研究者干预投递方式与合作过程 |
| Advances in Methods and Practices in Psychological Science | 交叉学科 | 待核 | 1 | LLM社会科学应用的评价与报告 |
| Ai | 交叉学科 | 待核 | 1 | 研究者协议化控制的生成式社会实验 |
| AI and Ethics | 交叉学科 | 待核 | 1 | 社交媒体推荐信号与转发动态 |
| Artificial Intelligence Review | 人工智能、信息科学 | 待核 | 1 | 生成式社会模拟验证实践 |
| Communication Theory | 传播学及相邻领域 | SSCI Q1 | 1 | 消息差异与说服 |
| Communications Earth & Environment | 交叉学科 | 待核 | 1 | 经济；气候；耦合政策 |
| Environmental Modelling & Software | 交叉学科 | 待核 | 1 | ODD标准的长期使用、扩展与共同体采纳 |
| Frontiers in Artificial Intelligence | 人工智能、信息科学 | 待核 | 1 | 生成式社会模拟的微观到宏观效度问题 |
| Frontiers in Social Psychology | 交叉学科 | 待核 | 1 | 行为理论到数学模型的形式化 |
| Health Research Policy and Systems | 交叉学科 | 待核 | 1 | 参与式；政策；研究治理 |
| IEEE Transactions on Computational Social Systems | 人工智能、信息科学 | 待核 | 1 | 可配置网络主体仿真平台 |
| Ieee Transactions On Professional Communication | 传播学及相邻领域 | SSCI Q2 | 1 | Twitter消息重复与扩散 |
| Information Communication & Society | 传播学及相邻领域 | SSCI Q1 | 1 | 线上/线下网络、算法过滤与回音室 |
| International Journal of Business Communication | 传播学及相邻领域 | SSCI Q1 | 1 | 商业组织沟通的微观互动与宏观涌现 |
| International Journal of Microsimulation | 交叉学科 | 待核 | 1 | 美国联邦税收与福利政策 |
| International Journal of Press-Politics | 传播学及相邻领域 | SSCI Q1 | 1 | GPT回答中的记者职业文化代表性 |
| International Journal Of Public Opinion Research | 传播学及相邻领域 | SSCI Q2 | 1 | 问卷理解与框架措辞 |
| International Journal of Social Research Methodology | 交叉学科 | 待核 | 1 | ABM资料使用透明性 |
| Journal of Economic Interaction and Coordination | 交叉学科 | 待核 | 1 | 公共品实验中异质合作策略 |
| Journal of Information Technology & Politics | 传播学及相邻领域 | SSCI Q2 | 1 | 智利政治人物点赞、信号及选民信念 |
| Journal Of Language And Social Psychology | 传播学及相邻领域 | SSCI Q1 | 1 | 生成AI与真人对材料真假的判断 |
| Journal of Simulation | 交叉学科 | 待核 | 1 | ABM日志与过程解释 |
| Journal of Social Computing | 计算社会科学、复杂系统 | 待核 | 1 | 合成主体推断边界 |
| Journal of the Royal Society Interface | 交叉学科 | 待核 | 1 | 身份偏向与网络聚集共同决定的意见过程 |
| Nature | 综合科学 | 待核 | 1 | 美国预注册调查实验及megastudy的模拟参与者和处理效应 |
| New Media & Society | 传播学及相邻领域 | SSCI Q1 | 1 | 职业persona中的阶级、品味和惯习表征 |
| Public Opinion Quarterly | 传播学及相邻领域 | SSCI Q1 | 1 | LLM合成联合实验参与者 |
| Public Relations Review | 传播学及相邻领域 | SSCI Q1 | 1 | 灾难期间社交媒体话题的时间增长 |
| Reviews of Modern Physics | 交叉学科 | 待核 | 1 | 意见动力学的微观规则与宏观现象 |
| Science Advances | 综合科学 | 待核 | 1 | AI规范与集体偏向 |
| Scientific Reports | 综合科学 | 待核 | 1 | GPT-4对真实人格特征的问卷仿真 |
| Social Networks | 计算社会科学、复杂系统 | 待核 | 1 | 组织咨询网络中的地位、认知过载与局部信息 |
| Social Science Computer Review | 交叉学科 | 待核 | 1 | 选择接触、讨论同质与情感极化 |
| Social Science Research | 交叉学科 | 待核 | 1 | 教师经验暴露差距 |
| Transactions of the Association for Computational Linguistics | 交叉学科 | 待核 | 1 | 独立合成问卷回答及响应偏向 |
| Transportation Research Part C: Emerging Technologies | 交叉学科 | 待核 | 1 | 旅客个体学习与路线调整行为 |
| 全球传媒学刊 | 新闻传播学 | CSSCI | 1 | LLM传播研究的方法范围 |
| 山东大学学报（哲学社会科学版） | 交叉学科 | 待核 | 1 | 复杂社会系统及社会治理建模 |
| 情报杂志 | 交叉学科 | 待核 | 1 | 国产大模型舆情演化 |
| 新闻界 | 新闻传播学 | CSSCI | 1 | 计算传播仿真的理论转译与经验参照 |
| 智能社会研究 | 交叉学科 | 待核 | 1 | ABM向GABM的方法转变 |
| 未来传播 | 新闻传播学 | 待核 | 1 | 城乡互动、知识鸿沟及网络演化 |
| 知识管理论坛 | 交叉学科 | 待核 | 1 | 网络舆情传播与治理干预 |
| 系统仿真学报 | 交叉学科 | 待核 | 1 | LLM社交网络仿真文献 |

</details>

国际会议也是生成式社会模拟的重要发表渠道，包括ACL、EMNLP、ICML、NeurIPS、ICLR、UIST、ICWSM等。

### 4.3 新闻传播学期刊的发表情况与选题特征

| 期刊 | 所属领域 | 收录与分区 | 频数 | 相关研究关注 |
|---|---|---|---:|---|
| Computational Communication Research | 传播学及相邻领域 | SJR Q1（JCR待核） | 5 | 少数协调、新信息及长期意见分布；沟通声誉、欺骗与群体冻结；LLM说服网络；不同网络中的假新闻转发与干预；计算传播论文的材料可得与结果重现 |
| Journal Of Communication | 传播学及相邻领域 | SSCI Q1 | 5 | AI角色对真人材料的真假判断；广播与同伴扩散的公共话语整合；情绪管理与媒体选择；媒体与公众政治极化的双向适应；Bilibili国家内容的推荐转移与自强化 |
| Media and Communication | 传播学及相邻领域 | SSCI Q1 | 3 | 南非疫苗话语、媒体退出与信息空缺；韩国劳动政策偏好；在线社区的系统研究和跨层机制 |
| Communication Research | 传播学及相邻领域 | SSCI Q1 | 2 | superdiffuser特征与行为扩散；私人态度与公开意见解耦 |
| Human Communication Research | 传播学及相邻领域 | SSCI Q1 | 2 | 组织企业社交媒体的参与和维持；学习、探索/利用和信息觅食中的顺序媒体选择 |
| Interaction Studies | 传播学及相邻领域 | SSCI Q3 | 2 | 多群体信念、转组与心智推理；人机团队中人类信任的数字孪生表示 |
| 国际新闻界 | 新闻传播学 | CSSCI | 2 | 互联网广告市场中的流量欺诈与治理；疫情信息、病毒和防控干预共同演化 |
| 新闻与传播评论 | 新闻传播学 | CSSCI | 2 | 集体把关与竞争传播；LLM虚拟被试与传播实验复刻 |
| 新闻大学 | 新闻传播学 | CSSCI | 2 | 双重意见气候、社交机器人与沉默螺旋；pending：民意合成及思维链任务待正式摘要确认 |
| Communication Theory | 传播学及相邻领域 | SSCI Q1 | 1 | 消息差异与说服 |
| Ieee Transactions On Professional Communication | 传播学及相邻领域 | SSCI Q2 | 1 | Twitter消息重复与扩散 |
| Information Communication & Society | 传播学及相邻领域 | SSCI Q1 | 1 | 线上/线下网络、算法过滤与回音室 |
| International Journal of Business Communication | 传播学及相邻领域 | SSCI Q1 | 1 | 商业组织沟通的微观互动与宏观涌现 |
| International Journal of Press-Politics | 传播学及相邻领域 | SSCI Q1 | 1 | GPT回答中的记者职业文化代表性 |
| International Journal Of Public Opinion Research | 传播学及相邻领域 | SSCI Q2 | 1 | 问卷理解与框架措辞 |
| Journal of Information Technology & Politics | 传播学及相邻领域 | SSCI Q2 | 1 | 智利政治人物点赞、信号及选民信念 |
| Journal Of Language And Social Psychology | 传播学及相邻领域 | SSCI Q1 | 1 | 生成AI与真人对材料真假的判断 |
| New Media & Society | 传播学及相邻领域 | SSCI Q1 | 1 | 职业persona中的阶级、品味和惯习表征 |
| Public Opinion Quarterly | 传播学及相邻领域 | SSCI Q1 | 1 | LLM合成联合实验参与者 |
| Public Relations Review | 传播学及相邻领域 | SSCI Q1 | 1 | 灾难期间社交媒体话题的时间增长 |
| 全球传媒学刊 | 新闻传播学 | CSSCI | 1 | LLM传播研究的方法范围 |
| 新闻界 | 新闻传播学 | CSSCI | 1 | 计算传播仿真的理论转译与经验参照 |
| 未来传播 | 新闻传播学 | 待核 | 1 | 城乡互动、知识鸿沟及网络演化 |

相关研究主要涉及意见形成与舆论演化、信息扩散与传播网络、传播行为与社会情境、合成样本与模拟有效性。传统ABM与生成式主体研究均已有发表先例。

**[具体发表文章及研究内容（非JASSS期刊，逐篇清单）](JOURNAL_ARTICLE_DETAILS.md)**

*分区依据[JCR目录快照](../../coverage-sprint-2026-11-29/ssci_universe_jcr2025_2026.json)及此前讨论；未核实者标待核。频数依据[分类总表](SCREENING_FOUR_PATHS_2026-11-29.csv)，期刊名称按归一规则合并。选题特征来自实际论文，不代表录用概率。*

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

当主体通过自然语言开展互动，群体的意见趋同可能来自社会输入，也可能来自语言模型自身的生成倾向。以下研究分别利用无互动基线、条件化采纳概率、贝叶斯参数分解与对话偏向测量，比较不同解释。

<details>

<summary><strong>05｜Chuang等（2024）｜意见动力学与确认偏误｜Findings of NAACL</strong></summary>

**[Simulating Opinion Dynamics with Networks of LLM-based Agents](https://doi.org/10.18653/v1/2024.findings-naacl.211)**（R001）

| 文章信息 | 内容 |
|---|---|
| **作者** | Yun-Shiuan Chuang; Agam Goyal; Nikunj Harlalka; Siddharth Suresh; Robert Hawkins; Sijia Yang; Dhavan Shah; Junjie Hu; Timothy T. Rogers |
| **发表年份** | 2024 |
| **发表期刊／会议** | Findings of the Association for Computational Linguistics: NAACL 2024 |
| **卷期／页码** | Pages 3326–3346 |
| **发表日期** | 正式会议出版月：2024/6（页面未给出独立在线日） |
| **DOI** | [10.18653/v1/2024.findings-naacl.211](https://doi.org/10.18653/v1/2024.findings-naacl.211) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://aclanthology.org/2024.findings-naacl.211/](https://aclanthology.org/2024.findings-naacl.211/) |

**Abstract（英文原文）**

Abstract Accurately simulating human opinion dynamics is crucial for understanding a variety of societal phenomena, including polarization and the spread of misinformation. However, the agent-based models (ABMs) commonly used for such simulations often over-simplify human behavior. We propose a new approach to simulating opinion dynamics based on populations of Large Language Models (LLMs). Our findings reveal a strong inherent bias in LLM agents towards producing accurate information, leading simulated agents to consensus in line with scientific reality. This bias limits their utility for understanding resistance to consensus views on issues like climate change. After inducing confirmation bias through prompt engineering, however, we observed opinion fragmentation in line with existing agent-based modeling and opinion dynamics research. These insights highlight the promise and limitations of LLM agents in this domain and suggest a path forward: refining LLMs with real-world discourse to better simulate the evolution of human beliefs.

**摘要（中文全文翻译）**

准确模拟人类意见动力学对于理解极化、虚假信息传播等多种社会现象至关重要。然而，常用于此类模拟的基于主体的模型（ABM）往往过度简化人类行为。我们提出一种基于大语言模型（LLM）群体的意见动力学模拟新方法。研究发现，LLM智能体具有较强的生成准确信息的内在偏向，使模拟主体形成与科学事实一致的共识。这种偏向限制了它们在理解气候变化等议题上公众为何抵制共识性观点方面的用途。然而，通过提示工程引入确认偏误后，我们观察到与既有主体建模及意见动力学研究一致的意见碎片化现象。这些发现揭示了LLM智能体在这一领域的潜力和局限，并指出未来方向：利用现实世界的话语材料进一步改进LLM，以更好地模拟人类信念的演化。

**研究问题：** LLM智能体网络观察到的共识，究竟是社会互动产生的结果，还是个体在没有社会输入时也会出现的立场漂移？

**研究设计：** 10名主体、100个交互步骤，GPT-3.5-turbo-16k，温度0.7；FLAN-T5-XXL根据文本读出意见。15个具有真假判断的议题，比较真/假陈述框架、无/弱/强确认偏误提示及累积/反思式记忆。设置不互动而反复询问的基线。B为终点平均意见，D为终点意见标准差；二者分别表示群体方向和分散。

![意见动力学与确认偏误](figures/sec5_05_r001.svg)

**核心发现：** Table 1中，累积记忆、假陈述框架下，无确认偏误的B=-1.33（SE=.17）、D=.60（SE=.11）；弱偏误D=.87（.12），强偏误D=1.24（.11）。真陈述下无偏误B=.52（.31）、D=.66（.11），强偏误D=1.52（.05）。这些是跨15议题汇总，不能当作独立随机种子误差。无互动基线本身也朝模型偏好方向移动；确认偏误提示可保持或扩大分散。对于全体初始支持假陈述的特定条件，立场可朝真实方向移动却不完全翻转（p.3333示例约-2到-1.2）。文章讨论模型训练与对齐倾向，但没有独立操纵RLHF。

**学术贡献：** 在生成式意见动力学中引入可区分社会影响和生成偏向的实验对照；将平均态度、分散程度和互动条件分别观察。

**讨论：** LLM群体意见趋同不能仅由社会交互解释，因为孤立主体也可能系统性漂移；社会输入的影响需相对于无互动基线及初始偏向进行辨识。

**与Agent-EX：** B0具有相近的反事实功能，但我们的匹配种子、固定保度网络和公开表达/私人立场分层不同。可比较同议题、同初态下B0与B1/B2的群体均值和分散变化；不可直接称已识别确认偏误或模型对齐的因果效应。

**实际读本：** A｜正式会议全文；[正文或摘要入口](https://aclanthology.org/2024.findings-naacl.211.pdf)。**定位：** §2–4；Table 1（印刷页3330）；Figs.4、6；p.3333。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#05-r001)

</details>

<details>

<summary><strong>06｜Cau等（2025）｜选择性赞同与说服｜EPJ Data Science</strong></summary>

**[Selective agreement, not sycophancy: investigating opinion dynamics in LLM interactions](https://doi.org/10.1140/epjds/s13688-025-00579-1)**（R002）

| 文章信息 | 内容 |
|---|---|
| **作者** | Erica Cau; Valentina Pansanella; Dino Pedreschi; Giulio Rossetti |
| **发表年份** | 2025 |
| **发表期刊／会议** | EPJ Data Science |
| **卷期／页码** | Volume 14; Issue 1; Article 59 |
| **发表日期** | 在线：2025-08-15 |
| **DOI** | [10.1140/epjds/s13688-025-00579-1](https://doi.org/10.1140/epjds/s13688-025-00579-1) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://doi.org/10.1140/epjds/s13688-025-00579-1](https://doi.org/10.1140/epjds/s13688-025-00579-1) |

**Abstract（英文原文）**

Understanding how opinions evolve is essential for addressing phenomena such as polarization, radicalization, and consensus formation. In this work, we investigate how language shapes opinion dynamics among Large Language Model (LLM) agents by simulating multi-round debates.Using our framework, we find that agent populations consistently converge toward agreement, not through sycophancy or blind conformity, but via a structured and asymmetric persuasion process. Agents are more likely to accept, and thus be persuaded by, opinions that are more agreeable relative to the discussion framing, revealing a directional bias in how opinions evolve. LLM agents selectively adopt peers’ views, showing neither bounded confidence nor indiscriminate agreement. Moreover, agents frequently produce fallacious arguments, and are significantly influenced by them: logical fallacies, especially those of relevance and credibility, play a measurable role in driving opinion change. These results not only uncover emergent behaviours in agents’ dynamics, but also highlight the dual role of LLMs as both generators and victims of flawed reasoning, raising important considerations for their deployment in socially sensitive contexts.

**摘要（中文全文翻译）**

理解意见如何演化，对于应对极化、激进化和共识形成等现象至关重要。本研究通过模拟多轮辩论，考察语言如何塑造大语言模型（LLM）智能体之间的意见动力学。借助这一框架，我们发现智能体群体持续趋向共识，这一过程并非通过迎合或盲目从众实现，而是通过一种具有结构性和不对称性的说服过程实现。智能体更可能接受相对于讨论框架而言更加倾向赞同的意见，并因而被其说服，揭示了意见演化中的方向性偏向。LLM智能体有选择地采纳同伴观点，既未表现出有界信心，也未表现出无差别赞同。此外，智能体经常生成存在逻辑谬误的论据，并受到这些论据的显著影响：逻辑谬误，尤其是涉及相关性和可信度的谬误，在推动意见变化方面具有可测量的作用。这些结果揭示了智能体动力学中的涌现行为，也突显LLM既是错误推理的生成者，又是其受影响者的双重角色，为在社会敏感情境中部署LLM提出了重要的考量。

**研究问题：** LLM意见趋同是简单的无差别迎合（sycophancy），还是主体对不同方向的论据进行选择性采纳？

**研究设计：** LODAS模型140个主体，立场七级（0–6），Mistral-7B-Instruct和Llama-3-8B；忒修斯之船是否为同一对象的正反问题框架，没有客观真假答案。比较均衡、极化、不均衡初态，12个设置各10次运行，随机配对论辩。计算对话者意见转移及接受/拒绝方向，构造随机±1/0更新参照；分析有效簇数及讨论文本。

![选择性赞同与说服](figures/sec5_06_r002.svg)

**核心发现：** 以Fig.4为例，Mistral面对比自己更赞同陈述的对象时，采纳概率超过60%；面对更不赞同陈述的对象时约20%，Llama的方向差异更弱。这里方向指相对命题措辞的赞同，不是政治左右。Fig.5显示真实语言互动的有效簇数减少。意见趋同伴随非对称采纳，不能概括为均等地迎合交流对象。论证谬误与采纳的关联不是随机干预产生的因果效应。

**学术贡献：** 将注意力从单一宏观分散指标推进到微观意见转移的方向性，比较竞争性社会影响解释。

**讨论：** LLM意见趋同可能源于方向不对称的选择性赞同，而非不加区分的对话迎合；分析意见变化应同时考察论辩方向和条件化转移概率。

**与Agent-EX：** 在实际feed和更新记录中区分目标立场、接触内容、移动方向及不变概率，有助于把意见分布变化解释为具体互动过程，而不只是报告方差。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://link.springer.com/article/10.1140/epjds/s13688-025-00579-1)。**定位：** Methods；Figs.3–6，尤其Fig.4采纳方向与Fig.5有效簇数。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#06-r002)

</details>

<details>

<summary><strong>07｜Brockers等（2026）｜互动效应与模型偏向｜Nature Communications</strong></summary>

**[Disentangling interaction and bias effects in opinion dynamics of large language models](https://doi.org/10.1038/s41467-026-77340-3)**（R004）

| 文章信息 | 内容 |
|---|---|
| **作者** | Vincent C. Brockers; David A. Ehrlich; Viola Priesemann |
| **发表年份** | 2026 |
| **发表期刊／会议** | Nature Communications |
| **卷期／页码** | Volume 17; Issue 1; Article 10077 |
| **发表日期** | 在线：2026-09-22 |
| **DOI** | [10.1038/s41467-026-77340-3](https://doi.org/10.1038/s41467-026-77340-3) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://doi.org/10.1038/s41467-026-77340-3](https://doi.org/10.1038/s41467-026-77340-3) |

**Abstract（英文原文）**

Large Language Models are increasingly used to simulate human opinion dynamics, yet the effect of genuine interaction is often obscured by systematic biases. We develop a Bayesian framework to disentangle and quantify three such biases: (i) A topic bias toward the LLM’s default stance; (ii) an agreement bias favoring agreement to the prompted statement irrespective of the question; and (iii) an anchoring bias toward the initiating agent’s stance. We apply this framework to various LLMs that performed multi-step dialogs on 12 different questions from climate change and societal justice to music preferences. We find that opinion trajectories tend to quickly converge to a shared attractor, with the influence of both interaction and biases decaying over time, and with the impact of biases differing between LLMs. In addition, we show that fine-tuning an LLM on different sets of strongly opinionated statements (including misinformation) shifts the opinion attractor correspondingly. By exposing stark differences between LLMs and providing quantitative tools for comparing interaction and bias contributions to opinion shifts in LLM agent discussions, our approach highlights both promises and pitfalls of using LLMs as proxies for human behavior.

**摘要（中文全文翻译）**

大语言模型越来越多地被用于模拟人类意见动力学，但真实互动的作用常被系统性偏向所掩盖。我们构建一个贝叶斯框架，用于区分和量化三类偏向：（i）趋向LLM默认立场的话题偏向；（ii）无论问题为何均倾向赞同提示中陈述的赞同偏向；（iii）趋向发起智能体立场的锚定偏向。我们将该框架应用于多种LLM，这些模型围绕12个不同问题展开多步对话，涉及气候变化、社会正义乃至音乐偏好。我们发现，意见轨迹往往迅速收敛至共同吸引子，互动及偏向的影响均随时间衰减，而且偏向的作用因LLM而异。此外，我们表明，使用不同的强立场陈述集合（包括虚假信息）对LLM进行微调，会相应改变意见吸引子。通过揭示不同LLM之间的显著差异，并提供量化工具比较LLM智能体讨论中互动与偏向对意见变化的贡献，本研究的方法突显了将LLM用作人类行为替代模型的潜力与风险。

**研究问题：** 如何在同一模型中区分对话对象的意见影响，以及LLM自身的话题默认立场、赞同措辞倾向和初始立场锚定？

**研究设计：** 六模型、12议题、双人五轮讨论，五档初始立场的5×5组合共25条讨论配置，不是25个独立匹配seed。立场读出为响应token分布的期望，不确定性为该分布的熵。将话题默认位置、赞同偏向、初态锚定、对方立场差异所带来的互动项纳入层级贝叶斯响应函数，允许效应衰减；比较增添各项后的留一预测解释度。另以气候议题Mixtral微调为干预实例。

![互动效应与模型偏向](figures/sec5_07_r004.svg)

**核心发现：** Fig.6显示话题偏向在多数模型中解释主要结构，而互动项等仍提供模型间的差异信息，GPT/Grok相对互动作用较大。多数效应会随时间改变或衰减，DolphinMixtral表现不同。Fig.7的微调改变相对互动与偏向关系；Fig.8中响应熵与下一步变化方差的相关，Llama约.38，Qwen约.95，表明不确定性与变化的联系具有模型差异。熵不等于群体意见标准差。

**学术贡献：** 将偏向和社会影响由互相竞争的笼统解释转化为可共同估计、可比较预测增益的参数结构。结果的可解释性依赖指定函数及测量，并非脱离假设的普遍机制识别。

**讨论：** 语言主体的意见变化可由话题偏向、初始锚定、赞同倾向与社会互动共同解释，其中话题偏向常具有较强解释力，但不同模型仍呈现不同的互动贡献。

**与Agent-EX：** 我们的B0可用于估计无社会输入时的漂移参照，但不能自动得到本文的参数分解。若进一步估计受众对不同方向feed的响应，需要明确重复单位、尺度及参数可识别性。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://www.nature.com/articles/s41467-026-77340-3?error=cookies_not_supported)。**定位：** Results；Eq.1；Figs.6–8；Methods（Simulating discussions／Bayesian modeling）。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#07-r004)

</details>

<details>

<summary><strong>08｜Coppolillo等（2026）｜对话偏向｜PLOS ONE</strong></summary>

**[Unmasking conversational bias in AI multiagent systems](https://doi.org/10.1371/journal.pone.0355458)**（R014）

| 文章信息 | 内容 |
|---|---|
| **作者** | Erica Coppolillo; Giuseppe Manco; Luca Maria Aiello |
| **发表年份** | 2026 |
| **发表期刊／会议** | PLOS One |
| **卷期／页码** | Volume 21; Issue 8; Article e0355458 |
| **发表日期** | 在线：2026-08-18 |
| **DOI** | [10.1371/journal.pone.0355458](https://doi.org/10.1371/journal.pone.0355458) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355458](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355458) |

**Abstract（英文原文）**

Detecting biases in the outputs produced by generative models is essential to reduce the potential risks associated with their application in critical settings. However, the majority of existing methodologies for identifying biases in generated text consider the models in isolation, overlooking the contextual dynamics of multi-agent systems. In particular, biases emerging from interactions among conversational agents remain largely unexplored. To address this gap, we present a framework designed to quantify biases within multi-agent systems of conversational Large Language Models (LLMs). Our approach involves simulating small echo chambers, where pairs of LLMs, initialized with aligned perspectives on a polarizing topic, engage in discussions. Contrary to expectations, we observe significant shifts in the stance expressed in the generated messages, particularly within echo chambers where all agents initially express conservative viewpoints, in line with the well-documented political bias of many LLMs toward liberal positions. Crucially, the bias observed in the echo-chamber experiment remains undetected by current state-of-the-art bias detection methods that rely on questionnaires. This highlights a critical need for the development of a more sophisticated toolkit for bias detection and mitigation for AI multi-agent systems.

**摘要（中文全文翻译）**

识别生成式模型输出中的偏向，对于降低其在关键情境中应用所带来的潜在风险至关重要。然而，现有识别生成文本偏向的方法大多孤立地考察模型，忽略多智能体系统中的情境动力学。尤其是，对话智能体之间互动所产生的偏向仍在很大程度上缺乏研究。为填补这一缺口，我们提出一种量化对话式大语言模型（LLM）多智能体系统内部偏向的框架。我们的方法模拟小型回音室：将一对LLM初始化为对某个极化议题持有一致观点，并让它们展开讨论。与预期相反，我们观察到生成消息所表达的立场发生显著变化，尤其是在所有智能体最初均表达保守观点的回音室中，这与许多LLM具有趋向自由主义立场的政治偏向这一已有充分记录的现象一致。关键在于，当前依赖问卷的先进偏向检测方法未能识别回音室实验中观察到的偏向。这凸显了开发更加完善的工具体系以检测和缓解AI多智能体系统偏向的迫切需要。

**研究问题：** 单次问答未显示的立场偏向，在同立场主体的多轮对话中是否会出现？

**研究设计：** 两名具有相同强立场的主体，20条公开消息，8个美国政治议题、9种模型；每模型×议题×初态名义50条对话，部分拒绝条件不能当作已完成。分类器将消息映射到五级立场并写回生成者system prompt，因而读出参与后续生成。比较单次问答的10次平均偏离和多轮对话内的最大绝对偏离再跨对话平均。

![对话偏向](figures/sec5_08_r014.svg)

**核心发现：** 多轮对话中观察到更多按作者定义的立场漂移，方向因议题和模型而异；部分保守初态朝自由方向移动。作者通过提示、消息长度及若干规模变化进行敏感性考察。既有阅读卡记录人工消息标注的macro-F1=.84、另一分类器在特定100条对话中的漂移判定一致率84%，这两个数值对应不同层次。最大偏离与单次平均偏离的统计机会不同；更长轨迹本身也增加观察到一次漂移的机会。

**学术贡献：** 把模型偏向研究从孤立问答扩展到持续互动；同时凸显立场读出及其回写在模拟中可能形成额外反馈。

**讨论：** 持续对话可揭示单次问答未充分呈现的模型立场漂移；偏向比较必须明确基准、测量统计量、观察机会及状态反馈机制。

**与Agent-EX：** 需要分别评价公开表达、私人态度以及分类器对它们的读出，说明分类是否进入下一轮生成。不能将文本测量误差直接等同于真实心理变化。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0355458)。**定位：** Experimental setup；Results；Figs.2–4；Opinion signal sensitivity／Table 3。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#08-r014)

</details>

**小结：** 四篇研究共同将意见趋同从一个宏观结果推进为可比较的机制问题：无互动漂移、选择性采纳、话题及锚定偏向、互动与测量反馈都可能参与意见演化。关键是把具体机制与对应的对照设计、测量定义联系起来。

---

### 5.3 动态网络、表达与传播演化

生成式社会模拟使社会关系、信息接触、语言表达和意见状态能够在同一计算环境中发生反馈。研究既可以在给定网络下比较传播后果，也可以把关系选择和议题变化本身作为待解释的社会过程。

<details>

<summary><strong>09｜Jin与Guo（2025）｜社交媒体影响力与动态关注关系｜JASSS</strong></summary>

**[Synthetic Social Media Influence Experimentation Via an Agentic Reinforcement Learning Large Language Model Bot](https://doi.org/10.18564/jasss.5726)**（R003）

| 文章信息 | 内容 |
|---|---|
| **作者** | Bailu Jin; Weisi Guo |
| **发表年份** | 2025 |
| **发表期刊／会议** | Journal of Artificial Societies and Social Simulation |
| **卷期／页码** | Volume 28; Issue 3; Article 6 |
| **发表日期** | 发表：2025-06-30 |
| **DOI** | [10.18564/jasss.5726](https://doi.org/10.18564/jasss.5726) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://www.jasss.org/28/3/6.html](https://www.jasss.org/28/3/6.html) |

**Abstract（英文原文）**

Understanding the dynamics of public opinion evolution on online social platforms is crucial for understanding influence mechanisms and the provenance of information.  Traditional influence analysis is typically divided into qualitative assessments of personal attributes (e.g., psychology of influence) and quantitative evaluations of influence power mechanisms (e.g., social network analysis). One challenge faced by researchers is the ethics of real-world experimentation and the lack of social influence data. In this study, we provide a novel simulated environment that combines agentic intelligence with Large Language Models (LLMs) to test topic-specific influence mechanisms ethically. Our framework contains agents that generate posts, form opinions on specific topics, and socially follow/unfollow each other based on the outcome of discussions. This simulation allows researchers to observe the evolution of how opinions form and how influence leaders emerge. Using our own framework, we design an opinion leader that utilizes Reinforcement Learning (RL) to adapt its linguistic interaction with the community to maximize its influence and followers over time. Our current findings reveal that constraining the action space and incorporating self-observation are key factors for achieving stable and consistent opinion leader generation for topic-specific influence. This demonstrates the simulation framework's capacity to create agents that can adapt to complex and unpredictable social dynamics. The work is important in an age of increasing online influence on social attitudes and emerging technologies.

**摘要（中文全文翻译）**

理解在线社交平台上公众意见演化的动力学，对于理解影响机制和信息来源至关重要。传统影响力分析通常分为对个人属性的定性评估（例如影响的心理机制），以及对影响力作用机制的定量评估（例如社会网络分析）。研究者面临的一个挑战是现实实验的伦理问题以及社会影响数据的缺乏。本研究提供一种新型模拟环境，将智能体智能与大语言模型（LLM）相结合，以符合伦理的方式检验特定议题上的影响机制。我们的框架包含能够生成帖子、对特定议题形成意见，并根据讨论结果相互关注或取消关注的智能体。该模拟使研究者能够观察意见形成的演化过程以及意见领袖如何涌现。利用这一框架，我们设计了一个采用强化学习（RL）的意见领袖，使其能够调整与社区的语言互动，从而随时间推移最大化自身影响力和关注者数量。当前研究发现，限制行动空间并引入自我观察，是实现稳定、一致的特定议题意见领袖生成的关键因素。这表明该模拟框架能够创建适应复杂且难以预测的社会动力学的智能体。在在线影响对社会态度的作用日益增强、技术不断涌现的时代，这项研究具有重要意义。

**研究问题：** 如何在合成社交媒体中同时模拟普通用户的语言表达、动态关注关系和以提升影响力为目的的策略型主体？

**研究设计：** 普通主体根据已有帖子和关注者的帖子生成内容；用pro/con条件困惑度比值提取立场，按立场一致性进行关注/取关。既有阅读卡核对N=20、50步的生成条件演示。另设RL主体，使用Q-learning从五种离散动作中选择，以粉丝增长作为奖励；动作库与普通LLM主体的自然语言生成并不相同。

![社交媒体影响力与动态关注关系](figures/sec5_09_r003.svg)

**核心发现：** 不同生成方式改变意见分散和传播过程；受限动作集合及对自身状态的观察有助于强化学习过程趋于稳定。Figs.4–7属于不同实验块，意见演化演示与RL奖励曲线不能合并成同一组独立重复。公开帖子派生的意见没有另设独立私人态度层。

**学术贡献：** 将生成式语言行为、显式网络反馈及策略学习耦合，展示如何在同一社会环境中表示不同目标和决策形式的行动者。

**讨论：** 生成式社交媒体模拟可以将文本表达、立场读出及关系选择组织为闭环，并加入优化影响力的策略主体；关系反馈与策略目标会改变可观察的群体过程。

**与Agent-EX：** 固定网络的受控对比有利于分离曝光结构与生成行为；动态关系则适于考察网络本身的形成。两种设计互补，不能以是否动态为单一质量标准。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://www.jasss.org/28/3/6.html)。**定位：** Simulated social environment；Agent design；Eq.4；Figs.2、4–7。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#09-r003)

</details>

<details>

<summary><strong>10｜Gu等（2025）｜回音室形成｜arXiv</strong></summary>

**[Large Language Model Driven Agents for Simulating Echo Chamber Formation](https://arxiv.org/abs/2502.18138)**（R018）

| 文章信息 | 内容 |
|---|---|
| **作者** | Chenhao Gu; Ling Luo; Zainab Razia Zaidi; Shanika Karunasekera |
| **发表年份** | 2025 |
| **发表期刊／会议** | arXiv（作者预印本） |
| **卷期／页码** | not_applicable：arXiv无卷期/页码 |
| **发表日期** | 作者版本日期：2025/02/25 |
| **DOI** | [10.48550/arXiv.2502.18138](https://doi.org/10.48550/arXiv.2502.18138) |
| **摘要版本** | arXiv:2502.18138v1（2025-02-25） |
| **摘要来源** | [https://arxiv.org/html/2502.18138v1](https://arxiv.org/html/2502.18138v1) |

**Abstract（英文原文）**

The rise of echo chambers on social media platforms has heightened concerns about polarization and the reinforcement of existing beliefs. Traditional approaches for simulating echo chamber formation have often relied on predefined rules and numerical simulations, which, while insightful, may lack the nuance needed to capture complex, real-world interactions. In this paper, we present a novel framework that leverages large language models (LLMs) as generative agents to simulate echo chamber dynamics within social networks. The novelty of our approach is that it incorporates both opinion updates and network rewiring behaviors driven by LLMs, allowing for a context-aware and semantically rich simulation of social interactions. Additionally, we utilize real-world Twitter (now X) data to benchmark the LLM-based simulation against actual social media behaviors, providing insights into the accuracy and realism of the generated opinion trends. Our results demonstrate the efficacy of LLMs in modeling echo chamber formation, capturing both structural and semantic dimensions of opinion clustering.

**摘要（中文全文翻译）**

社交媒体平台上回音室的兴起加剧了人们对极化及既有信念强化的担忧。传统模拟回音室形成的方法通常依赖预先定义的规则和数值模拟，尽管能够提供洞见，却可能缺乏刻画现实世界复杂互动所需的细致程度。本文提出一种新框架，利用大语言模型（LLM）作为生成式智能体，模拟社会网络中的回音室动力学。该方法的创新在于同时纳入由LLM驱动的意见更新和网络重连行为，使社会互动模拟能够感知情境并具有丰富的语义。此外，我们利用现实世界的Twitter（现为X）数据，将基于LLM的模拟与实际社交媒体行为进行基准比较，从而认识生成意见趋势的准确性和真实性。研究结果表明，LLM能够有效模拟回音室形成，刻画意见聚类的结构和语义两个维度。

**研究问题：** 语言生成与动态关系相结合，能否较传统方程模型更接近真实社交媒体中的回音室特征？

**研究设计：** 使用COVID-19疫苗及乌克兰相关Twitter资料，约6000条推文用于构造初始状态；2000个模拟步骤，对六种LLM分别运行5次，并与方程模型比较。主体生成意见、进行互动并更新关系；评价包括模块度、聚类系数、平均路径和密度，也考察语义及立场读出。

![回音室形成](figures/sec5_10_r018.svg)

**核心发现：** Table 1中，疫苗真实网络模块度.7125、聚类系数.0393、平均路径5.1384、密度.0024；GPT-4o-mini分别.7055、.0461、4.9221、.0015。部分Llama/Gemma配置的模块度偏高，模拟网络密度总体偏低。乌克兰议题真实模块度.3706、Gemini .3837、方程模型.4137。Fig.4还显示Meta-Llama的文本格式问题会影响立场提取。不同模型在不同指标上表现不一，不能说LLM在全部指标上普遍优于ABM。

**学术贡献：** 将现实网络结构特征与生成式互动放在同一评价中，使回音室不再只由意见分布来定义。

**讨论：** LLM动态网络可以重现部分经验回音室结构，但结构匹配具有模型和指标差异；需要同时考察网络统计、语言语义与立场测量。

**与Agent-EX：** 模块度、同质性、网络密度与意见分散衡量不同现象。固定图实验应主要解释既定结构对意见的影响，不能宣称已解释回音室网络的生成。

**实际读本：** B｜作者预印本v1；正式发表未核；[正文或摘要入口](https://arxiv.org/html/2502.18138v1)。**定位：** Methods；Table 1；Results／Fig.4。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#10-r018)

</details>

<details>

<summary><strong>11｜Huang与Zhang（2026）｜说服与网络共同演化｜Computational Communication Research</strong></summary>

**[Influence in Motion: Tracing Persuasive Dynamics via Multi‐Agent Networks](https://doi.org/10.5117/CCR2026.2.9.HUAN)**（EN03）

| 文章信息 | 内容 |
|---|---|
| **作者** | Ming Huang; Zi-Ke Zhang |
| **发表年份** | 2026 |
| **发表期刊／会议** | Computational Communication Research |
| **卷期／页码** | Volume 8; Issue 2; 页码未核，不能把题名内编号当页码 |
| **发表日期** | 发表：2026/04/21 |
| **DOI** | [10.5117/CCR2026.2.9.HUAN](https://doi.org/10.5117/CCR2026.2.9.HUAN) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://journal.computationalcommunication.org/article/view/9217](https://journal.computationalcommunication.org/article/view/9217) |

**Abstract（英文原文）**

A bottom–up, reproducible multi-agent simulation framework is presented for investigating opinion dynamics via LLM-based agents embedded in an endogenously evolving small-world network. The study simulates cognitive–affective agents deliberating the real-world controversy over rounds, generating natural-language exchanges, instantaneous appraisals, and systemic reflections. Network topology co-evolves through agent-driven edge rewiring. Community detection and intra-community stance-variance analyses reveal three temporal phases—turbulence, coalescence, consolidation—with opinion variance declining. Correlations between closeness centrality and Influence Score uncover heterogeneous influence patterns, exemplified by positively, negatively, and negligibly correlated agent archetypes. These results demonstrate that LLM-based generative agents can (1) reproduce key opinion and network structural dynamics (H1), (2) self-organize into stable communities with constructive opinion aggregation via endogenous rewiring (H2), and (3) convert network structure into persuasive influence through adaptive discourse strategies (H3). This framework bridges micro-level cognitive–affective processes and macro-level network phenomena, offering a versatile platform for computational communication research.

**摘要（中文全文翻译）**

本文提出一个自下而上、可复现的多智能体模拟框架，通过嵌入内生演化小世界网络的LLM智能体研究意见动力学。研究模拟认知—情感智能体围绕现实世界中的争议展开多轮审议，生成自然语言交流、即时评价和系统性反思。网络拓扑通过智能体驱动的边重连共同演化。群落检测与群落内部立场方差分析揭示了三个时间阶段——动荡、聚合与巩固，意见方差随之下降。接近中心性与影响力得分（Influence Score）之间的相关性揭示了异质性的影响模式，表现为正相关、负相关及相关性微弱的不同智能体类型。结果表明，基于LLM的生成式智能体能够：（1）再现关键的意见及网络结构动力学（H1）；（2）通过内生重连自组织形成稳定群落，并实现建设性的意见聚合（H2）；（3）借助适应性话语策略，将网络结构转化为说服影响力（H3）。该框架连接微观认知—情感过程和宏观网络现象，为计算传播研究提供了具有多种用途的平台。

**证据说明：** 研究设计及发现均依据正式摘要，尚未取得全文；不提供未经核验的主体规模、图号和数值。

**研究问题：** 当语言主体之间的说服、认知与情感变化同关系网络重连相互作用时，影响力与群落结构怎样共同演化？

**研究设计：** 作者提出认知—情感主体，借助自然语言讨论、评价与反思更新，并在小世界网络中让主体内生地调整关系；考察群落、意见方差以及Influence Score与接近中心性之间的关系。

![说服与网络共同演化](figures/sec5_11_en03.svg)

**核心发现：** 作者概括动荡、聚合、巩固三个阶段，报告群落内部方差下降，接近中心性和影响力之间存在正向、负向及不明显等异质关联。

**学术贡献：** 将说服效果、情感和关系形成组织为共同演化过程，与固定网络的意见更新研究形成互补。

**讨论：** Huang与Zhang将自然语言说服与内生关系调整结合，关注网络群落及主体影响力的动态关系（依据正式摘要）。

**尚不能引用：** 两个正式入口已尝试，OJS PDF未能取得，AUP仅返回摘要及全文加载入口。主体数量、议题、独立重复、具体指标公式、数值与图号均不写成已核结果；中心性关系不能直接称为因果作用。

**实际读本：** D｜正式摘要；全文未取得；[正文或摘要入口](https://www.aup-online.com/content/journals/10.5117/CCR2026.2.9.HUAN)。**定位：** 正式摘要；OJS题录 https://journal.computationalcommunication.org/article/view/9217。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#11-en03)

</details>

<details>

<summary><strong>12｜Piao等（2026）｜网络中的意见极化｜Nature Communications</strong></summary>

**[Emergence of polarization in networks of large language model agents](https://doi.org/10.1038/s41467-026-78228-y)**（R013）

| 文章信息 | 内容 |
|---|---|
| **作者** | Jinghua Piao; Zhihong Lu; Chen Gao; Fengli Xu; Qinghua Hu; Fernando P. Santos; Yong Li; James Evans |
| **发表年份** | 2026 |
| **发表期刊／会议** | Nature Communications |
| **卷期／页码** | Volume 17; Issue 1; Article 11463 |
| **发表日期** | 在线：2026-10-08 |
| **DOI** | [10.1038/s41467-026-78228-y](https://doi.org/10.1038/s41467-026-78228-y) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://doi.org/10.1038/s41467-026-78228-y](https://doi.org/10.1038/s41467-026-78228-y) |

**Abstract（英文原文）**

Rapid advances in large language models (LLMs) have empowered autonomous agents to generate social networks, communicate, and form shared and diverging opinions on political issues. However, our understanding of their collective behaviours and underlying mechanisms remains incomplete. In this paper, we simulate networked systems involving thousands of LLM agents across different backbone models (GPT-3.5, GPT-4o, ChatGLM, Llama-3, and DeepSeek-V3), in which agents interact through LLM-guided conversations and update their opinions over time, resulting in the emergence of opinion polarization. We discover that these agents spontaneously develop their own social network with properties characteristic of human social networks, such as homophilic clustering. The collective opinions of these LLM agents evolve in ways that exhibit behavioural patterns consistent with social phenomena and mechanisms widely discussed in empirical studies of human behaviour and opinion-dynamics models. This consistency suggests that LLM agents can serve as a valuable synthetic testbed for exploring hypothetical intervention strategies in networked LLM-agent systems. Using this testbed, we further examine the effects of a range of network- and individual-level interventions, such as promoting more diverse interactions and reducing confirmation bias. Overall, this work not only sheds light on subtle opinion dynamics and collective behaviour of LLM agents from a network perspective, but also demonstrates their potential for testing hypotheses about opinion dynamics and intervention strategies.

**摘要（中文全文翻译）**

大语言模型（LLM）的快速发展使自主智能体能够生成社会网络、开展沟通，并在政治议题上形成共同或分化的意见。然而，我们对其集体行为及潜在机制的认识仍不完整。本文模拟包含数千名LLM智能体的网络化系统，使用不同基础模型（GPT-3.5、GPT-4o、ChatGLM、Llama-3和DeepSeek-V3）；智能体通过LLM引导的对话进行互动并随时间更新意见，从而涌现出意见极化。我们发现，这些智能体自发形成自身社会网络，呈现人类社会网络的典型属性，例如同质性聚类。LLM智能体的集体意见演化呈现出与人类行为经验研究及意见动力学模型中广泛讨论的社会现象和机制一致的行为模式。这种一致性表明，LLM智能体可以成为有价值的合成实验平台，用于探索网络化LLM智能体系统中的假设性干预策略。利用这一实验平台，我们进一步考察了一系列网络层面和个体层面干预措施的效果，例如促进更多样化的互动和减少确认偏误。总体而言，本研究不仅从网络视角揭示LLM智能体细致的意见动力学和集体行为，也展示其用于检验意见动力学及干预策略相关假设的潜力。

**研究问题：** LLM主体的关系选择与政治立场能否形成共同演化，并产生群体极端化及同质聚集？模型的自我不一致怎样影响这一过程？

**研究设计：** 主实验N=1000（主要GPT-3.5），初态近高斯；小世界初图重连概率.001，报告归一化聚类约.99、路径约.71。主体在维持关系与探索新伙伴之间选择，形成有向关系；通过意见、理由、说服消息与更新组织互动。机制实验N=100；考察相同立场配对、自我一致性和外部干预。极化主指标为距中立点的平均绝对距离。

![网络中的意见极化](figures/sec5_12_r013.svg)

**核心发现：** Fig.3中同阵营互动比例上升，各议题终点约48.5%–88.3%。即便相同立场主体之间也可出现更新不一致，相关比例差约.068，95% CI [.052,.084]，z=8.27。自我调节干预在生成中进行一致性检查/必要时重新生成，属于额外实验条件。Fig.4中随机网络、反方接触与提示干预效果不同。图中部分统计样本为末期5或6个时间点，不是相同数量独立seed。

**学术贡献：** 将意见演化推进到意见—网络的内生反馈，同时显示生成过程中的自我不一致也是结果的来源之一。

**讨论：** 动态关系选择可与语言主体的政治立场变化共同形成同质聚集及极端化；模型自身的立场不一致又会改变该过程。由于极化指标不同，平均绝对极端度上升不必意味着双峰化或方差上升。

**与Agent-EX：** 对比固定网络与动态网络不能直接以论文标签上的“极化/趋同”判断结论冲突。建议并列报告平均态度、标准差、距中立点距离及公开表达分布，并以图结构、更新机制及独立重复为比较基础。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://www.nature.com/articles/s41467-026-78228-y?error=cookies_not_supported)。**定位：** Results/Figs.1–4；Methods M1–M5；Discussion。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#12-r013)

</details>

<details>

<summary><strong>13｜Zhang等（2025）｜SPARK：立场与话题共同演化｜EMNLP</strong></summary>

**[SPARK: Simulating the Co-evolution of Stance and Topic Dynamics in Online Discourse with LLM-based Agents](https://doi.org/10.18653/v1/2025.emnlp-main.1176)**（R020）

| 文章信息 | 内容 |
|---|---|
| **作者** | Bowen Zhang; Yi Yang; Fuqiang Niu; Xianghua Fu; Genan Dai; Hu Huang |
| **发表年份** | 2025 |
| **发表期刊／会议** | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing |
| **卷期／页码** | Pages 23061–23073 |
| **发表日期** | 正式会议出版月：2025/11（页面未给出独立在线日） |
| **DOI** | [10.18653/v1/2025.emnlp-main.1176](https://doi.org/10.18653/v1/2025.emnlp-main.1176) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://aclanthology.org/2025.emnlp-main.1176/](https://aclanthology.org/2025.emnlp-main.1176/) |

**Abstract（英文原文）**

Abstract Topic evolution and stance dynamics are deeply intertwined in online social media, shaping the fragmentation and polarization of public discourse. Yet existing dynamic topic models and stance analysis approaches usually consider these processes in isolation, relying on abstractions that lack interpretability and agent-level behavioral fidelity. We present stance and topic evolution reasoning framework (SPARK), the first LLM-based multi-agent simulation framework for jointly modeling the co-evolution of topics and stances through natural language interactions. In SPARK, each agent is instantiated as an LLM persona with unique demographic and psychological traits, equipped with memory and reflective reasoning. Agents engage in daily conversations, adapt their stances, and organically introduce emergent subtopics, enabling interpretable, fine-grained simulation of discourse dynamics at scale. Experiments across five real-world domains show that SPARK captures key empirical patterns—such as rapid topic innovation in technology, domain-specific stance polarization, and the influence of personality on stance shifts and topic emergence. Our framework quantitatively reveals the bidirectional mechanisms by which stance shifts and topic evolution reinforce each other, a phenomenon rarely addressed in prior work. SPARK provides actionable insights and a scalable tool for understanding and mitigating polarization in online discourse. Code and simulation resources will be released after acceptance.

**摘要（中文全文翻译）**

在线社交媒体中的话题演化与立场动力学深度交织，共同塑造公共话语的碎片化和极化。然而，现有动态主题模型及立场分析方法通常将这些过程分开考察，并依赖缺乏可解释性和智能体层面行为保真度的抽象表示。我们提出立场与话题演化推理框架（SPARK），作者将其界定为首个通过自然语言互动联合模拟话题与立场共同演化的LLM多智能体框架。在SPARK中，每个智能体均被实例化为具有独特人口和心理特征、配备记忆及反思推理能力的LLM角色。智能体每天开展对话、调整立场并自然引入涌现的子话题，从而实现具有可解释性、细粒度的大规模话语动力学模拟。覆盖五个现实领域的实验表明，SPARK能够刻画关键经验模式，例如技术领域快速的话题创新、特定领域的立场极化，以及人格对立场变化和话题涌现的影响。该框架量化揭示了立场变化与话题演化相互强化的双向机制，这一现象在既有研究中较少受到关注。SPARK为理解和缓解在线话语极化提供可供行动参考的洞见及可扩展工具。代码和模拟资源将在论文录用后发布。

**研究问题：** 多主体传播过程中，立场变化之外，讨论议题本身是否也会在互动中形成、分化和转移？

**研究设计：** SPARK使用108个DeepSeek-V3-0324主体；persona抽取姓名、18–64岁年龄及二分Big Five特征。每日随机采样其他主体，结合记忆更新生成推文与立场；通过hashtags等生成子话题树。不是必然存在内生动态关注图。OB为最终意见均值，OD为标准差；TC为话题分布熵，TD为相邻时点话题分布KL差异。

![SPARK：立场与话题共同演化](figures/sec5_13_r020.svg)

**核心发现：** Table 1政治领域OB=1、OD=0，说明所有主体达到同一极端，而不是双峰极化。技术OB=-.20、OD=.97；科学OB=.89、OD=.46。轻信/怀疑主体比较的OB为.54/.49、OD为.45/.61。不同领域出现不同程度的议题创新、集中和分散，persona类别与演化差异相关。正文将部分指标描述为变化量或方差，与指标定义有区别，引用应依定义和表格；Fig.2为示例轨迹，不足以证明话题—意见的因果中介。

**学术贡献：** 将固定议题的意见模型扩展到立场与话语内容的共同演化，连接传播学的议题形成与意见表达研究。

**讨论：** 生成式模拟能够同时追踪立场和讨论子话题；不同议题情境的均值、离散度与话题结构可以呈现不同演化特征。极端共识与群体分化必须分开测量。

**与Agent-EX：** 现有固定议题允许清楚控制比较；现有理由/表达文本也可用于后续话语主题分析。但若声称话题变化导致意见改变，需独立设计和测量，而非仅靠轨迹相关。

**实际读本：** A｜正式会议全文；[正文或摘要入口](https://aclanthology.org/2025.emnlp-main.1176.pdf)。**定位：** §3.5、Algorithm 1；§4.1–4.2、Table 1（PDF第6页）；Fig.2。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#13-r020)

</details>

<details>

<summary><strong>14｜Orlando等（2026）｜友谊悖论与网络验证｜Information Processing & Management</strong></summary>

**[Validating generative agent-Based modeling in social media simulations through the lens of the friendship paradox](https://doi.org/10.1016/j.ipm.2026.104636)**（R012）

| 文章信息 | 内容 |
|---|---|
| **作者** | Gian Marco Orlando; Valerio La Gatta; Diego Russo; Vincenzo Moscato |
| **发表年份** | 2026 |
| **发表期刊／会议** | Information Processing &amp; Management |
| **卷期／页码** | Volume 63; Issue 4; Article 104636 |
| **发表日期** | 出版：2026-06 |
| **DOI** | [10.1016/j.ipm.2026.104636](https://doi.org/10.1016/j.ipm.2026.104636) |
| **摘要版本** | 2026 IPM正式版（完整原摘要未取得） |
| **摘要来源** | [https://www.sciencedirect.com/science/article/pii/S0306457326000282](https://www.sciencedirect.com/science/article/pii/S0306457326000282) |

**Abstract（英文原文）**

未取得2026年IPM正式版完整原摘要，暂缺。

**摘要（中文全文翻译）**

待正式英文摘要取得后补入；不以2025早期版本替代。

**版本说明：** 本节以下研究设计、数值和图件均来自2025同研究谱系作者稿；2026正式摘要与正文未取得，不将早期数据署为2026期刊结果。

**研究问题：** 生成式社交网络能否复现友谊悖论及广义友谊悖论，即行动者的邻居通常拥有更高连接度或其他网络相关属性？

**研究设计：** 2025早期工作构造生成式社交平台主体，并使用两个真实Twitter数据集作为经验参照，比较关注者和被关注者在连接度、活动及其他属性上的邻居优势。既有M051阅读卡记录N100、3次模拟；本轮阅读早期作者全文的Table 1。2026期刊扩展版的正式摘要亦以友谊悖论检验GABM，但正式正文未获访问。

![友谊悖论与网络验证](figures/sec5_14_r012.svg)

**核心发现：** 早期稿Table 1的2数据集×7属性构成14个比较单元，其中12个单元的followee优势高于follower；美国选举资料对应模拟中，入度项为86.33%对41.33%。这些是早期稿网络统计单元，不是14个独立实验，更不是整体预测准确率。2026正式摘要支持网络经验规律的复现方向，但不把上述数字移植到期刊版。

**学术贡献：** 以具体经验网络规律作为宏观验证靶点，使生成式社会模型的评价超出文本是否自然以及网络是否视觉相似。

**讨论：** 友谊悖论为生成式社交网络提供了可明确计算的结构评价指标；该类宏观规律的再现不直接验证主体的私人态度与社会影响机制。

**版本提示：** R012与M051在本综述按同一研究谱系计一次；2025 WebSci论文DOI 10.1145/3717867.3717895。引用数值时注明2025作者稿版本及对应表格，不署为2026期刊数据。

**实际读本：** C｜2026期刊摘要；2025同研究谱系作者全文；[正文或摘要入口](https://arxiv.org/html/2502.05919v1)。**定位：** 2025作者稿§2–4、Table 1；2026 IPM正式入口 https://doi.org/10.1016/j.ipm.2026.104636。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#14-r012)

</details>

<details>

<summary><strong>15｜Li等（2026）｜虚假信息扩散与网络结构｜Computational Communication Research</strong></summary>

**[Large Language Model-driven Multi-Agent Simulation for Fake News Diffusion Under Different Network Structures](https://doi.org/10.5117/ccr2026.2.8.li)**（EN04）

| 文章信息 | 内容 |
|---|---|
| **作者** | Xinyi Li; Yu Xu; Yongfeng Zhang; Edward Malthouse |
| **发表年份** | 2026 |
| **发表期刊／会议** | Computational Communication Research |
| **卷期／页码** | Volume 8; Issue 2; 页码未核，不能把题名内编号当页码 |
| **发表日期** | 发表：2026/04/21 |
| **DOI** | [10.5117/ccr2026.2.8.li](https://doi.org/10.5117/ccr2026.2.8.li) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://journal.computationalcommunication.org/article/view/9203](https://journal.computationalcommunication.org/article/view/9203) |

**Abstract（英文原文）**

The spread of misinformation threatens societal trust and democratic processes, motivating extensive research on how misinformation diffuses through social networks in communication research. While simulation has long been a central tool for studying such processes, existing agent-based models typically rely on hand-crafted contagion rules that limit behavioral expressiveness. In this work, we propose a novel approach of using generative AI (GenAI) as a methodological tool for simulating complex dynamics in information ecosystems. Specifically, we introduce a large language model (LLM)-driven multi-agent simulation framework in which LLM-driven agents make forwarding decisions conditioned on psychological traits, while misinformation propagates through given network structures. Simulations conducted across network topologies indicate that LLM-driven agents generate diffusion patterns that are both internally coherent and sensitive to structural properties of the network. Moreover, they exhibit emergent behavioral phenomena that are not replicated by conventional rule-based models. To assess external plausibility, we further conduct simulations on an empirical community derived from the Higgs dataset and show that the resulting diffusion patterns exhibit key qualitative regularities observed in real-world rumor propagation. Finally, we evaluate several intervention strategies and find that their effectiveness varies across network structures. Taken together, our results suggest that LLMs can serve as a flexible and expressive simulation component for studying information diffusion, enabling network-aware and behaviorally grounded analysis of misinformation dynamics beyond traditional modeling approaches.

**摘要（中文全文翻译）**

虚假信息的传播威胁社会信任和民主进程，促使传播研究广泛关注虚假信息如何在社会网络中扩散。模拟长期以来是研究此类过程的核心工具，但现有基于主体的模型通常依赖手工构建的传播规则，限制了行为表达能力。本研究提出将生成式人工智能（GenAI）用作模拟信息生态复杂动力学的方法工具。具体而言，我们提出一个由大语言模型（LLM）驱动的多智能体模拟框架，其中LLM智能体根据心理特征作出转发决策，虚假信息则沿给定网络结构传播。在不同网络拓扑下开展的模拟表明，LLM智能体产生的扩散模式具有内部一致性，同时对网络结构属性敏感。此外，这些智能体表现出传统规则模型未能复现的涌现行为现象。为评估外部合理性，我们进一步在源自Higgs数据集的经验社区中开展模拟，并表明由此形成的扩散模式呈现出真实谣言传播中的关键定性规律。最后，我们评价多种干预策略，发现其有效性随网络结构而异。综合而言，研究结果表明，LLM可作为研究信息扩散的灵活且富有表达力的模拟组件，使研究者能够超越传统建模方法，开展考虑网络结构并以行为为基础的虚假信息动力学分析。

**研究问题：** 人格异质性与社会网络拓扑如何共同影响LLM主体的新闻转发、覆盖范围及传播干预效果？

**研究设计：** 作者v1设置随机/高经纪网络N300，无标度N288，T=7天，最高度节点首先获得新闻；GPT-3.5依据persona及新闻决定是否转发，已转发者不再转发。Big Five人格与人口特征进入提示。比较拓扑、人格、准确性提示、评论与阻断，指标包括spreaders、reached及到达50%的速度。

![虚假信息扩散与网络结构](figures/sec5_15_en04.svg)

**核心发现：** 作者报告高外向性和开放性转发更多；在源节点实际转发的运行中，无标度传播较快、随机其次、高经纪较慢。准确性提示与阻断效果依赖网络及指标。作者v1中平均度约12，按无向密度公式应约.04，但Table 2报告.08（此前阅读卡已做算术核查）；不据此断言实现错误或正式版未修正。源拒绝转发的运行被排除，因此传播结果条件于成功启动。

**学术贡献：** 将人格化语言决策纳入网络扩散模型，表明干预效果依赖具体拓扑与行为/覆盖指标；对计算传播学中的信息扩散问题具有直接意义。

**讨论：** 生成式传播模拟中，网络结构与主体转发倾向共同影响信息扩散，治理干预的效果具有拓扑依赖性。

**版本与Agent-EX：** 实际读本为2024作者v1；2026正式摘要另外涉及经验数据与规则基线，其具体设计尚不能用v1替代。转发行为不等于私人信念变化；图结构比较需说明实际边数、度和曝光，保持分母可比。

**实际读本：** B｜2024作者全文v1；2026正式摘要；[正文或摘要入口](https://arxiv.org/html/2410.13909v1)。**定位：** 作者稿§3–6；Tables 1–2；Figs.2–3、6–7；正式摘要 https://journal.computationalcommunication.org/article/view/9203。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#15-en04)

</details>

**小结：** 固定网络、内生关系与每日随机接触是不同设计；立场均值、离散度、极端度、网络模块度与转发覆盖是不同构念。传播研究可以由此把实际信息接触、公开表达、话题及关系变化纳入理论机制，避免用一个“极化”指标概括所有结果。

---

### 5.4 规范、合作与复杂社会系统

语言主体的互动不仅能够产生意见变化，还可以在明确的资源、制度和奖励结构中形成合作、社会规范、经济行为及集体行动。以下研究展示生成式建模如何扩展到不同类型的社会系统。

<details>

<summary><strong>16｜Piatti等（2024）｜GovSim：公共资源与合作｜NeurIPS</strong></summary>

**[Cooperate or Collapse:  Emergence of Sustainable Cooperation in a Society of LLM Agents](https://doi.org/10.52202/079017-3548)**（SEED-20261129-05）

| 文章信息 | 内容 |
|---|---|
| **作者** | Giorgio Piatti; Zhijing Jin; Max Kleiman-Weiner; Bernhard Schölkopf; Mrinmaya Sachan; Rada Mihalcea |
| **发表年份** | 2024 |
| **发表期刊／会议** | Advances in Neural Information Processing Systems 37 (NeurIPS 2024) |
| **卷期／页码** | Volume 37; Pages 111715–111759 |
| **发表日期** | 正式论文集页面citation_publication_date: 2024-12-16 |
| **DOI** | [10.52202/079017-3548](https://doi.org/10.52202/079017-3548) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://proceedings.neurips.cc/paper_files/paper/2024/hash/ca9567d8ef6b2ea2da0d7eed57b933ee-Abstract-Conference.html](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ca9567d8ef6b2ea2da0d7eed57b933ee-Abstract-Conference.html) |

**Abstract（英文原文）**

As AI systems pervade human life, ensuring that large language models (LLMs) make safe decisions remains a significant challenge. We introduce the Governance of the Commons Simulation (GovSim), a generative simulation platform designed to study strategic interactions and cooperative decision-making in LLMs. In GovSim, a society of AI agents must collectively balance exploiting a common resource with sustaining it for future use. This environment enables the study of how ethical considerations, strategic planning, and negotiation skills impact cooperative outcomes. We develop an LLM-based agent architecture and test it with the leading open and closed LLMs. We find that all but the most powerful LLM agents fail to achieve a sustainable equilibrium in GovSim, with the highest survival rate below 54%. Ablations reveal that successful multi-agent communication between agents is critical for achieving cooperation in these cases. Furthermore, our analyses show that the failure to achieve sustainable cooperation in most LLMs stems from their inability to formulate and analyze hypotheses about the long-term effects of their actions on the equilibrium of the group. Finally, we show that agents that leverage "Universalization"-based reasoning, a theory of moral thinking, are able to achieve significantly better sustainability. Taken together, GovSim enables us to study the mechanisms that underlie sustainable self-government with specificity and scale. We open source the full suite of our research results, including the simulation environment, agent prompts, and a comprehensive web interface.

**摘要（中文全文翻译）**

随着AI系统渗透人类生活，确保大语言模型（LLM）作出安全决策仍是一项重要挑战。我们提出公共资源治理模拟（GovSim），这是一个用于研究LLM战略互动与合作决策的生成式模拟平台。在GovSim中，由AI智能体构成的社会必须共同平衡对公共资源的利用与为未来维持资源的可持续性。该环境使研究者能够考察伦理考量、战略规划与协商技能如何影响合作结果。我们开发一种基于LLM的智能体架构，并使用领先的开放及闭源LLM进行测试。我们发现，除能力最强的LLM智能体外，其余智能体均无法在GovSim中实现可持续均衡，最高存续率也低于54%。消融实验揭示，在这些情境中，智能体之间成功的多主体沟通对于实现合作至关重要。此外，分析表明，多数LLM未能实现可持续合作，原因在于其无法提出并分析自身行为对群体均衡长期影响的假设。最后，我们证明，采用基于“普遍化”（Universalization）推理——一种道德思维理论——的智能体能够显著提高可持续性。综合而言，GovSim使我们能够具体且规模化地研究可持续自治背后的机制。我们开源了整套研究成果，包括模拟环境、智能体提示词和完整的网页界面。

**研究问题：** 语言智能体在共用资源困境中能否通过沟通和对长期后果的推理，自发形成可持续的合作？

**研究设计：** GovSim构造捕捞、牧场、污染三类共同资源场景；主体的行为改变共享资源状态，资源会再生或枯竭。每模型×场景5个种子，主要采用greedy decoding，评价12个月生存与资源利用；另比较撤掉交流及要求考虑普遍化后果的推理干预。

![GovSim：公共资源与合作](figures/sec5_16_govsim.svg)

**核心发现：** Table 1中表现最佳的GPT-4o在15次场景运行中8次存续（53.3%），没有模型在所有场景中保持可持续。新成员条件报告的生存率为33.3%，参照53.3%。无沟通消融仅针对基线存续率高于10%的四模型，作者报告过度使用增加22%；普遍化推理平均延长4个月、增加29单位资源并报告约24%效率改善。数值按作者任务指标，不等同跨任务的效应量。100条话语的自动分类与人类评价一致率72%，不代表所有文本分类都准确。

**学术贡献：** 将生成式多主体研究推进到公共资源、制度与集体行动，并以可控沟通和推理条件比较合作形成机制。

**讨论：** 在明确的共同资源反馈下，LLM主体的长期合作具有较强条件性；沟通与考虑行为普遍化后果的推理能够改变部分任务中的资源可持续性。

**实际读本：** B｜作者全文v4；NeurIPS正式题录；[正文或摘要入口](https://arxiv.org/html/2404.16698)。**定位：** GovSim environments；Table 1；Figs.3–4；Communication／Universalization。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#16-seed-20261129-05)

</details>

<details>

<summary><strong>17｜Ashery等（2025）｜社会规范与集体偏向｜Science Advances</strong></summary>

**[Emergent social conventions and collective bias in LLM populations](https://doi.org/10.1126/sciadv.adu9368)**（R009）

| 文章信息 | 内容 |
|---|---|
| **作者** | Ariel Flint Ashery; Luca Maria Aiello; Andrea Baronchelli |
| **发表年份** | 2025 |
| **发表期刊／会议** | Science Advances |
| **卷期／页码** | Volume 11; Issue 20; Article eadu9368 |
| **发表日期** | 正式论文首页日期：2025-05-14；Crossref published-print：2025-05-16（不同来源字段，未混作同一在线日） |
| **DOI** | [10.1126/sciadv.adu9368](https://doi.org/10.1126/sciadv.adu9368) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://openaccess.city.ac.uk/id/eprint/35211/1/sciadv.adu9368.pdf](https://openaccess.city.ac.uk/id/eprint/35211/1/sciadv.adu9368.pdf) |

**Abstract（英文原文）**

Social conventions are the backbone of social coordination, shaping how individuals form a group. As growing populations of artificial intelligence (AI) agents communicate through natural language, a fundamental question is whether they can bootstrap the foundations of a society. Here, we present experimental results that demonstrate the spontaneous emergence of universally adopted social conventions in decentralized populations of large language model (LLM) agents. We then show how strong collective biases can emerge during this process, even when agents exhibit no bias individually. Last, we examine how committed minority groups of adversarial LLM agents can drive social change by imposing alternative social conventions on the larger population. Our results show that AI systems can autonomously develop social conventions without explicit programming and have implications for designing AI systems that align, and remain aligned, with human values and societal goals.

**摘要（中文全文翻译）**

社会规范是社会协调的基础，塑造个体如何形成群体。随着越来越多的人工智能（AI）智能体通过自然语言开展沟通，一个基础问题在于，它们能否自主建立社会的基础。在此，我们呈现实验结果，证明在去中心化的大语言模型（LLM）智能体群体中，能够自发涌现得到普遍采纳的社会规范。随后，我们展示在这一过程中如何产生强烈的集体偏向，即使智能体在个体层面未表现出偏向。最后，我们考察由具有对抗性的LLM智能体组成的、坚持特定规范的少数群体如何通过向更大群体施加替代性社会规范来推动社会变迁。研究结果表明，AI系统无需显式编程即可自主形成社会规范，并对设计能够与人类价值观及社会目标对齐、且持续保持对齐的AI系统具有启示意义。

**研究问题：** 在孤立选择阶段未观察到显著个体偏向的LLM群体，是否仍会通过局部互动形成共同规范和集体偏向？

**研究设计：** 随机配对命名博弈，成功协调得到奖励、失败受惩罚，主体只有有限的自身互动历史，选项顺序随机；四种同质模型群体，主要配置N=24、词汇规模W=10、历史H=5，Fig.1示例40次运行。另比较两选项的孤立首轮偏好、群体规范与承诺少数干预。

![社会规范与集体偏向](figures/sec5_17_r009.svg)

**核心发现：** Fig.2中若干模型的孤立两选项选择未达显著性（作者报告p=.068、.116、.757、.849），不能当作严格零偏向的证明。成功后的再次选择具有很强延续性（Table 1报告99.4%重复），失败后97.3%切换；配对历史条件相关概率可明显不对称。局部反馈可积累并形成共同规范和群体偏向。Fig.3的规范翻转阈值随模型及规范而变，约2%–67%，成功判据与末期互动窗口有关。

**学术贡献：** 直接以AI群体为研究对象，提供局部社会反馈产生集体规范的证据；说明孤立模型偏好并不能穷尽群体行为。

**讨论：** 在局部协调与有限历史反馈的人工社会中，集体偏向可能通过互动过程形成，即使初始孤立选择没有显示显著偏向；群体规范不能被简单还原为孤立主体偏好。

**与Agent-EX：** R001揭示无互动漂移，R009揭示互动新增的集体偏向，两者构成互补问题而非相互否定。命名博弈与政治立场任务的测量和奖励结构不同，不能直接移植其阈值。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://pmc.ncbi.nlm.nih.gov/articles/PMC12077490/)。**定位：** Materials and Methods；Figs.1–3、Table 1。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#17-r009)

</details>

<details>

<summary><strong>18｜Li等（2024）｜EconAgent：宏观经济模拟｜ACL</strong></summary>

**[EconAgent: Large Language Model-Empowered Agents for Simulating Macroeconomic Activities](https://doi.org/10.18653/v1/2024.acl-long.829)**（SEED-20261129-06）

| 文章信息 | 内容 |
|---|---|
| **作者** | Nian Li; Chen Gao; Mingyu Li; Yong Li; Qingmin Liao |
| **发表年份** | 2024 |
| **发表期刊／会议** | Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers) |
| **卷期／页码** | Pages 15523–15536 |
| **发表日期** | 正式会议出版月：2024/8（页面未给出独立在线日） |
| **DOI** | [10.18653/v1/2024.acl-long.829](https://doi.org/10.18653/v1/2024.acl-long.829) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://aclanthology.org/2024.acl-long.829/](https://aclanthology.org/2024.acl-long.829/) |

**Abstract（英文原文）**

Abstract The advent of artificial intelligence has led to a growing emphasis on data-driven modeling in macroeconomics, with agent-based modeling (ABM) emerging as a prominent bottom-up simulation paradigm. In ABM, agents ( e.g. , households, firms) interact within a macroeconomic environment, collectively generating market dynamics. Existing agent modeling typically employs predetermined rules or learning-based neural networks for decision-making. However, customizing each agent presents significant challenges, complicating the modeling of agent heterogeneity. Additionally, the influence of multi-period market dynamics and multifaceted macroeconomic factors are often overlooked in decision-making processes.In this work, we introduce EconAgent , a large language model-empowered agent with human-like characteristics for macroeconomic simulation. We first construct a simulation environment that incorporates various market dynamics driven by agents’ decisions regarding work and consumption. Through the perception module, we create heterogeneous agents with distinct decision-making mechanisms. Furthermore, we model the impact of macroeconomic trends using a memory module, which allows agents to reflect on past individual experiences and market dynamics.Simulation experiments show that EconAgent can make realistic decisions, leading to more reasonable macroeconomic phenomena compared to existing rule-based or learning-based agents. Our codes are released at https://github.com/tsinghua-fib-lab/ACL24-EconAgent .

**摘要（中文全文翻译）**

人工智能的出现使宏观经济学越来越重视数据驱动建模，基于主体的建模（ABM）成为一种重要的自下而上模拟范式。在ABM中，主体（例如家庭、企业）在宏观经济环境中互动，共同产生市场动力学。既有主体建模通常采用预设规则或基于学习的神经网络进行决策。然而，为每个主体定制模型面临重大挑战，使主体异质性建模更加困难。此外，决策过程常忽略多期市场动力学以及多方面宏观经济因素的影响。本文提出EconAgent，一种具有类人特征、由大语言模型赋能的宏观经济模拟智能体。首先，我们构建一个模拟环境，纳入由主体工作与消费决策驱动的多种市场动力学。通过感知模块，我们创建具有不同决策机制的异质主体。此外，我们使用记忆模块对宏观经济趋势的影响进行建模，使主体能够反思过去的个人经历与市场动力学。模拟实验表明，与既有基于规则或学习的主体相比，EconAgent能够作出更加贴近现实的决策，并产生更加合理的宏观经济现象。代码已发布于https://github.com/tsinghua-fib-lab/ACL24-EconAgent。

**研究问题：** LLM能否表示异质经济行动者的工作、消费与预期，并在市场和制度约束中形成可解释的宏观经济波动？

**研究设计：** 100个主体，GPT-3.5-turbo-0613，通过感知、记忆与定期反思生成工作及消费决策；显式市场价格、工资、利率、税收及政府反馈仍由模型实现。与规则经济主体及RL主体比较，并消融感知和反思机制。

![EconAgent：宏观经济模拟](figures/sec5_18_econagent.svg)

**核心发现：** 作者稿Fig.2中，模拟在第三年以后通胀大致波动于-5%至5%，失业率约2%–12%，部分RL参照失业率约46%。Fig.3报告模拟轨迹的菲利普斯曲线相关r=-.619（p<.01）、奥肯关系r=-.918（p<.001）。去除感知后部分宏观指标过于稳定，去除反思后前三年通胀约15%（Fig.4）。这些是人工经济系统内部生成的关联，不是对真实经济数据的独立预测检验。

**学术贡献：** 展示生成式主体如何嵌入经典经济制度与反馈过程，为社会系统模拟提供灵活微观行为表示；宏观规律检验仍需与真实资料及微观选择效度结合。

**讨论：** LLM可在显式经济制度约束下承担个体行为生成，并形成与经典宏观关系相似的轨迹；宏观模式的合理性与真实经济机制识别应分别考察。

**实际读本：** B｜作者全文v4；ACL正式题录；[正文或摘要入口](https://arxiv.org/html/2310.10436v4)。**定位：** §3–5；Figs.2–4；正式 https://aclanthology.org/2024.acl-long.829/。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#18-seed-20261129-06)

</details>

<details>

<summary><strong>19｜Mou等（2024）｜大规模社会运动模拟｜Findings of ACL</strong></summary>

**[Unveiling the Truth and Facilitating Change: Towards Agent-based Large-scale Social Movement Simulation](https://doi.org/10.18653/v1/2024.findings-acl.285)**（SEED-20261129-07）

| 文章信息 | 内容 |
|---|---|
| **作者** | Xinyi Mou; Zhongyu Wei; Xuanjing Huang |
| **发表年份** | 2024 |
| **发表期刊／会议** | Findings of the Association for Computational Linguistics: ACL 2024 |
| **卷期／页码** | Pages 4789–4809 |
| **发表日期** | 正式会议出版月：2024/8（页面未给出独立在线日） |
| **DOI** | [10.18653/v1/2024.findings-acl.285](https://doi.org/10.18653/v1/2024.findings-acl.285) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://aclanthology.org/2024.findings-acl.285/](https://aclanthology.org/2024.findings-acl.285/) |

**Abstract（英文原文）**

Abstract Social media has emerged as a cornerstone of social movements, wielding significant influence in driving societal change. Simulating the response of the public and forecasting the potential impact has become increasingly important. However, existing methods for simulating such phenomena encounter challenges concerning their efficacy and efficiency in capturing the behaviors of social movement participants. In this paper, we introduce a hybrid framework for social media user simulation, wherein users are categorized into two types. Core users are driven by Large Language Models, while numerous ordinary users are modeled by deductive agent-based models. We further construct a Twitter-like environment to replicate their response dynamics following trigger events. Subsequently, we develop a multi-faceted benchmark SoMoSiMu-Bench for evaluation and conduct comprehensive experiments across real-world datasets. Experimental results demonstrate the effectiveness and flexibility of our method.

**摘要（中文全文翻译）**

社交媒体已成为社会运动的重要基础，在推动社会变迁方面发挥显著影响。模拟公众反应并预测潜在影响变得越来越重要。然而，现有此类现象模拟方法在有效、 高效地刻画社会运动参与者行为方面面临挑战。本文提出一种社交媒体用户混合模拟框架，将用户划分为两类：核心用户由大语言模型驱动，而大量普通用户采用演绎式主体模型。我们进一步构建一个类似Twitter的环境，以复现触发事件之后用户反应的动力学。随后，我们开发多维评价基准SoMoSiMu-Bench，并利用现实世界数据集开展全面实验。实验结果表明，所提出的方法具有有效性和灵活性。

**研究问题：** 大规模社会运动中的关键参与者与普通用户如何共同影响信息传播及舆情演化？怎样在自然语言行为与计算成本之间取得平衡？

**研究设计：** 每事件模拟1000名用户：100名影响者、200名活跃者组成核心主体，700名普通主体使用演绎型意见规则；核心主体使用GPT-3.5-turbo-0613、温度0。对MeToo、Roe及BLM等社会运动的实际事件，比较一轮微观预测与14步宏观模拟；宏观主要以3次运行汇总。普通主体使用BC、HK、RA、SJ、Lorenz等规则参照。

![大规模社会运动模拟](figures/sec5_19_somosimu.svg)

**核心发现：** 作者稿Table 2中三个场景立场准确率约.9679/.9430/.8991，但F1约.3400/.3361/.3735，说明高准确率不能概括少数类别效果。行为准确率为.7313/.6665/.7796；正文概括全部超过72%与Roe表格值不一致，引用以表为准。生成内容的余弦相似度约.8064/.8090/.8406。Table 3显示部分混合模型提高宏观相关性，但偏差指标并非一致改善。

**学术贡献：** 提出按行动者社会角色分配生成式与规则式主体的混合模拟，兼顾传播内容、规模与计算成本，并在微观和宏观层分别进行评价。

**讨论：** 混合主体建模可以利用语言模型表示重要行动者，同时用规则模型扩展人口规模；其有效性需联合考察行为分类、群体轨迹及误差，而不是以准确率或相关系数单独概括。

**实际读本：** B｜作者全文；Findings ACL正式题录；[正文或摘要入口](https://arxiv.org/html/2402.16333)。**定位：** §3–5；Tables 2–3；正式 https://aclanthology.org/2024.findings-acl.285/。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#19-seed-20261129-07)

</details>

<details>

<summary><strong>20｜Zhang等（2026）｜GPLab：政策模拟与评价｜JASSS</strong></summary>

**[GPLab: A Generative Agent-Based Framework for Policy Simulation and Evaluation](https://doi.org/10.18564/jasss.5933)**（M052）

| 文章信息 | 内容 |
|---|---|
| **作者** | Shuhan Zhang; Zifan Peng; Yinwang Ren |
| **发表年份** | 2026 |
| **发表期刊／会议** | Journal of Artificial Societies and Social Simulation |
| **卷期／页码** | Volume 29; Issue 1; Article 6 |
| **发表日期** | 发表：2026-01-31 |
| **DOI** | [10.18564/jasss.5933](https://doi.org/10.18564/jasss.5933) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://www.jasss.org/29/1/6.html](https://www.jasss.org/29/1/6.html) |

**Abstract（英文原文）**

Real-world social policy problems invariably involve complex dynamics with cross-domain, multi-factor interactions, posing significant challenges to ex-ante policy simulation and impact evaluation. Traditional statistical modeling approaches often fail to adequately capture individual behavioral heterogeneity and system-level dynamic propagation effects, while conventional agent-based modeling (ABM) relies heavily on hand-crafted behavioral rules, which constrains its adaptability to realistic decision-making processes and diverse policy contexts. To address this challenge, we propose GPLab (Generative Policy Laboratory), a general-purpose framework for policy simulation and evaluation that integrates generative Large Language Models (LLMs). By leveraging LLM-based agents with bounded rationality, GPLab simulates the cognition and behavior of social individuals, overcoming critical limitations of rule-based ABM in policy semantic understanding and scenario adaptation. Furthermore, its modular architecture explicitly represents interconnected social subsystems, enabling heterogeneous agents to interact dynamically across multiple domains and produce contextually grounded behavioral responses. In two representative policy evaluation cases, we successfully captured policy intensity-dependent effects, group behavioral heterogeneity, and emotional opinion evolution patterns. Formal consistency metrics further confirmed the stability of agent behavior and coherence of individual traits throughout simulations. Extended experiments demonstrated that our framework achieved high rationality scores across five policy scenarios, validating its cross-domain transferability. This study presents a scenario-agnostic policy simulation platform that significantly advances computational social science applications in public decision support. The code is available at: https://github.com/SmartLegislation/GPLab

**摘要（中文全文翻译）**

现实社会政策问题总是涉及跨领域、多因素相互作用的复杂动力学，给事前政策模拟和影响评估带来重大挑战。传统统计建模方法通常难以充分刻画个体行为异质性和系统层面的动态传导效应，而传统主体建模（ABM）高度依赖手工构建的行为规则，限制了其对现实决策过程和多样化政策情境的适应能力。为应对这一挑战，我们提出GPLab（Generative Policy Laboratory，生成式政策实验室），一种整合生成式大语言模型（LLM）的通用政策模拟与评价框架。GPLab利用具有有限理性的LLM智能体模拟社会个体的认知与行为，克服基于规则的ABM在政策语义理解与情境适应方面的关键局限。此外，其模块化架构显式表示彼此关联的社会子系统，使异质性智能体能够跨多个领域动态互动，并产生基于具体情境的行为反应。在两个代表性政策评价案例中，我们成功刻画政策强度依赖的效应、群体行为异质性和情绪性意见演化模式。形式化一致性指标进一步证实模拟过程中主体行为的稳定性和个体特征的一致性。扩展实验表明，该框架在五种政策情境中取得较高的合理性评分，验证了其跨领域迁移能力。本研究提出不依赖特定情境的政策模拟平台，显著推进计算社会科学在公共决策支持中的应用。代码见：https://github.com/SmartLegislation/GPLab。

**研究问题：** 如何把生成式主体组织进政策模拟的不同社会子系统，比较政策强度、居民异质反应及相关经济和舆论结果？

**研究设计：** GPLab以模块化生成式ABM连接居民属性、政策信息、经济行为和意见。消费券案例12个月、月4–6发放100/1000/2000等额度；碳政策案例使用500主体及GLM-4-9B，连接经济与意见子系统。另在住房、医疗、教育、健康码和税收等五种情境比较框架表现，部分评价采用DeepSeek-R1评分。

![GPLab：政策模拟与评价](figures/sec5_20_gplab.svg)

**核心发现：** 碳政策示例中绿色消费群体比例由20%到第一个月45.4%，后稳定在约53.4%。Table 2内部评价记录漂移.117/.109、稳定性.922/.935及行为—特征一致性约.944–.961。不同指标的含义和分母各异。政策强度、群体异质性和情感反应可以在模拟中展开；语言模型评分及内部一致性不等同于真实政策结果。

**学术贡献：** 把生成式互动拓展至跨子系统的政策实验框架，使主体经济行为与社会意见可在共同环境中反馈。

**讨论：** 生成式ABM可用于比较条件化政策情景，并表达不同人群的行为反应；框架内部的合理性与现实政策效果仍属于不同证据层次。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://www.jasss.org/29/1/6.html)。**定位：** Consumption voucher／Carbon tax cases；Table 2；multi-scenario evaluation。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#20-m052)

</details>

**小结：** 规范形成、公共资源合作、宏观经济、社会运动及政策模拟均依赖主体行为与显式社会环境之间的反馈。可控人工社会中的集体规律为理论探索提供材料；与现实社会的对应关系需要匹配具体研究对象的经验检验。

---

### 5.5 互动过程与经验验证

社会模拟的有效性需要与具体研究目的对应。本组论文分别从真人实验效应、真实社区的多维运行特征、经验初始化后的政治讨论，以及研究者干预的过程可追溯性展开。

<details>

<summary><strong>21｜Cross等（2025）｜社会规范效应复现与新预测｜arXiv</strong></summary>

**[Validating Generative Agent-Based Models of Social Norm Enforcement: From Replication to Novel Predictions](https://arxiv.org/abs/2507.22049)**（M005）

| 文章信息 | 内容 |
|---|---|
| **作者** | Logan Cross; Nick Haber; Daniel L.K. Yamins |
| **发表年份** | 2025 |
| **发表期刊／会议** | arXiv（作者预印本） |
| **卷期／页码** | not_applicable：arXiv无卷期/页码 |
| **发表日期** | 作者版本日期：2025/07/29 |
| **DOI** | [10.48550/arXiv.2507.22049](https://doi.org/10.48550/arXiv.2507.22049) |
| **摘要版本** | arXiv:2507.22049v1（2025-07-29） |
| **摘要来源** | [https://arxiv.org/abs/2507.22049v1](https://arxiv.org/abs/2507.22049v1) |

**Abstract（英文原文）**

As large language models (LLMs) advance, there is growing interest in using them to simulate human social behavior through generative agent-based modeling (GABM). However, validating these models remains a key challenge. We present a systematic two-stage validation approach using social dilemma paradigms from psychological literature, first identifying the cognitive components necessary for LLM agents to reproduce known human behaviors in mixed-motive settings from two landmark papers, then using the validated architecture to simulate novel conditions. Our model comparison of different cognitive architectures shows that both persona-based individual differences and theory of mind capabilities are essential for replicating third-party punishment (TPP) as a costly signal of trustworthiness. For the second study on public goods games, this architecture is able to replicate an increase in cooperation from the spread of reputational information through gossip. However, an additional strategic component is necessary to replicate the additional boost in cooperation rates in the condition that allows both ostracism and gossip. We then test novel predictions for each paper with our validated generative agents. We find that TPP rates significantly drop in settings where punishment is anonymous, yet a substantial amount of TPP persists, suggesting that both reputational and intrinsic moral motivations play a role in this behavior. For the second paper, we introduce a novel intervention and see that open discussion periods before rounds of the public goods game further increase contributions, allowing groups to develop social norms for cooperation. This work provides a framework for validating generative agent models while demonstrating their potential to generate novel and testable insights into human social behavior.

**摘要（中文全文翻译）**

随着大语言模型（LLM）的发展，利用生成式主体建模（GABM）模拟人类社会行为受到越来越多的关注。然而，这些模型的验证仍是一项关键挑战。我们提出系统性的两阶段验证方法，利用心理学文献中的社会困境范式，首先识别LLM智能体复现两篇代表性论文中混合动机情境下已知人类行为所需的认知组件，再使用经过验证的架构模拟新条件。对不同认知架构的模型比较表明，基于角色画像的个体差异和心智理论能力，对于复现作为可信赖性成本信号的第三方惩罚（TPP）均不可或缺。第二项公共品博弈研究中，该架构能够复现通过八卦传播声誉信息所带来的合作增加。然而，要复现同时允许排斥和八卦条件下合作率的进一步提高，还需要额外的战略组件。随后，我们利用经过验证的生成式智能体，对每篇论文提出的新预测进行检验。我们发现，在惩罚匿名的情境下，TPP发生率显著下降，但仍有相当数量的TPP存在，表明声誉动机与内在道德动机均可能发挥作用。对于第二篇论文，我们引入一种新干预措施，发现公共品博弈每轮开始前的开放讨论时段能够进一步提高贡献，使群体形成合作的社会规范。本研究提供一个验证生成式主体模型的框架，同时展示其产生关于人类社会行为的新颖、可检验洞见的潜力。

**研究问题：** 能否先依据既有真人实验的社会规范效应比较生成式主体认知架构，再由较合适的架构导出可供未来经验研究检验的预测？

**研究设计：** Concordia框架、GPT-4o；第一类实验涉及第三方惩罚与信任，第二类涉及公共品任务中的八卦和排斥。逐步比较base、social（含社会认知）、strategic与emotion组件，以既有真人实验的条件差异和时间趋势为参照。Fig.3的主体数与重复模拟数不能混作独立样本。

![社会规范效应复现与新预测](figures/sec5_21_m005.svg)

**核心发现：** Study 2的social架构只复现6项效应中的3项；加入strategic后复现更多条件差异及时间趋势，但仍未复现gossip条件的下降趋势（作者报告该趋势检验约p=.225）。增加emotion并没有稳定改善，且产生与既有实验相反的排序。效应复现与效应量等效是两件事。

**学术贡献：** 将生成式架构研究推进到与已知社会科学经验效应的明确比较，保留失败结果；以复现—消融—新预测连接方法发展和理论研究。

**讨论：** 对生成式主体的认知组件评价可以从已知真人实验效应出发，检验不同架构的适用范围并产生新的经验研究问题。架构依据既有结果选择之后，新预测仍需独立真人检验。

**与Agent-EX：** 可将真实实验或传播行为资料作为后续比较的效标，但应先明确哪些效应用于构模、哪些用于独立检验。当前稿不能因为写入社会身份标签就宣称真实社会认同机制已复现。

**实际读本：** B｜作者预印本v1；正式论文集身份待核；[正文或摘要入口](https://arxiv.org/html/2507.22049v1)。**定位：** Study 1／2；Tables 2–3；Fig.3。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#21-m005)

</details>

<details>

<summary><strong>22｜Tomašević等（2026）｜生成式论坛的运行验证｜EPJ Data Science</strong></summary>

**[Towards operational validation of LLM-agent social simulations: a replicated study of a Reddit-like technology forum](https://doi.org/10.1140/epjds/s13688-026-00674-x)**（M006）

| 文章信息 | 内容 |
|---|---|
| **作者** | Aleksandar Tomašević; Darja Cvetković; Sara Major; Slobodan Maletić; Miroslav Anđelković; Ana Vranić; Boris Stupovski; Dušan Vudragović; Aleksandar Bogojević; Marija Mitrović Dankulov |
| **发表年份** | 2026 |
| **发表期刊／会议** | EPJ Data Science |
| **卷期／页码** | Volume 15; Issue 1; Article 72 |
| **发表日期** | 在线：2026-06-11 |
| **DOI** | [10.1140/epjds/s13688-026-00674-x](https://doi.org/10.1140/epjds/s13688-026-00674-x) |
| **摘要版本** | 正式出版版本 |
| **摘要来源** | [https://doi.org/10.1140/epjds/s13688-026-00674-x](https://doi.org/10.1140/epjds/s13688-026-00674-x) |

**Abstract（英文原文）**

Validation of LLM-agent social simulations remains underdeveloped, with most studies relying on subjective assessments or single runs. We address this gap by running 30 independent 30-day simulations of a technology forum modeled on Voat’s v/technology, using stateless Dolphin Mistral 24B agents on the Y Social platform, and evaluating operational validity across five dimensions: activity patterns, network structure, toxicity, topical coverage, and stylistic convergence. Against 30 matched, non-overlapping 30-day Voat comparison windows, results show overlapping 99% confidence intervals for unique users, root posts, and daily active users, while comments, average thread length, and mean toxicity remain higher in simulation. Both simulated and empirical networks exhibit core–periphery structure, though simulated cores are larger and more diffuse and repeated interactions are less frequent. Topic alignment is near-complete, but toxicity is misallocated across content layers: simulated root posts are substantially more toxic than real submissions, while simulated comments are less toxic than Voat comments. These findings demonstrate that LLM agents in platform-faithful environments can reproduce familiar online regularities, while systematic divergences—particularly those linked to stateless agent design and content-layer calibration—point to concrete directions for future improvement.

**摘要（中文全文翻译）**

LLM智能体社会模拟的验证仍不够成熟，多数研究依赖主观评估或单次运行。为填补这一缺口，我们在Y Social平台上使用无状态Dolphin Mistral 24B智能体，对以Voat的v/technology为原型的技术论坛开展30次独立的30日模拟，并从活动模式、网络结构、毒性、话题覆盖和文体趋同五个维度评价运行有效性。与30个匹配且互不重叠的Voat真实30日比较窗口相比，独立用户数、主帖数和日活跃用户数的99%置信区间存在重叠，而模拟中的评论数、平均讨论串长度和平均毒性仍较高。模拟网络与经验网络均呈现核心—边缘结构，但模拟网络的核心更大且更加分散，重复互动也更少。话题匹配近乎完整，但毒性在内容层次之间的分配存在偏差：模拟主帖的毒性明显高于真实主帖，模拟评论的毒性则低于Voat评论。研究结果表明，在忠实呈现平台机制的环境中，LLM智能体能够复现常见的在线社会规律；与此同时，系统性差异——尤其是与无状态智能体设计和内容层次校准有关的差异——为未来改进指明了具体方向。

**研究问题：** 已经运行起来的生成式社交平台，在活动规模、网络结构及内容特征等多个层面与真实社区究竟有多相似？

**研究设计：** Y Social模拟小型Reddit-like技术社区；初始约50名主体并允许成员变化，stateless Dolphin Mistral-24B，平台服务端维持时间、状态和内容；活动预算、排序、帖子有效期和线程上下文由研究者设定。先以10个30日真实窗口校准，再比较30次独立30日模拟与30个非重叠真实比较窗口（比较窗口彼此不重叠，未证明全部与校准窗口独立）。

![生成式论坛的运行验证](figures/sec5_22_m006.svg)

**核心发现：** 部分规模指标99%区间重叠，但评论量、长度和毒性等并不一致。真实社区发主帖最多的top 1%用户贡献30.4%，模拟为5.1%；平均度20.3对7.2、最大连通分量85.3%对66.5%。模拟网络密度约为经验网络1.6倍、聚类约4.6倍；主帖毒性偏高、评论毒性偏低。区间重叠不是等效检验；stateless模型是否造成这些差异并未由记忆消融直接识别。

**学术贡献：** 将宏观操作效度分解为活动、网络、主题、文体和毒性等不同维度，展示规模匹配与结构性误差可以同时存在。

**讨论：** 生成式社交平台在活动规模上接近现实社区，并不能保证其参与集中度、关系结构和表达分布同样逼真；经验评价需要采用与研究目标相匹配的多维指标。

**与Agent-EX：** 现有匹配seed与日志完整性是内部证据；如要模拟真实舆论过程，可另设经验群体的活跃度分布、意见与表达差异、关系结构等效标。不同层次的吻合与失配应分别呈现。

**实际读本：** A｜正式期刊全文；[正文或摘要入口](https://link.springer.com/article/10.1140/epjds/s13688-026-00674-x)。**定位：** §2–5；activity/network/content measures；结果表及Discussion。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#22-m006)

</details>

<details>

<summary><strong>23｜Composta等（2026）｜基于现实数据的政治讨论模拟｜ICWSM</strong></summary>

**[Simulating Online Social Media Conversations on Controversial Topics Using AI Agents Calibrated on Real-World Data](https://doi.org/10.1609/icwsm.v20i1.42655)**（M021）

| 文章信息 | 内容 |
|---|---|
| **作者** | Elisa Composta; Nicolò Fontana; Francesco Corso; Francesco Pierri |
| **发表年份** | 2026 |
| **发表期刊／会议** | Proceedings of the International AAAI Conference on Web and Social Media |
| **卷期／页码** | Volume 20; Issue 1; Pages 578-594 |
| **发表日期** | 在线：2026-05-25 |
| **DOI** | [10.1609/icwsm.v20i1.42655](https://doi.org/10.1609/icwsm.v20i1.42655) |
| **摘要版本** | 正式发表记录的完整出版商登记摘要（Crossref） |
| **摘要来源** | [https://api.crossref.org/works/10.1609/icwsm.v20i1.42655](https://api.crossref.org/works/10.1609/icwsm.v20i1.42655) |

**Abstract（英文原文）**

Online social networks offer a valuable lens to analyze both individual and collective phenomena. Researchers often use simulators to explore controlled scenarios, and the integration of Large Language Models (LLMs) makes these simulations more realistic by enabling agents to understand and generate natural language content. In this work, we offer an exploratory investigation of the behavior of LLM-based agents in a simulated microblogging social network. We initialize agents with realistic profiles and opinions calibrated on real-world online conversations from the 2022 Italian political election and extend an existing simulator by introducing mechanisms for opinion modeling. We examine how LLM agents simulate online conversations, interact with others, and evolve their opinions under different scenarios. Our results show that LLM agents generate coherent content, form connections, and build a realistic social network structure. However, their generated content displays less heterogeneity in tone and toxicity compared to real data. We also find that LLM-based opinion dynamics evolve over time in ways similar to traditional mathematical models. Varying parameter configurations produces no significant changes, indicating that simulations require more careful cognitive modeling at initialization to replicate human behavior more faithfully. Overall, we demonstrate the potential of LLMs for simulating user behavior in social environments, while also identifying key challenges in capturing heterogeneity and complex dynamics.

**摘要（中文全文翻译）**

在线社会网络为分析个体和集体现象提供了重要视角。研究者经常使用模拟器探索受控情境，整合大语言模型（LLM）则通过使智能体能够理解和生成自然语言内容，提高了模拟的真实性。本研究对模拟微博客社交网络中LLM智能体的行为开展探索性研究。我们使用2022年意大利政治选举期间的现实在线讨论资料校准具有真实感的主体画像和意见，并通过引入意见建模机制扩展既有模拟器。我们考察LLM智能体如何在不同情境下模拟在线讨论、与其他主体互动并演化其意见。研究结果显示，LLM智能体能够生成连贯的内容、形成连接并构建具有真实感的社会网络结构。然而，与真实数据相比，其生成内容在语气和毒性方面的异质性较低。我们还发现，基于LLM的意见动力学随时间演化的方式与传统数学模型相似。改变参数配置没有产生显著变化，表明模拟需要在初始化阶段开展更加细致的认知建模，以更忠实地复现人类行为。总体而言，我们展示了LLM模拟社会环境中用户行为的潜力，同时识别了刻画异质性与复杂动力学的关键挑战。

**研究问题：** 使用实际争议性政治讨论资料初始化LLM主体，能够在多大程度上重现真实互动结构、毒性与意见变化？

**研究设计：** 2022年意大利选举语境，100个主体、21个虚拟日；两Llama模型×两种初始网络（空图/经验图）×两种推荐条件，名义每条件10次，共80次预算。以四政治联盟、活跃度和毒性等真实资料初始化；分析实际互动及联盟配对间关系，与Friedkin–Johnsen（FJ）数学意见模型比较。作者v2为本轮实际读本，既有M021阅读卡另有正式17页PDF的定向核验。

![基于现实数据的政治讨论模拟](figures/sec5_23_m021.svg)

**核心发现：** 作者v2的Fig.5/6报告组内及组间相关检验中约98%和97%不显著（图点对应run，联盟配对单元不是独立运行）。生成式主体与FJ条件对照均可能出现趋同，但FJ使用模拟网络，不是独立真人意见时间序列。经验初始化未保证真实互动与毒性分布重现；不同初始化及推荐条件具有特定效应。此前卡记录制品树78份CSV/DB与名义80预算不一致，未读取所有数据，不能断言具体缺失原因。

**学术贡献：** 对以真实平台痕迹构造生成式主体的研究提出具体经验对照，并展示负面验证结果，区分初始化、平台暴露及数学机制参照。

**讨论：** 经验资料初始化能够约束合成人群及环境，但不自动保证持续互动、意见轨迹和表达差异的经验有效性。

**与Agent-EX：** 如果使用真实平台资料初始化，需要避免把同一资料的拟合视作外部验证；区分实际feed与图邻接，并报告名义运行预算、真实成功运行和数据覆盖。

**实际读本：** B｜作者全文v2；仓库既有正式全文卡；[正文或摘要入口](https://arxiv.org/html/2509.18985v2)。**定位：** §Methods／Results；Figs.5–6；Formal DOI https://doi.org/10.1609/icwsm.v20i1.42655。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#23-m021)

</details>

<details>

<summary><strong>24｜Zhang等（2026）｜CMASE：研究者在场与社会干预｜ACM Transactions on Social Computing</strong></summary>

**[Computational Multi-Agent Society Experiments: Social Modeling Framework Based on Generative Agents](https://doi.org/10.1145/3860291)**（M022）

| 文章信息 | 内容 |
|---|---|
| **作者** | Hanzhong Zhang; Muhua Huang; Jindong Wang |
| **发表年份** | 2026 |
| **发表期刊／会议** | ACM Transactions on Social Computing |
| **卷期／页码** | Article 3860291 |
| **发表日期** | 在线：2026-11-05 |
| **DOI** | [10.1145/3860291](https://doi.org/10.1145/3860291) |
| **摘要版本** | 正式发表记录的完整出版商登记摘要（Crossref） |
| **摘要来源** | [https://api.crossref.org/works/10.1145/3860291](https://api.crossref.org/works/10.1145/3860291) |

**Abstract（英文原文）**

Computational social science has extensively developed descriptive, interpretative, and predictive modeling, but comprehensive modeling, which both admits human intervention into a simulated society and aims to forecast outcomes, remains underexplored. Existing generative agent-based platforms scale up populations or reproduce complex social scenarios, but researcher involvement is generally implemented through initial configuration, external runtime controls, or post-hoc analysis rather than as an explicit in-world role within the ongoing simulation. This paper introduces Computational Multi-Agent Society Experiments (CMASE), a generative agent-based framework that explicitly integrates the researcher into simulation runtime through role-based, in-world participation and traceable intervention channels. By treating the simulation as a simulated ethnographic field, CMASE shifts the researcher from an external operator to an embedded participant, and is designed to achieve three core capabilities: (1) enabling real-time human-computer interaction that allows researchers to dynamically embed themselves into the system to characterize complex social intervention processes; (2) combining controlled computational experimentation with ethnography-inspired observation, interviewing, and interpretation within the simulated field; and (3) supporting forward exploration of intervention trajectories and their downstream social responses within the simulation. Methodologically, CMASE realizes these capabilities through agents whose perception, memory, and emotion are driven by a large language model, a composable environment built from a texture and area map, and a typology of researcher roles spanning observation, interviewing, embedded participation, and intervention, so that an intervention enters the society as a social event rather than an exogenous parameter. We evaluate the framework through computational replications of two published field studies from different disciplines, one on urban greenery and social fragmentation and one on cooperation dynamics in a public goods game, using two substantially different language models. CMASE reproduces reported statistical patterns and yields process-level records that support mechanism-oriented interpretation within the simulated settings, while a controlled comparison shows that an intervention delivered as an embedded social event leaves an observable, auditable social process that a parametric manipulation does not. These findings demonstrate CMASE’s methodological value for studying intervention processes in small- and medium-scale social settings, highlighting its potential to advance interdisciplinary integration in the social sciences. The official code is available at: https://github.com/armihia/CMASE.

**摘要（中文全文翻译）**

计算社会科学已经广泛发展了描述性、解释性和预测性建模，但兼顾人类介入模拟社会与预测结果的综合建模仍缺乏充分研究。现有生成式主体建模平台能够扩大模拟人口规模或复现复杂社会情境，但研究者参与通常通过初始配置、外部运行控制或事后分析实现，而非在持续运行的模拟中承担明确的场内角色。本文提出计算多智能体社会实验（Computational Multi-Agent Society Experiments，CMASE），一种通过基于角色的场内参与及可追溯干预渠道，将研究者显式纳入模拟运行过程的生成式主体建模框架。CMASE将模拟视为模拟的民族志田野，使研究者从外部操作者转变为嵌入式参与者，旨在实现三项核心能力：（1）支持实时人机交互，使研究者动态嵌入系统，以刻画复杂社会干预过程；（2）将受控计算实验与借鉴民族志的模拟田野观察、访谈和解释相结合；（3）支持对模拟中干预轨迹及其后续社会反应的前瞻性探索。在方法上，CMASE通过由大语言模型驱动感知、记忆和情绪的智能体、基于纹理与区域地图构建的可组合环境，以及涵盖观察、访谈、嵌入式参与和干预的研究者角色类型，实现上述能力，使干预作为社会事件而非外生参数进入社会。我们使用两种存在显著差异的语言模型，对不同学科的两项已发表田野研究进行计算复现，以评价该框架：一项关于城市绿化与社会碎片化，另一项关于公共品博弈中的合作动力学。CMASE复现已报告的统计模式，并产生支持模拟情境内机制导向解释的过程层记录；同时，受控比较表明，以嵌入式社会事件实施的干预留下了参数操控所不具备的可观察、可审计的社会过程。这些发现展示CMASE研究中小规模社会情境中干预过程的方法论价值，并突显其促进社会科学跨学科整合的潜力。官方代码见：https://github.com/armihia/CMASE。

**研究问题：** 如果研究者在生成式人工社会中进行干预，直接注入主体内部信念与通过可见社会行动传播同一信息，是否产生相同的宏观结果和经历？

**研究设计：** 作者v3先重构公共品合作实验，比较26组不同构成的群体（Qwen3.5-9B）。再以5个配对种子比较O基线、D示范行为、P外部注入信念、E在场表达等条件；保持可比较的动作及信息内容，通过日志与探索性访谈检查主体经历。

![CMASE：研究者在场与社会干预](figures/sec5_24_m022.svg)

**核心发现：** Fig.6示范条件由基线均值约.87提高至2.80；P与E均为2.33，现有五配对种子下未显示额外信息方式差异，不是统计等效的证明。§5.4的探索性访谈中，参数注入主体可能虚构明确的面对面说服经历：具体说服者回忆约3.75对1.00，并出现6/16对1/16的指定角色提及差异，即使对应真实事件日志并无此类说服。必须将干预记录与生成自述分开。

**学术贡献：** 区分在社会过程中经历干预与由研究者直接设置内部状态；揭示相似的宏观结果可能由不同的信息接触与状态变化过程生成。

**讨论：** 生成式社会实验中的干预渠道是模型机制的一部分；相近的群体结果并不能证明主体经历相同，模型生成的回忆需要与实际事件日志互证。

**与Agent-EX：** 私人态度、公开表达、实际接触和生成理由分别存档的价值在于提供可检查的过程证据。现有身份操纵没有通过预定检查，不能用主体事后理由替代操纵有效性。

**实际读本：** B｜作者全文v3；正式ACM题录；[正文或摘要入口](https://arxiv.org/html/2508.17366v3)。**定位：** §4–5.4；Fig.6；正式 https://doi.org/10.1145/3860291。

[逐篇精读记录](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md#24-m022)

</details>

**小结：** 四篇研究说明，既有真人效应的复现、平台活动与内容分布的匹配、参数条件比较、过程日志和主体自述承担不同的证据任务。宏观结果相似并不意味着微观过程相同，经验初始化也不能替代独立检验。

---

### 5.6 研究之间的关键对话

| 核心问题 | 代表性研究 | 文献之间的对话 |
|---|---|---|
| 语言生成如何改变社会模拟？ | Betz（2022）；Park等（2023）；Ghaffarzadegan等（2024） | 新论据生成、持续记忆与显式社会反馈分别改变行为表示与群体演化。 |
| 意见趋同来自社会影响还是模型偏向？ | Chuang等（2024）；Cau等（2025）；Brockers等（2026）；Coppolillo等（2026） | 无互动漂移、选择性采纳、话题与锚定偏向及对话测量反馈是不同解释，需要相应的对照设计。 |
| 社会关系是解释条件还是演化结果？ | Jin与Guo（2025）；Gu等（2025）；Piao等（2026）；Huang与Zhang（2026） | 固定网络可控制曝光结构；内生重连使关系形成成为解释对象；网络同质性与立场分化并不等同。 |
| 意见、信息与话语如何共同演化？ | Betz（2022）；Zhang等（2025，SPARK）；Li等（2026） | 将论据、话题、公开表达和转发行为引入社会过程；需要区分表达、传播行为与私人态度。 |
| 个体偏向是否决定集体偏向？ | Chuang等（2024）；Piatti等（2024）；Ashery等（2025） | 孤立主体的生成倾向与局部协调、沟通和资源反馈可以共同塑造集体结果。 |
| 模拟结果如何与现实社会建立联系？ | Cross等（2025）；Tomašević等（2026）；Composta等（2026）；Orlando等（2026研究谱系） | 真人效应、平台活动、网络结构、内容特征属于不同效标；构模、校准与独立评价需要区分。 |
| 相同群体结果是否意味着相同互动过程？ | Park等（2023）；Coppolillo等（2026）；Zhang等（2026，CMASE） | 共享历史的回答消融、立场读出回写、在场干预与内部状态注入都提示过程证据的独立价值。 |

**总体判断：** 生成式主体使传播内容、意见表达、社会关系和情境化行为成为可计算、可观察的社会互动过程，也使模型自身的生成倾向、信息反馈与测量方式成为新的解释对象。研究需要根据具体的社会理论问题设计机制比较，并明确经验资料和验证证据的作用。

[24篇完整精读及引用笔记](LLM_MULTIAGENT_DEEP_READING_2026-11-29.md) · [24篇英文原摘要及书目核验](LLM_MULTIAGENT_ABSTRACTS_2026-11-29.md)

## 六、社会模拟的方法论问题：涌现、人的角色与理论验证

**既然模型的规则和条件都是研究者设定的，那么模拟结果究竟是在发现社会规律，还是在复现研究者自己的假设？**

### 6.1 “涌现”在大模型出现前就已经是核心思想

经典的例子是Schelling（1971）的居住隔离模型。

![Schelling居住隔离模型的原理示意](figures/sec6_schelling.svg)

*Schelling居住隔离模型的原理示意，非实际模拟运行结果。*

研究者设置两类居民，每个居民只希望自己的邻居中有一定比例的同类群体。如果不满意，就会搬家。

模型运行后，即使居民的同类偏好并不十分强烈，最终也可能形成明显的群体空间隔离。

**研究者规定的是个体选择规则，出现的却是宏观隔离格局。**

研究者并没有直接规定“最终必须形成隔离”，而是通过模拟发现，局部选择与群体结构之间存在未必直观的联系。

Schelling（1971），*Dynamic Models of Segregation*，Journal of Mathematical Sociology。[原文入口](https://doi.org/10.1080/0022250X.1971.9989794)

Epstein（1999）进一步提出“生成式解释”（Generative Explanation）的思路：通过计算模型运行微观行为与互动规则，解释特定宏观社会现象能够如何生成。[文献入口](https://pure.johnshopkins.edu/en/publications/agent-based-computational-models-and-generative-social-science-7/)

### 6.2 这种涌现到底是不是研究者“设计出来”的？

| 层次 | 什么由研究者决定？ | 能支持怎样的认识？ |
|---|---|---|
| 模型设定 | 主体属性、初始条件、行为规则、互动网络、信息环境等 | 将理论假设或经验规律转化为可运行机制 |
| 模型运行 | 各主体在既定条件下连续行动、互动、更新状态 | 观察微观过程如何生成宏观结果，包括未预先指定的模式 |
| 结果解释与验证 | 比较实验条件、分析机制、检验稳健性和经验一致性 | 判断哪些机制可能产生某种现象，以及解释适用于什么条件 |

传统的ABM方法，比如研究意见极化。

假设设置了三个条件：人们只接触相似观点、接触相反观点会更加坚定原有立场、强烈立场更容易被表达。

最后模型出现极化，其实并不令人意外。这些规则本身就可能推动观点分化。

但如果进一步发现，在相同的个体规则下，仅改变网络结构，系统就从意见趋同转向持续分化，那么我们至少识别出：

**在这套模型及其假设下，网络结构是影响群体意见演化的重要条件。**

![相同的行为规则与不同网络结构](figures/sec6_network_conditions.svg)

*假设性计算实验示例：比较网络结构的作用，而非直接指定群体演化结果。*

### 6.3 加入LLM后，是不是可以减少研究者的规则干预？

传统ABM通常需要明确规定“主体接触信息后如何改变观点”。LLM-ABM则可以将接收到的信息、个人背景、历史记忆交给语言模型，让它生成下一步表达或行动。

![传统ABM与LLM-ABM的行为生成方式](figures/sec6_abm_llm.svg)

*根据Chuang等（2024）的基本研究逻辑绘制的原理示意。*

某种意义上，我们希望通过LLM的语言理解与生成能力，将其作为更接近真实人的计算主体。

然而，LLM真的能够模拟人吗？**LLM本身也具有来自训练数据和模型训练过程的行为倾向。**

> **Chuang等（2024）**，[Simulating Opinion Dynamics with Networks of LLM-based Agents](https://aclanthology.org/2024.findings-naacl.211/)，Findings of NAACL 2024。
>
> 作者发现，LLM智能体具有倾向于给出科学上正确答案的偏好，容易在互动中形成共识。当研究者通过提示词引入确认偏误后，才观察到更加明显的意见分化。

**我们看到的群体趋同或极化，究竟来自主体互动的社会机制，还是模型本身的生成偏好与提示词设定？**

这也引出了模型审计、生成偏向、价值对齐以及模型行为有效性等一系列研究问题。

#### （一）社会模拟中没有真人参与，是一个问题吗？

传统ABM的运行过程中同样没有真实的人。例如Schelling的居住隔离模型，每个主体只是具有群体属性和搬迁规则的计算单元，但这并不妨碍研究者提出关于现实社会隔离现象的解释。

社会模拟的重要价值，恰恰在于研究者可以在计算环境中组织社会行为与互动，开展现实中难以实施、控制或重复的实验。

| 研究方法 | 参与研究的主体 | 研究者主要控制什么 |
|---|---|---|
| 真人实验 | 真实的人 | 实验条件、刺激材料 |
| 传统ABM | 基于规则的计算主体 | 行为规则、互动机制、社会环境 |
| LLM-ABM | 基于大语言模型的生成式主体 | 角色、信息环境、提示、互动机制 |

因此，**没有真人直接参与模拟运行，本身并不构成社会模拟的方法缺陷。**

真正需要讨论的是：计算主体与真实的人建立了怎样的对应关系，以及模拟结果能够在多大程度上解释人类社会现象。

#### （二）LLM究竟是模拟人的工具，还是一种新的社会研究对象？

传统ABM中，计算主体主要是研究者对现实行动者的抽象表示。但大语言模型本身已经具有一定的语言生成和互动能力，同时也越来越多地参与现实社会的传播活动。

由此，实际上产生了三种不同的研究情形。

![AI作为研究工具、研究对象与现实传播行动者](figures/sec6_three_research_scenarios.svg)

| 研究情形 | 核心问题 | 评价标准 |
|---|---|---|
| 模拟人类社会 | 人类的社会行为及群体现象如何产生？ | 主体行为、社会机制与人类社会的对应关系 |
| 研究AI群体 | AI主体如何形成集体行为与社会结构？ | 对AI主体及其互动机制的解释 |
| 研究现实人机互动 | AI参与真实传播活动会产生怎样的社会影响？ | 现实传播过程中的行为与效果证据 |

当Agent实际进入现实舆论环境，参与信息生产、传播与说服时，它已经成为现实传播过程中的行动者，研究对象也随之拓展至人机传播和人机共生环境。社会模拟仍可作为研究这种环境的方法。

#### （三）新闻传播学接受没有真人参与的社会模拟研究吗？

回到第四节中梳理的新闻传播学期刊，可以看到，以计算模拟为主要研究方法的论文已经在多个传播学重要期刊发表。

| 期刊及研究 | 主要研究内容 | 真实的人如何进入研究 |
|---|---|---|
| **CR：** [Sohn（2025）](https://doi.org/10.1177/00936502251362278) | 将沉默螺旋与态度形成机制结合，模拟私人态度与公开意见分化 | 主要依据理论模型与计算实验 |
| **CR：** [Carpenter等（2024）](https://doi.org/10.1177/00936502241285574) | 通过ABM拓展超级传播者理论，研究主体特征及网络条件 | 主要依据理论模型与计算实验 |
| **JoC：** [Soroka等（2026）](https://doi.org/10.1093/joc/jqag001) | 将政治极化理解为媒体与公众共同适应的过程 | 既有理论与现实极化趋势 |
| **CCR：** [Pogson与Nicholls（2024）](https://doi.org/10.5117/CCR2024.1.3.POGS) | 模拟少数群体、新信息与意见多样性对公众意见形成的影响 | 理论驱动的计算模拟 |
| **CCR：** [Huang与Zhang（2026）](https://doi.org/10.5117/CCR2026.2.9.HUAN) | LLM主体的说服互动与网络共同演化 | 主要实验为LLM主体之间的互动 |
| **HCR：** [Foote等（2024）](https://doi.org/10.1093/hcr/hqad029) | 模拟企业社交媒体的功能使用与集体采纳 | 组织案例与访谈为模型规则提供依据 |
| **Media and Communication：** [Morselli等（2025）](https://doi.org/10.17645/mac.10462) | 模拟媒体参与对疫苗话语传播的影响 | 真实平台数据与反事实模拟结合 |
| **JoC：** [Markowitz与Levine（2025）](https://doi.org/10.1093/joc/jqaf034) | 检验AI persona的欺骗判断行为 | 与既有真人实验结果进行比较 |

传播学期刊中已经出现了不同的社会模拟研究路径。

![传播学社会模拟研究的三种路径](figures/sec6_publication_paths.svg)

现有发表先例表明，理论驱动的计算模拟可以独立形成传播学研究。真人经验资料也可以在模型构建、参数校准、机制比较及结果验证等不同环节发挥作用。

*部分论文目前依据摘要及已有阅读卡归纳，尚不能据此推断各刊统一的审稿要求。详见[具体期刊发表先例](JOURNAL_ARTICLE_DETAILS.md)。*

#### （四）为什么社会模拟在传播学中仍然相对少见？

> **Waldherr、Hilbert & González-Bailón（2021）**
>
> [Worlds of Agents: Prospects of Agent-Based Modeling for Communication Research](https://doi.org/10.1080/19312458.2021.1986478)
>
> Communication Methods and Measures, 15(4), 243–254。
>
> 这是该刊社会模拟专题的导论。作者关注ABM在传播学中的应用与方法潜力，并指出这种方法在当时尚未得到充分应用。
>
> ABM对于传播学的五项价值：**理论形式化（Formalization）、理解（Understanding）、解释（Explanation）、预测（Prediction）、探索（Exploration）。**
>
> 该专题收录的研究涉及意义涌现、政治协商、信息扩散、媒介使用与社会影响等传播学问题。

更有意思的是，作者将ABM视为能够与数据驱动的计算传播研究相互补充的、**理论驱动的计算研究方法**。

> **Waldherr & Wettstein（2019）**
>
> [Bridging the Gaps: Using Agent-Based Modeling to Reconcile Data and Theory in Computational Communication Science](https://ijoc.org/index.php/ijoc/article/view/10588)
>
> International Journal of Communication, 13, 3976–3999。
>
> 作者指出，ABM在其他社会科学领域已经有长期应用，但在传播学中仍然相对少见。其价值在于弥合计算传播研究中的两类断裂：

![连接微观传播互动与宏观传播现象、经验数据与传播理论](figures/sec6_bridging_gaps.svg)

这与本次文献梳理的结果形成了一定的呼应。

**社会模拟在传播学中已经获得了一定的方法论认可，但尚未成为主流研究方法。** 尤其是LLM多智能体模拟，其理论解释与经验有效性的评价标准仍在发展之中。

发表数量较少可能与方法训练、研究传统、投稿规模以及检索范围等因素有关。仅依据发表数量，还难以判断学术期刊对社会模拟研究的实际接纳程度。

### 6.4 社会模拟怎么才能真正形成理论贡献？

#### 社会模拟应该具有独立的方法论价值

如果将社会模拟的价值仅仅理解为替代真人实验、降低研究成本，那么评价一项社会模拟研究的标准就很容易变成：它究竟有多像真人实验？

但社会模拟本身能够回答一些传统研究方法难以回答的问题。

例如，研究社会认同如何影响意见极化：

| 研究方法 | 主要回答的问题 |
|---|---|
| 问卷调查 | 现实人群中的社会认同与意见极化存在怎样的关系？ |
| 真人实验 | 改变社会认同条件，会如何影响个体的态度与表达？ |
| 社会模拟 | 社会认同如何通过持续互动、信息传播和网络结构，逐渐形成群体意见格局？ |

![问卷调查、真人实验与社会模拟的典型解释侧重点](figures/sec6_method_comparison.svg)

传播学的许多经典理论本身就包含从微观互动到宏观传播现象的解释过程，例如沉默螺旋、创新扩散、知识沟、社会影响和意见极化等。

社会模拟可以将这些理论中的主体行为、互动关系、信息环境和反馈机制转化为可运行的计算模型，在不同条件下观察传播现象的生成过程。

**社会模拟不应仅仅被理解为真人实验的低成本替代方案，它本身就是一种研究社会生成机制、探索理论可能性的科学方法。**

#### 从宏观涌现走向理论解释

我之前一直担心：我们人为设定了主体、身份、网络结构、议题、程序等大量条件，会不会最终得到的只是一个精密设计出来的实验？

**社会模拟的科学价值不取决于模型有多少自主性，也不取决于宏观结果看起来有多么意外，而取决于它能否将微观机制与宏观现象建立可解释、可检验的联系。**

因此，社会模拟完全可以有大量人工设定。关键在于这些设定有没有理论或经验依据，哪些结果是由设定直接决定的，哪些是在互动过程中产生的，以及其他合理的模型是否也能生成相同的结果。

值得注意的是，**即使模型成功复现了现实中的极化，也不能仅凭这一点证明模型内的极化机制就是现实中的形成机制。**

不同微观规则可能产生非常相似的宏观结果；相似的模型设定也可能产生不同的宏观结果。

![不同机制与相似结果、相似机制与不同结果](figures/sec6_mechanisms.svg)

这也是我在自己的研究中遇到的问题：我们与Nature Communications等期刊上的LLM意见动力学研究存在一些相近的设计，但具体演化结果可能存在差异。进一步比较这些研究中的主体设定、网络结构、互动机制和测量方式，本身就是一个值得深入讨论的问题。

#### 不同研究目的，意味着不同的模型要求

| 研究目的 | 社会模拟能够发挥的作用 | 主要评价标准 |
|---|---|---|
| **理论探索** | 提出可能的微观机制，探索其能够生成哪些宏观现象 | 理论意义、解释逻辑、新假说 |
| **机制检验** | 通过控制、改变或移除机制，比较不同条件下的演化结果 | 机制识别、竞争性解释、稳健性 |
| **经验模拟与预测** | 使用真实资料对主体行为及模型结果进行校准与验证 | 行为有效性、经验一致性、预测能力 |

> **Edmonds等（2019）**
>
> [Different Modelling Purposes](https://www.jasss.org/22/3/6.html)，Journal of Artificial Societies and Social Simulation, 22(3)。
>
> 文章的核心观点是：**建模目的决定了模型应该怎样构建、检验和解释。** 作者具体区分了七种建模目的：预测、解释、描述、理论探索、示例说明、类比、社会学习。

> **Larooij & Törnberg（2026）**
>
> [Validation is the central challenge for generative social simulation: a critical review of LLMs in agent-based modeling](https://doi.org/10.1007/s10462-025-11412-6)，Artificial Intelligence Review；2025年11月在线发表。
>
> 文章系统梳理了35篇生成式ABM研究，提出LLM的引入可能进一步增加社会模拟的验证难度。
>
> 传统抽象模型具有规则明确、机制可解释的优势；经验驱动模型则强调与真实社会数据的对应。生成式ABM具有更丰富的行为表达能力，但其黑箱特征、随机性和文化偏向，使机制解释与经验验证面临新的挑战。

#### 最后一个值得继续讨论的问题

社会模拟领域究竟如何定义“好的模拟研究”？

![好的社会模拟研究的五个讨论维度](figures/sec6_quality.svg)

尤其是在生成式人工智能进入社会模拟之后，主体的自主性、行为真实性、机制的可解释性以及模拟结果的现实有效性之间，可能存在新的张力。

**如果未来要做社会模拟方面的文献综述或专题讲座，我觉得这本身就是一个值得深入研究的方法论问题：不同类型的社会模拟研究，应当如何建立与其研究目的相适应的科学评价标准？**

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
