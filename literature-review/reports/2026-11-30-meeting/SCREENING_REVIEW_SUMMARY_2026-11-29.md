# 第二轮全量文献遴选报告

判断截止：2026-11-29（Asia/Shanghai）；输入分支同步至`e40ac3d`。**450条原池已逐条复筛，新增7项定向补漏，共457条工作记录。建议暂定保留240项，其中重点候选90、试纳入150；这是AI辅助学术建议，未宣布人工正式纳入，也未确定30篇。**

## 数量与范围

|集合|重点候选|试纳入|待核|背景|排除|总数|
|---|---|---|---|---|---|---|
|原450条|85|148|63|88|66|450|
|新增作品|5|2|0|0|0|7|
|合计|90|150|63|88|66|457|

241条主库＋219条广度源记录−10项跨表重复＝450条。全部460个源ID留在统一索引，10项对账见查漏报告。优先范围293条（241主库＋52广度A/B/C新增）；边界157条另行逐篇复核。R012/M051的实质版本关系仍未解决，因此这些是**书目工作记录数，不是独立作品/实验数**；去重没有把尚不确定的版本强行合并。

正向建议数高于80—120的参考规模。原因是先按实际问题与贡献保留了大量有辨识度的传统ABM和经验模拟，而没有按主题配额或分数截断；其中试纳入是比较候选，不意味着每项都值得在有限篇幅详细叙述。下一步比较贡献重叠、证据边界及叙事不可替代性，允许继续压缩，也允许保留必要差异，不能为了100或30机械删除。

来源、处置、既有候选功能、发表学科、年份和证据层级的完整描述统计另存[分组统计表](SCREENING_DESCRIPTIVE_COUNTS_2026-11-29.csv)。使用逐篇证据支持的既有disciplinary_home及功能字段，广度来源未编码学科则明确unknown，不能从期刊名直接推断。此表是事后描述，不是预设研究路径。年份保留卷期口径，M012的2027卷期/2026正式在线及M047日期待核另列，不能据年份表否定资格。

|既有证据组（非效度等级）|记录数|
|---|---|
|abstract_or_selected_excerpt|276|
|existing_fulltext_card_reused|92|
|metadata_or_abstract_pending|59|
|mixed_abstract_summary_or_metadata|13|
|prior_content_summary_or_partial_text|10|

|复核范围|重点候选|试纳入|待核|背景|排除|
|---|---|---|---|---|---|
|优先293条|85|147|21|37|3|
|边界157条|0|1|42|51|63|

## 实际核查了什么

完整读取本轮任务、协议与40篇校准表，逐篇使用原主库研究问题/结果/方法证据、59项广度收尾材料、已有正文阅读卡及可取得的摘要。工作按稳定ID分成三个混合分片，各150条；三份均逐项形成学术判断，合并后交叉核对对象、处置理由、待核和历史冲突。这是AI分工及复核，**不是两名人类盲态筛选或PRISMA查全认证**。

450条中有282条可复用实际缓存摘要，92条复用了已有正文阅读卡；二者交叉，不能相加当阅读量。来源包括132次JASSS正式页面摘要匹配、110次Crossref登记摘要匹配及42次中文来源摘要匹配（中文含多缓存重复），均不是新增作品数量。没有批量获取PDF，没有重新开展代码、参数、补充材料或复现审计。

证据没有摘要或只有期目时，研究发现、贡献等明确记pending；边界上已确定为HRI/真实平台测试者可给有据的范围判断，而没有捏造结果。作者、DOI、首发日无法取得时保留unknown/空原值及待核，不能将字段齐全误当书目事实已齐。目前作者unknown有26条。

40篇校准样本逐一对照后，本轮处置均未提出异议；保留原pilot推荐，`pilot_override_proposal`明确无变更。校准样本刻意包含重要研究，不代表全池比例：校准27/40为重点，而全池85/450为重点。这不是按校准比例训练或抽签外推。

## 原79篇如何重新定位

历史79篇仍是原79篇，源表未改。新的学术判断为36重点候选、38试纳入、5背景，未把已读全文当作核心重要性的充分条件。

|ID|转背景的原纳入文献|理由|
|---|---|---|
|M042|MetaAgents: Large Language Model Based Agents for Decision-making on Teaming|提供AI团队配置的具体能力与失败证据。 主要为工程任务完成，社会情境不足以承担社会机制主体文献。|
|M056|From Concepts to Model: Automating Feature Extraction of Agent-Based Models Using Large Language Models|虽历史已纳入，学术目标主要是规格抽取工具，本次先留技术背景|
|M147|A Microsimulation Model of Behaviour Change Calibrated to Reversal Learning Data|有校准与识别方法启发，但对象是动物独立学习。 不是人类社会过程或LLM；可留跨领域行为子模型背景，不作为主体综述中心。|
|M177|ReplicatorBench: Benchmarking LLM Agents for Replicability in Social and Behavioral Sciences|对研究助手执行忠实和评价器有方法反思。 对象是科学工作流而非人工人群，虽属社会科学也不自动为社会模拟核心。|
|M184|Using (Not-so) Large Language Models to Generate Simulation Models in a Formal DSL: A Study on Reaction Networks|按学术对象降为跨领域工具背景，不能凭已读全文保留主体优先。|

38项转一般试纳入的完整ID：R003, R010, CN003, CN006, CN007, M001, M002, M003, M010, M011, M007, M014, M020, M021, M022, M024, M026, M028, M030, M032, M034, M035, M037, M038, M039, M041, M052, M053, M054, M055, M057, M060, M065, M161, M175, M179, M180, M182。这里的“降低优先级”指相对重点讲述的价值，不否定其研究质量，也不表示旧79当时的全文/资格判断错误。逐篇理由如下。

|ID|论文|为何暂作一般试纳入|
|---|---|---|
|R003|Synthetic Social Media Influence Experimentation Via an Agentic Reinforcement Learning Large Language Model Bot|结合公开发帖、意见提取与关系反馈，展示混合环境。 关系与策略主体是固定网络之外的反馈；不能单归因为LLM互动。|
|R010|Do LLMs Exhibit Human-like Response Biases? A Case Study in Survey Design|合成受访者方法的重要限制证据；不直接证明互动群体模拟效度。|
|CN003|计算传播学的仿真研究范式：优势、挑战与发展|与pilot一致，补中文学科方法论脉络及传统仿真基础|
|CN006|社会复杂系统智能模拟：涌现机理与方法路径|直接讨论社会模拟方法，但独特贡献属于概念整合，应标论述证据|
|CN007|大模型驱动的社交网络多智能体仿真综述|提供多层社交网络仿真的中文方法整理。 层次和效度讨论与单列工具的综述有差别，可与专门验证综述互补。|
|M001|Multi-Agent Social Simulation: Protocolizing LLM-Driven Agent-Based Modeling as a Quantitative Research Method|有方法可操作价值；多案例不自动等于跨情境经验验证。|
|M002|Beyond static responses: multi-agent LLM systems as a new paradigm for social science research|直接方法贡献明确，作为架构论述试纳入而非默认重点|
|M003|Can large language models implement agent-based models? An ODD-based replication study|虽跨领域，直接关系模型实现可信性；单模型及版本分母限制使其为方法补充|
|M010|RAT-RS: a reporting standard for improving the documentation of data use in agent-based modelling|连接理论、资料、构模、校准和验证的使用角色。 补充ODD结构描述，关注为何用资料，是直接方法规范。|
|M011|Using the ODD protocol and NetLogo to replicate agent-based models|直接补传统ABM可复现实践，但练习发生2009、2024首次发表。|
|M007|Don’t Trust Generative Agents to Mimic Communication on Social Networks Unless You Benchmarked their Empirical Realism|有明确经验检验价值，但不宜替代多轮社会动态证据。|
|M014|Position: Time to Close The Validation Gap in LLM Social Simulations|有明确方法争议价值，但与实证检验论文分开，不因正式会议自动升重点|
|M020|Influencing LLM Multi-Agent Dialogue via Policy-Parameterized Prompts|保留为对话控制方法补充；不把可控输出视作真实社会行为|
|M021|Simulating Online Social Media Conversations on Controversial Topics Using AI Agents Calibrated on Real-World Data|联结生成式互动和真实资料，明确不同评价终点。 不同无参照人工世界，单场景及资料双重使用限制外推。|
|M022|Computational Multi-Agent Society Experiments: Social Modeling Framework Based on Generative Agents|具有实验方法反思价值，但结论限本设置且读本非VoR。|
|M024|Self-Emotion Blended Dialogue Generation in Social Simulation Agents|把情绪构件操作化并分开组件和群体结果评价。 不是纯架构，亦不等于真人群体情绪因果效应。|
|M026|Evaluating the ability of large language models to emulate personality|对主体构件有效性有直接证据；应限制在独立人格回答层面|
|M028|A Primer for Evaluating Large Language Models in Social-Science Research|适合作为邻近方法参照，不能让一般LLM评估挤占社会模拟实质研究。|
|M030|EFECT enables reliable and reproducible stochastic simulations across disciplines|把分布复现和单次轨迹相同区别。 对ABM直接方法邻近，非人类行为效度且不解决不可识别。|
|M032|Crowd: A Social Network Simulation Framework|直接模拟基础设施可试纳入，但本轮重点不应被工具性能占据|
|M034|GA-S3: Comprehensive Social Network Simulation with Group Agents|可用于讨论规模、计算成本与社会机制细节之间的取舍。|
|M035|EcoLANG: Efficient and Effective Agent Communication Language Induction for Social Simulation|直接方法相关，定位效率补充；不据token节省将其提升为社会机制进展|
|M037|Can Large Language Model Agents Simulate Human Trust Behavior?|属于生成式个体/互动行为验证实例，应保留人类参照条件差异。|
|M038|Position: LLM Social Simulations Are a Promising Research Method|与批判性验证综述形成方法争论，但其中比例需回原研究，不当普遍准确率|
|M039|Position: LLM-Based Social Simulations Require a Boundary|把问题要求、行为分布和证据强度对应。 提供条件观点，非一概否定；样本不代表全领域。|
|M041|Evaluating Large Language Models in Generating Synthetic HCI Research Data: a Case Study|属于独立合成研究数据，提供自然度与有效性区分的邻近实证|
|M052|GPLab: A Generative Agent-Based Framework for Policy Simulation and Evaluation|可作为政策生成式模拟架构实例，不能因内部一致性宣称政策有效。|
|M053|Assessing Parameter Identifiability in Agent-Based Models with Bayesian Amortized Inference|与pilot一致，提供拟合并不唯一识别机制的直接方法证据|
|M054|Statistical Model Checking of NetLogo Models|将模型逻辑与统计分析分离，改进惯例设置。 传统ABM统计推进，与人类外部效度和LLM架构不同。|
|M055|Methods That Support the Validation of Agent-Based Models: An Overview and Discussion|直接相关且实用，综合覆盖不代表各方法已经有效。|
|M057|Exploring the Potential of Conversational AI Support for Agent-Based Social Simulation Model Design|把概念建模、表格和UML转成提示脚本。 LLM是助手，虚拟利益相关者非真实共同创作。|
|M060|Unpacking a Black Box: A Conceptual Anatomy Framework for Agent-Based Social Simulation Models|连接能动性—结构理论与模型说明。 不同固定清单，框架灵活但未证优于ODD。|
|M065|Visual ODD: A Standardised Visualisation Illustrating the Narrative of Agent-Based Models|直接报告规范可试纳入，保持规范提案和效果证据分离|
|M161|Modeling Sentiment Spread in Reddit's Financial Communities Through Epidemiological and Deep Learning Approaches|经验传播模型有代表性用途，但不能把整体性能概括为ABM全面优胜|
|M175|LiveCultureBench: a Multi-Agent, Multi-Cultural Benchmark for Large Language Models in Dynamic Social Simulations|保留为有界评估方法，优先级低于实质社会理论/经验研究。|
|M179|Too Open for Opinion? Embracing Open-Endedness in Large Language Models for Social Simulation|方法问题明确但主要概念综合，保留对偏差方向未知的作者限制|
|M180|Algorithmic Fidelity of Large Language Models in Generating Synthetic German Public Opinions: A Case Study|连接自由文本测量链、人口分布及时间有效性。 区别封闭选择题，展示内容/风格/历史泄漏不能用一个分数覆盖。|
|M182|Generating Daily Activities with Need Dynamics|补足非LLM行为合成路线，分开分布、用途、心理解释与隐私证据|

## 应优先提升的旧候选与广度条目

旧candidate中有39项、frontier中1项进入重点比较；广度独立新增中9项进入重点。以下列出会明显改变综述重心的例子；完整名单可按ALL表的历史状态＋新处置筛选。

|ID|研究|提升理由|
|---|---|---|
|M082|Deriving an Opinion Dynamics Model from Experimental Data|学科意义清晰，不能因尚未全文阅读继续压在普通候选。|
|M088|Evolutionary Model Discovery of Human Behavioral Factors Driving Decision-Making in Irrigation Experiments|社会生态困境的经验模型发现进展，传统ABM不只是人工随意设定。|
|M090|Dyadic Interaction Shapes Social Identity in the Axelrod Model Using Empirical Data|用经验反证检查理论构件是否真正增加解释力。 对更多理论组件必然更好提出具体反例，兼顾隐式身份涌现解释。|
|M098|How Polarization Extends to New Topics: An Agent-Based Model Derived from Experimental Data|经验规则来源与替代机制清楚，不能把规则证据等同宏观独立验证|
|M103|Opinion Dynamics Model Revealing Yet Undetected Cognitive Biases|理论贡献与经验反馈清晰，具有强叙事价值。|
|M111|Calibrating an Opinion Dynamics Model to Empirical Opinion Distributions and Transitions|将分布匹配与个体转变放到同一评价链，保留失败区域。 超出是否能产生极化的现象级验证，提供多层经验目标。|
|M117|Raising the Spectrum of Polarization: Generating Issue Alignment with a Weighted Balance Opinion Dynamics Model|把人际情感与多议题立场共同演化连接起来。 超出单议题两极分化，直接解释意识形态组织且有经验比较。|
|M119|Validating Argument-Based Opinion Dynamics with Survey Experiments|与pilot一致；经验验证问题直接且代表性强，独立数据划分待核|
|M123|Polarization on Social Media: Micro-Level Evidence and Macro-Level Implications|将相竞争微观机制与实验资料及宏观预测连接。 直接显示未校准微观直觉可反转宏观判断，是理论—经验桥梁代表。|
|M136|An Empirical and Simulation Investigation of Bounded Confidence and Negative Influence in Opinion Dynamics Using Stochastic Actor-Oriented Modelling|直接挑战微观负向影响必然带来强宏观极化的推断。|
|M149|Structural Sculpting: Making Inverse Modelling Generate and Deal with Variable Structures|直接连接理论构造、经验拟合和等效性，是方法学高价值候选|
|M154|Empirically Estimating an Agent-Based Model of School Choice on Household-Level Register Data|社会科学问题与推断方法贡献兼具，是成熟经验模拟先例。|
|M163|Heterogeneity in Agent-Based Models|具有跨传统/生成式ABM可迁移的方法警示和清楚理论对话。|
|M170|Will China Become a Christian-Majority Nation? Regulation, Demand, and an Agent-Based Test of the Supply-Side Theory|是传统ABM对社会科学理论作反驳的鲜明近期案例，独特性充分|
|EN09|Expansion and Exploration of the Superdiffuser Model With Agent-Based Modeling|把传播理论转成主体特征与网络调节的可比较命题。 扩展superdiffuser理论并产生经验假说，行为扩散不可混作意见改变。|
|CN019|集体把关：竞争传播环境和意见交互阈值的作用|将传播把关理论转译成环境—互动阈值机制。 中文理论建模先例，贡献不在NetLogo本身。|
|BREADTH-4e8f69bb5fdc|When Opinions Polarize Without Persuasion: Modeling the Dynamics of Attitude-Opinion Convergence and Decoupling|与pilot一致；真实摘要支持明确传播理论贡献及私人/公开双层区分|
|BREADTH-3101275dbaab|Broadcast information diffusion processes on social media networks: exogenous events lead to more integrated public discourse|区分网络内同伴与外生信息驱动，解释公共话语时变结构。 传播过程而非单一LLM效能，有现实资料和形式机制对照。|
|BREADTH-8ed445a941de|Political polarization as a co-adaptive process|有明确传播理论推进，应从旧C提升实质理论模型优先。|

边界D类没有整批排除。`BREADTH-dc41c02b3b55` *Exploratory models of human-AI teams* 有明确的人类信任数字孪生与经验团队资料，提升为试纳入。相反，部分叫“agent-based testing”的研究实际在真实平台投放探针，不应与内生人工社会混计。

## 查漏带来的判断变化

新增7项的完整题录、方法、发现、贡献、证据和待核已另列[新增作品表](SCREENING_NEW_SEEDS_2026-11-29.csv)及[查漏报告](SCREENING_GAPS_AND_SEEDS_2026-11-29.md)。Argyle补合成样本的正向方法起点；Mou补跨层次综述；Ashokkumar补实验效应预测及效应高估；Park补真实访谈/问卷锚定并保留经济行为失败；GovSim补共同资源合作机制；EconAgent和社会运动混合模拟补经济与传播场景。Aher已在M040，未重复新增。

形成的学术判断：社会模拟的进展不宜只按模型/平台复杂度叙述。多篇传统研究已经从真人实验、登记、纵向关系或质性资料导出和检验规则，并比较多个可以产生相似宏观结果的机制；LLM扩展了行为表示，但静态分布吻合、处理效应相关、互动机制与长期群体效度仍是不同命题。这个判断来自逐篇结果，不预先把论文塞入固定研究路径，也没有规定每条路径篇数。

## 保留给人工判断的边界

|记录|具体争点与最小下一步|
|---|---|
|R012 / M051|疑似同作不同版本；比较研究问题、数据与作者版本声明，先不要计两次独立验证。|
|R019 Social Simulacra|重要社区原型先例，但本轮可用内容不足；补最小作者摘要，确认原型评价与社会行为贡献。|
|CN002；CN005；CN008；CN013|有直接模拟线索但缺足够文章内容；先核摘要/对象及方法，不把题名转成发现。|
|BREADTH-6e309406fe06；BREADTH-ea44f56b303f|模拟平台究竟是给真人用的实验界面，还是内生人工社会？这一对象差异决定准入。|
|BREADTH-de6837320994 (CASSCO)|两情景是可运行计算模型还是概念演示？已有摘要不足确认执行结果。|
|BREADTH-c8e13abf1c32|思维链民意模拟只有题录；补正式摘要再判行为合成贡献。|
|BREADTH-aad606fe2aa8；BREADTH-056f6874fbbd|媒体并购反事实、出版演化博弈可能是非ABM但实质相关的社会经济模型，不能按方法名称误排。|
|M047；BREADTH-7e309f11805d|分别涉及2027卷期未知首发、2021/2022首发边界；学术价值与日期资格分别判断。|
|BREADTH-641efb4061dd|灾害响应训练是否提供实际社会模型方法贡献？不把演练名称直接等同社会模拟。|

共63项待核，均有具体问题。其余虚拟网红、一般HRI及工程线索的未知内容继续保留，低优先不等于不存在；避免将人工时间集中在已明显偏离的材料。

## 交付、字段与下一步

|文件|用途|
|---|---|
|SCREENING_UNIVERSE_2026-11-29.csv|450行索引；460源ID、旧状态、日期、版本及10项去重证据。|
|SCREENING_REVIEW_ALL_2026-11-29.csv|450行逐篇多维判断，可导入Notion；方法、问题、贡献、证据与处置分列。|
|SCREENING_REVIEW_PRIORITY_2026-11-29.csv|150行人工审查队列，含重点、实质高价值待核、旧79与新建议差异；不是最终排名或30篇。|
|SCREENING_GAPS_AND_SEEDS_2026-11-29.md|定向查漏、10项合并对账、版本/日期争议及来源访问限制。|
|SCREENING_REVIEW_SUMMARY_2026-11-29.md|本报告，说明数量、变更、证据边界与讨论点。|
|SCREENING_NEW_SEEDS_2026-11-29.csv|附加7行新增作品，原450基线不扩大。|

CSV为UTF-8带BOM，每行稳定ID；逗号和换行按CSV标准引号处理。`screening_recommendation`可筛选重要性，四项0—3诊断分数不相加排序；`simulation_method`与`research_question`支持方法/问题筛选，`venue`支持期刊筛选。unknown、pending、not_applicable分别保留。`review_scope`分开293/157，新增7在单独CSV；`source_ids`保留别名，`priority_queue_reason`解释人工队列缘由。发表记录、研究任务、真人数、模拟主体数与独立实验均不混为一项总数。

验证由`literature-review/scripts/verify_screening_450.py`执行：450索引一一对应、460源ID覆盖、10合并、字段非空/允许未知、5种处置、优先队列子集、7新增去重及两原始CSV SHA256不变。验证只检查交付结构和历史保护，不认证每项学术结论已经人工同意。摘要/卡证据定位保留正式URL与仓库材料；临时原始缓存不进入Git。

下一项具体任务是与用户及ChatGPT讨论并记录：①5项旧included转背景是否认可；②在90项重点候选与150项一般试纳入间，哪些贡献可互相替代、哪些有不可替代的机制/经验增量；③预印本是否与正式论文并列，Park/Mou/EN04等版本用哪一份；④优先解决会改变准入的模拟平台、微观模拟/形式模型和日期边界。**人工确认实际保留集合后再归纳研究路径、选择约30篇并更新第三节；本轮不提前改正文。**
