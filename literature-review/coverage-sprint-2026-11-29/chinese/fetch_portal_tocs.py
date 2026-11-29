"""Fetch publisher-provided issue identities and every linked TOC page; raw snapshots stay local."""
import requests,concurrent.futures,json,re,time,hashlib,csv,html
from pathlib import Path
from urllib.parse import urlencode,urlparse,parse_qs
from bs4 import BeautifulSoup
ROOT=Path(r"C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese")
OUT=Path(__file__).resolve().parent
CONFIG={"CNJ003":("出版发行研究","cbfx"),"CNJ009":("全球传媒学刊","qqcm"),"CNJ015":("新闻与传播评论","whds"),"CNJ017":("新闻与写作","xwxz"),"CNJ018":("中国编辑","bjzg"),"CNJ005":("传媒观察","cmgc"),"CNJ014":("新闻界","news")}
PAT=r"guokanTurnPageList\(\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*\)"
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
def parse_records(s,id,journal,year,issue,source):
 b=BeautifulSoup(s,"html.parser");records=[]
 for box in b.select(".paperBox"):
  a=box.select_one('h3 a[href]')
  if not a:continue
  ab=box.find('p');auth=box.find('span',recursive=False)
  records.append({"venue_id":id,"journal":journal,"title":a.get_text(' ',strip=True),"year":year,"issue":issue,"url":a['href'],"authors":auth.get_text(' ',strip=True) if auth else '',"abstract":html.unescape(ab.get_text(' ',strip=True)) if ab else '',"source_toc_url":source})
 return records,b

def fetch_issue(task):
 id,journal,code,x=task;year,issue,yearid,issueid=x
 saved=ROOT/id/(year+'_'+issue+'.json')
 if saved.exists():
  old=json.loads(saved.read_text(encoding='utf-8'))
  if old.get('complete'):return old
 base=f'https://{code}.cbpt.cnki.net/portal/journal/portal/client/'
 params={'year':year,'issue':issue,'yearId':yearid,'issueId':issueid}
 url=base+'guokan_list?'+urlencode(params)
 text,meta=get(url,ROOT/id/(year+'_'+issue+'_1.html'))
 state={'venue_id':id,'journal':journal,'year':year,'issue':issue,'issue_identity':issueid,'pages': [meta],'records':[],'complete':False}
 if text is not None:
  records,b=parse_records(text,id,journal,year,issue,url);state['records']+=records
  nums=[int(z) for z in re.findall(r'paperPage_list\?pageNum=(\d+)',text)]
  n=max(nums,default=1);state['advertised_pages']=n
  for num in range(2,n+1):
   u=base+'paperPage_list?'+urlencode({'pageNum':num,**params})
   ss,mm=get(u,ROOT/id/(year+'_'+issue+'_'+str(num)+'.html'));state['pages'].append(mm)
   if ss is not None:state['records']+=parse_records(ss,id,journal,year,issue,u)[0]
  state['complete']=all(z['status']==200 for z in state['pages']) and len(state['pages'])==n
  ids=[x['url'] for x in state['records']]
  state['duplicate_records']=len(ids)-len(set(ids))
  if state['duplicate_records']:state['complete']=False
 saved.parent.mkdir(parents=True,exist_ok=True);saved.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
 return state

def main():
 tasks=[];entries=[]
 for id,(journal,code) in CONFIG.items():
  url=f'https://{code}.cbpt.cnki.net/portal/journal/portal/client/index';text,meta=get(url,ROOT/(id+'_entry.html'));meta.update(venue_id=id,journal=journal);entries.append(meta)
  if text:
   issueids=sorted(set(x for x in re.findall(PAT,text) if '2022'<=x[0]<='2026'),reverse=True)
   meta['issue_count']=len(issueids)
   for x in issueids:tasks.append((id,journal,code,x))
 print('TARGET_ISSUES',len(tasks),'JOURNALS',len(CONFIG),flush=True)
 (OUT/'portal_entry_manifest.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2),encoding='utf-8')
 results=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  for i,x in enumerate(pool.map(fetch_issue,tasks),1):
   results.append(x)
   if i%15==0:print('ISSUES_FINISHED',i,'records',sum(len(z['records']) for z in results),'failed',sum(not z['complete'] for z in results),flush=True)
 manifest=[]
 for x in results:manifest.append({k:v for k,v in x.items() if k!='records'}|{'records_retrieved':len(x['records']),'abstracts_available':sum(bool(y['abstract']) for y in x['records'])})
 (OUT/'portal_issue_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
 allrecords={z['url']:z for x in results for z in x['records']}
 (ROOT/'portal_records.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in allrecords.values())+'\n',encoding='utf-8')
 print('FINISHED',len(results),len(allrecords),'complete issues',sum(x['complete'] for x in results),flush=True)
if __name__=='__main__':main()
