"""Fresh, bounded issue-tail source probes; raw pages stay outside Git."""
import concurrent.futures
import csv
import hashlib
import json
import re
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

SPRINT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
RAW = Path('C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/closing_tails')
RAW.mkdir(parents=True, exist_ok=True)


def fetch(task):
    identifier, label, url = task
    path = RAW / (identifier + '.html')
    errors = []
    for attempt in range(2):
        try:
            response = requests.get(url, timeout=13, headers={'User-Agent': 'Mozilla/5.0 (academic issue-index check)'})
            response.raise_for_status()
            path.write_bytes(response.content)
            soup = BeautifulSoup(response.content, 'html.parser')
            return {'probe_id': identifier, 'label': label, 'url': url, 'final_url': response.url,
                    'status': response.status_code, 'raw_path': str(path),
                    'sha256': hashlib.sha256(response.content).hexdigest(), 'bytes': len(response.content),
                    'title': soup.title.get_text(' ', strip=True) if soup.title else '',
                    'portal_issues': sorted(set(re.findall(r"guokanTurnPageList\(\s*'2026'\s*,\s*'([^']+)'", str(soup)))),
                    'year_issue_contexts': list(dict.fromkeys(re.findall(r'.{0,35}2026.{0,45}', soup.get_text(' ', strip=True))))[:60],
                    'links_2026': [{'text': a.get_text(' ',strip=True), 'href': a['href']} for a in soup.select('a[href]')
                                   if '2026' in (a.get_text(' ',strip=True) + a['href'])][:100],
                    'attempts': attempt + 1, 'retrieved_date': '2026-11-29'}
        except Exception as exc:
            errors.append(type(exc).__name__ + ': ' + str(exc)[:180])
            time.sleep(.15)
    return {'probe_id': identifier, 'label': label, 'url': url, 'status': 'failed', 'errors': errors,
            'retrieved_date': '2026-11-29'}


def main():
    with (SPRINT / 'chinese/coverage.csv').open(encoding='utf-8-sig') as handle:
        journals = list(csv.DictReader(handle))
    tasks = []
    for row in journals:
        url = row['source_url']
        if row['venue_id'] == 'CNJ013': url = 'https://www.xinwenjizhe.cn/'
        if row['venue_id'] == 'CNJ020': url = 'https://www.cjstp.cn/CN/archive_by_issues'
        if 'ncpssd.cn' in url: url += '&years=2026'
        tasks.append((row['venue_id'] + '_baseline', row['journal_title'], url))
    tasks += [
        ('CNJ011_publisher', '现代传播主办方', 'https://periodical.cuc.edu.cn/_s156/main.psp'),
        ('CNJ007_current', '国际新闻界当期', 'http://cjjc.ruc.edu.cn/CN/current'),
        ('CNJ007_top', '国际新闻界官方浏览榜', 'http://cjjc.ruc.edu.cn/CN/article/showBrowseTopList.do'),
        ('CNJ004_publisher', '出版科学官网', 'http://cbkx.whu.edu.cn/'),
        ('CNJ019_vip', '中国出版维普目录', 'https://www.cqvip.com/journal/97201X/97201X'),
        ('CNJ012_vip', '新闻大学维普目录', 'https://www.cqvip.com/journal/80902X/80902X'),
        ('CNJ010_publisher', '现代出版主办方', 'https://periodical.cuc.edu.cn/8283/list.htm'),
        ('CNJ002_publisher', '编辑之友', 'http://bjzy.sxpmg.com/'),
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(fetch, tasks))
    (OUT / 'tail_source_probes.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
    for row in results:
        print(row['probe_id'], row['status'], row.get('title'), row.get('portal_issues'), str(row.get('year_issue_contexts', []))[:280], flush=True)


if __name__ == '__main__':
    main()
