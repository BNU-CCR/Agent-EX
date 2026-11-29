"""Publish the closing view, keeping baseline source closure separate from tails."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPRINT = ROOT.parent
REVIEW = SPRINT.parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def norm(value):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", str(value).casefold().replace("&", "and"))


def main():
    tails = read(ROOT / "tails/chinese_tail_audit.csv")
    tail_map = {x["venue_id"]: x for x in tails}
    tail_summary = json.loads((ROOT / "tails/summary.json").read_text(encoding="utf-8"))
    methods = json.loads((ROOT / "method_confirmation_summary.json").read_text(encoding="utf-8"))
    joined = []
    for x in read(SPRINT / "coverage_113_current.csv"):
        t = tail_map.get(x["coverage_id"], {})
        added = int(t.get("added_records", 0))
        joined.append(dict(coverage_id=x["coverage_id"], journal=x["journal"], language=x["language"],
            roster_verified=x["roster_verified"], public_pass_done=x["public_pass_done"],
            baseline_source_result_set_complete=x["source_result_set_complete"],
            baseline_retrieved_records=x["retrieved_records"], baseline_records_triaged=x["title_records_screened"],
            baseline_source_scope=x["collection_scope"], closing_net_added_records=added,
            current_retrieved_records=int(x["retrieved_records"]) + added,
            baseline_retrieved_last_issue=t.get("baseline_retrieved_last_issue", "not_applicable"),
            retrieved_last_issue=t.get("retrieved_last_issue", "not_audited_in_chinese_tail_pass"),
            verified_available_last_issue=t.get("verified_available_last_issue", "not_audited_in_chinese_tail_pass"),
            tail_status=t.get("tail_status", "not_applicable_English_source_set_unchanged"),
            tail_evidence_url=t.get("tail_evidence_url", ""), online_first_status=t.get("online_first_status", "not_audited_this_round"),
            remaining_tail_gap=t.get("remaining_tail_gap", "English missing abstracts and registry coverage boundary retained"),
            historical_collection_gap=t.get("historical_collection_gap", "Fixed snapshot, not historical roster union"),
            evidence_file="tails/chinese_tail_audit.csv" if t else "../acquisition/english_union_manifest.json"))
    write(ROOT / "coverage_113_with_tails.csv", joined)

    # Add use/evidence annotations to the longlist without rewriting its baseline fit judgments.
    pool = read(REVIEW / "data/method_breadth_candidates_2026-11-29.csv")
    priorities = read(ROOT / "journals/journal_priorities_by_use.csv")
    purposes = {norm(x["journal"]): x["use_group"] for x in priorities}
    longlist = read(SPRINT / "method_journal_longlist.csv")
    for x in longlist:
        linked = [p for p in pool if norm(p["journal"]) == norm(x["journal"])]
        x["closing_use_group"] = purposes.get(norm(x["journal"]), "长名单保留，本轮未进入用途优先组")
        x["closing_priority_for_assessment"] = "yes" if norm(x["journal"]) in purposes else "no"
        x["closing_supported_pool_ids"] = ";".join(p["pool_id"] for p in linked if p["closing_map_eligible"] == "True")
        x["closing_background_only_pool_ids"] = ";".join(p["pool_id"] for p in linked if p["closing_map_status"] == "background_only")
        x["closing_pending_pool_ids"] = ";".join(p["pool_id"] for p in linked if p["closing_map_status"].startswith("pending"))
        x["priority_version_note"] = "原priority_for_further_assessment为1011fa5的12刊快照；当前按closing/journals用途分组13项使用"
    write(SPRINT / "method_journal_longlist.csv", longlist)
    (SPRINT / "METHOD_JOURNAL_LONGLIST.md").write_text(
        "# 方法—期刊长名单：当前按用途使用\n\n2026-11-29收尾版。74刊发现底表保留，原12刊同表优先标记是前轮快照。当前重排为13个按用途评估条目，加入Media and Communication，组内不作接收概率排名。\n\n"
        "- **[当前用途优先表：四格与证据](closing/journals/JOURNAL_PRIORITIES_BY_USE.md)**\n"
        "- [13项用途CSV](closing/journals/journal_priorities_by_use.csv)\n"
        "- [74刊长名单CSV，追加closing用途／可用证据／背景／待核列](method_journal_longlist.csv)\n\n"
        "当前稿的社会模拟／机制路径、方法借鉴／主题条件路径、独立方法论文路径分别讨论。IJBC的primer值得借鉴但投稿需要组织／商业传播问题；CMM需独立方法评价贡献；MAC已有反事实ABM与合成公共意见两类先例。每项均区分真实先例、方法关系、当前稿主题条件和仍缺证据，不由先例推导免验证或统一招募真人要求。\n",
        encoding="utf-8")

    report = ["# 11月30日汇报：广度收尾与有限方法综合", "", "实际更新：2026-11-29（Asia/Shanghai）。英文93刊、中文20刊的固定名录与前轮采集复用，本轮不重跑全库。", "",
        "## 1. 分开五个层次", "", "|层次|本版结果|", "|---|---|",
        "|前轮来源集合完成|英文93／93；中文17／20，仅指各自定义的API／官网返回集合|",
        f"|中文出版末端对账|20刊全部有处置；19刊取得公开来源可核的末期下限，17刊对齐该可见末端。更晚期与首发不据此排除|",
        f"|题录取得与规则处置|英文30,469条沿用；中文16,184条基线上净补{tail_summary['net_new_records']}条，当前{tail_summary['current_chinese_records']:,}条。增量均做题名／可用摘要处置|",
        "|59条方法方向的读取依据|46条有摘要、定向方法概览或既有全文卡依据；13条主要是题录／既有公共线索。不是46篇新增全文精读|",
        "|核心正式纳入|仍为79篇，主库241条；本轮不自动升级纳入或全文状态|", "",
        "[113刊分层覆盖表](closing/coverage_113_with_tails.csv)保留baseline来源集合状态，另列出版末端、净新增、首发及历年缺口，避免把17刊来源闭合写成出版截止日期已齐全。", "",
        "## 2. 中文20刊确实补到了什么", "",
        f"本轮去重源记录{tail_summary['source_records_unique_this_round']}条，其中{tail_summary['matched_old_records']}条重遇旧集合，净新增{tail_summary['net_new_records']}条，来自6刊：", "",
        "|刊物|净补题录／实际范围|", "|---|---|",
        "|中国科技期刊研究|140条；2026第1—8期，2022—2025仍缺，不能写成完整2022+集合|",
        "|国际新闻界|51条；补齐可靠目录可核的2026第2—7期，8—10期还只有转载标题线索|",
        "|现代传播|32条；第9期16条＋第10期正式图片目录转写16条；个别作者字形待核|",
        "|出版科学|13条；第5期，原只到第4期|",
        "|中国出版|13条；第12期，期号不解释为月份|",
        "|科技与出版|净补10条；第9期跨源合并32条，与另一源声明32数量相符，单源分页／成员同口径未独立认证|", "",
        "这说明原来需要补尾的不是只有3个blocked刊。其他刊也逐一核了当前公开末期；没有按月刊或按2025期数推断2026必然缺刊。", "",
        "仍需明确：新闻记者现行末期未核，旧仅2026第6—9期28条且历年大部缺；国际新闻界更晚期线索未转成可靠原始目录；科技与出版数量对齐不冒充单源翻页闭合；全部20刊的完整在线首发集合未认证。", "",
        "[20刊逐项末端表](closing/tails/chinese_tail_audit.csv)｜[增量去重与全部处置](closing/tails/added_records_screened.csv)｜[新增边界线索](closing/tails/added_candidates.csv)。增量中22条D边界另存，未强行扩入本轮固定AB22／C37。", "",
        "## 3. 22＋37条转成可用的方法证据", "",
        "- **A13＋B9**：22条均有六项处置；19条达到最小方法方向确认，3条仍缺正式摘要：双重意见气候、糖域／知沟、思维链模拟民意。未见的资料角色保留待核。",
        "- **C37**：13条形式方法（3条方法或日期仍待核）、14条方法议程／综述、10条一般AI／学科背景。可用于当前方法地图的24项含14项议程，其中部分只是题录入口，不称24项模型或验证研究。",
        "- **合并看59项**：43项可供本版方法谱系使用、6项待核、10项一般背景另置；原pool_id和A/B/C基线不改。不是43个独立模型或实验。", "",
        "四个值得组会讲清的判断：", "",
        "1. 主体互动、个体DDM和聚合SIR并非同一种模拟对象。JoC mood-management以三项决策实验连接理论与个体选择，不是多Agent社会。",
        "2. 真人／经验资料可以用于规则构建、初始化、校准或评价。TPC前置实验、ICS调查初始化、MAC经验推文＋反事实ABM承担不同责任。",
        "3. 合成受访者效度、专家报告评级和AI角色定性访谈不等价；原B9不能概括成9项真人替代验证。",
        "4. 教学primer与方法议程可供论证借鉴，但不证明新模型有效，也不免除当前稿的验证责任。", "",
        "[方法谱系短综合](closing/METHOD_MAP_CLOSING.md)｜[59项证据表](closing/method_evidence_59.csv)｜[AB22六项表](closing/ab/ab22_minimal_evidence.csv)｜[C37分流](closing/c/c37_triage.csv)。", "",
        "## 4. 期刊按用途评估，不混成一个排序", "",
        "当前重排原12刊并加入MAC，共13项：当前稿社会模拟／机制路径10刊；IJBC单列方法借鉴／组织商业传播条件；CMM与EPJ Data Science单列独立方法／经验评价路径。每刊有真实先例—方法关系—当前稿主题条件—仍缺证据四格；费用、周期与完整指南留待选定少数目标。", "",
        "**[按用途分组的当前优先表](closing/journals/JOURNAL_PRIORITIES_BY_USE.md)**｜[13项CSV](closing/journals/journal_priorities_by_use.csv)｜[74刊发现长名单](method_journal_longlist.csv)。", "",
        "## 5. 本轮结束边界", "",
        "本轮广度补尾在已取得可用版本与具体缺口后收口，转入上述有限文献综合。19刊可见末期证据不是20刊绝对出版／首发全集证明；原始网页、图片与摘要缓存留本地，Git保存来源、hash、数量和自己撰写的处置表。本轮没有开展代码、参数、补充材料或复现深审计。"]
    (SPRINT / "REPORT_FOR_2026-11-30.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    summary = dict(as_of="2026-11-29", baseline_commit="1011fa51f5bbd74d209bfb9eee71ff5e298777b9",
        joined_coverage_rows=len(joined), chinese_tail=tail_summary, method_evidence=methods,
        journal_use_groups=dict(Counter(x["use_group"] for x in priorities)), master_records=241, formal_included=79,
        scope="有限补尾与最小方法证据；不宣称出版／首发绝对查全")
    (ROOT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "README.md").write_text("# 广度收尾交付\n\n2026-11-29，执行CODEX_CLOSE_COVERAGE_GAPS_2026-11-29.md。\n\n"
        "- [更新的11月30日汇报](../REPORT_FOR_2026-11-30.md)\n- [113刊来源基线＋末端对账](coverage_113_with_tails.csv)\n"
        "- [中文20刊末端与增量](tails/README.md)\n- [59项方法谱系与证据](METHOD_MAP_CLOSING.md)\n"
        "- [13项期刊用途分组](journals/JOURNAL_PRIORITIES_BY_USE.md)\n- [汇总](summary.json)\n\n"
        "重建顺序：merge_method_evidence.py → build_journal_groups.py → finalize_tail_audit.py（复用本地缓存及实际目录图转写）→ assemble_close.py。"
        "前轮integration脚本生成的是1011fa5基线视图；当前收尾应用在其后，不以重跑前轮生成器覆盖closing层。\n",
        encoding="utf-8")
    print(f"Saved closing report; coverage={len(joined)}, net added={tail_summary['net_new_records']}, method usable={methods['map_usable']}, purpose entries={len(priorities)}")


if __name__ == "__main__":
    main()
