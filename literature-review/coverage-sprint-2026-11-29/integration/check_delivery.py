"""One bounded structural reconciliation before committing the breadth delivery."""
import csv
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT.parent


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def normal(value):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]", "", str(value).casefold())


def main():
    coverage = read_csv(ROOT / "coverage_113_current.csv")
    assert len(coverage) == 113
    assert len({x["coverage_id"] for x in coverage}) == 113
    assert len({normal(x["journal"]) for x in coverage}) == 113
    assert sum(x["language"] == "en" for x in coverage) == 93
    assert sum(x["language"] == "zh" for x in coverage) == 20
    manifest = json.loads((ROOT / "acquisition/english_union_manifest.json").read_text(encoding="utf-8"))
    assert len(manifest["journals"]) == 93
    assert sum(x["alias_endpoint_count"] for x in manifest["journals"]) == 180
    for x in manifest["journals"]:
        assert x["source_result_set_complete"] and x["aliases_complete"] == x["alias_endpoint_count"]
        assert Path(x["raw_union_file"]).stat().st_size == x["raw_union_bytes"]
        for endpoint in x["endpoint_evidence"]:
            assert endpoint["records_saved"] == endpoint["total_results_final"]
    all_en = read_csv(ROOT / "screening/crossref_records_screened.csv")
    assert len(all_en) == 30469 == len({x["doi"] for x in all_en})
    assert sum(int(x["title_records_screened"]) for x in coverage if x["language"] == "en") == len(all_en)
    all_cn = read_csv(ROOT / "chinese/records_screened.csv")
    assert sum(int(x["title_records_screened"] or 0) for x in coverage if x["language"] == "zh") == len(all_cn)
    pool = read_csv(REVIEW / "data/method_breadth_candidates_2026-11-29.csv")
    assert len(pool) == len({x["pool_id"] for x in pool})
    identifiers = [x["doi"] for x in pool if x["doi"]]
    assert len(identifiers) == len(set(identifiers))
    assert len(pool) == len({normal(x["title"]) for x in pool})
    longlist = read_csv(ROOT / "method_journal_longlist.csv")
    assert len(longlist) == len({normal(x["journal"]) for x in longlist})
    assert all(x["actual_precedents"] for x in longlist)
    assert 8 <= sum(x["priority_for_further_assessment"] == "yes" for x in longlist) <= 12
    master = read_csv(REVIEW / "data/literature_master.csv")
    assert len(master) == 241
    assert sum(x["screening_status"] == "included" for x in master) == 79
    assert subprocess.run(["git", "diff", "--quiet", "HEAD", "--", str(REVIEW / "data/literature_master.csv")]).returncode == 0
    english_seeds = json.loads((ROOT / "screening/seed_checks.json").read_text(encoding="utf-8"))
    assert all(x["retrieved"] for x in english_seeds["checks"])
    cn_seed_titles = ["疫情信息怎样影响疫情演化：一个计算实验模型", "谁更像"]
    cn_seed_hits = {title: [x["pool_id"] for x in pool if normal(title) in normal(x["title"])] for title in cn_seed_titles}
    assert all(cn_seed_hits.values())
    result = dict(as_of="2026-11-29", coverage_rows=113, english_aliases=180,
                  english_screened=len(all_en), chinese_screened=len(all_cn),
                  candidate_pool=len(pool), longlist=len(longlist),
                  priority_journals=sum(x["priority_for_further_assessment"] == "yes" for x in longlist),
                  master_records=241, master_included=79, english_seeds_found=True,
                  chinese_seeds_in_integrated_pool=cn_seed_hits,
                  boundary="Structural reconciliation and seed retrieval only; no claim of full recall, human double screening, or all-source completeness",
                  status="passed")
    (ROOT / "delivery_check.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
