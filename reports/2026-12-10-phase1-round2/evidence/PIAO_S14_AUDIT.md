# Piao et al. (2026)：Supplementary Fig. S14 数值反读与可复算边界

**结论：两种替代互动机制都出现单侧占优，不是平衡双极。** 从正式补充 PDF 矢量图反读，图中最后一个时间点 t=19：静态网络的主导阵营占 **76%**，随机互动占 **79%**；最大单端分别占 **69%** 和 **74%**，对侧单端仅 **2%** 和 **3%**。没有找到对应原始运行数据，这是对已发表图形的独立数字化和指标重算，不是重新跑模拟，也不是从逐代理输入复算。

## 来源和覆盖

- [发表版正文](https://www.nature.com/articles/s41467-026-78228-y)：Results 的网络组织段落指向 S14，Methods M5 的 polarization level 是平均绝对离中立距离。正式[补充 PDF，第 19 页](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-78228-y/MediaObjects/41467_2026_78228_MOESM1_ESM.pdf#page=19) Note 4 最后一段定义两条件：static 只与最初的互动对象交流，random 与随机对象交流；正文概述约四分之三的代理同向。正式[补充 PDF，第 21 页](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-78228-y/MediaObjects/41467_2026_78228_MOESM1_ESM.pdf#page=21) S14a 为 static，S14b 为 random。补充 PDF 56 页、38,463,658 bytes，SHA256 `d065c074a3e38f3bd09bbb68e5b976593142f41068008b46e37ec9f2f8719e00`。
- [作者 GitHub 发布树](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/tree/7bc447f6d470aa232f93de5dabaa4c87fc4414d9)：检查全部文件名与 [SI 绘图 notebook](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/SI/SI_codes.ipynb) 的数据读取项（notebook blob `83eac7585acc6512621e1dc9e7373532da44eb96`）。`figures/SI/data/` 共 21 个聚合表，没有 S14 的逐轮占比或 static/random 对照，notebook 也没有 S14 绘图 cell；`source_data/` 仅有 WS 初始化和主文三个议题各 41 个 epoch 文件（共 123 个），未见匹配 S14 的数据路径。主文 Fig. 4、补充 Fig. S22–S26 的 Random Interactions 是后置干预，不能拿来替代 S14 的全程条件。未反序列化逐代理文件，也未运行模拟代码。
- [文中引用的 Zenodo 归档](https://zenodo.org/records/21991289)也核看了文件目录：单个 `v1.0.2.zip`，MD5 `e554d529709b4324847eaffd3da3fe7a`，内部目录标记 `7bc447f`；同为 21 个 SI CSV、三个主题各 41 个 pkl，没有新增 S14 数据/绘图文件。另检查[出版社 Source Data XLSX](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-78228-y/MediaObjects/41467_2026_78228_MOESM4_ESM.xlsx) 的 XML 索引，23 个 sheet 为 README 及 Fig.1–4 数据，未见 S14 sheet；SHA256 `7129aa517dc79bf32059ab4cfa16e7d3cf4653b2a489a6a99dabb3a9cdafdde3`。

## 矢量提取和结果

[数字化脚本](digitize_piao_s14.py)读取固定 hash 的 PDF 第 21 页，将图形的 x 坐标按横轴刻度配到 0–19 的 20 个顶点，从 y 轴 0–1 标定下取五层堆叠面积高度。内部相邻层边界交叉检查；200 个比例都能匹配 1 个百分点网格，舍入前最大残差 **0.00000821**（比例单位）。这只验证了图形几何，不说明图中百分比未经作者舍入，也不提供采样误差。每面板每时点的五类合计为 1。S14 自己没有颜色图例；脚本根据同色、同堆叠布局的[作者 Fig.1 notebook](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/figure1/figure1_codes.ipynb)（单元 `ade8fb36`、`673ac826`、`33b2a2a0`）与[同图源表](https://github.com/tsinghua-fib-lab/LLM_for_Polarization/blob/7bc447f6d470aa232f93de5dabaa4c87fc4414d9/figures/figure1/data/figure1_node_state_proportions.csv)把从下到上的五层映射为 `(+2,+1,0,-1,-2)`。最佳主张是大小与形状；有符号数值依赖同色同符号假设，不解释为 Agent-EX 的具体政治方向。

| 面板和时点 | 五层：深蓝 / 浅蓝 / 中立 / 浅红 / 深红 | 主导阵营 | 均值 x | 极端度 E abs(x) | 总体方差 | H/ln(5) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| a、b，t=0 | 10 / 20 / 40 / 20 / 10% | 30%（平手） | 0.000 | 0.400 | 0.3000 | 0.9139 |
| a 静态，t=19 | 69 / 7 / 22 / 0 / 2% | 76% | +0.705 | 0.745 | 0.2305 | 0.5303 |
| b 随机，t=19 | 74 / 5 / 18 / 0 / 3% | 79% | +0.735 | 0.795 | 0.2423 | 0.4887 |

这里的 `x=k/2`；主导阵营取两侧非中立比例中较大者；极端度是作者 M5 指标的一半。两端合计从 20% 升到 71% 与 77%，但这个总和遮蔽了两侧不对称。熵和方差都下降，离中立距离却上升，是**向单侧端点集中**的例子；没有理由将小体量对极或中立次峰称为平衡的两极。图示末帧 76% 与 79% 接近作者粗略概述的 75%，但 75% 不是两个面板各自的精确读数，也不知作者概述取了什么窗口。见[40 行逐时点数据](piao_s14_vector_digitized.csv)。复算：`python digitize_piao_s14.py <官方补充PDF路径> <输出CSV路径>`（核验使用 PyMuPDF 1.26.6）。

## 不能恢复或外推的内容

未从 S14 图注及配套材料判明该分面的议题、代理数、独立种子数、是单次还是重复聚合、精确模型快照或连接抽样实现，因此不能恢复个体转移、交互同配率、网络度数、初始图或 seed 不确定性；不把整数百分比当成某个已知 N 的精确计数，也不把 20 个轮次当 20 个独立观测。S14 的 random 不是一直固定的逐节点度数匹配 shadow graph（E1），static 也不等同于 Agent-EX 的 WS feed（E2）；两者仍有社会互动，不是无社会 feed 对照 B0。S14 与 Agent-EX 可互证的是“强烈平均极端化与一侧占优可以共存”的**形状例证**，不是跨平台拓扑效应、等量效应或重复验证。Fig.1 是另一组出版图表，不因横轴上有同号时点就变成 S14 的匹配参照。

补充 Note 8 **不是 S14 的方法位置**：Note 8（[pp. 25–30](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-78228-y/MediaObjects/41467_2026_78228_MOESM1_ESM.pdf#page=25)，Table S3、Fig. S35）另做知觉评分、自报理由与更极端前后支持论点比较。作者用 LLM 从自报中提取不同论点并计数，发现入选的极端化个体后期有更多支持性论点。这可以提示“观点方向、论点数量、跨人共用与原文复用”要分开分析，不是理由中介、隐性认知或因果说服的证明；不可把理由主题频率直接外推到 Agent-EX。
