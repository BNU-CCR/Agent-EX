# 证据、质量与复算

[覆盖及未决项](tables/coverage.csv) · [数据字典](tables/README.md) · [分析规则](methods.md) · [分段与审计](codebook.md) · [程序](reproducibility/)

## 哪些证据可重新生成？

基线 156ca2342c2e410c92e53a62a04971099bd5f53b。[第一阶段](../2026-12-10-phase1-round2/README.md)的共同面板与历史 A3.1 独立保存。只读恢复 36 个 Qwen 与 36 个 Gemma 运行，按原运行标识、种子、实验格、成功提交序与实际展示槽连接；复用[身份专题](../2026-12-27-social-identity-analysis/semantic.md)的归档指纹及[网络专题](../2026-12-27-network-structure-analysis/semantic.md)的社群规则。原始成功记录、受控恢复脚本和文本文件非公开依赖，公开仓库不包含它们，只有聚合量与允许的程序。仅凭 GitHub 不能重做原始分段或验证原引文。

- 运行：每条 30,000 次，核对初始 500 人、紧邻前态、时间与发布身份、展示计数，72 个本地压缩文件各存 SHA-256。72 旧卡均与恢复的前后原文及展示顺序完全一致。旧两套切分 565 与 516 项定位到原文，39 项与来源逐一关联。新增 480 事件独立于旧样本，逐事件差集与背景分别封存。历史排除与扩样两条实现重算主差一致。
- 盲法：原模型双编和第三方定向机器复核是既有资料，新内容编码为同一固定规则，不宣称机器双盲复验。对真实与虚拟帖不提供来源标签，不以事后数值反推语义。离线规则存在归并过宽、转述漏配、引述或否定误判，[历史参照误差](tables/validation.csv)限制了机制主张。未发现已回收的独立人工双标。
- 运行记录：文本、帖子、历史三个封存文件的 SHA-256 前 12 位依次 95b85f062c5a、c6cb794ee179、b227e20fb6f1，联结 c8ff78d46ef7、旧切分 c1274e03d1fb、受控复核表 58dfd17df2f4、案例册 ebe799d51ef8。运行顺序和环境见下。只作同批定位；压缩时间、库版本和文件换行可能影响字节值。
- 人工复核：受控区两套独立乱序包各 170 个案例，同一批匿名化事件，含原 72 卡、下游读者、边界、竞争线索与扩样随机对应/不对应各 15 例，按事件去重。优先 6 张 C2、3 张维持边界、13 张共存、8 张 C4、47 张非严格、下一跳和中断。查案册用本地 index 联结 segments、audit 和 reader_index，原文按前、展示、后保留；不交给盲编者。两人各自复制空表为 returned.csv，独立填判定与证据，双方交回后才能执行 human.py return 指向受控复核目录。程序拒绝空表、缺失、重复 ID 和非法值；输出矩阵、双方可判子集一致性和保留双侧判断的空裁决表。**人工尚未回收**，现有数字不是人工信度；随机快照的独立语义校验仍欠缺。

## 公开复核

实际环境 Python 3.14.3，pandas 2.3.3，NumPy 2.2.6，NetworkX 3.6.1，SciPy 1.16.3。使用正常模式，不关断言。以本专题为当前目录，保留同仓库第二轮汇总端点表。在干净导出目录实跑以下命令，70 项测试通过；分别重核 576 运行时段、576 匹配变化差（均含两版）、两张快照图和正文表；重算 48 运行的真实与背景差 +0.07453869。包括轨迹去重、跨运行拒绝、发布时序、多来源、空集和无对照、图文、作者总数等测试。部分命令再生聚合文件，请在副本运行。

```text
python -B -m unittest discover -s reproducibility -p "test*.py"
python -B reproducibility/converge.py
python -B reproducibility/converge_plot.py
python -B reproducibility/placebo.py aggregate
python -B reproducibility/population.py
python -B reproducibility/focus.py
python -B reproducibility/chart.py
```

## 持有原始归档者的离线重放

在仓库副本执行；BASE 是已经配置的受控证据根，W 必须是**仓库外新建空目录**，OLD 为 BASE 下 2026-12-10/phase1-results-analysis/round2/a31-results-v1/source_card_linkage.jsonl。不要重用既有输出目录。需保留原始映射中的路径和校验文件、封存分段、原始归档和旧分析依赖。PUBLIC 为[作者源文件](piao_source.md)所在外部目录。以下用 PowerShell 变量示意，凭据和实际路径不入库。

```powershell
0..3 | ForEach-Object {
  python -B reproducibility/restore.py "$BASE" "$W" $_ 4
  if ($LASTEXITCODE -ne 0) { throw "restore" }
}
python -B reproducibility/placebo.py census "$W" "$OLD"
python -B reproducibility/placebo.py draw "$W" "$OLD"
python -B reproducibility/placebo.py freeze "$W"
python -B reproducibility/placebo.py generate "$W"
python -B reproducibility/placebo.py score "$W"
python -B reproducibility/analysis.py "$W" "$BASE"
python -B reproducibility/placebo.py contrast "$W"
python -B reproducibility/redisplay.py "$W"
python -B reproducibility/summaries.py "$W" "$BASE"
python -B reproducibility/alignment.py "$W" "$BASE"
python -B reproducibility/sensitivity.py "$W"
python -B reproducibility/human.py "$W"
python -B reproducibility/converge.py "$W"
python -B reproducibility/converge_plot.py --write
python -B reproducibility/population.py "$W"
python -B reproducibility/focus.py "$W"
python -B reproducibility/chart.py
python -B reproducibility/piao_source.py "$PUBLIC"
```

任一步失败先停止排查。只复核已有结果，不启动仿真。实际先分四片恢复，后按独立模块并行；追加检验见方法登记。仅对公开聚合与去敏程序提供 Git 复算，不上传运行级私有定位、原文、卡片、索引或人工空表。

## 发布自检

本专题包含 40 个 CSV、5 张 SVG、29 个 Python 文件、13 个 Markdown 文件（含字典），另更新 5 处项目导航。检查列名、链接、图内嵌对象及元数据、本地可识别路径，并在受控区以 552 个事件的前后理由及展示正文逐条比对公开文件（长度超过 10 字的整段），未发现整段泄漏。这不等同于对任意短语作匿名保证。
