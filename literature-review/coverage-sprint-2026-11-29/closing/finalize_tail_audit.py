"""Recover cached closing work, reconcile 20 tails, and screen only new records."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPRINT = ROOT.parent
REVIEW = SPRINT.parent
OUT = ROOT / "tails"
RAW = Path("C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/closing_tails")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write(path, rows, fields=None):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields or list(rows[0]), extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def norm(value):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", str(value).casefold())


def number(value):
    found = re.findall(r"\d+", str(value))
    return int(found[-1]) if found else 0


def key(row):
    return (row["venue_id"], str(row["year"]), number(row.get("issue", "")), norm(row["title"]))


def main():
    baseline = read(SPRINT / "chinese/records_screened.csv")
    old = {key(x) for x in baseline}
    pool = read(REVIEW / "data/method_breadth_candidates_2026-11-29.csv")
    pool_titles = {norm(x["title"]): x for x in pool}
    allrows, sources = [], []
    original_increment = RAW / "tail_increment_records.jsonl"
    if original_increment.exists():
        allrows += [json.loads(line) for line in original_increment.read_text(encoding="utf-8").splitlines() if line]
    selected = [(f"CNJ007_vip_issue{i}", "CNJ007", "国际新闻界", i) for i in range(2, 7)]
    selected += [("CNJ007_vip", "CNJ007", "国际新闻界", 7),
                 ("CNJ004_vip_extra", "CNJ004", "出版科学", 5),
                 ("CNJ011_vip_extra", "CNJ011", "现代传播（中国传媒大学学报）", 9),
                 ("CNJ019_vip_extra", "CNJ019", "中国出版", 12),
                 ("CNJ008_vip", "CNJ008", "科技与出版", 9)]
    for name, venue, journal, expected_issue in selected:
        path = RAW / (name + ".state.json")
        if not path.exists():
            continue
        state = json.loads(path.read_text(encoding="utf-8"))
        v = next(x for x in state["fetch"].values() if isinstance(x, dict) and "catalog" in x)
        years = v["summaryList"]["timeList"]
        selected_year = years[v["summaryList"]["activeYear"]]
        selected_issue = selected_year["periodical"][v["summaryList"]["activePeriodical"]]
        assert str(selected_year["year"]) == "2026" and number(selected_issue["name"]) == expected_issue
        catalog = v["catalog"]
        items = [item for group in catalog["records"] for item in group.get("children", [])]
        journal_id = str(v["journalId"])
        source_url = f"https://www.cqvip.com/journal/{journal_id}/{selected_issue['id']}"
        sources.append(dict(venue_id=venue, issue=f"2026#{expected_issue}", source_url=source_url,
                            expected_count=catalog["count"], retrieved_count=len(items),
                            source_issue_set_complete=catalog["count"] == len(items), raw_path=str(path),
                            sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        for item in items:
            allrows.append(dict(venue_id=venue, journal=journal, year="2026", issue=str(expected_issue),
                                title=item["title"], authors=";".join(x["name"] for x in item.get("authorInfo", [])),
                                url="https://www.cqvip.com/doc/journal/" + item["id"], abstract="",
                                source_toc_url=source_url, evidence_level="public_bibliographic_title_metadata"))

    for x in read(OUT / "cjstp_extra/records_screened.csv"):
        allrows.append(dict(venue_id="CNJ020", journal="中国科技期刊研究", year=x["year"], issue=x["issue"],
                            title=x["title"], authors=x.get("authors", ""), url=x.get("source_url", x.get("url", "")),
                            abstract="", source_toc_url=x.get("source_toc_url", ""),
                            evidence_level="public_bibliographic_title_metadata",
                            prior_tier=x.get("tier", x.get("triage_category", ""))))

    # Actual visual transcription of two publisher-linked contents images, not article bodies.
    image_rows = [
        (1, "“公是非得失于天下”：明代后期君臣政治信息博弈与邸报的早期近代化嬗变", "刘晓伟"),
        (15, "数据新闻场域何以自主：一项基于编辑部的田野研究", "何映霏；张国良"),
        (26, "空间·媒介·主体：后工业城市的记忆再造——东北城市“新地标”研究", "赵贺；步尧"),
        (34, "“启蒙引领”：《妇女生活》中的编读互动与战时女性的社会参与", "王雅婷；孙江"),
        (45, "“人类命运共同体”理念在印度印地语与英语媒体中的传播比较——评价共选与再语境化的分析", "杨瑞；第二作者字形待核"),
        (61, "人与智能体的分野：从“媒介化生存”到“智能化生存”的路径与危机", "李京丽；李立"),
        (71, "从“生成”到“型构”：人工智能时代艺术媒介的哲学审思", "汤筠冰；杨志远"),
        (81, "算法视觉秩序下青年撕拉片实践中的影像生产自主权重构", "任航；张子涵"),
        (90, "清前期中国官话在东亚地区的传播动因与当代启示", "李丹丹"),
        (102, "古装偶像剧“颜值至上”审美偏向的生成逻辑、文化后果与治理进路——以“粉底液将军”现象为中心的考察", "王子；刘天依"),
        (110, "电影声景的观念辨析与媒介文化考察", "姚睿"),
        (121, "中国互联网文化的实践谱系与观念考察", "吴炜华；第二作者字形待核"),
        (131, "媒介化触摸：触觉意义的价值迂回与感官整合", "刘振；谢朵"),
        (140, "感知重构、行为适配与关系重塑：智能耳机的入身性实践与准主体性建构", "陈梅婷；陈家彦"),
        (149, "自我决定理论视角下游戏化公益用户参与的驱动机制研究——以“蚂蚁森林”微博超话为例", "张慧子；葛梦佳"),
        (158, "从技术幻觉到信任困境：媒介唤起范式下的人机信任关系研究", "胡阳；叶立"),
    ]
    image_source = "https://mp.weixin.qq.com/s/_dQTdTHK2qbhzkUbkJe0qQ"
    image_manifest = json.loads((RAW / "modern10_extra/image_requests.json").read_text(encoding="utf-8"))
    transcribed = []
    for page, title, authors in image_rows:
        item = dict(venue_id="CNJ011", journal="现代传播（中国传媒大学学报）", year="2026", issue="10", title=title,
                    authors=authors, url=image_source, abstract="", source_toc_url=image_source,
                    evidence_level="publisher_linked_contents_image_transcription", start_page=page,
                    transcription_uncertainty="部分作者字形待核" if "待核" in authors else "")
        allrows.append(item)
        transcribed.append(item)
    modern = OUT / "modern10_extra"
    modern.mkdir(exist_ok=True)
    write(modern / "contents_transcription.csv", transcribed)
    (modern / "image_evidence.json").write_text(json.dumps(dict(source_url=image_source, publication_date="2026-10-28",
        image_records=image_manifest, records_transcribed=16, actual_reading="Viewed image_3.jpg and image_4.jpg; titles/start pages, not article abstracts or bodies",
        scope="Two readable contents images; two author names explicitly unresolved; no claim about covers/inserts"), ensure_ascii=False, indent=2), encoding="utf-8")

    unique = {}
    for row in allrows:
        k = key(row)
        if k in unique:
            if len(row.get("abstract", "")) > len(unique[k].get("abstract", "")):
                unique[k] = row
        else:
            unique[k] = row
    screened = []
    for k, row in sorted(unique.items()):
        existing = k in old
        text = row["title"] + " " + row.get("abstract", "")
        hit = pool_titles.get(norm(row["title"]))
        ab_available = len(re.sub(r"\s", "", row.get("abstract", ""))) > 40
        if hit:
            tier, reason = hit["tier"], "既有工作池重遇，复用ID；未升级正式纳入"
        elif row.get("prior_tier") in {"A", "B", "C", "D"}:
            tier, reason = row["prior_tier"], "保留该期目增量初筛已登记线索；尚未作方法最小证据确认"
        elif re.search(r"ABM|基于主体|主体仿真|多主体仿真|人工社会", text, re.I):
            tier, reason = "A", "明确主体模拟词；增量方法候选待最小证据确认"
        elif re.search(r"合成被试|合成参与者|模拟民意|硅基被试|复刻.*实验", text):
            tier, reason = "B", "合成回应／效度词；待进一步确认"
        elif re.search(r"演化博弈|系统动力学|模型仿真|计算实验", text):
            tier, reason = "C", "形式化／仿真线索；不自动认证ABM"
        elif re.search(r"智能体|多智能体|机器人|人机|虚拟代理|数字孪生|智能耳机", text):
            tier, reason = "D", "相邻主体／人机／工作流线索，不作为直接社会模拟"
        else:
            tier, reason = ("E", "规则未见方法信号，非人工排除证明") if ab_available else ("U", "题名不足且缺摘要，保留待查")
        screened.append(dict(increment_id="TAIL-" + hashlib.sha256(repr(k).encode()).hexdigest()[:12],
            venue_id=row["venue_id"], journal=row["journal"], year=row["year"], issue=str(number(row["issue"])),
            title=row["title"], authors=row.get("authors", ""), source_url=row.get("url", ""),
            source_toc_url=row.get("source_toc_url", ""), old_match=existing, net_added=not existing,
            tier=tier, reason=reason, abstract_available=ab_available,
            evidence_level=row.get("evidence_level", "official_toc_title_available_abstract" if ab_available else "title_metadata_only"),
            screening_basis="bounded_rule_title_available_abstract; image titles visually transcribed where specified",
            previous_pool_id=hit["pool_id"] if hit else "", start_page=row.get("start_page", ""),
            transcription_uncertainty=row.get("transcription_uncertainty", "")))
    write(OUT / "added_records_screened.csv", screened)
    net = [x for x in screened if x["net_added"]]
    candidates = [x for x in net if x["tier"] in {"A", "B", "C", "D"}]
    write(OUT / "added_candidates.csv", candidates, list(screened[0]))
    (OUT / "recovered_increment_sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")

    probes = []
    for f in OUT.glob('tail_*probes.json'):
        probes += json.loads(f.read_text(encoding="utf-8"))
    by_probe = {x["probe_id"]: x for x in probes}
    old_tails = json.loads((SPRINT / "coverage_tail_2026.json").read_text(encoding="utf-8"))["journals"]
    visible = [5, 10, 10, 5, 10, 5, 7, 9, 5, 10, 10, 7, None, 8, 6, 10, 10, 10, 12, 8]
    evidence_override = {"CNJ004": "CNJ004_vip_extra", "CNJ007": "CNJ007_vip", "CNJ011": "CNJ011_publisher",
                         "CNJ012": "CNJ012_vip", "CNJ014": "CNJ014_vip", "CNJ019": "CNJ019_vip_extra", "CNJ020": "CNJ020_vip"}
    audits = []
    for base, last in zip(old_tails, visible):
        vid = base["venue_id"]
        baseline_issues = sorted({number(x) for x in base["issues_2026"]})
        new_issues = sorted({number(x["issue"]) for x in net if x["venue_id"] == vid})
        obtained = sorted(set(baseline_issues + new_issues))
        last_obtained = max(obtained, default=0)
        ev = by_probe.get(evidence_override.get(vid, vid + "_baseline"), {})
        ev_url = ev.get("url", "")
        status = "visible_tail_aligned" if last and last_obtained >= last else ("confirmed_tail_gap" if last else "publication_tail_unconfirmed")
        gap = "未证实更晚期目；可见末期是公开来源下限，不能推定无首发或其他内容。"
        if vid == "CNJ007":
            status = "higher_issue_lead_unconfirmed"
            gap = "已补所核2—7期；转载目录列表有8—10期标题线索，但无可用官方原始链接/目录核对，8—10不计已核/已取。"
        if vid == "CNJ008":
            status = "cross_source_count_aligned_pagination_unverified"
            gap = "第9期旧22条＋新源前20条去重后32条，与新源声明32数量相符；两源目录成员是否完全同口径及单源分页仍未独立认证。不是本轮直接取完了新源32条。"
            ev_url = "https://www.cqvip.com/journal/92078A/92078A"
        if vid == "CNJ013":
            gap = "可靠现行出版末期未获核；旧仅2026第6—9期28条，2022—2025、其余2026期及首发仍缺。"
        history = "2022—2025未取，当前仅补2026可见1—8期140条。" if vid == "CNJ020" else (
            "2022—2025及多数2026期仍未覆盖。" if vid == "CNJ013" else "原来源集合范围限制保留；未重跑2022—2025。")
        added = [x for x in net if x["venue_id"] == vid]
        audits.append(dict(venue_id=vid, journal=base["journal"], baseline_retrieved_last_issue=f"2026#{max(baseline_issues)}" if baseline_issues else "none",
            retrieved_last_issue=f"2026#{last_obtained}" if last_obtained else "none",
            verified_available_last_issue=f"2026#{last}" if last else "unconfirmed",
            tail_status=status, tail_evidence_url=ev_url, evidence_probe=ev.get("probe_id", ""),
            publication_tail_certainty="可核公开来源可见末期下限；非绝对出版全集认证",
            online_first_status="未取得完整首发集合；期目核对不替代首发覆盖",
            baseline_issues_2026=",".join(map(str, baseline_issues)), closing_obtained_issues=",".join(map(str, new_issues)),
            confirmed_gap_at_baseline="yes" if last and last > max(baseline_issues, default=0) else "no_or_unconfirmed",
            added_records=len(added), added_records_screened=len(added), added_abstracts_available=sum(x["abstract_available"] for x in added),
            remaining_tail_gap=gap, historical_collection_gap=history))
    write(OUT / "chinese_tail_audit.csv", audits)
    summary = dict(as_of="2026-11-29", journals_disposed=20, source_visible_tail_evidence=19,
        tail_status_counts=dict(Counter(x["tail_status"] for x in audits)),
        journals_with_confirmed_baseline_tail_gap=sum(x["confirmed_gap_at_baseline"] == "yes" for x in audits),
        source_records_unique_this_round=len(screened), matched_old_records=sum(x["old_match"] for x in screened),
        net_new_records=len(net), current_chinese_records=16184 + len(net),
        new_records_with_abstract=sum(x["abstract_available"] for x in net), increment_candidate_counts=dict(Counter(x["tier"] for x in candidates)),
        increment_triage_counts=dict(Counter(x["tier"] for x in net)),
        current_formal_core=79, no_new_core_inclusion=True,
        source_closure_boundary="原17/20来源闭合保留为1011fa5基线，不转换为20刊实际出版末端闭合。")
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# 中文20刊末端与补尾对账", "", "2026-11-29。所有20刊均有新鲜入口处置；19刊取得可核公开来源的可见末期证据，新闻记者的现行出版末期未核。可见末期只是下限，不证明没有更晚期或首发。", "",
             f"本轮来源去重记录{len(screened)}条，扣除旧集合重遇后净新增{len(net)}条；均有题名／可用摘要初筛处置。原中文16,184条与新增量分开，当前累计{16184+len(net)}条。", "",
             "|刊物|原取得末期|本轮后取得末期|来源可核末期|状态|净新增|", "|---|---|---|---|---|---|"]
    for x in audits:
        lines.append("|" + "|".join(str(x[k]) for k in ["journal", "baseline_retrieved_last_issue", "retrieved_last_issue", "verified_available_last_issue", "tail_status", "added_records"]) + "|")
    lines += ["", "主要剩余：国际新闻界8—10期仅转载标题线索；科技与出版第9期跨源32条数量对齐，但单源分页／成员同口径未认证；新闻记者多数年期与现行末期未核；中国科技期刊研究补了2026八期但2022—2025仍缺。全部刊的首发全集均未认证。", "",
              "现代传播第10期16条来自实际查看两张主办方链接目录图，两个作者字形待核；不是文章摘要或全文阅读。新增候选独立保留，不扩张本轮固定AB22/C37，也不升级核心纳入。", "",
              "[20刊CSV](chinese_tail_audit.csv)｜[增量全部处置](added_records_screened.csv)｜[增量候选／边界](added_candidates.csv)｜[重建来源manifest](recovered_increment_sources.json)。"]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
