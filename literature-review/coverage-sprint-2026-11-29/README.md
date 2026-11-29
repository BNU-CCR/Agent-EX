# 2026-11-29 新闻传播期刊广度补查与接续

## 当前：补尾收口版（2026-11-29）

[最新汇报](REPORT_FOR_2026-11-30.md)｜[收尾全部入口](closing/README.md)｜[113刊来源基线＋末端表](closing/coverage_113_with_tails.csv)。本轮净补259条、中文累计16,443；20刊末端均有处置，但来源可见下限、出版实际末期、首发全集并不等同。

[59项方法证据](closing/method_evidence_59.csv)为43本版方法谱系可用／6待核／10一般背景；[用途期刊表](closing/journals/JOURNAL_PRIORITIES_BY_USE.md)按三种用途分13项，原12优先标记只作基线。核心79不变。以下保留上一轮广度版数字与过程。

## 上一轮广度基线（1011fa5；非当前统计）

- [短报告与具体缺口](REPORT_FOR_2026-11-30.md)｜[113刊逐刊四层状态CSV](coverage_113_current.csv)｜[本批对账](delivery_check.json)。
- 英文93刊180纸电ISSN接口限定集合全部取得并规则初筛，合并30,469条DOI；可用摘要13,392，缺17,077。
- 中文20刊均有处置：17刊所选来源集合闭合，19刊取得记录并初筛，共16,184条；可用摘要6,413，缺9,771。科技与出版、新闻记者、中国科技期刊研究的具体缺期／页段仍列阻塞，不标完整覆盖。
- [整合工作池](../data/method_breadth_candidates_2026-11-29.csv)219条＝59方法分层候选（A13/B9/C37）＋160边界；10条交叉匹配主库。不是新增219篇核心文献，主库241／79正式纳入不变。
- [方法—期刊长名单](METHOD_JOURNAL_LONGLIST.md)／[完整CSV](method_journal_longlist.csv)：74载体，12刊优先进一步评估；[15项下一步阅读](priority_reading.csv)。
- [英文采集](acquisition/README.md)｜[英文初筛](screening/README.md)｜[中文覆盖](chinese/README.md)。规则初筛、助理复判与缺摘要待查分开，不称人类双筛或全领域查全。

以下继续保留更早的接续基线，30,226条／30发现等数字均为历史快照；当前统计以本文件顶部收尾版及closing目录为准。

## 先看执行文件

**[给 Codex 的广度优先任务 MD](CODEX_BREADTH_FIRST_PASS_2026-11-29.md)**

本轮目标是基本全面覆盖：方法、社会模拟、多智能体互动是主轴，应用主题不限定为网络或信息接触。正文精读、代码复现和参数审计不作为前置门槛。

## 原来还缺多少

对照最新仓库报告 d09c2e7（2026-11-29）：该提交新增覆盖实绩说明，没有新增逐刊检索；文献主表与 c744150 相同。

| 范围 | 固定目录 | 原目录内有逐刊公开查询证据 | 原缺口 | 本轮公开首查 |
|---|---:|---:|---:|---:|
| SSCI Communication | 93 | 11 | **82刊** | 93/93 |
| CSSCI新闻学与传播学来源刊 | 20 | 20 | 名录0刊；20刊需补词和更新 | 20/20 |
| 合计 | **113** | **31** | **82刊** | **113/113** |

原12本英文代表刊中的CCR不在本次Communication快照内，仍保留为重要方法载体，不能据原标签计入这93本。SSCR、AI and Ethics的旧日志只有单篇访问证据，不另算逐刊主题查询。

SSCI采用[JCR 2025、2026年6月发布快照](https://uefiscdi.gov.ro/resource-832709-JCR-2025.iunie-2026.site.pdf)：Communication全类别227条中93条为SSCI、134条为ESCI。不是11月29日MJL实时认证，也不是2022年以来历年目录并集。旧版94与新版93的差别是Technical Communication未出现在新快照，原因未推断。详见[目录核验](ssci_universe_audit.md)。

CSSCI采用2025–2026来源期刊目录高校镜像核定20刊。扩展版、集刊单列；旧3条扩展线索不是完整扩展目录。

## 本轮已经做完什么

### 1. 逐刊公开发现：113刊、246条基础查询

英文A32刊×2式，B31刊×2式，C30刊×2式；中文20刊×3式，共**246条**。消歧和单篇核验另计。每刊留存实际查询、日期、返回URL、判断和局限，目录对账无漏刊或重复。

[113刊覆盖矩阵](coverage_matrix.md) · [基本对账](sprint_validation.json)

这些查询只证明公开发现流程执行完毕。“本轮未发现合格线索”不能写成该刊零发表。

### 2. 英文公开题录：93个主ISSN、30,226条

| 指标 | 结果 |
|---|---:|
| 主ISSN接口限定集合取完 | **93/93** |
| 终局失败/待续跑 | **0/0** |
| 题录数/跨刊唯一DOI数 | **30,226 / 30,226** |
| 有摘要 | **13,170（43.57%）** |
| 无摘要 | **17,056（56.43%）** |
| 实际采集用时 | 166.6秒 |

窗口为2022-01-01至2026-11-29；95个成功cursor页取完，逐刊取得数与API总数相符。未进行逐条内容筛选，未下载正文PDF。

**这是给定主ISSN的Crossref当前登记集合，不是全部期刊论文总数或WoS全量导出。** 已发现明确的ISSN差异：International Journal of Public Opinion Research纸本ISSN只有11条，电子ISSN同窗计数为254条。后者尚未下载，未混入30,226；下一步必须补电子ISSN并集和来源缺漏。

[逐刊计数与限制](crossref/summary.md) · [manifest](crossref/manifest.json) · [采集脚本和运行说明](crossref/README.md)

原始题录/摘要为本地中间快照，未作为大规模正文集合提交Git。Codex在另一环境接续时可以重跑脚本；只有manifest不能当作原始题录已在本地。

### 3. 公开发现净新增30条候选

与原241条主库及分组间去重后，新增A5、B9、C7、CSSCI9，共**30条**：

| 分层 | 数量 |
|---|---:|
| 直接模拟/实质方法示例 | 4 |
| 合成参与者有效性 | 3 |
| 邻近形式模型或互动方法 | 7 |
| 方法背景/议程 | 7 |
| 边界或仅题录线索 | 9 |
| 合计 | **30** |

其中7条优先级较高：3篇直接ABM、1篇ABM方法primer、3篇合成参与者效度研究。**不是新增30篇核心论文。** 主库仍241条、正式纳入79条；未自动升级全文阅读或纳入状态。

16条已有正式日期，14条仅有卷期/引文年份。后者保留候选和日期待核即可，不让精确到日的补证拖住广度。

[完整新发现队列](discovery_queue.json)

## 最值得接续的几个方法先例

- **《国际新闻界》2024**：[疫情信息怎样影响疫情演化：一个计算实验模型](https://cjjc.ruc.edu.cn/CN/Y2024/V46/I5/133)。官方摘要明确使用ABM，补充中文新传直接模拟的发表先例。
- **International Journal of Business Communication，2026**：[S(t)imulating Interesting Business Communication Research: An Agent-Based Modeling Primer](https://journals.sagepub.com/doi/10.1177/23294884261496441)。专门介绍ABM，并演示组织传播中的信息质量、数量和关系机制。
- **《新闻与传播评论》2026**：[谁更像“人”？模型类型与人格设定对大语言模型复刻传播学实验准确率的影响](https://xwcbpl.whu.edu.cn/gkll/dqml/2026-01-05/535.html)。合成被试与真人实验基准的效度研究，不归为多智能体互动。
- **Media and Communication，2025**：[Ideology and Policy Preferences in Synthetic Data](https://www.cogitatiopress.com/mediaandcommunication/article/view/9677)。合成公共意见数据与真实调查比较，可补代表性和偏差讨论。
- **Journal of Communication，2023**：[Computationally modeling mood management theory](https://academic.oup.com/joc/article-abstract/73/5/476/7194700)。传播理论的计算决策模型，属于形式化方法先例，不能自动归成ABM。

这些例子支持存在方法发表路径。它们分别涉及方法介绍、理论形式化和有效性评价，不能合并推断任何无真人模拟都可被接收。投稿适配仍需区分方法贡献、传播问题与验证要求。

## 还缺哪些、先做什么

1. **英文ISSN并集与来源缺漏**：先补电子ISSN，按DOI合并；异常低计数和最新首发补查出版社/数据库。
2. **英文题录初筛**：对取得记录做题名/可用摘要筛选，方法候选分层。缺摘要单列，不直接判无关。
3. **中文完整题录或完整主题结果**：20刊公共查询完成，但尚无CNKI或完整官网卷期题录的闭环。
4. **期刊长名单更新**：将新方法先例归到期刊，区分直接方法、有效性、邻近模型与边界。
5. **范围余项**：历年目录并集、CSSCI扩展与集刊全集尚未冻结，不混入本轮113刊。

最快路径：集合获取题录→统一去重→题名/摘要分层→方法期刊长名单。全文与复现审计留到后续。执行[任务MD](CODEX_BREADTH_FIRST_PASS_2026-11-29.md)；字段和分页补充参考[检索规程](database_completion_protocol.md)。

## 文件索引

- [执行任务MD](CODEX_BREADTH_FIRST_PASS_2026-11-29.md)
- [最新SSCI目录](ssci_universe_jcr2025_2026.json)／[旧目录序号映射](ssci_universe.json)
- [113刊覆盖矩阵](coverage_matrix.md)
- [英文A](english_screening_A.md)／[英文B](english_screening_B.md)／[英文C](english_screening_C.md)／[中文CSSCI](cssci_audit.md)
- 各分组JSON保留实际查询和来源；A另有[返回题名/URL日志](english_screening_A_search_results.json)。
- [新发现队列](discovery_queue.json)／[基本对账](sprint_validation.json)
- [Crossref汇总](crossref/summary.md)

