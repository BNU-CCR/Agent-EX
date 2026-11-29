import requests,concurrent.futures,json,re,hashlib
from pathlib import Path
from bs4 import BeautifulSoup
from fetch_portal_tocs import get,ROOT,OUT
BASE='http://cjjc.ruc.edu.cn'
ARCHIVE=ROOT/'CNJ007_archive.html'
b=BeautifulSoup(ARCHIVE.read_text(encoding='utf-8'),'html.parser')
urls=sorted(set(a['href'] for a in b.find_all('a',href=True) if re.search(r'/CN/Y202[2-6]/V\d+/I\w+$',a['href'])))
def fetch(u):
 m=re.search(r'/Y(\d+)/V\d+/I(\w+)',u);year,issue=m.groups();s,meta=get(u,ROOT/'CNJ007'/(year+'_'+issue+'.html'));r=[]
 if s:
  b=BeautifulSoup(s,'html.parser')
  for box in b.select('.article-l.article-w'):
   a=box.select_one('.j-title-1 a[href]');auth=box.select_one('.j-author');ab=box.select_one('.j-abstract')
   if a:r.append({'venue_id':'CNJ007','journal':'国际新闻界','title':a.get_text(' ',strip=True),'year':year,'issue':issue,'url':a['href'],'authors':auth.get_text(' ',strip=True) if auth else '', 'abstract':ab.get_text(' ',strip=True) if ab else '', 'source_toc_url':u})
 return {'venue_id':'CNJ007','year':year,'issue':issue,'pages':[meta],'records_retrieved':len(r),'abstracts_available':sum(bool(x['abstract']) for x in r),'complete':meta['status']==200 and bool(r)},r
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:x=list(pool.map(fetch,urls))
(OUT/'cjjc_issue_manifest.json').write_text(json.dumps([a for a,b in x],ensure_ascii=False,indent=2),encoding='utf-8')
rec={z['url']:z for a,b in x for z in b}
(ROOT/'cjjc_records.jsonl').write_text('\n'.join(json.dumps(z,ensure_ascii=False) for z in rec.values())+'\n',encoding='utf-8')
print('CJJC',len(urls),'issues',len(rec),'records','complete',sum(a['complete'] for a,b in x))
