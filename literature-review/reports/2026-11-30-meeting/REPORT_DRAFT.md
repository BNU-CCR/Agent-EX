# 社会模拟的研究版图与传播学发表路径

## 基于2022年以来文献的梳理

汇报日期：2026年11月30日  
材料更新至：2026年11月29日  
版本：工作稿 v0.5（第三节候选遴选中；第四、六、七节讨论稿）

> 第1节沿用用户定稿；第2节已整合。第3、五节待Codex全量文献遴选后形成，第4、6、7节已补成组会讨论稿。第7节仅依据实际发布的N500结果说明已观察事实与解释范围。[写作与续接指引](CONTINUATION_GUIDE.md)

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

## 三、2022—2026年社会模拟研究的主要进展与代表文献

> **文献遴选中。** 已核对的工作池为241条主库＋219条新闻传播广度候选，跨表重复10条，共450条工作记录；它们不等于整个领域的全部相关文献。现在按相关性、学术贡献与代表性重新遴选，之后依据实际纳入文献归纳研究路径，并选出约30篇重点分享；**不沿用原79篇的全文阅读准入状态作重要性排序**。
>
> [40篇试筛表](SCREENING_PILOT_40_2026-11-29.csv)｜[新版筛选准则](SCREENING_PROTOCOL_2026-11-29.md)。此节待全量初筛后实质撰写，当前不提前确定各路径篇数与重点论文名单。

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

## 五、核心研究对读与发展脉络

> **待文献重筛结果。** 从正式纳入文献中选择约30篇展开，每篇说明研究问题、理论依据、方法、核心发现、对研究路径的增量；其中4—6篇作为重点对读。优先比较形成竞争关系的论文，避免逐篇罗列标题。完整数据库单列在附录，正文突出研究路线与知识贡献。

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
