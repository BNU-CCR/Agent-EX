# 原覆盖审计与2022年起加速检索方案

审计日：2026-11-29（Asia/Shanghai）。只读 GitHub 分支 `codex/social-identity-network-2x3`；期刊表 blob `6de9b56a4eca761973a2eeca79b937d30c8670bc` 与固定提交 c7441500 一致。检索日志 blob `c7567cd0db537d7f16a1c11537c4f396a0300d8b`。本文件是本轮冲刺的中间工作材料，不是已执行新查询的宣告。

## 1. 先说准确结论

旧工作已经做过32本期刊的逐刊公开关键词查询：12本英文代表刊与20本CSSCI来源刊。原55行表把SSCR与AI and Ethics也标为公开补查，然而原231行日志只定位到两刊的单篇记录访问，未定位到逐刊主题查询。不能把“规定数据库检索完成为0”转述成“以前完全没查”。

55行构成：12英文传播代表刊＋2英文问题补充刊＋20本CSSCI来源刊＋18本其他问题来源刊＋3条扩展线索。其中英文26、中文29。按表中状态为34公开补查、18仅来源核实、3未检索。

### 原14英文条目

12代表：CMM、CCR、JOC、NMS、SMS、DJ、HCR、CR、PC、JCMC、CT、ICS。E02–E32共31条实际公开逐刊查询，包含旧年份字符串查询、出版社site查询和校准后的社会模拟/生成式智能体/多智能体查询。

另2补充：SSCR、AIE。前者EV13是指定SAGE论文访问，后者EV11是指定Springer论文访问。两刊是否属于当前SSCI Communication母表应以新目录判定；在表则补统一公开扫描，在表外保留学科补充。

### 原20中文来源刊

CNJ001–CNJ020全部有CNV001–CNV020公开查询。前4刊初次把2022–2026写成连续关键词，后用CNV21–24删除年份串重检，因此累计24式。其余16刊初次即采用“刊名 AND (社会模拟 OR 多智能体 OR 仿真 OR 计算实验)”。

CNKI日志只有CNACCESS01：入口超时，query_fields=not_executed，未提交表单。中文完成的是公开发现，不是知网字段化检索。

### 另外18与3是什么

18来源刊＝12英文来源刊（V-EPJDS、V-JASSS、V-NCOMMS、V-IPM、V-JRSI、V-SDR、V-SCIADV、V-TACL、V-RMP、V-PLOSONE、V-AIR、V-POLAN）＋6中文问题来源刊（CNX001–CNX006）。这是论文发现后的来源核验组，不应强加18刊整刊遍历为本轮完成门。

3扩展线索为CNEXT01出版广角、CNEXT02出版与印刷、CNEXT03传媒；旧表明确未确认目录、未检索。它们不属于已确认20本CSSCI来源刊分母。

## 2. 逐journalID的旧证据与待办

完整待办字段和每个实际检索式在existing_coverage.json。下表“文章访问”不等于逐刊检索；带刊名的其他主题查询也已在JSON另列，避免夸大。

|ID|刊名|旧范围|直接逐刊查询ID|文章/来源访问ID|
|---|---|---|---|---|
|CMM|Communication Methods and Measures|communication_draft|E02, E05, E25|EV12, EV16|
|CCR|Computational Communication Research|communication_draft|E03, E06, E26|EV01, EV02, EV03, EV04, EV05, EV06, EV07, EC01, EC02, EC03, EC04, CCR-FOLLOW-01, CCR-FOLLOW-02, CCR-FOLLOW-03, CCR-FOLLOW-04, CCR-FOLLOW-05, CCR-FOLLOW-06, CCR-FOLLOW-07, CCR-FOLLOW-08, CCR-FOLLOW-09|
|JOC|Journal of Communication|communication_draft|E04, E07, E15, E21|—|
|NMS|New Media & Society|communication_draft|E08, E13, E22|—|
|SMS|Social Media + Society|communication_draft|E10, E14, E23|—|
|DJ|Digital Journalism|communication_draft|E11, E24|—|
|HCR|Human Communication Research|communication_draft|E09, E16, E27|EV08|
|CR|Communication Research|communication_draft|E12, E28|EV09, EV10|
|PC|Political Communication|communication_draft|E17, E29|—|
|JCMC|Journal of Computer-Mediated Communication|communication_draft|E18, E32|EV15, EC05|
|CT|Communication Theory|communication_draft|E19, E31|EV14|
|ICS|Information, Communication & Society|communication_draft|E20, E30|—|
|SSCR|Social Science Computer Review|problem_led_supplement|未定位到逐刊式|EV13|
|AIE|AI and Ethics|problem_led_supplement|未定位到逐刊式|EV11|
|CNJ001|编辑学报|CSSCI_source_subject_catalog|CNV001, CNV21|—|
|CNJ002|编辑之友|CSSCI_source_subject_catalog|CNV002, CNV22|—|
|CNJ003|出版发行研究|CSSCI_source_subject_catalog|CNV003, CNV23|—|
|CNJ004|出版科学|CSSCI_source_subject_catalog|CNV004, CNV24|—|
|CNJ005|传媒观察|CSSCI_source_subject_catalog|CNV005|—|
|CNJ006|当代传播|CSSCI_source_subject_catalog|CNV006|—|
|CNJ007|国际新闻界|CSSCI_source_subject_catalog|CNV007|—|
|CNJ008|科技与出版|CSSCI_source_subject_catalog|CNV008|—|
|CNJ009|全球传媒学刊|CSSCI_source_subject_catalog|CNV009|—|
|CNJ010|现代出版|CSSCI_source_subject_catalog|CNV010|—|
|CNJ011|现代传播（中国传媒大学学报）|CSSCI_source_subject_catalog|CNV011|—|
|CNJ012|新闻大学|CSSCI_source_subject_catalog|CNV012|—|
|CNJ013|新闻记者|CSSCI_source_subject_catalog|CNV013|—|
|CNJ014|新闻界|CSSCI_source_subject_catalog|CNV014|—|
|CNJ015|新闻与传播评论|CSSCI_source_subject_catalog|CNV015|—|
|CNJ016|新闻与传播研究|CSSCI_source_subject_catalog|CNV016|—|
|CNJ017|新闻与写作|CSSCI_source_subject_catalog|CNV017|—|
|CNJ018|中国编辑|CSSCI_source_subject_catalog|CNV018|—|
|CNJ019|中国出版|CSSCI_source_subject_catalog|CNV019|—|
|CNJ020|中国科技期刊研究|CSSCI_source_subject_catalog|CNV020|—|
|V-EPJDS|EPJ Data Science|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R002|
|V-JASSS|Journal of Artificial Societies and Social Simulation|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R003, S-X-VERIFY-R006|
|V-NCOMMS|Nature Communications|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R004, S-X-VERIFY-R013|
|V-IPM|Information Processing & Management|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R005, S-X-VERIFY-R012|
|V-JRSI|Journal of the Royal Society Interface|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R007|
|V-SDR|System Dynamics Review|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R008|
|V-SCIADV|Science Advances|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R009|
|V-TACL|Transactions of the Association for Computational Linguistics|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R010|
|V-RMP|Reviews of Modern Physics|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R011|
|V-PLOSONE|PLOS ONE|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R014|
|V-AIR|Artificial Intelligence Review|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R015|
|V-POLAN|Political Analysis|problem_led_supplement|未定位到逐刊式|S-X-VERIFY-R017|
|CNX002|山东大学学报（哲学社会科学版）|problem_led_supplement|未定位到逐刊式|—|
|CNX001|系统仿真学报|problem_led_supplement|未定位到逐刊式|S-BATCH-CN007|
|CNX003|知识管理论坛|problem_led_supplement|未定位到逐刊式|S-BATCH-CN011|
|CNX004|智能社会研究|problem_led_supplement|未定位到逐刊式|—|
|CNX005|情报杂志|problem_led_supplement|未定位到逐刊式|—|
|CNX006|未来传播|problem_led_supplement|未定位到逐刊式|S-BATCH-CN016|
|CNEXT01|出版广角|extension_lead|未定位到逐刊式|—|
|CNEXT02|出版与印刷|extension_lead|未定位到逐刊式|—|
|CNEXT03|传媒|extension_lead|未定位到逐刊式|—|

统一待办：确认母表内各刊执行同样的宽词组初筛；已有题录直接去重复用，不重读已有全文。旧表没有逐刊式的条目优先补齐。母表以新核实来源为准，不能把旧12代表刊当SSCI全集。

## 3. 公共检索冲刺：三组即可

对每本确认母表期刊执行以下三个查询模板，去掉机械并列年份词。搜索引擎年份过滤只帮助发现，最终候选按首次正式发表日期筛到2022起。

```text
"<JOURNAL>" ("agent-based" OR "social simulation" OR "agent based")
"<JOURNAL>" ("multi-agent" OR "multiagent" OR "generative agents" OR "synthetic population")
"<JOURNAL>" ("simulation" OR "computational model") ("opinion" OR "social" OR "communication")

"<中文刊名>" ("社会模拟" OR "社会仿真" OR "仿真" OR "计算实验")
"<中文刊名>" ("多智能体" OR "多主体" OR "主体建模" OR "行动者模型")
"<中文刊名>" ("模拟受访者" OR "合成人群" OR "生成式智能体" OR "意见演化")
```

记录实际查询、时间、返回证据URL、是否发现2022起候选；候选只要求题名/来源/年份/链接及相关理由。无相关结果写“本轮公开查询未发现”，不写“该刊无文献”。出现可靠候选后仅做官方身份核查；无需全候选精读。

## 4. 有数据库权限时：一次集合检索，导出后按刊分流

### Web of Science

先选择Core Collection中的SSCI，官方专用入口为：
https://www.webofscience.com/wos/woscc/search-with-editions?editions=WOS.SSCI

按官方字段执行：

```text
WC=(Communication) AND PY=(2022-2026)
```

这是基础集合；记录数据库/索引、日期、查询结果数。再在同一集合上执行三个方法组并取并集：

```text
WC=(Communication) AND PY=(2022-2026) AND
TS=("social simulation" OR "social simulations" OR "agent-based" OR "agent based" OR "computational simulation" OR "computational modeling" OR "computational modelling")

WC=(Communication) AND PY=(2022-2026) AND
TS=("multi-agent" OR multiagent OR "generative agents" OR "synthetic populations" OR "synthetic respondents")

WC=(Communication) AND PY=(2022-2026) AND
TS=("opinion dynamics" OR "opinion formation" OR "norm diffusion" OR "spiral of silence") AND
TS=(simulat* OR model* OR agent*)
```

一次按集合查，比94本各重复三次更快，导出后用SO/ISSN归刊、DOI/UT去重。保存全部命中及分页记录，字段选完整记录（至少题名、作者、来源、摘要、关键词、DOI、UT、出版年和Early Access日期），导出限制按实际界面分批，不假定一个固定上限。

WC/SSCI的索引集合与“当前期刊目录的历史全部文章”可能不完全相同。将命中来源与固定母表核对；必要时对缺失/变更刊名用 `SO=("Journal title")` 或 `IS=(ISSN)` 单独补查，不能用只有命中期刊的列表替代完整母表。

官方说明：PY同时匹配Early Access年和最终卷期年。因此PY=2022–2026会包含首发2021/卷期2022的记录，须按已批准规则排除；首发2026/卷期2027会由PY捕获。不要把筛选一律限最终卷期年。官方也建议年份区间五年以内，本次2022–2026正好五年。

### CNKI

最快做法是固定20本来源刊，使用高级检索中的来源字段OR集合，与篇关摘/主题方法词组AND，再设置2022-01-01至实际截止日。使用期刊数据库，不混入学位论文。出版物筛选必须绑定这20本具体刊名，单独勾选“CSSCI”不能自动等于新闻传播学期刊集合。

推荐高级检索逻辑（界面操作规则，不冒充跨版本通用的专业语法）：

- 来源：20本已确认刊名，用OR连接；长列表不被界面接受时按10本分两批。
- 第一组篇关摘/主题：社会模拟 OR 社会仿真 OR 仿真 OR 计算模拟 OR 计算实验。
- 第二组：多智能体 OR 多主体 OR 主体建模 OR 行动者模型 OR 基于主体。
- 第三组：生成式智能体 OR 模拟受访者 OR 合成人群 OR 意见演化。
- 三组分别执行取并集，导出来源、题名、作者、摘要、关键词、发表日期、DOI、链接。

CNKI专业字段随产品界面存在LY/JN差异；本次官方帮助入口与高级页面均未成功读取，不能声称已核现行专业语法。清华图书馆提供的原始培训界面明确展示SU、TKA、LY及布尔组合；执行时优先用当前可见的高级检索字段，保存系统实际检索式，不照搬未经核实的JN或YE表达式。此处选择可执行界面逻辑，避免把语法不确定性变成新的阻塞。

## 5. 四worker与结束规则

若总量为新母表约94英文＋20中文，建议：

- Worker 1：英文A段约31刊；
- Worker 2：英文B段约31刊；
- Worker 3：英文C段约32刊；
- Worker 4（协调者）：中文20刊、合并与去重、覆盖矩阵；若有WoS/CNKI权限则集中执行集合检索，其他worker处理导出分片。

每个worker仅写自己的日志与候选文件，不同时写主表。当前已有发现可复用，只补缺失查询组与新时间窗口。

冻结：按母表每刊执行完三组，或发生一次明确访问阻碍并完成公共替代查询，即结束该刊本轮。每条候选完成标题/来源/年份/链接检查即可；有价值但缺摘要的写候选。完成所有母表行后统一去重、形成核心候选优先阅读顺序并交付；不因新引用链、全文或代码可得性继续扩张。

保留三个互不混淆的完成字段：

1. `catalogue_closed`：有明确目录版本、全部期刊行、来源/扩展分开。
2. `public_pass_done`：本轮约定查询已逐刊执行，未发现相关不等于学术零发表。
3. `database_query_complete`：有真实字段化查询、固定索引/来源、年份、命中数、全部导出与分页证据。授权不足时保持未完成，不妨碍前两项交付。

“完整”仅指约定数据库与检索式的检索完成，不能声明全领域绝对穷尽或100%召回。此次不增加全候选精读、代码复现、人工双筛、所有跨学科来源刊全扫等门槛。

## 6. 单独保留的项目修正

报告中的旧12格/N1000/T50应按现行AGENTS改回身份显著性×网络结构2×3；这是短小的必要修正，不占用此次逐刊扫描的主要工作量。

## 证据来源

- GitHub：本轮所读journals_master、search_log、search_strategy、coverage_and_gaps、原CODEX_TASK，精确blob见JSON。
- [WoS官方字段](https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags)
- [WoS官方查询构建](https://webofscience.zendesk.com/hc/en-us/articles/20130361503249-Advanced-Search-Query-Builder)
- [WoS官方索引入口说明](https://support.clarivate.com/ScientificandAcademicResearch/s/article/Web-of-Science-Direct-links-and-URLs-to-go-directly-to-a-specific-database?language=en_US)
- [清华图书馆检索培训原件](https://lib.tsinghua.edu.cn/__local/D/C0/7E/677422B87B341E43DEA9E105C0C_868AC3D2_701FBB.pdf?e=.pdf)

