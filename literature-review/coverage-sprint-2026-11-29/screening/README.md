# 英文题录广度初筛：固定版 v1.1

日期：2026-11-29；筛选对象为93刊纸／电子ISSN并集的Crossref登记集合，不是WoS导出或全刊绝对全集。

## 本次实际完成

- 180个完整ISSN文件、56,467条接口记录，按DOI并为30,469条；均给出题名机械处置，使用登记摘要文本时辅助分层。
- 实际非空摘要文本13,392条，缺摘要17,077条。采集层原始abstract字段非空13,395，其中3条是空HTML／NBSP，见acquisition/abstract_markup_only_records.json。
- 初始规则命中291条，随后以更宽simulation／synthetic／formalization词干检查190条原阴性记录，选择性补回8项；并非对所有原阴性逐项人工复审。
- 最终助理语义复判账299条：260条依据题名＋触发片段，39条读了登记摘要的关键内容或复用既有卡。这里是AI助理分层，不是人类双筛、人工信度或全文阅读。
- 最终方法候选147条：A7、B7、C22、D111。A/B/C共36条；其中EN08、EN09、M049复用主库ID，不新增核心纳入。D是边界，不作直接社会模拟证据。
- 全量30,469条还包括E13,414条和U16,908条。E主要为规则阴性，另含127个补充材料组件及行政重复等；U表示缺摘要且题名不足以判断，不能写成没有相关方法。
- 已有30条公开发现队列20条在此英文快照查回；未查回的10条为9条中文和1条英文题录线索。这些公开线索继续保留，不因API未查回而删除。

## 文件与使用顺序

1. `confirmed_method_precedents.csv`：36条A/B/C已由助理复判的方法先例候选，供期刊长名单；不是36条纳入。
2. `crossref_method_candidates.csv`：147条最终A/B/C/D候选，整合器用`triage_category`、`semantic_review_status`、`master_record_id`、`discovery_queue_ids`；无独立semantic_category列。
3. `semantic_overrides.csv`：299条逐项复判，含降E／待查U的记录，避免规则误命中永久留在方法池。
4. `crossref_records_screened.csv`：全量30,469条机械处置账；不含原始摘要，含少量触发片段。约17.6MB，原始JSONL留scratch，不进入Git。
5. `english_screening_by_journal.csv`：93刊计数、摘要可用性、A—E/U、已有主库匹配。
6. `discovery_queue_crosswalk.csv`：30条既有新发现与当前题录、主库的交叉账。
7. `priority_reading_15.csv`：15项下一步阅读／复用优先级，已有卡不要求重审。
8. `seed_checks.json`、`screening_manifest.json`：种子回查、分层数及输入文件hash。

## 规则和证据纪律

`screen_crossref.py`的规则版本为2026-11-29-v1.1，可重跑。默认先识别ABM／多主体／社会模拟、合成参与者／硅基样本、形式动态模型及边界方法，再用`semantic_overrides.csv`覆盖明确误判。AI、model或agent单词本身不构成A。

- A是直接社会过程模拟／ABM或具体模型示例；B是合成人格／受访者及有效性比较；C是形式化、邻近建模或方法背景；D是审计、普通HRI、虚拟网红、训练和工程多Agent等边界；E为规则或语义不相关／非独立组件；U为题名不足且摘要缺失。
- 先用明确online／print登记日期的最早值，缺失时退到published／issued。年份明确即可保留候选；日级完整性不是门槛。Telecommunications Policy微观模拟（DOI含2021、print2022且online缺失）在理由中单列首发边界待核，不自动当合格正式核心。
- 摘要缺失不自动排除，题名足以说明方法的记录保留候选；题名不足的记录留U。30,469条机械处置不等于30,469条逐项语义或人类审阅。
- 直接模拟、合成参与者、游戏／训练环境、普通人机互动、算法审计和工程网络分别处理。无线网络MARL、虚拟网红、补充材料DOI不能充当人工社会新研究。
- 两对Inderscience工程题录疑似不同登记版本，D理由已提示可能关系，不把它们当两个独立社会模拟研究；本轮不为此展开版本审计。
- 规则阴性仍可能漏掉未披露术语的研究。种子可查回只证明这些种子成功，不推断100%召回或全刊无遗漏。

## 一次提交前对账

30,469 DOI唯一、分层计数闭合，147候选无`.supp`／component类型。IJBC ABM primer、JoC mood-management、JoC AI-persona三种子都已查回并分类；中文两种子由中文覆盖分支另记。主库241条与79正式纳入未改。

后续优先合并中文题录与公开30条队列、形成逐刊四状态与长名单；不再扩单篇全文／代码／参数核验。
