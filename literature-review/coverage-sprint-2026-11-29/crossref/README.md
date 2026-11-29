# Crossref 题录快照采集

本目录的脚本按最新 Communication SSCI 母表中的 93 个主 ISSN，调用公开 Crossref `/journals/{ISSN}/works`，取得 `2022-01-01` 至 `2026-11-29` 日期筛选下的当前登记集合。它不调用 WoS，也不能据此声称期刊全部发表记录均已找齐。未登记 DOI、登记缺漏、摘要未提交及各日期字段差异均可能影响后续筛选。

## 已验证的试跑

African Journalism Studies（2374-3670）试跑成功：HTTP 200；请求的 15 个 select 字段均被接受。正式 rows=1000 试跑完整返回 142 条、142 个 DOI；该刊登记记录中摘要为 0。首条字段试验和整刊试跑各约 5–6 秒。

## 运行与续跑

在脚本所在目录执行：

```bash
python crossref_fetch.py --max-seconds 0
```

默认母表为上级目录 `ssci_universe_jcr2025_2026.json`，结果写入脚本所在目录。也可用 `--universe PATH --out PATH` 指定母表和本地数据目录。默认单次预算 170 秒，`--max-seconds 0` 表示继续至完成或明确失败。并发最多 4；单请求 30 秒；临时网络错误最多重试 3 次，429 遵守 Retry-After。自定义 User-Agent 不含私人邮箱。

每刊输出 `journals/{ISSN}.jsonl`，只保存指定题录字段与原始 abstract。逐页断点在 `checkpoints/`，进度汇总在 `manifest.json`，请求和重试日志在 `events.jsonl`。成功页写入并同步数据后才保存下一页 cursor。

只有 prior manifest、该刊 checkpoint 和对应 JSONL 同时存在，且状态、文件大小与记录数一致时才跳过已完成刊。仅从 GitHub 拷贝 manifest 而没有原始数据，会重新采集，不会误报数据已存在。对缺失数据的旧 checkpoint 会记录事件后从头重取。

## 完成含义与后续工作

`complete` 表示取到了最后一个 cursor 页，保存的去重记录数与 API 返回的总数相符。计数不符另记 `cursor_exhausted_count_mismatch`；超时预算、失败或未启动各有状态。API 登记集合可能在采集期间更新，这不是不可变的官方数据库快照。

保留 published、published-online、published-print 与 issued 原字段。日期筛选仅用于采集；2021 online / 2022 卷期等边界仍应在后续本地筛选中按既定协议处理。摘要缺失不能据关键词未命中而判无相关论文。

本轮只采集题录，不逐篇分析、不下载 PDF、不修改核心文献库。

## 提交范围

GitHub 只提交脚本、manifest 和简短采集报告；每刊 JSONL 与其摘要留作本地中间数据，不提交原始摘要集合。换环境可重跑脚本复现当前登记集合。若要保留断点续跑，应在同一数据目录保存 JSONL 与 checkpoints，不能仅保存 manifest。

官方方法文档：https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/ （本轮已核对 1000 rows 上限、cursor 终止规则、select 与日期筛选用法）。

