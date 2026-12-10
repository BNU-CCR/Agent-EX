# Qwen ICA 批次：离线复现材料

此目录是历史批次分析代码的独立快照，不安装为主线平台组件，也不启动仿真。原数值计算、渲染与合成测试源码按原字节收录；其默认目录是历史机器的配置，使用时应明确传入路径。

- [批次方法](../../reports/2026-11-01-ica-rq2-rq3-work/METHODS.md) · [原复现协议](../../reports/2026-11-01-ica-rq2-rq3-work/REPRODUCE.md)
- [RQ2 数值表与图](../../reports/2026-11-01-ica-rq2-micro-macro-v1/) · [RQ3 数值表与图](../../reports/2026-11-01-ica-rq3-communication-structure-v1/)
- `metrics_rq2.py`、`metrics_rq3.py`、`plot_figures.py` 和 `tests/`：原有数值／绘图实现与测试。环境需要 NumPy、pandas；绘图需要 Matplotlib。可用 `python -B -m unittest discover -s reproduction/qwen-ica-20261101/tests` 检查合成用例。

主分支的公开表是子集，不能替代完整审阅包，也不保证能生成原批次所有图。完整绘图时使用已获准访问的全部表，向 `plot_figures.py` 显式传入 `--tables` 与 `--output`。从原数据库重放还需要受控归档；原脚本、证据清单及准确版本都保存在[完整六格快照](https://github.com/BNU-CCR/Agent-EX/tree/archive-six-cell-2026-11-30)。不要用当前主线平台替代历史批次代码后称为原样复现。
