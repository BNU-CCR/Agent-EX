"""Read four discovered publisher-group reposted TOCs; never claim full archive."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import requests
from bs4 import BeautifulSoup

ROOT = Path(r"C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese_extra")
OUT = Path(__file__).resolve().parent
ISSUES = [(6, "4006627"), (7, "4027958"), (8, "4047680"), (9, "4071373")]


def fetch(task):
    issue, source_id = task
    url = "https://www.jfdaily.com/sgh/detail?id=" + source_id
    meta = {"venue_id": "CNJ013", "journal": "新闻记者", "year": 2026, "issue": issue, "url": url}
    records = []
    try:
        response = requests.get(url, timeout=18)
        meta["status"] = response.status_code
        response.raise_for_status()
        response.encoding = response.apparent_encoding
        path = ROOT / ("CNJ013_2026_" + str(issue) + ".html")
        path.write_text(response.text, encoding="utf-8")
        meta.update(raw_path=str(path), sha256=hashlib.sha256(response.content).hexdigest(), bytes=len(response.content))
        soup = BeautifulSoup(response.text, "html.parser")
        content = soup.select_one(".newscontents")
        lines = [x.get_text(" ", strip=True) for x in content.find_all("p") if x.get_text(" ", strip=True)] if content else []
        previous = []
        for text in lines:
            if re.match(r"^[／/]", text):
                if previous:
                    if previous[-1].startswith(("—", "-")) and len(previous) > 1:
                        title = previous[-2] + previous[-1]
                    else:
                        title = previous[-1]
                    records.append({"venue_id": "CNJ013", "journal": "新闻记者", "title": title,
                                    "year": "2026", "issue": str(issue), "url": url + "#title=" + str(len(records) + 1),
                                    "authors": text.lstrip("/／").strip(), "abstract": "", "source_toc_url": url,
                                    "scope_note": "Discovered publisher-group reposted TOC only; not a complete journal/year archive"})
                previous = []
            else:
                previous.append(text)
        meta["records_retrieved"] = len(records)
        meta["page_text_lines"] = lines
        meta["retrieved_toc_page_screenable"] = bool(records)
    except Exception as exc:
        meta["error"] = repr(exc)
    return meta, records


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        result = list(pool.map(fetch, ISSUES))
    (OUT / "journalist_partial_issue_manifest.json").write_text(json.dumps([a for a, b in result], ensure_ascii=False, indent=2), encoding="utf-8")
    records = [record for meta, rows in result for record in rows]
    (ROOT / "journalist_partial_records.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in records), encoding="utf-8")
    print("partial issues", len(result), "records", len(records))
