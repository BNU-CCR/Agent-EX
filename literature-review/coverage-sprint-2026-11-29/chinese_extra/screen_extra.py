"""Title-first screen of acquired records, keeping missing abstracts explicit."""
import collections
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import parse_qs, urlparse

OUT = Path(__file__).resolve().parent
SPRINT = OUT.parent
RAW = Path(r"C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese_extra")


def norm(text):
    return "".join(x for x in unicodedata.normalize("NFKC", text).casefold() if x.isalnum())


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows({field: row.get(field, "") for field in fields} for row in rows)


def classify(title):
    if re.search(r"ABM|主体建模|基于主体|多智能体|多主体|社会仿真|人工社会", title, re.I):
        return "A", "题名明确主体建模或ABM；候选，未读摘要／全文"
    if re.search(r"大语言模型模拟民意|合成被试|虚拟被试|硅基被试|复刻.*实验", title):
        return "B", "题名显示LLM模拟或合成参与者评价；方法支持候选，待摘要"
    if re.search(r"算法审计|虚拟代理|人机互动|模拟新闻平台|AI腹语", title):
        return "D", "算法／平台／人机实验边界；不作内生人工社会证据"
    if re.search(r"生成式螺旋|理解生成式AI|生成式人工智能的价值对齐比较|计算传播学|系统动力学|演化博弈|计算模型|数学模型|形式模型", title):
        return "C", "形式／生成式方法背景或评价近邻；与直接社会模拟的距离待摘要"
    return "U", "题名未出现目标方法线索；缺摘要仍待查，不是已证实无关"


def main():
    master = list(csv.DictReader((SPRINT.parent / "data/literature_master.csv").open(encoding="utf-8-sig")))
    master_titles = {norm(x["title"]): x["record_id"] for x in master}
    queue = json.loads((SPRINT / "discovery_queue.json").read_text(encoding="utf-8"))["records"]
    queue_titles = {norm(x["title"]): x["queue_id"] for x in queue}
    before = []
    for name in ["nssd_records.jsonl", "journalist_partial_records.jsonl"]:
        path = RAW / name
        before.extend(json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
    unique = {}
    for record in before:
        source_id = parse_qs(urlparse(record["url"]).query).get("id", [""])[0] if "ncpssd.cn" in record["url"] else ""
        key = record["venue_id"] + ":" + (source_id or norm(record["title"]))
        if key not in unique:
            unique[key] = record.copy()
            if source_id:
                unique[key]["url"] = "https://m.ncpssd.cn/Literature/articleinfo?id=" + source_id + "&type=journalArticle&nav=1&langType=1"
            unique[key]["source_article_id"] = source_id
    records = list(unique.values())
    records.sort(key=lambda x: (x["venue_id"], x["year"], int(x["issue"]), x["title"]))
    rows = []
    for i, x in enumerate(records, 1):
        category, reason = classify(x["title"])
        title = norm(x["title"])
        x.update(candidate_id=f"CNEXTRA-20261129-{i:04d}", doi="", category=category,
                 method_category={"A": "agent_based_or_direct_simulation", "B": "synthetic_participant_or_validity", "C": "formal_or_method_background", "D": "boundary", "U": "pending_absent_abstract"}[category],
                 evidence_level="metadata_only", relevance=reason, existing_master_id=master_titles.get(title, ""),
                 existing_discovery_queue_id=queue_titles.get(title, ""), abstract_missing=True,
                 dedup_status="existing_master" if title in master_titles else ("existing_discovery_queue" if title in queue_titles else "new_candidate"),
                 screening_status="title_rule_negative" if category == "U" else "title_screen_completed_abstract_pending", date_status="journal_issue_year_in_window_first_online_pending")
        rows.append(x)
    fields = ["candidate_id", "venue_id", "journal", "title", "year", "issue", "doi", "url", "authors", "evidence_level", "category", "method_category", "relevance", "existing_master_id", "existing_discovery_queue_id", "dedup_status", "abstract_missing", "screening_status", "date_status", "source_toc_url", "source_article_id"]
    write_csv(OUT / "records_screened.csv", rows, fields)
    candidates = [x for x in rows if x["category"] in {"A", "B", "C", "D"}]
    write_csv(OUT / "method_candidates.csv", candidates, fields)
    (RAW / "records_unique.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in records), encoding="utf-8")
    year_manifest = json.loads((OUT / "nssd_year_manifest.json").read_text(encoding="utf-8"))
    issue_manifest = json.loads((OUT / "nssd_issue_manifest.json").read_text(encoding="utf-8"))
    news_uni = [x for x in rows if x["venue_id"] == "CNJ012"]
    journalist = [x for x in rows if x["venue_id"] == "CNJ013"]
    coverage = [
        {"venue_id": "CNJ012", "journal_title": "新闻大学", "source_scope": "NSSD gch80902X, all issue IDs returned for 2022-2026; latest returned2026#7; not complete publisher archive", "records_retrieved": len(news_uni), "records_screened": len(news_uni), "missing_abstract": len(news_uni), "source_result_set_complete": all(x.get("complete") for x in issue_manifest) and len(issue_manifest) == sum(x["issues_returned"] for x in year_manifest), "retrieved_records_screened": True, "raw_path": str(RAW / "records_unique.jsonl"), "blocked_segment": "NSSD currently exposes 2026#1-7 only; subsequent publisher issues/online-first unverified. Two tested article-detail URLs returned generic/login shell, so abstracts remain missing."},
        {"venue_id": "CNJ013", "journal_title": "新闻记者", "source_scope": "Four discovered publisher-group reposted TOCs:2026#6-9 only", "records_retrieved": len(journalist), "records_screened": len(journalist), "missing_abstract": len(journalist), "source_result_set_complete": False, "retrieved_records_screened": True, "raw_path": str(RAW / "journalist_partial_records.jsonl"), "blocked_segment": "Official xinwenjizhe.cn HTTP502/HTTPSreset; CQVIP search412; stable NSSD gch not found.2022-2025 and2026#1-5,#10+ and online-first not covered."},
        {"venue_id": "CNJ020", "journal_title": "中国科技期刊研究", "source_scope": "Official archive and alternate metadata access attempted; no new closed title set", "records_retrieved": 0, "records_screened": 0, "missing_abstract": 0, "source_result_set_complete": False, "retrieved_records_screened": False, "raw_path": str(RAW / "CNJ020_nssd_entry.html"), "blocked_segment": "cjstp.cn official archive HTTP502/HTTPS proxy errors; Crossref journal1001-7143 returns404; NSSD97176X returns generic homepage, not journal.2022-2026 all issue sets unresolved; existing discovery queue candidate retained separately."}
    ]
    write_csv(OUT / "coverage.csv", coverage, list(coverage[0]))
    summary = {"raw_url_records": len(before), "deduplicated_records": len(rows), "within_collection_duplicate_urls_removed": len(before) - len(rows),
               "unique_by_journal": dict(collections.Counter(x["journal"] for x in rows)), "categories": dict(collections.Counter(x["category"] for x in rows)),
               "method_candidate_rows": len(candidates), "new_AB_candidates": [{k: x[k] for k in ["candidate_id", "title", "year", "category", "url"]} for x in candidates if x["category"] in ["A", "B"] and x["dedup_status"] == "new_candidate"],
               "source_sets_complete": sum(bool(x["source_result_set_complete"]) for x in coverage), "full_publisher_archives_complete": 0,
               "missing_abstracts": len(rows), "dedup_rule": "NSSD article id across query variants, then normalized-title within journal for reposted TOCs",
               "source_limit": "Title-first screen; U/pending_absent_abstract retains title_rule_negative as substatus. No-cue records with missing abstracts are not E/irrelevant exclusions. No fulltext reading or model audit.",
               "records_csv_sha256": hashlib.sha256((OUT / "records_screened.csv").read_bytes()).hexdigest()}
    (OUT / "screening_manifest.json").write_text(json.dumps({"as_of": "2026-11-29", "summary": summary, "coverage": coverage}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
