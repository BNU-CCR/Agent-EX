"""Join independently produced acquisition/screening evidence into 113 fixed rows."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def truth(value):
    return value is True or str(value).lower() in {"true", "yes", "1"}


def main():
    roster = json.loads((ROOT / "ssci_universe_jcr2025_2026.json").read_text(encoding="utf-8"))["journals"]
    cn_roster = json.loads((ROOT / "cssci_screening.json").read_text(encoding="utf-8"))["journals"]
    acquisition = json.loads((ROOT / "acquisition/english_union_manifest.json").read_text(encoding="utf-8"))
    acquired = {x["primary_issn"]: x for x in acquisition["journals"]}
    screened = {x["canonical_issn"]: x for x in read_csv(ROOT / "screening/english_screening_by_journal.csv")}
    cn = {x.get("venue_id", x.get("journal_title", "")): x for x in read_csv(ROOT / "chinese/coverage.csv")}
    rows = []
    for i, journal in enumerate(roster, 1):
        a = acquired[journal["issn"]]
        b = screened.get(journal["issn"], {})
        taken = int(a["union_records"])
        n_screened = int(b.get("records_title_screened", 0))
        screen_complete = bool(b) and n_screened == taken
        rows.append(dict(coverage_id=f"EN-{i:03d}", journal=journal["title"], language="en",
                         directory_identity="JCR2025 released 2026-06; fixed 93 SSCI Communication snapshot",
                         issn=journal["issn"], eissn=journal.get("eissn", ""), roster_verified=True,
                         public_pass_done=True, source="Crossref public API; all roster-listed ISSN aliases",
                         year_start=2022, date_end="2026-11-29", collection_scope="all_current_registered_metadata; not all publisher publications",
                         source_result_set_complete=a["source_result_set_complete"],
                         retrieved_records=taken, title_records_screened=n_screened,
                         usable_abstracts=a.get("abstracts_text_usable", a["abstracts_available"]),
                         missing_abstracts=a.get("abstracts_text_missing", a["abstracts_missing"]),
                         retrieved_records_screened=screen_complete,
                         screening_basis="automated title/available-abstract triage; selected method hits semantically reviewed; missing abstracts pending",
                         missing_segment="Crossref-unregistered/unlinked records outside source; missing abstract rows individually logged",
                         blocked=False, raw_file=a["raw_union_file"],
                         evidence_file="acquisition/english_union_manifest.json;screening/english_screening_by_journal.csv",
                         notes="Endpoint completion and screening completion are separate; no human full-corpus review or WoS coverage claimed"))
    for journal in cn_roster:
        a = cn.get(journal["venue_id"], cn.get(journal["title"], {}))
        rows.append(dict(coverage_id=journal["venue_id"], journal=journal["title"], language="zh",
                         directory_identity="CSSCI2025-2026 source journals; fixed 20 subject roster; original-document university mirror",
                         issn=a.get("issn", journal.get("issn", "")), eissn=a.get("eissn", ""),
                         roster_verified=True, public_pass_done=True,
                         source=a.get("source", a.get("source_url", "public discovery only; source acquisition pending")),
                         year_start=2022, date_end="2026-11-29",
                         collection_scope=a.get("source_scope", a.get("collection_scope", "not_yet_closed")),
                         source_result_set_complete=truth(a.get("source_result_set_complete", False)),
                         retrieved_records=a.get("records_retrieved", a.get("retrieved_records", 0)),
                         title_records_screened=a.get("records_screened", a.get("title_records_screened", 0)),
                         usable_abstracts=a.get("usable_abstracts", a.get("with_abstract", "")),
                         missing_abstracts=a.get("missing_abstract", a.get("missing_abstracts", "")),
                         retrieved_records_screened=truth(a.get("retrieved_records_screened", False)),
                         screening_basis=a.get("screening_basis", "prior public queries; complete new source set not certified"),
                         missing_segment=a.get("blocked_segment", a.get("gap", "new source ledger still in progress")),
                         blocked=truth(a.get("blocked", not a)), raw_file=a.get("raw_path", ""),
                         evidence_file="chinese/coverage.csv;chinese/portal_issue_manifest.json;cssci_screening.json",
                         notes=a.get("notes", "No source-result or abstract completion inferred from prior public pass")))
    assert len(rows) == 113 and len({x["coverage_id"] for x in rows}) == 113
    with (ROOT / "coverage_113_current.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {}
    for language in ["en", "zh"]:
        group = [x for x in rows if x["language"] == language]
        summary[language] = dict(journals=len(group), roster_verified=sum(x["roster_verified"] for x in group),
                                 public_pass_done=sum(x["public_pass_done"] for x in group),
                                 source_result_sets_complete=sum(truth(x["source_result_set_complete"]) for x in group),
                                 retrieved_sets_triaged=sum(truth(x["retrieved_records_screened"]) for x in group),
                                 blocked=sum(truth(x["blocked"]) for x in group),
                                 retrieved_records=sum(int(x["retrieved_records"] or 0) for x in group),
                                 title_records_triaged=sum(int(x["title_records_screened"] or 0) for x in group))
    (ROOT / "breadth_coverage_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
