"""One brief count/ID/link reconciliation for the closing delivery."""
import csv
import io
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPRINT = ROOT.parent
REVIEW = SPRINT.parent


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    audit = read(ROOT / "tails/chinese_tail_audit.csv")
    assert len(audit) == len({x["venue_id"] for x in audit}) == 20
    assert {x["venue_id"] for x in audit} == {f"CNJ{x:03d}" for x in range(1, 21)}
    increments = read(ROOT / "tails/added_records_screened.csv")
    assert len(increments) == len({x["increment_id"] for x in increments}) == 269
    added = [x for x in increments if x["net_added"] == "True"]
    assert len(added) == sum(int(x["added_records"]) for x in audit) == 259
    assert sum(x["venue_id"] == "CNJ020" for x in added) == 140
    assert sum(x["venue_id"] == "CNJ011" and x["issue"] == "10" for x in added) == 16
    joined = read(ROOT / "coverage_113_with_tails.csv")
    assert len(joined) == len({x["coverage_id"] for x in joined}) == 113
    assert sum(int(x["current_retrieved_records"]) for x in joined if x["language"] == "zh") == 16443
    assert sum(int(x["current_retrieved_records"]) for x in joined if x["language"] == "en") == 30469
    pool = read(REVIEW / "data/method_breadth_candidates_2026-11-29.csv")
    assert len(pool) == len({x["pool_id"] for x in pool}) == 219
    assert Counter(x["tier"] for x in pool) == dict(A=13, B=9, C=37, D=160)
    prior_text = subprocess.check_output(["git", "show", "1011fa5:literature-review/data/method_breadth_candidates_2026-11-29.csv"]).decode("utf-8-sig")
    prior = list(csv.DictReader(io.StringIO(prior_text)))
    by_id = {x["pool_id"]: x for x in pool}
    assert all(all(by_id[x["pool_id"]][k] == value for k, value in x.items()) for x in prior)
    evidence = read(ROOT / "method_evidence_59.csv")
    assert len(evidence) == 59
    assert sum(x["closing_map_eligible"] == "True" for x in evidence) == 43
    assert sum(x["closing_map_status"].startswith("pending") for x in evidence) == 6
    assert sum(x["closing_map_status"] == "background_only" for x in evidence) == 10
    priorities = read(ROOT / "journals/journal_priorities_by_use.csv")
    assert len(priorities) == len({x["journal"] for x in priorities}) == 13
    lookup = {x["journal"]: x for x in priorities}
    assert "Media and Communication" in lookup
    assert lookup["International Journal of Business Communication"]["use_group"] == "方法借鉴／主题条件路径"
    assert lookup["Communication Methods and Measures"]["use_group"] == "独立方法论文路径"
    longlist = read(SPRINT / "method_journal_longlist.csv")
    assert len(longlist) == 74
    assert sum(x["closing_priority_for_assessment"] == "yes" for x in longlist) == 13
    master = read(REVIEW / "data/literature_master.csv")
    assert len(master) == 241 and sum(x["screening_status"] == "included" for x in master) == 79
    assert subprocess.run(["git", "diff", "--quiet", "HEAD", "--", str(REVIEW / "data/literature_master.csv")]).returncode == 0
    for path in list(ROOT.rglob("*.md")) + [SPRINT / "REPORT_FOR_2026-11-30.md", SPRINT / "METHOD_JOURNAL_LONGLIST.md"]:
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if not link.startswith(("http:", "https:", "#")):
                assert (path.parent / link.split("#")[0]).exists(), (path, link)
    result = dict(as_of="2026-11-29", status="passed", audit_journals=20, joined_coverage=113,
                  increment_source_unique=269, old_matches=10, net_added=259, current_chinese=16443,
                  baseline_pool=219, baseline_tiers_preserved=True, method_rows=59,
                  map_materials_usable=43, pending=6, general_background=10, grouped_priority_journals=13,
                  formal_included_unchanged=79,
                  boundary="计数／ID／本地链接对账，不是独立人类双筛、出版／首发绝对查全或验证通过认证")
    (ROOT / "delivery_check.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
