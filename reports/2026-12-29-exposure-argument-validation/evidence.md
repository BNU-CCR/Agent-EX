# 第八轮复核记录与数据字典

## 证据链及执行顺序

分析基线 [1934621](https://github.com/BNU-CCR/Agent-EX/commit/1934621dd3e15bad59a97c4b9dba979dc5ec7c79)。发布前快进至 [09a4011](https://github.com/BNU-CCR/Agent-EX/commit/09a401113907aceb8e64e21504926ecd16019975)：仅新增汇报及导航，不改分析输入；核对[任务书](../2026-12-29-report-brief/ROUND8_CODEX.md)，补跑[汇报复算](../2026-12-29-report-brief/check_brief.py)。[主方法](methods.md)先记录，按模块在分析前补记。Windows、Python 3.14.3、pandas 2.3.3、NumPy 2.2.6；无新模拟或生成调用。

在干净副本保留本目录、[R7](../2026-12-29-social-influence-analysis/evidence.md)及 12-27 同级网络、身份、语义分析目录。公开复核从本目录运行，勿设 -O。只看 GitHub 可复核聚合和图，不能还原逐人记录。

```powershell
python -B -m unittest discover -s reproducibility
python -B reproducibility/background_tables.py
python -B reproducibility/draw.py
```

受控复算另用空输出副本，变量 W 是按[第四轮证据](../2026-12-27-semantic-reason-analysis/evidence.md)恢复的受控语义目录，S 是新建数值暂存路径，R 是封存证据根，C 是尚不存在的本轮接触缓存路径。均不在仓库中。不要覆盖正式表或重发盲审。

```powershell
# 在第七轮副本中
python -B reproducibility/core.py "$W" "$S"
python -B reproducibility/rollup.py "$S"
python -B reproducibility/sem.py "$W" 3
python -B reproducibility/sem_sample.py "$W"
python -B -m unittest discover -s reproducibility
# 回到第八轮副本目录
python -B reproducibility/exposure.py "$R" "$C"
python -B reproducibility/matched.py "$C"
python -B reproducibility/recheck.py "$C"
```

- 第七轮 42 测试通过，副本 21 张 core 表和 6 张 sem 表与基线同名文件逐一 SHA-256 一致。包括 [240 对](../2026-12-29-social-influence-analysis/tables/sem_pairs.csv)、[路径](../2026-12-29-social-influence-analysis/tables/sem_paths.csv)、[扩样](../2026-12-29-social-influence-analysis/tables/sem_sample.csv)、[旧卡](../2026-12-29-social-influence-analysis/tables/sem_legacy.csv)。
- 本轮接触从 [88 组输入摘要](tables/exp_inputs.csv)按实际运行和 horizon 回放，48 个 R60 视图及 40 个退休 R30 视图，8 个短视图逐次签名与长视图前缀相同，分开报告。复用第七轮 compare.read 检查 500 人初值、连续成功序号、私人前后态、末态方差、展示顺序、接收者、无自帖、同事件无重复帖、作者与先前发布状态、初始公开帖。先聚合再联结。同作者多帖不去掉。逐运行九类回加及路径总数核对；独立从私有数值缓存先计数再按层还原 4 个匹配池的机会、改档、缓和及条件率。
- [旧卡、留出与回收](audit.md)、[全量重构](argument.md)、[历史背景](background.md)分别给出执行命令、指纹或指纹表、版本、抽取边界及 audit、arg、bg 各表字段。无独立回执；不模拟结果、不估计人工准确率。抽样初检修正见旧卡页。交叉核对有帖改档各路径真实命中数和扣历史后命中数，三张图从公开表重建比对。

## 接触表怎么读

以下为 [tables](tables/) 中 exp_ 前缀。输入的 model、topic_key、matched_seed、A（身份条件）、network 为运行维度，另用 horizon 区别前缀。无独立个人索引。非改档、前档 4、零支持等按问题分别限制，空值为无分母、不可估或不适用；无原侧时路径次数可为结构零，不能以此定义语义比例。

|表|来源、行和口径|
|---|---|
|inputs / nine|数值档案每运行视图三个 SHA-256；九类按有记录的运行视图×类别报实际次数、改档、缓和及正负收缩绝对量，未出现类别无行。全程 D=G−E。|
|baseline / margin|R7 两表回加的三元计数；本轮 R60 三类全机会按 x、槽、作者、含中点及同作者跨侧列真实总量，不互加重复视图。|
|ranges|1–4 槽七档可重复无序组合按前档、槽数、类别、12 倍相对位置 s12 列合法组合数 n 和实测机会 n_obs；均值分别按组合和机会等权，没观察到不补均值。|
|loss|2/6 主池独立复算，depth 0 为仅运行，1–4 顺加前档、阶段、槽、作者。raw−overlap 为没有伙伴，overlap−n 为层内降权。|
|balance|每规格每臂按三种权重统计层数 cell、机会质量 n、有效量 ess 和协变量均值。stage=1/2/3，ten 为原轮数；stable 封顶 5；dist 为距其他人均值，room 为遍历七个落点所得最大收缩，age 为平均激活间隔。signed 为展示均值减 x，distance 为其绝对值，mean_dist 为平均逐帖距离，sd 为槽间总体标准差。|
|rates / run_raw / run_overlap / run_std|合并与分层率；后三张分运行按原资格、只限共同层、再加权拆表。分组行不是额外样本。每项之和的分母是 n，后缀 _k 表每千次，_cond 用同权重改档量 move 作分母。step 为绝对步长总和，toward 为朝展示均值方向移动，closer 才要求末距严格缩短。G_share 为缓和的正收缩占 G 比。|
|difference / run_diff / sign|按 pair 首字母组减末字母组；机会差分解为 opportunity 与 destination（千次量，任一组无改档则缺）。逐运行差另列，sign 对各指标有效运行差等权，绝对差不超 1e−9 记平。各臂无原始记录不生成配对差，权重为零的率不入有效数。|

panel=common、ret10、ret8；starts 为前档集合。arms=TO、TM、OM、TOM 分别独立匹配。分层限定在 base；其余敏感性针对共同面板 2/6。spec 依[方法](methods.md)：no4 去中点帖；two 仅两帖；split/mixed 在无中点帖时区别 T 两侧作者分离/存在跨侧作者；ten、stable、dist、room、pattern、age 分别增加十轮窗、连续维持、距他人、可缩空间、作者次数谱、帖龄；signed、distance 精确匹配及 _bin 半档窗。分箱前乘 12 转整数，不沿梯度择优。可支持的组内均衡不意味着全部条件可交换。

## 独立核验结果

由 Git 暂存内容导出无受控数据的独立副本：第七轮 42 项、第八轮 50 项测试均通过。独立加总检验了八路径、机会 × 条件率、差分解、分层平衡、逐运行符号分母、重构与历史背景交叉回加；背景表公开检查通过。重新生成图 4–6，三份 SVG 的 SHA-256 均与入库版一致，并已渲染检查。聚合表共 33 份；私有缓存、个案、回执与候选帖映射不随公开文件分发。图为分析建议，不覆盖汇报定稿。
