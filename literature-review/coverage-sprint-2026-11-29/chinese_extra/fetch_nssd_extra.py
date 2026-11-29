import requests,concurrent.futures,json,re,hashlib,time
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlencode
ROOT=Path(r"C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese_extra")
OUT=Path(__file__).resolve().parent
HEADERS={"User-Agent":"Mozilla/5.0 (compatible; academic-bibliography-metadata-only/1.0)"}
def get(url,path):
 if path.exists():return path.read_text(encoding="utf-8"),{"url":url,"status":200,"cached":True,"raw_path":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
 errors=[]
 for attempt in range(2):
  try:
   r=requests.get(url,headers=HEADERS,timeout=22);r.raise_for_status();r.encoding="utf-8";path.parent.mkdir(parents=True,exist_ok=True);path.write_text(r.text,encoding="utf-8")
   return r.text,{"url":url,"status":r.status_code,"cached":False,"raw_path":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
  except Exception as e:errors.append(repr(e));time.sleep(.3)
 return None,{"url":url,"status":"failed","errors":errors,"raw_path":str(path)}
CONFIG={'CNJ012':('新闻大学','80902X')}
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
   rr[url]={'venue_id':id,'journal':j,'title':title,'year':str(y),'issue':str(n),'url':url,'authors':'','abstract':'','source_toc_url':u}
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
 rr={z['url']:z for a,b in results for z in b}
 (ROOT/'nssd_records.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rr.values())+'\n',encoding='utf-8')
 print('NSSD_FINISH',len(results),len(rr),sum(a['complete'] for a,b in results),flush=True)
if __name__=='__main__':main()
