"""Reframe the previous shortlist by use; no acceptance-probability ranking."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPRINT = ROOT.parent
REVIEW = SPRINT.parent


def read(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def norm(value):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", value.casefold().replace("&", "and"))


def main():
    master = {x["record_id"]: x for x in read(REVIEW / "data/literature_master.csv")}
    pool_rows = read(REVIEW / "data/method_breadth_candidates_2026-11-29.csv")
    pool = {x["pool_id"]: x for x in pool_rows}
    ab = {x["pool_id"]: x for x in read(ROOT / "ab/ab22_minimal_evidence.csv")}
    c_rows = read(ROOT / "c/c37_triage.csv")
    c = {x["pool_id"]: x for x in c_rows}
    specs = [
        ("Journal of Artificial Societies and Social Simulation", "当前稿：社会模拟／机制路径", ["R006", "M052", "M053"],
         "规则、语言主体与方法推断均有先例；共享重点是社会过程及其解释。",
         "呈现身份显著性×网络结构的受控机制、替代解释和结论边界。",
         "当前稿具体理论增量、稳健性与测量贡献；不能用模拟可运行代替解释。"),
        ("Computational Communication Research", "当前稿：社会模拟／机制路径", ["EN02", "EN04"],
         "信誉、网络与生成式扩散模拟直接对话；正式全文和实际读本分开。",
         "以传播互动、信息过程和群体身份为问题中心；网络比较本身不是空白。",
         "直接竞争正式正文／版本仍有限；需要说明相对既有模型新增什么。"),
        ("Communication Research", "当前稿：社会模拟／机制路径", ["BREADTH-4e8f69bb5fdc", "EN09"],
         "ABM机制研究及私人态度／公开意见解耦先例，适合比较状态与表达机制。",
         "理论机制与可检验预测需充分，不能只报告模型条件下轨迹。",
         "本稿的身份机制是否形成新的传播理论解释；先例不是接收保证。"),
        ("Human Communication Research", "当前稿：社会模拟／机制路径", ["EN08"],
         "组织公共品与媒介使用ABM，及个体时间选择形式化均说明理论入模路径。",
         "明确传播理论问题，区分主体互动模拟和个体决策模型。",
         "本稿理论构件、操作与机制证据；不能由先例推导统一真人资料门槛。"),
        ("Information, Communication & Society", "当前稿：社会模拟／机制路径", ["BREADTH-f2b8c2bb6852"],
         "过滤泡／网络结构ABM，提供经验初始化与社会结构建模参照。",
         "需社会与平台语境贡献，并限定LLM群体与现实社会之间的证据桥梁。",
         "当前稿经验锚定及社会意义；不把调查初始化等同干预外部验证。"),
        ("Media and Communication", "当前稿：社会模拟／机制路径", ["BREADTH-f97461da931e", "BREADTH-aa48f75b3cdd"],
         "正式ABM反事实与合成公共意见比较两类方法先例，加入优先评估。",
         "区分模拟机制、真实推文分析和合成回答效度，围绕传播问题构建论证。",
         "本稿的现实主张及所需参照；未核统一真人要求，不从两篇先例推免验证。"),
        ("Computational and Mathematical Organization Theory", "当前稿：社会模拟／机制路径", ["M017", "M018"],
         "社会网络、组织与形式模型共同体；敏感性协议是方法责任参照。",
         "需要组织／群体过程或一般建模机制贡献，而不只是传播案例。",
         "理论问题与该共同体的连接，及是否有足够机制区分。"),
        ("Journal of Communication", "当前稿：社会模拟／机制路径", ["BREADTH-3101275dbaab", "doi:10.1093/joc/jqad020", "M049"],
         "传播网络模型、个体DDM及AI效度比较是不同方法先例。",
         "须形成跨传播专门领域的理论贡献；形式模型存在不代表当前稿容易适配。",
         "本稿理论普遍性、验证目标及证据强度；不把不同路线混成单一有效性。"),
        ("国际新闻界", "当前稿：社会模拟／机制路径", ["BREADTH-4aec4b14473f", "CN015"],
         "疫情信息ABM及广告流量欺诈演化博弈仿真是中文方法先例。",
         "以传播理论问题连接微观规则、互动过程与群体现象。",
         "本稿身份操纵和网络机制的独立贡献，及人类外推的资料需求。"),
        ("新闻与传播评论", "当前稿：社会模拟／机制路径", ["CN019", "BREADTH-7182a0655d37"],
         "集体把关主体模型与合成参与者效度研究并存，分别服务机制稿与方法稿。",
         "当前稿要明确理论机制；若转方法稿则需独立效用／效度评价。",
         "两类论文证据标准不同；旧集体把关材料有限，细节待核不填默认。"),
        ("International Journal of Business Communication", "方法借鉴／主题条件路径", ["BREADTH-78b632089e98"],
         "ABM primer优先借鉴论文组织、模型示例与方法解释，而非效果验证范本。",
         "只有建立实质组织／商业传播问题才进入当前稿投稿评估。",
         "当前稿尚需组织／商业语境；教学primer不能认证新模型效用。"),
        ("Communication Methods and Measures", "独立方法论文路径", ["EN12", "doi:10.1080/19312458.2026.2742796"],
         "测量、计算方法评价与守则议程是方法稿的对话对象。",
         "需独立可检验的方法评价贡献；当前应用稿使用LLM／ABM本身不足。",
         "方法相对基线的收益、失败与可迁移范围；不作为当前稿同序优选。"),
        ("EPJ Data Science", "独立方法论文路径", ["M006"],
         "真实社区操作效度研究为多维验证、偏离和经验参照提供方法先例。",
         "应有经验社会系统洞见或明确评价贡献；当前机制稿需要相应证据才能转入。",
         "真实参照、泛化范围及评价设计；不是统一强制新招真人的政策证明。"),
    ]
    output = []
    for journal, group, refs, relation, condition, gap in specs:
        cases, urls, roles, levels = [], [], [], []
        for ref in refs:
            if ref.startswith("doi:"):
                ref = next((x["pool_id"] for x in pool_rows if x["doi"].casefold() == ref[4:].casefold()), ref)
            if ref in master:
                item = master[ref]
                cases.append(ref + ": " + item["title"])
                urls.append(item["official_url"])
                levels.append(ref + ": " + item["reading_status"] + "; " + item["card_path"])
            elif ref in pool:
                item = pool[ref]
                cases.append(ref + ": " + item["title"])
                urls.append(item["source_url"])
                levels.append(ref + ": " + item["evidence_level"])
            if ref in ab:
                roles.append(ref + ": " + ab[ref]["human_empirical_data_role"])
                urls += ab[ref].get("evidence_urls", "").split(";")
                levels.append(ref + ": " + ab[ref]["reading_level"])
            if ref in c:
                data_role = c[ref].get("human_empirical_role_if_visible", c[ref].get("human_empirical_role", ""))
                if data_role:
                    roles.append(ref + ": " + data_role)
        if journal == "EPJ Data Science":
            roles.append("M006复用已读卡：真实社区活动、网络及文本的多维比较；部分匹配与系统偏离并存。")
        if not roles:
            roles.append("具体资料角色按既有卡／摘要；本轮未认证期刊统一真人、校准或验证硬要求。")
        output.append(dict(journal=journal, use_group=group, real_precedents=" | ".join(cases),
                           method_relation=relation, current_manuscript_condition=condition,
                           evidence_still_needed=gap, human_empirical_role=" | ".join(roles),
                           evidence_urls=";".join(dict.fromkeys(x for x in urls if x)),
                           actual_reading_basis=" | ".join(levels),
                           grouping_rule="用途分组，非接收概率或统一投稿排名", as_of="2026-11-29"))
    destination = ROOT / "journals"
    destination.mkdir(exist_ok=True)
    with (destination / "journal_priorities_by_use.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    lines = ["# 期刊优先评估：按用途分组", "", "2026-11-29收尾版。保留74刊长名单为发现底表；这里重排原12刊并补入Media and Communication，共13个有条件评估条目。组内不作接收概率排名，也不把不同用途放在同一投稿顺序。", "",
             "[完整四格与证据CSV](journal_priorities_by_use.csv)｜[74刊发现底表](../../method_journal_longlist.csv)"]
    for group in dict.fromkeys(x["use_group"] for x in output):
        lines += ["", "## " + group, "", "|期刊|真实先例与方法关系|当前稿主题／贡献条件|仍缺证据|", "|---|---|---|---|"]
        for item in output:
            if item["use_group"] == group:
                lines.append("|" + "|".join(item[k].replace("|", "/") for k in ["journal", "method_relation", "current_manuscript_condition", "evidence_still_needed"]) + "|")
    lines += ["", "真人实验、调查初始化、真实平台资料、专家材料对照及纯模拟承担不同责任。有相近发表不等于本稿免验证；有真人比较先例也不是所有模型都必须新招真人的刊规。本轮不查费用、周期、影响因子或完整投稿指南。"]
    (destination / "JOURNAL_PRIORITIES_BY_USE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Saved 13 purpose-grouped journal entries (10 current mechanism; 1 borrowing; 2 independent method)")


if __name__ == "__main__":
    main()
