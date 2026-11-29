#!/usr/bin/env python3
"""Use the public /works ISSN filter when a journal endpoint failed.

Only failed endpoints are retried. A zero-record alias does not prove absence
of journal publications; primary/electronic unions remain source-qualified.
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import time
import requests

FIELDS = "DOI,title,author,container-title,ISSN,published,published-online,published-print,issued,volume,issue,page,type,abstract,URL"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw-root", required=True)
    args = parser.parse_args()
    root = Path(args.raw_root)
    manifest_path = root / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    events = []
    for state in manifest["journals"]:
        if state["status"] == "complete":
            continue
        issn = state["issn"]
        prior_error = state.get("last_error")
        cursor = "*"
        rows = []
        pages = []
        try:
            while True:
                params = {"filter": "issn:" + issn + "," + manifest["filter"], "rows": 1000, "cursor": cursor, "select": FIELDS}
                last = None
                for attempt in range(3):
                    time.sleep(0.4 if not attempt else 2 ** attempt)
                    try:
                        response = requests.get("https://api.crossref.org/works", params=params, headers={"User-Agent": manifest["user_agent"], "Accept": "application/json"}, timeout=30)
                        event = {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "issn": issn,
                                 "url": response.url, "status_code": response.status_code, "attempt": attempt + 1,
                                 "response_bytes": len(response.content), "response_sha256": hashlib.sha256(response.content).hexdigest()}
                        events.append(event)
                        response.raise_for_status()
                        payload = response.json()
                        message = payload["message"]
                        if not isinstance(message, dict) or "items" not in message:
                            raise ValueError("Unexpected Crossref response")
                        event["total_results"] = message.get("total-results")
                        event["items_returned"] = len(message["items"])
                        break
                    except Exception as exc:
                        last = exc
                        events[-1]["error"] = type(exc).__name__ + ": " + str(exc)[:180]
                else:
                    raise last
                items = message["items"]
                rows.extend(items)
                pages.append({"page": len(pages) + 1, "items_returned": len(items), "total_results": message.get("total-results"), "source_url": response.url})
                if len(items) < 1000:
                    break
                cursor = message["next-cursor"]
            records = {}
            for record in rows:
                key = str(record.get("DOI", "")).lower().strip() or hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
                records[key] = record
            body = "".join(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n" for record in records.values()).encode()
            data_path = root / "journals" / (issn + ".jsonl")
            data_path.write_bytes(body)
            state.update({"status": "complete" if len(records) == message["total-results"] else "cursor_exhausted_count_mismatch",
                          "data_bytes": len(body), "pages": pages, "records_saved": len(records), "unique_doi": sum(bool(x.get("DOI")) for x in records.values()),
                          "records_without_doi": sum(not x.get("DOI") for x in records.values()),
                          "total_results_initial": pages[0]["total_results"], "total_results_final": message["total-results"],
                          "abstracts_available": sum(bool(x.get("abstract")) for x in records.values()),
                          "next_cursor": None, "endpoint": "https://api.crossref.org/works?filter=issn:" + issn,
                          "prior_endpoint_error": prior_error, "fallback_note": "Public works ISSN-filter cursor set; alias with zero records does not establish absence of journal papers.",
                          "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
            state.pop("last_error", None)
            (root / "checkpoints" / (issn + ".json")).write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
            print(issn, state["status"], state["records_saved"], flush=True)
        except Exception as exc:
            state["status"] = "failed"
            state["last_error"] = type(exc).__name__ + ": " + str(exc)[:250]
            print(issn, state["status"], state["last_error"], flush=True)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    manifest["updated_at"] = now
    manifest["fallback_events"] = events
    states = manifest["journals"]
    manifest["summary"].update({"journals_complete": sum(x["status"] == "complete" for x in states),
                                "journals_failed": sum(x["status"] == "failed" for x in states),
                                "journals_partial_or_pending": sum(x["status"] != "complete" for x in states),
                                "records_saved_sum": sum(x.get("records_saved", 0) for x in states),
                                "abstracts_available_sum": sum(x.get("abstracts_available", 0) for x in states)})
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    Path(__file__).with_name("alias_fallback_operations.json").write_text(json.dumps({"date": "2026-11-29", "operations": events}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
