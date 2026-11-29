# 英文ISSN并集采集：2026-11-29

范围固定为JCR2025／2026年6月快照中的93本SSCI Communication，日期窗2022-01-01至2026-11-29。本目录记录采集脚本、逐刊计数、manifest和失败切换证据；原始题录／摘要仅保存在本地临时目录，不进入Git。

## 实际执行结果

- 原交接manifest的raw位置位于另一环境`/workspace/...`，当前Windows环境未发现原JSONL；因此按任务书复用原采集脚本重取，而非把旧manifest当成本地数据。
- 固定93刊共180个不同纸本／电子ISSN接口。先用`crossref/crossref_fetch.py`，175接口完成、4电子ISSN的`/journals`路径404、1主ISSN限流429。
- 对5个失败接口切换公开`/works?filter=issn:...`。4个电子ISSN返回有效200与0条登记，限流接口取得441条。全部180个限定API集合最终闭合。
- 按刊、按DOI合并：主ISSN30226条→并集30469条，新增243条均来自International Journal of Public Opinion Research（主11→并集254）。未发现跨刊重复DOI。
- 摘要字段非空13395条、缺字段17074条；其中3条实际上只有空白HTML，因此可用文本13392条、缺可用文本17077条。筛选使用文本口径，差异DOI见`abstract_markup_only_records.json`。
- 这只证明Crossref所列ISSN别名及日期过滤下的当前登记集合取完，不证明出版社全部论文、WoS全部结果或所有缺摘要记录的方法已能判断。4个别名0条不是对应期刊无论文。

## 文件与恢复

- `issn_alias_universe.json`：180个唯一别名与规范主ISSN映射。
- `english_endpoint_manifest.json`：180接口最终状态、cursor页数与计数；不含原始摘要。
- `english_union_manifest.json`、`english_union_coverage.csv`、`english_union_summary.md`：93刊按DOI合并结果及原始文件位置、hash。
- `alias_fallback_operations.json`：5个失败接口的备用查询URL、HTTP状态、响应hash与数量。
- 原始单接口快照：`C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/english/journals/{ISSN}.jsonl`。
- 原始逐刊并集：同一临时目录下`union/{主ISSN}.jsonl`。

在另一环境接续时，必须先确认原始文件存在。若不存在，复用以下流程重取；新获取时间和API计数可能变化，保留实际快照，不据历史hash伪称相同原始数据。

```text
python crossref/crossref_fetch.py --universe acquisition/issn_alias_universe.json --out <local-scratch>/english --max-seconds 600 --timeout 25 --retries 2
python acquisition/recover_alias_endpoints.py --raw-root <local-scratch>/english
python acquisition/build_english_union.py --raw-root <local-scratch>/english
```

以上相对路径从`coverage-sprint-2026-11-29/`执行。脚本不获取全文、不执行模型，也不改动文献主库。
