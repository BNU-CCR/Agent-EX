"""Collect only newly verified issue tails; never rewrite the baseline source sets."""
import concurrent.futures
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from probe_tail_sources import fetch, RAW, OUT, SPRINT


def cjjc(n):
    identifier=f'CNJ007_increment_{n}'
    meta=fetch((identifier,'国际新闻界2026候选期目',f'http://cjjc.ruc.edu.cn/CN/Y2026/V48/I{n}'))
    rows=[]
    if meta.get('status')==200:
        soup=BeautifulSoup(Path(meta['raw_path']).read_bytes(),'html.parser')
        text=soup.get_text(' ',strip=True)
        valid=bool(re.search(r'2026年\s*[,，]?\s*第48卷\s*[,，]?\s*第'+str(n)+r'期',text))
        publication=re.search(r'刊出日期[：:]\s*(\d{4}-\d\d-\d\d)',text)
        pubdate=publication.group(1) if publication else ''
        valid=valid and (not pubdate or pubdate<='2026-11-29')
        meta.update(venue_id='CNJ007',year='2026',issue=str(n),issue_identity_matches=valid,publication_date=pubdate)
        if valid:
            for box in soup.select('.article-l.article-w'):
                a=box.select_one('.j-title-1 a[href]'); auth=box.select_one('.j-author'); ab=box.select_one('.j-abstract')
                if a:
                    rows.append(dict(venue_id='CNJ007',journal='国际新闻界',title=a.get_text(' ',strip=True),year='2026',issue=str(n),url=urljoin(meta['url'],a['href']),authors=auth.get_text(' ',strip=True) if auth else '',abstract=ab.get_text(' ',strip=True) if ab else '',source_toc_url=meta['url']))
        meta['complete']=valid and bool(rows)
    else:meta['complete']=False
    meta['records_retrieved']=len(rows)
    return meta,rows


def vip_latest(name,venue_id,journal,issue,url):
    path=RAW/(name+'.state.json')
    state=json.loads(path.read_text(encoding='utf-8'))
    value=next(v for v in state['fetch'].values() if isinstance(v,dict) and 'catalog' in v)
    catalog=value['catalog']; rows=[]
    for group in catalog['records']:
        for item in group.get('children',[]):
            rows.append(dict(venue_id=venue_id,journal=journal,title=item['title'],year='2026',issue=str(issue),url='https://www.cqvip.com/doc/journal/'+item['id'],authors=';'.join(x['name'] for x in item.get('authorInfo',[])),abstract='',source_toc_url=url,source_record_id=item['id']))
    meta=dict(venue_id=venue_id,journal=journal,year='2026',issue=str(issue),url=url,source='CQVIP publicly embedded metadata',advertised_count=catalog['count'],retrieved_count=len(rows),complete=catalog['count']==len(rows),raw_path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    return meta,rows


def main():
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(cjjc,range(2,12)))
    for args in [('CNJ004_vip_extra','CNJ004','出版科学',5,'https://www.cqvip.com/journal/86642X/86642X'),('CNJ011_vip_extra','CNJ011','现代传播（中国传媒大学学报）',9,'https://www.cqvip.com/journal/84461A/84461A'),('CNJ019_vip_extra','CNJ019','中国出版',12,'https://www.cqvip.com/journal/97201X/97201X')]:
        results.append(vip_latest(*args))
    allrows=[row for meta,rows in results for row in rows]
    # Compare normalized title plus journal/year against baseline retrieval, not just URL aliases.
    def norm(s):return re.sub(r'[^\w]','',s).lower()
    baseline=list(csv.DictReader((SPRINT/'chinese/records_screened.csv').open(encoding='utf-8-sig')))
    old={(x['venue_id'],norm(x['title']),x['year']) for x in baseline}
    unique={}
    for row in allrows:
        key=(row['venue_id'],norm(row['title']),row['year'])
        if key not in old:unique[key]=row
    (RAW/'tail_increment_records.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in unique.values())+'\n',encoding='utf-8')
    (OUT/'tail_increment_manifest.json').write_text(json.dumps([meta for meta,rows in results],ensure_ascii=False,indent=2),encoding='utf-8')
    print('INCREMENT',len(unique),[(m['venue_id'],m.get('issue'),m['complete'],m.get('records_retrieved',m.get('retrieved_count'))) for m,r in results],flush=True)


if __name__=='__main__':main()
