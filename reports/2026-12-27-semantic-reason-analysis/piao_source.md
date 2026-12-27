# Piao 等（2026）｜支持论据前后计数的公开复算

**三题的平均值都上升，但数量没有变化才是最常见情形。** 1,500 条前后配对记录，增加 381（25.40%）、持平 931（62.07%）、减少 188（12.53%）。总数相同不保证是同一组论据。堕胎禁令最值得保留：增加和减少仅差 6 条，平均数仍增加 0.260，不能把均数增加改写成“大多数个体累积了论据”。

## 读到什么，复算到哪一步

本轮直接重读 [正文](https://doi.org/10.1038/s41467-026-78228-y) 的 PMC XML 和 [补充材料](https://pmc-oa-opendata.s3.amazonaws.com/PMC13740318.1/41467_2026_78228_MOESM1_ESM.pdf)，并对照作者指定提交的[图码](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/SI/SI_codes.ipynb)、[计数](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/SI/data/si_argument_toward_pro_counts.csv)和[主题频度](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/SI/data/si_argument_popularity_top10.csv)。下表不是从出版图估读。

- 正文把同质互动中的支持论据累积视为与极化相容的解释，采用五档立场和可以自行形成关系的互动网络。补充 Note 8（第 25、28、30 页）讨论对走向更极化立场前后可见理由的比较，由语言模型抽取不同论据。Fig. S35a（第 36 页）展示每题前后均数；S35b–d 是极化后常见主题。表 S3（第 43–44 页）另以更新方向区分所归纳的行为解释，例如党派认同题更极化组的确认偏误为 97%，不变组也有 71%。各标签比例不互斥；不能把 S3 当作 S35 逐条命题标注、独立心理测量或本研究的编码金标准。
- CSV 仅含记录序号、议题、智能体 ID、轮次和 `toward_pro_previous/current`。图码把这两列画成更极化前后的支持论据数，未给出“支持”按固定议题端、原侧还是后侧定义。[SI 说明](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/SI/README.md) 指向 `NC_experiments/argument_extraction.ipynb`；[所核提交](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/tree/7bc447f6d470aa232f93de5dabaa4c87fc4414d9)未见这一上游目录。[网络源表说明](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/source_data/README.md)描述的有向边和端点状态也不定义论据筛选。是否纳入中点出发、跨侧、两个方向或全部极化事件以及精确抽样概率，均未据此确认。这里复算的是**作者提供的配对记录**，不外推至全部极化者或一般更新。

## 逐题复算

| 议题（每题 500 条） | 前 → 后 | 差 | 增加 | 持平 | 减少 | 配对 t(499) |
|---|---:|---:|---:|---:|---:|---:|
| 党派认同 | 2.398 → 3.078 | +0.680 | 148（29.6%） | 304（60.8%） | 48（9.6%） | 8.597 |
| 枪支管制 | 0.862 → 1.194 | +0.332 | 125（25.0%） | 337（67.4%） | 38（7.6%） | 6.776 |
| 堕胎禁令 | 1.112 → 1.372 | +0.260 | 108（21.6%） | 290（58.0%） | 102（20.4%） | 4.614 |

按图码用当前减上期，SciPy 双侧配对 t 检验，三题均 p < .001。**图注和图码有两处差别**：图注称每柱随机抽取 500 名智能体，但 CSV 每题 500 条是重复测量，不能写成 500 名互异个体；图注称误差条为 95% 置信区间，代码向绘图函数传入的是前、后各自的一个均值标准误，三题依次为 .086/.075、.043/.047、.062/.071。不能据此倒推出版图最终采用哪一种区间。

| 议题 | 不同 ID | 至少两次出现的 ID | 超出首条的记录 | 单人最多条数 | 按人等权差 | 人均差检验 t |
|---|---:|---:|---:|---:|---:|---:|
| 党派认同 | 364 | 102 | 136 | 5 | +0.802 | 9.088 |
| 枪支管制 | 411 | 84 | 89 | 3 | +0.335 | 6.761 |
| 堕胎禁令 | 427 | 64 | 73 | 4 | +0.272 | 4.476 |

三题各自 ID × 轮次未见重复。补充口径在题内先求各 ID 的平均变化，再对不同 ID 等权，做相对零的双侧单样本 t 检验（自由度各为人数减一，均 p < .001）。这改变权重并处理了同 ID 多行，仍未消除同一网络内的相互依赖，不作独立网络重复。S35b–d 按各题原排名读取相对频率，首项分别 5.42%、29.32%、14.82%，前十加总为 33.34%、59.08%、60.50%。这不是智能体份额，也不能由主题表重建每人的命题进出。

[三题结果与完整 p 值](tables/piao_source.csv) · [复算脚本](reproducibility/piao_source.py) · [本研究对照](piao_dialogue.md)。Python 3.14.3、SciPy 1.16.3；把三份原始 GitHub 文件同置一目录，运行 `python -B piao_source.py <目录>`。脚本先比对三份原文件的 SHA-256，再读取数据和核验图码关键词，不执行外部笔记本。表中 `repeats` 是重复 ID 数，`excess` 是额外记录数，`p_inc/p_tie/p_dec` 是比例而非显著性水平，`paired_p/agent_p` 才是两种检验的 p 值。
