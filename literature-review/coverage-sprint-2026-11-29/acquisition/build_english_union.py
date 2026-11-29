#!/usr/bin/env python3
"""Merge completed primary/electronic ISSN Crossref snapshots, preserving provenance.

Raw records and abstracts remain outside Git. This is metadata collection only,
not a claim of whole-journal coverage beyond the requested Crossref set.
"""
import argparse
import csv
import datetime as dt
import hashlib
import html
import json
import re
from pathlib import Path


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-root", required=True)
    parser.add_argument("--universe", default=str(here.parent / "ssci_universe_jcr2025_2026.json"))
    args = parser.parse_args()
    raw = Path(args.raw_root)
    out = raw / "union"
    out.mkdir(exist_ok=True)
    universe_path = Path(args.universe)
    universe = read_json(universe_path)
    source_manifest = read_json(raw / "manifest.json")
    endpoints = {x["issn"]: x for x in source_manifest.get("journals", [])}
    rows = []
    all_dois = set()
    for journal in universe["journals"]:
        aliases = list(dict.fromkeys(x for x in [journal["issn"], journal.get("eissn")] if x and x != "N/A"))
        records = {}
        evidence = []
        primary_keys = set()
        issues = []
        for alias in aliases:
            state = endpoints.get(alias, {})
            path = raw / "journals" / (alias + ".jsonl")
            info = {"issn": alias, "status": state.get("status", "not_started"),
                    "records_saved": state.get("records_saved", 0),
                    "total_results_initial": state.get("total_results_initial"),
                    "total_results_final": state.get("total_results_final"),
                    "pages": len(state.get("pages", [])),
                    "endpoint": state.get("endpoint", "https://api.crossref.org/journals/" + alias + "/works"),
                    "prior_endpoint_error": state.get("prior_endpoint_error"),
                    "data_file": str(path), "raw_sha256": None}
            if path.exists():
                body = path.read_bytes()
                info["raw_sha256"] = hashlib.sha256(body).hexdigest()
                file_rows = [json.loads(line) for line in body.splitlines() if line.strip()]
                info["actual_rows"] = len(file_rows)
                info["file_matches_checkpoint"] = len(body) == state.get("data_bytes") and len(file_rows) == state.get("records_saved")
                if not info["file_matches_checkpoint"]:
                    issues.append(alias + ": checkpoint/file mismatch or still writing")
                for record in file_rows:
                    doi = str(record.get("DOI", "")).strip().lower()
                    key = doi or "nodoi:" + hashlib.sha256(json.dumps(record, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
                    if alias == journal["issn"]:
                        primary_keys.add(key)
                    if key not in records:
                        records[key] = {**record, "_retrieved_via_issns": [alias]}
                    else:
                        existing = records[key]
                        if alias not in existing["_retrieved_via_issns"]:
                            existing["_retrieved_via_issns"].append(alias)
                        for field, value in record.items():
                            if not existing.get(field) and value:
                                existing[field] = value
            else:
                info["actual_rows"] = 0
                info["file_matches_checkpoint"] = False
                issues.append(alias + ": raw file absent")
            if state.get("status") != "complete":
                issues.append(alias + ": " + state.get("status", "not_started") + ("; " + state.get("last_error", "") if state.get("last_error") else ""))
            evidence.append(info)
        path = out / (journal["issn"] + ".jsonl")
        body = "".join(json.dumps(records[key], ensure_ascii=False, separators=(",", ":")) + "\n" for key in sorted(records)).encode("utf-8")
        path.write_bytes(body)
        titles = sorted({title for record in records.values() for title in record.get("container-title", [])})
        n_abstract = sum(bool(str(record.get("abstract", "")).strip()) for record in records.values())
        n_usable = sum(bool(re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", str(record.get("abstract", "")))))) for record in records.values())
        complete = all(x["status"] == "complete" and x["file_matches_checkpoint"] and x["actual_rows"] == x["total_results_final"] for x in evidence)
        dois = {key for key in records if not key.startswith("nodoi:")}
        all_dois.update(dois)
        row = {"title": journal["title"], "primary_issn": journal["issn"],
               "electronic_issn": journal.get("eissn", ""), "queried_issns": ";".join(aliases),
               "alias_endpoint_count": len(aliases), "aliases_complete": sum(x["status"] == "complete" and x["file_matches_checkpoint"] for x in evidence),
               "primary_records": len(primary_keys), "alias_records_sum": sum(x["actual_rows"] for x in evidence),
               "union_records": len(records), "added_over_primary": len(set(records) - primary_keys),
               "within_journal_alias_duplicates_removed": sum(x["actual_rows"] for x in evidence) - len(records),
               "abstracts_available": n_abstract, "abstracts_missing": len(records) - n_abstract,
               "abstracts_text_usable": n_usable, "abstracts_text_missing": len(records) - n_usable,
               "source_result_set_complete": complete, "scope": "Crossref current records for all roster-listed ISSN aliases; publication-date filter 2022-01-01 to 2026-11-29; not all publisher or WoS records",
               "retrieved_records_screened": False, "low_count_flag": len(records) < 20,
               "raw_union_file": str(path), "raw_union_bytes": len(body), "raw_union_sha256": hashlib.sha256(body).hexdigest(),
               "crossref_container_titles": titles, "endpoint_evidence": evidence, "issues": issues}
        rows.append(row)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    summary = {"journals": len(rows), "source_sets_complete": sum(x["source_result_set_complete"] for x in rows),
               "incomplete_journals": sum(not x["source_result_set_complete"] for x in rows),
               "alias_endpoints": len(endpoints), "alias_endpoints_complete": sum(x["status"] == "complete" for x in endpoints.values()),
               "primary_records_sum": sum(x["primary_records"] for x in rows),
               "union_records_sum": sum(x["union_records"] for x in rows), "unique_dois_across_journals": len(all_dois),
               "added_over_primary_sum": sum(x["added_over_primary"] for x in rows),
               "abstracts_available_sum": sum(x["abstracts_available"] for x in rows),
               "abstracts_missing_sum": sum(x["abstracts_missing"] for x in rows),
               "abstracts_text_usable_sum": sum(x["abstracts_text_usable"] for x in rows),
               "abstracts_text_missing_sum": sum(x["abstracts_text_missing"] for x in rows),
               "low_count_journals": [x["title"] for x in rows if x["low_count_flag"]]}
    manifest = {"schema_version": "1.0", "updated_at": now, "roster_file": str(universe_path),
                "roster_sha256": hashlib.sha256(universe_path.read_bytes()).hexdigest(),
                "raw_root": str(raw), "endpoint_manifest_path": str(raw / "manifest.json"),
                "date_filter": source_manifest["filter"], "summary": summary, "journals": rows,
                "rules": ["DOI case-normalized and deduplicated within journal across ISSN aliases.",
                          "Missing fields filled from alias records; no new abstracts invented.",
                          "Source complete means each requested alias reached API cursor/count closure and the actual JSONL agrees with checkpoint.",
                          "Source collection completion does not certify missing DOI registrations, missing abstracts, publisher archive coverage or WoS coverage.",
                          "Raw snapshots stay outside Git; this manifest preserves counts, hashes and recovery paths."]}
    (here / "english_union_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fields = [k for k in rows[0] if k not in {"endpoint_evidence", "issues", "crossref_container_titles"}]
    with (here / "english_union_coverage.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields + ["issues"])
        writer.writeheader()
        for row in rows:
            writer.writerow({**{k: row[k] for k in fields}, "issues": "; ".join(row["issues"])})
    lines = ["# 英文纸本／电子ISSN并集采集", "", "更新：" + now, "", "|指标|值|", "|---|---:|"]
    lines.extend("|" + str(k) + "|" + str(value) + "|" for k, value in summary.items() if not isinstance(value, list))
    lines += ["", "仅代表固定93刊、2022-01-01至2026-11-29、所列全部ISSN别名的Crossref当前登记集合。不是所有期刊发表记录，不是WoS全量结果。缺摘要不能自动排除。", "", "|期刊|主ISSN数|并集数|新增|有摘要|缺摘要|别名闭合|", "|---|---:|---:|---:|---:|---:|---|"]
    lines.extend("|" + x["title"] + "|" + "|".join(str(x[k]) for k in ["primary_records", "union_records", "added_over_primary", "abstracts_available", "abstracts_missing", "source_result_set_complete"]) + "|" for x in rows)
    lines += ["", "异常低计数：" + ("；".join(summary["low_count_journals"]) or "无低于20条的期刊") + "。低计数是进一步核查信号，不是无论文或登记完整的证明。", "", "原始文件和摘要位于manifest记录的本地临时目录，不进入Git；在其他环境需依脚本重取并核对新快照，不凭本manifest假装原始数据已在本地。"]
    (here / "english_union_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
