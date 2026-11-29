"""Follow NSSD journal page's disclosed getnum API and every returned issue identity."""
import requests,concurrent.futures,json,re,hashlib
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlencode,urlparse,parse_qs
from fetch_portal_tocs import get,ROOT,OUT
CONFIG={'CNJ002':('编辑之友','96389X'),'CNJ004':('出版科学','86642X'),'CNJ006':('当代传播','82254X'),'CNJ010':('现代出版','82625A'),'CNJ011':('现代传播（中国传媒大学学报）','84461A'),'CNJ016':('新闻与传播研究','83042X'),'CNJ019':('中国出版','97201X')}
BASE='https://m.ncpssd.cn'
def get_year(t):
 id,j,gch,y=t;u=BASE+'/journal/journalHandler?'+urlencode({'op':'getnum','gch':gch,'years':y,'langType':1})
 s,meta=get(u,ROOT/'nssd'/id/(str(y)+'_issues.json'));tasks=[]
 if s:
  try:
   x=json.loads(s);b=BeautifulSoup(x.get('data',''),'html.parser')
   tasks=[(id,j,z.get('dtgch') or gch,y,z['data-val']) for z in b.select('li[data-val]') if z.get('data-val')!='0'];meta['api_result']=x.get('succee',x.get('result'))
  except Exception as e:meta.update(parse_error=repr(e))
 meta.update(venue_id=id,year=y,issues_returned=len(tasks))
 return meta,tasks

def get_issue(t):
 id,j,gch,y,n=t;u=BASE+'/journal/details?'+urlencode({'gch':gch,'years':y,'num':n,'num2':n,'langType':1,'nav':1})
 s,meta=get(u,ROOT/'nssd'/id/(str(y)+'_'+str(n)+'.html'));rr={}
 if s:
  b=BeautifulSoup(s,'html.parser')
  for a in b.select('a[onclick]'):
   onclick=a.get('onclick','');m=re.search(r"openDetail\('([^']+)'",onclick)
   if not m:continue
   title=a.get_text(' ',strip=True)
   if not title:continue
   url=BASE+m.group(1)
   # NSSD page has the regular and priority panel repeated; stable article URL deduplicates them.
   record_id=parse_qs(urlparse(url).query).get('id',[url])[0]
   rr[record_id]={'source_record_id':record_id,'venue_id':id,'journal':j,'title':title,'year':str(y),'issue':str(n),'url':url,'authors':'','abstract':'','source_toc_url':u}
 meta.update(venue_id=id,journal=j,year=y,issue=n,records_retrieved=len(rr),abstracts_available=0,complete=meta.get('status')==200 and bool(rr))
 return meta,list(rr.values())

def main():
 years=[(id,j,gch,y) for id,(j,gch) in CONFIG.items() for y in range(2022,2027)]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:yy=list(pool.map(get_year,years))
 tasks=[t for a,b in yy for t in b]
 print('NSSD_ISSUES',len(tasks),flush=True)
 results=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  for i,x in enumerate(pool.map(get_issue,tasks),1):
   results.append(x)
   if i%30==0:print('NSSD_DONE',i,'records',sum(len(b) for a,b in results),flush=True)
 (OUT/'nssd_year_manifest.json').write_text(json.dumps([a for a,b in yy],ensure_ascii=False,indent=2),encoding='utf-8')
 (OUT/'nssd_issue_manifest.json').write_text(json.dumps([a for a,b in results],ensure_ascii=False,indent=2),encoding='utf-8')
 rr={z.get('source_record_id',z['url']):z for a,b in results for z in b}
 (ROOT/'nssd_records.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rr.values())+'\n',encoding='utf-8')
 print('NSSD_FINISH',len(results),len(rr),sum(a['complete'] for a,b in results),flush=True)
if __name__=='__main__':main()
