"""Build a linked breadth candidate view and journal longlist without changing inclusion."""
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

SPRINT = Path(__file__).resolve().parents[1]
REVIEW = SPRINT.parent


def read_csv(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def norm(value):
    value = str(value).casefold().replace("&", "and")
    value = re.sub(r"^the\s+", "", value)
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", value)


def doi(value):
    return str(value or "").lower().removeprefix("https://doi.org/").strip()


def main():
    master = read_csv(REVIEW / "data/literature_master.csv")
    master_doi = {doi(x["doi"]): x["record_id"] for x in master if x["doi"]}
    master_title = {norm(x["title"]): x["record_id"] for x in master}
    master_by_id = {x["record_id"]: x for x in master}
    roster = json.loads((SPRINT / "ssci_universe_jcr2025_2026.json").read_text(encoding="utf-8"))["journals"]
    cn_roster = json.loads((SPRINT / "cssci_screening.json").read_text(encoding="utf-8"))["journals"]
    roster_titles = {norm(x["title"]): x for x in roster}
    roster_issns = {x["issn"]: x["title"] for x in roster}
    cn_titles = {norm(x["title"]): x for x in cn_roster}
    pool = {}

    def add(title, venue, year, identifier, url, category, evidence, reason, source_id, review_status):
        key = "doi:" + doi(identifier) if identifier else "title:" + norm(title)
        matched = master_doi.get(doi(identifier), "") or master_title.get(norm(title), "")
        if key not in pool:
            title_match = next((k for k, v in pool.items() if norm(v["title"]) == norm(title)), None)
            if title_match:
                key = title_match
        if key in pool:
            old = pool[key]
            old["source_ids"] = ";".join(dict.fromkeys((old["source_ids"] + ";" + source_id).split(";")))
            if evidence and evidence not in old["evidence_level"].split(";"):
                old["evidence_level"] += ";" + evidence
            if url and not old["source_url"]:
                old["source_url"] = url
            if identifier and not old["doi"]:
                old["doi"] = doi(identifier)
            if matched and not old["existing_master_id"]:
                old["existing_master_id"] = matched
                old["pool_status"] = "existing_master_reused"
            if "semantic" in review_status and "automated" not in review_status:
                old["tier"] = category
                old["screening_basis"] = review_status
                old["reason"] = reason
            return
        pool[key] = dict(title=title, journal=venue, year=year, doi=doi(identifier), source_url=url,
                         tier=category, evidence_level=evidence, reason=reason, source_ids=source_id,
                         screening_basis=review_status, existing_master_id=matched,
                         pool_status="existing_master_reused" if matched else "new_breadth_candidate_not_included")

    discovery = json.loads((SPRINT / "discovery_queue.json").read_text(encoding="utf-8"))["records"]
    for x in discovery:
        cat = x["classification"]
        if cat in {"direct_rule_abm", "abm_method_primer"}:
            tier = "A"
        elif "synthetic" in cat:
            tier = "B"
        elif any(term in cat for term in ["audit", "robot", "workflow", "counterfactual_model_pending"]):
            tier = "D"
        else:
            tier = "C"
        urls = x.get("source_urls", [])
        add(x["title"], x["venue"], x.get("window_year") or x.get("source_year"), x.get("doi"),
            urls[0] if urls else "", tier, x.get("evidence_level", "metadata"), x.get("relevance", ""),
            x["queue_id"], "prior_public_pass_candidate")

    # Semantic review file, where present, takes precedence over rule-only candidates.
    candidates_path = SPRINT / "screening/crossref_method_candidates.csv"
    semantic_paths = [SPRINT / "screening/semantic_review.csv", SPRINT / "screening/crossref_candidates_reviewed.csv"]
    for path in [candidates_path] + [x for x in semantic_paths if x.exists()]:
        for x in read_csv(path):
            tier = x.get("semantic_category") or x.get("final_category") or x.get("triage_category", "U")
            status = x.get("semantic_review_status", "automated_rule_triage_only")
            if tier not in {"A", "B", "C", "D"}:
                continue
            canonical = x.get("canonical_issns", "").split(";")[0]
            journal_name = roster_issns.get(canonical, x.get("venue", x.get("journal", "")))
            add(x["title"], journal_name, x.get("year", ""), x.get("doi", ""),
                x.get("source_url", ""), tier, x.get("evidence_level", "metadata"),
                x.get("semantic_reason") or x.get("review_reason") or x.get("rationale", ""),
                x.get("screen_id", ""), status)

    for x in read_csv(SPRINT / "chinese/candidates.csv"):
        add(x["title"], x.get("journal", x.get("journal_title", "")), x.get("year", ""), x.get("doi", ""),
            x.get("url", x.get("source_url", "")), x.get("tier", "C"), x.get("evidence_level", "title_metadata_only"),
            x.get("reason", ""), x.get("candidate_id") or x.get("screen_id") or x.get("venue_id", "CN"),
            x.get("screening_basis", "chinese_title_available_abstract_triage"))

    fields = ["pool_id", "title", "journal", "year", "doi", "source_url", "tier", "evidence_level", "reason",
              "source_ids", "screening_basis", "existing_master_id", "pool_status"]
    rows = sorted(pool.values(), key=lambda x: (x["tier"], norm(x["journal"]), norm(x["title"])))
    for x in rows:
        identity = "doi:" + x["doi"] if x["doi"] else "title:" + norm(x["title"])
        x["pool_id"] = "BREADTH-" + hashlib.sha256(identity.encode("utf-8")).hexdigest()[:12]
    assert len({x["pool_id"] for x in rows}) == len(rows)
    write_csv(REVIEW / "data/method_breadth_candidates_2026-11-29.csv", rows, fields)

    grouped = defaultdict(list)
    for x in rows:
        reviewed = ("agent_semantic_review" in x["screening_basis"] or
                    x["screening_basis"] == "prior_public_pass_candidate")
        if x["tier"] in {"A", "B", "C"} and reviewed:
            grouped[norm(x["journal"])].append(x)
    venue_map = read_csv(REVIEW / "data/method_venue_map.csv")
    journals = {norm(x["venue"]): x for x in venue_map if x["venue_type"] == "journal" and x["record_ids"]}
    for x in master:
        key = norm(x["venue"])
        reused_method_journal = (x["screening_status"] == "included" and
                                 x["document_type"] in {"journal_article", "review"} and
                                 x["method_relevance_tier"] in {"method_core", "method_validation", "direct_comparator"})
        if (key in roster_titles or reused_method_journal) and x["screening_status"] != "excluded":
            display_name = roster_titles[key]["title"] if key in roster_titles else x["venue"]
            journals.setdefault(key, dict(venue=display_name, record_ids="", venue_id="existing_master"))
            old_ids = journals[key].get("record_ids", "").split(";")
            journals[key]["record_ids"] = ";".join(dict.fromkeys(y for y in old_ids + [x["record_id"]] if y))
    for key, values in grouped.items():
        journals.setdefault(key, dict(venue=values[0]["journal"], record_ids="", venue_id="breadth_discovery"))

    priority = {
        norm("Journal of Artificial Societies and Social Simulation"): "直接社会模拟共同体；优先呈现受控机制、主体互动和替代解释。",
        norm("Computational Communication Research"): "传播计算与生成式模拟先例接近；突出身份显著性与网络互动的传播贡献。",
        norm("EPJ Data Science"): "已有操作效度先例；需社会系统洞见，真实经验锚定仍是当前稿缺口。",
        norm("Computational and Mathematical Organization Theory"): "主体、组织与网络机制贴近；需要明确集体过程或建模贡献。",
        norm("Communication Methods and Measures"): "适合方法评价路径；当前应用稿需另形成可检验方法贡献。",
        norm("Human Communication Research"): "已有形式／模拟先例；需扎实传播理论问题，不能仅报告LLM群体曲线。",
        norm("Journal of Communication"): "已有形式模型及AI效度论文；跨传播领域的理论贡献门槛需单独判断。",
        norm("Information, Communication & Society"): "新发现网络与回音室ABM先例；需社会机制与平台语境贡献。",
        norm("International Journal of Business Communication"): "新发现ABM primer；只有明确组织／商业传播问题才适配当前稿。",
        norm("Communication Research"): "新发现ABM与私人态度／公开意见模型；优先检视对理论检验的实际要求。",
        norm("国际新闻界"): "中文新传已有疫情信息ABM及演化博弈仿真先例；须突出身份与网络互动的传播理论贡献。",
        norm("新闻与传播评论"): "已有集体把关主体模型及合成参与者效度研究；分别评估当前应用稿和后续方法稿。",
    }
    human_notes = {
        "JASSS": "存在风格化、规则、生成式及经验模型；不能据单篇推导统一真人要求。",
        "CCR": "EN04有定性真实网络参照；正式正文未齐，尚不能据此决定当前稿验证需求。",
        "EPJDS": "M006有真实社区多维比较及偏离；支持评价设计，不等于通用人类替代。",
        "JOC": "M049含真人对照；本轮JoC形式模型先例的经验角色需与当前稿具体主张区分。",
        "PAN": "R017讨论合成人类调查替代风险；对现实代表性主张需要相应经验效标。",
    }
    out = []
    for key, old in sorted(journals.items(), key=lambda z: (z[0] not in priority, z[0])):
        new = grouped.get(key, [])
        old_ids = [x for x in old.get("record_ids", "").split(";") if x]
        examples = [master_by_id[x] for x in old_ids if x in master_by_id]
        real_cases = [x["record_id"] + " [" + x["method_type"] + "]: " + x["title"] for x in examples[:3]]
        real_cases += [x["pool_id"] + ": " + x["title"] for x in new[:4]]
        if not real_cases:
            continue
        direct = any(x["tier"] == "A" for x in new)
        support = any(x["tier"] == "B" for x in new)
        if key in priority or direct:
            fit = "高（方法层）；投稿适配仍有条件"
        elif support or any(x["method_relevance_tier"] != "peripheral" for x in examples):
            fit = "中；依具体方法主张"
        else:
            fit = "低／邻近方法背景"
        identity = "固定93刊SSCI Communication；JCR2025／2026-06快照" if key in roster_titles else (
            "固定20刊CSSCI来源；2025—2026目录镜像" if key in cn_titles else
            "固定113刊之外的方法／跨学科载体；索引身份以旧表证据及待核项为准")
        links = [x["official_url"] for x in examples[:3] if x["official_url"]] + [x["source_url"] for x in new[:4] if x["source_url"]]
        if support:
            default_human_note = "有合成参与者／回应效度候选；真人参照、代表性及效标细节按对应记录，本轮未核期刊统一硬要求。"
        elif direct:
            default_human_note = "有直接模拟／ABM方法候选；真人资料、校准与外部验证的具体角色尚未查清，不据先例豁免本稿验证。"
        else:
            default_human_note = "正文／摘要先例的经验资料角色见对应记录；本轮未查清统一真人资料或验证硬要求。"
        out.append(dict(journal=old["venue"], directory_identity=identity, method_fit=fit,
                        priority_for_further_assessment="yes" if key in priority else "no",
                        precedent_role="直接模拟候选" if direct else ("合成参与者／效度候选" if support else ("既有方法／应用先例及邻近背景，角色见各记录" if examples else "邻近形式模型／方法背景；非直接社会模拟证明")),
                        actual_precedents=" | ".join(real_cases), evidence_urls=";".join(dict.fromkeys(links)),
                        evidence_level="复用旧卡／题录；新增候选以题名／可用摘要为主，未新增全文纳入",
                        current_manuscript_fit=priority.get(key, old.get("current_paper_judgment", "本轮仅确认方法先例；当前身份2×网络3稿主题匹配待评")),
                        human_calibration_validation_evidence=human_notes.get(old.get("venue_id"), default_human_note),
                        unknowns="正式投稿适配、所需经验桥梁及现行完整指南未定；有先例不等于可免验证或保证接收",
                        prior_evidence_ids=";".join(old_ids), breadth_pool_ids=";".join(x["pool_id"] for x in new)))
    write_csv(SPRINT / "method_journal_longlist.csv", out, list(out[0]) if out else [])
    print(json.dumps(dict(candidate_pool=len(rows), longlist=len(out), priority=sum(x["priority_for_further_assessment"] == "yes" for x in out)), ensure_ascii=False))


if __name__ == "__main__":
    main()
