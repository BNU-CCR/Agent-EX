# 中文补充3刊：新闻大学、新闻记者、中国科技期刊研究

2026-11-29。配合主中文批次，文件独立，避免重抓／改写其他17刊。全部原始HTML与JSONL位于`C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese_extra/`，不进入Git。

## 本次交付

|刊物|取得／标题初筛|实际覆盖与缺口|
|---|---:|---|
|新闻大学|476／476|NSSD公开gch80902X在2022—2026年返回的55期全部取回；当前返回2026仅1—7期，后续期及官网首发未覆盖|
|新闻记者|28／28|上观／解放日报集团平台可访问的2026年第6—9期目录；不是全刊或全年，其他年／期受阻|
|中国科技期刊研究|0／0|官网archive多入口HTTP502／HTTPS代理失败；Crossref刊ISSN404；NSSD返回首页而非题录，未取得新增闭合集|

新闻大学初始952条URL包含同一文章两套参数；按文章`id`去重后476条，不能按URL字符串或952计篇。合计504条题录全部完成标题初筛；摘要均未取得。“题名未见线索”标为`U/pending_absent_abstract`，保留`title_rule_negative`子状态，不标E／无关，不当作确定排除。

分层：A1、B1、C3、D7、U492。A/B/C/D共12条进入方法／边界候选表，其中有既有主库／发现队列的重遇，不能都计净新增。新增优先B候选是《思维链的影响：大语言模型模拟民意的实证研究》，《新闻大学》2026(4)，NSSD文章ID`XWDX2026004001`。既有CN002“ABM沉默螺旋”能由本次题录查回。

## 文件

- `coverage.csv`：供113刊总表合并的3行覆盖状态。
- `records_screened.csv`：504条标题筛选、证据层级与主库／原30队列去重。
- `method_candidates.csv`：12条A/B/C/D候选／边界记录。
- `screening_manifest.json`：数量、分类和范围；`source_blockers.json`记录真实访问结果。
- `nssd_year_manifest.json`／`nssd_issue_manifest.json`：55期API发现与实际请求证据。
- `journalist_partial_issue_manifest.json`：上观4期目录的URL、状态、hash及解析文本。
- `fetch_nssd_extra.py`、`fetch_journalist_partial.py`、`screen_extra.py`：可恢复采集与标题筛选；没有全文阅读、代码复现或主库升级。

新闻大学的`source_result_set_complete=true`仅指NSSD实际返回的55期限定集合，**不是2022—2026所有出版社内容或当前年份全部期号已覆盖**。新闻记者与中国科技期刊研究均不标全范围完成。NSSD两个抽测文章详情返回通用页面，未把它们当成摘要已取得。
