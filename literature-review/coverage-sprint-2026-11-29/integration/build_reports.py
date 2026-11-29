"""Render short meeting deliverables from the current, explicitly scoped ledgers."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    pool = rows(ROOT.parent / "data/method_breadth_candidates_2026-11-29.csv")
    longlist = rows(ROOT / "method_journal_longlist.csv")
    cov = rows(ROOT / "coverage_113_current.csv")
    summary = json.loads((ROOT / "breadth_coverage_summary.json").read_text(encoding="utf-8"))
    english = json.loads((ROOT / "screening/screening_manifest.json").read_text(encoding="utf-8"))
    en = summary["en"]
    cn = summary["zh"]
    tiers = Counter(x["tier"] for x in pool)
    existing = sum(bool(x["existing_master_id"]) for x in pool)
    priority = [x for x in longlist if x["priority_for_further_assessment"] == "yes"]

    text = ["# 方法—期刊长名单：先例、方法匹配与当前稿适配", "",
            "2026-11-29｜11月30日组会可用版｜不是最终投稿排序", "",
            f"当前长名单{len(longlist)}个载体，优先进一步评估{len(priority)}刊。完整字段见[长名单CSV](method_journal_longlist.csv)。主范围为固定113刊；JASSS、CCR等范围外方法共同体保留，未混入113分母。", "",
            "每刊区分：有真实发表先例、方法接近、当前稿主题匹配。这三者不互相替代。新增先例多数停在题录／摘要层，未据此声称全部正文已读或接收要求已查清。", "",
            "## 优先进一步评估的期刊", "",
            "|期刊|方法与当前稿关系|真人／校准／验证证据边界|", "|---|---|---|"]
    for x in priority:
        text.append("|" + x["journal"] + "|" + x["current_manuscript_fit"] + "|" + x["human_calibration_validation_evidence"] + "|")
    text += ["", "## 怎么使用这张表", "",
             "当前研究是群体身份显著性2×网络结构3的受控LLM主体过程。首先评估模型中的社会机制与传播理论贡献；如要解释真人或真实平台，再补相应经验桥梁。部分方法期刊适合后续独立方法稿，不一定适合当前应用稿。", "",
             "有无真人资料不是由期刊名称统一决定。存在无真人的形式模型先例，不表示当前稿可免于验证；存在真人比较的论文，也不证明所有模拟稿都必须新招真人。表中未知项保留为未知。", "",
             "费用、审稿周期、影响因子、分区和完整指南不在本轮深查；实际投稿前只对选定少数目标刷新。不得把历史政策或单篇先例变成现行硬规则。"]
    (ROOT / "METHOD_JOURNAL_LONGLIST.md").write_text("\n".join(text) + "\n", encoding="utf-8")

    patterns = [
        ("Agent-Based Modeling Primer", "读方法目的、规则表示和示例评价，补组织传播中的ABM发表路径。"),
        ("When Opinions Polarize Without Persuasion", "比较私人态度与公开意见的状态和测量，不先审参数或代码。"),
        ("Message Repetition", "读重复消息、扩散过程及评价参照，辨明规则模型的贡献。"),
        ("echoes from social media", "读网络结构、信息选择与群体现象的连接，确认直接对照边界。"),
        ("疫情信息怎样影响疫情演化", "读中文新传ABM如何定义信息—行为反馈及其经验依据。"),
        ("谁更像", "读合成被试与真人实验的比较对象和效度判据。"),
        ("Covid-19 Information Void", "读疫苗信息互动模型的机制与参照，区分描述和干预主张。"),
        ("Going with the Mainstream", "读合成回答对职业文化代表性的偏差。"),
        ("Ideology and Policy Preferences", "读合成公共意见与调查参照怎样匹配。"),
        ("Computationally modeling mood", "读传播理论如何形式化为决策过程，勿自动称为ABM。"),
        ("Silicon Samples", "读合成样本用于联合实验的任务效度。"),
        ("Truth-Biased Than Humans", "读理论复刻中的人类参照和偏差，区别互动社会模拟。"),
        ("formalizing sequential media", "读时间结构怎样进入理论和可执行模型。"),
        ("Political polarization as a co-adaptive", "读主体与环境共同变化的理论及模型用途。"),
        ("思维链的影响", "读思维链如何影响大语言模型模拟民意；题录候选先补摘要，不先审参数。"),
    ]
    selected = []
    seen = set()
    for pattern, focus in patterns:
        hit = next((x for x in pool if pattern.casefold() in x["title"].casefold() and x["pool_id"] not in seen), None)
        if hit:
            seen.add(hit["pool_id"])
            selected.append(dict(rank=len(selected) + 1, pool_id=hit["pool_id"], title=hit["title"], journal=hit["journal"],
                                 year=hit["year"], doi=hit["doi"], source_url=hit["source_url"], tier=hit["tier"],
                                 evidence_level=hit["evidence_level"], existing_master_id=hit["existing_master_id"], next_reading_focus=focus))
    if selected:
        with (ROOT / "priority_reading.csv").open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(selected[0]))
            writer.writeheader()
            writer.writerows(selected)

    report = ["# 11月30日汇报用：期刊广度补齐短报告", "",
              "实际执行与快照日期：2026-11-29（Asia/Shanghai）；供11月30日组会使用。", "",
              "## 本轮补了什么", "",
              "原先固定SSCI Communication快照中有82刊没有逐刊公共查询；本轮继承已完成的113刊／246条基础查询，推进题录集合获取与初筛，没有重跑这些基础查询冒充新增覆盖。", "",
              "|层次|英文93刊|中文20刊|", "|---|---:|---:|",
              f"|固定名录／公共首轮|93/93|20/20|",
              f"|所选来源限定集合取得闭合|{en['source_result_sets_complete']}/93|{cn['source_result_sets_complete']}/20|",
              f"|已取得集合完成规则初筛处置|{en['retrieved_sets_triaged']}/93|{cn['retrieved_sets_triaged']}/20|",
              f"|取得题录数|{en['retrieved_records']}|{cn['retrieved_records']}|",
              f"|完成题名初筛处置数|{en['title_records_triaged']}|{cn['title_records_triaged']}|", "",
              "上述是来源有界集合，不是WoS／CNKI授权检索或全领域绝对查全。‘初筛处置’包括规则阴性、方法候选、边界以及缺摘要待查，不表示每条都经助理深读摘要，更不表示人工独立双筛。", "",
              "英文补齐180个纸本／电子ISSN接口，按DOI合并30,469条，较主ISSN增加243条；增量来自International Journal of Public Opinion Research的11→254条。可用摘要文本13,392条，缺17,077条；3条空白XML摘要未充当可用文本。", "",
              f"英文规则初筛及命中复判：A直接模型{english['categories']['A']}、B效度{english['categories']['B']}、C邻近形式模型／背景{english['categories']['C']}、D边界{english['categories']['D']}；另E规则阴性／组件等{english['categories']['E']:,}、U缺摘要待查{english['categories']['U']:,}。命中者进一步作助理语义复判，题名／触发片段判断和实际读到摘要者分开；规则阴性不是人工排除证明。规则版本{english.get('rule_version','见manifest')}。", "",
              "## 方法池与发表地图", "",
              f"整合原30条发现、新取得题录及中文新结果后，工作池共{len(pool)}条，其中方法分层候选{tiers['A']+tiers['B']+tiers['C']}条（A直接模型{tiers['A']}、B效度{tiers['B']}、C邻近形式模型／方法背景{tiers['C']}），另D边界{tiers['D']}条。其中{existing}条匹配原主库ID，其余保留候选或边界，不自动纳入正式核心。主库241条、正式纳入79条不变。", "",
              "[方法池CSV](../data/method_breadth_candidates_2026-11-29.csv)使用DOI／规范化题名去重和确定性ID；原队列ID与主库ID交叉保留。D为边界，不能混作人工社会或直接ABM。", "",
              f"[投稿长名单](METHOD_JOURNAL_LONGLIST.md)有{len(longlist)}个载体，其中{len(priority)}刊优先进一步评估。列表区分既有先例、方法匹配、当前身份2×网络3稿主题，以及人类资料／验证仍未知的要求；不排影响因子或承诺接收。", "",
              "本轮发现支持三条并行路径：直接ABM与互动机制；合成参与者的任务效度与代表性；传播理论的形式化／动态模型。私人态度与公开意见解耦、组织传播ABM primer、中文疫情信息计算实验等，拓宽了对照与发表证据；它们不共享一个统一效度等级。", "",
              "## 尚未闭合的具体刊／集合", "",
              "|期刊|尚缺范围／失败原因|证据账|", "|---|---|---|"]
    gaps = [x for x in cov if x["source_result_set_complete"].lower() != "true"]
    gap_explanations = {
        "科技与出版": "2026年第9期目录声明4页，但第2／3页返回重复题录，该期只取得22条唯一记录，缺少的独立页段尚未闭合。其他已取得期目保留。",
        "新闻记者": "只取得2026年第6—9期28条题录；2022—2025年各期、2026年第1—5期与第10期以后、在线首发尚缺。官网及备用完整目录入口受阻。",
        "中国科技期刊研究": "2022—2026完整题录集合未取得：官网连接错误，备用登记／导航未形成可用集合。既有单篇公开发现候选仍保留。",
    }
    for x in gaps:
        explanation = gap_explanations.get(x["journal"], x["missing_segment"].replace("|", "/"))
        report.append("|" + x["journal"] + "|" + explanation + "|" + x["evidence_file"] + "|")
    if not gaps:
        report.append("|固定113刊|当前所选来源集合均闭合；来源之外及摘要缺失仍不等于查全|coverage_113_current.csv|")
    report += ["", "三项英文指定种子及两项中文核心种子均查回。虚拟代理测试的方法信号也在新题录中检出并单列D；旧发现队列中的两个具体题名尚未查回，分别保留未覆盖期目或来源／年期未确认的缺口，不用其他论文替代原题名。详见中英文seed_checks.json。", "",
               "即使集合闭合，Crossref未登记记录、NSSD／官网未呈现记录和缺失摘要仍可能漏研究；历年名录并集、CSSCI扩展／集刊不属于固定113分母。原始题录／摘要及网页放本地scratch，仓库保存可恢复脚本、分页／hash、计数和筛选账，不能凭manifest假装原始数据已在另一环境。", "",
               "## 下一步阅读优先项", "",
               "这是后续阅读建议，不是本轮交付前置门槛。详细目标见[优先阅读CSV](priority_reading.csv)。", "",
               "|序号|材料|当前证据|", "|---|---|---|"]
    for x in selected:
        report.append(f"|{x['rank']}|{x['title']}（{x['journal']}）|{x['evidence_level']}|")
    report += ["", "## 交付入口与完成边界", "",
               "[113刊逐刊覆盖表](coverage_113_current.csv)｜[逐刊摘要与类别计数](screening/english_screening_by_journal.csv)｜[英文采集manifest](acquisition/english_union_manifest.json)｜[中文覆盖账](chinese/coverage.csv)。", "",
               "只对第3层取得闭合且第4层初筛处置闭合的行，称该来源范围完成；仍有未闭合行时，本版为可汇报版本，不能声称113刊全范围检索完成。缺摘要U与其他待查不因交付冻结而消失。本轮没有新增全文阅读卡、第三方模型运行、参数审计或核心纳入升级。"]
    (ROOT / "REPORT_FOR_2026-11-30.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Saved reports; longlist={len(longlist)}, pool={len(pool)}, priority_reading={len(selected)}, gaps={len(gaps)}")


if __name__ == "__main__":
    main()
