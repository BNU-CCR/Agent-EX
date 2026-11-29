# 11月30日汇报用：期刊广度补齐短报告

实际执行与快照日期：2026-11-29（Asia/Shanghai）；供11月30日组会使用。

## 本轮补了什么

原先固定SSCI Communication快照中有82刊没有逐刊公共查询；本轮继承已完成的113刊／246条基础查询，推进题录集合获取与初筛，没有重跑这些基础查询冒充新增覆盖。

|层次|英文93刊|中文20刊|
|---|---:|---:|
|固定名录／公共首轮|93/93|20/20|
|所选来源限定集合取得闭合|93/93|17/20|
|已取得集合完成规则初筛处置|93/93|19/20|
|取得题录数|30469|16184|
|完成题名初筛处置数|30469|16184|

上述是来源有界集合，不是WoS／CNKI授权检索或全领域绝对查全。‘初筛处置’包括规则阴性、方法候选、边界以及缺摘要待查，不表示每条都经助理深读摘要，更不表示人工独立双筛。

英文补齐180个纸本／电子ISSN接口，按DOI合并30,469条，较主ISSN增加243条；增量来自International Journal of Public Opinion Research的11→254条。可用摘要文本13,392条，缺17,077条；3条空白XML摘要未充当可用文本。

英文规则初筛及命中复判：A直接模型7、B效度7、C邻近形式模型／背景22、D边界111；另E规则阴性／组件等13,414、U缺摘要待查16,908。命中者进一步作助理语义复判，题名／触发片段判断和实际读到摘要者分开；规则阴性不是人工排除证明。规则版本2026-11-29-v1.1。

## 方法池与发表地图

整合原30条发现、新取得题录及中文新结果后，工作池共219条，其中方法分层候选59条（A直接模型13、B效度9、C邻近形式模型／方法背景37），另D边界160条。其中10条匹配原主库ID，其余保留候选或边界，不自动纳入正式核心。主库241条、正式纳入79条不变。

[方法池CSV](../data/method_breadth_candidates_2026-11-29.csv)使用DOI／规范化题名去重和确定性ID；原队列ID与主库ID交叉保留。D为边界，不能混作人工社会或直接ABM。

[投稿长名单](METHOD_JOURNAL_LONGLIST.md)有74个载体，其中12刊优先进一步评估。列表区分既有先例、方法匹配、当前身份2×网络3稿主题，以及人类资料／验证仍未知的要求；不排影响因子或承诺接收。

本轮发现支持三条并行路径：直接ABM与互动机制；合成参与者的任务效度与代表性；传播理论的形式化／动态模型。私人态度与公开意见解耦、组织传播ABM primer、中文疫情信息计算实验等，拓宽了对照与发表证据；它们不共享一个统一效度等级。

## 尚未闭合的具体刊／集合

|期刊|尚缺范围／失败原因|证据账|
|---|---|---|
|科技与出版|2026年第9期目录声明4页，但第2／3页返回重复题录，该期只取得22条唯一记录，缺少的独立页段尚未闭合。其他已取得期目保留。|chinese/coverage.csv;chinese/portal_issue_manifest.json;cssci_screening.json|
|新闻记者|只取得2026年第6—9期28条题录；2022—2025年各期、2026年第1—5期与第10期以后、在线首发尚缺。官网及备用完整目录入口受阻。|chinese/coverage.csv;chinese/portal_issue_manifest.json;cssci_screening.json|
|中国科技期刊研究|2022—2026完整题录集合未取得：官网连接错误，备用登记／导航未形成可用集合。既有单篇公开发现候选仍保留。|chinese/coverage.csv;chinese/portal_issue_manifest.json;cssci_screening.json|

三项英文指定种子及两项中文核心种子均查回。虚拟代理测试的方法信号也在新题录中检出并单列D；旧发现队列中的两个具体题名尚未查回，分别保留未覆盖期目或来源／年期未确认的缺口，不用其他论文替代原题名。详见中英文seed_checks.json。

即使集合闭合，Crossref未登记记录、NSSD／官网未呈现记录和缺失摘要仍可能漏研究；历年名录并集、CSSCI扩展／集刊不属于固定113分母。原始题录／摘要及网页放本地scratch，仓库保存可恢复脚本、分页／hash、计数和筛选账，不能凭manifest假装原始数据已在另一环境。

## 下一步阅读优先项

这是后续阅读建议，不是本轮交付前置门槛。详细目标见[优先阅读CSV](priority_reading.csv)。

|序号|材料|当前证据|
|---|---|---|
|1|S(t)imulating Interesting Business Communication Research: An Agent-Based Modeling Primer（International Journal of Business Communication）|publisher_title_date_abstract;title_and_registered_abstract|
|2|When Opinions Polarize Without Persuasion: Modeling the Dynamics of Attitude-Opinion Convergence and Decoupling（COMMUNICATION RESEARCH）|title_and_registered_abstract|
|3|The Effect of Message Repetition on Information Diffusion on Twitter: An Agent-Based Approach（IEEE Transactions on Professional Communication）|publisher_indexed_abstract_and_metadata;title_metadata_only|
|4|The echoes from social media: modeling how filter bubbles and network structure shape echo chamber emergence（Information, Communication & Society）|publisher_indexed_abstract_and_metadata_plus_institutional_repository|
|5|疫情信息怎样影响疫情演化：一个计算实验模型（国际新闻界）|journal_official_indexed_abstract_and_citation;abstract|
|6|谁更像“人”？模型类型与人格设定对大语言模型复刻传播学实验准确率的影响（新闻与传播评论）|journal_official_abstract_and_pdf_indexed;abstract|
|7|The Covid-19 Information Void: How Pro-Vaccination Voices Lost the Narrative in South Africa（Media and Communication）|title_and_registered_abstract|
|8|Going with the Mainstream: Exploring GPT Representation of Journalistic Culture（International Journal of Press-Politics）|publisher_metadata_abstract_repository_abstract;title_and_registered_abstract|
|9|Ideology and Policy Preferences in Synthetic Data: The Potential of LLMs for Public Opinion Analysis（Media and Communication）|publisher_date_verified;title_and_registered_abstract|
|10|Computationally modeling mood management theory: a drift-diffusion model of people’s preferential choice for valence and arousal in media（JOURNAL OF COMMUNICATION）|publisher_metadata_abstract;title_and_registered_abstract|
|11|Investigating the Utility of LLM-Based “Silicon Samples” in Political Science Conjoint Experiments（PUBLIC OPINION QUARTERLY）|title_and_registered_abstract|
|12|Generative AI Are More Truth-Biased Than Humans: A Replication and Extension of Core Truth-Default Theory Principles（JOURNAL OF LANGUAGE AND SOCIAL PSYCHOLOGY）|title_and_registered_abstract|
|13|Consider the time dimension: theorizing and formalizing sequential media selection（HUMAN COMMUNICATION RESEARCH）|title_and_registered_abstract|
|14|Political polarization as a co-adaptive process（JOURNAL OF COMMUNICATION）|title_and_registered_abstract|
|15|思维链的影响：大语言模型模拟民意的实证研究（新闻大学）|metadata|

## 交付入口与完成边界

[113刊逐刊覆盖表](coverage_113_current.csv)｜[逐刊摘要与类别计数](screening/english_screening_by_journal.csv)｜[英文采集manifest](acquisition/english_union_manifest.json)｜[中文覆盖账](chinese/coverage.csv)。

只对第3层取得闭合且第4层初筛处置闭合的行，称该来源范围完成；仍有未闭合行时，本版为可汇报版本，不能声称113刊全范围检索完成。缺摘要U与其他待查不因交付冻结而消失。本轮没有新增全文阅读卡、第三方模型运行、参数审计或核心纳入升级。
