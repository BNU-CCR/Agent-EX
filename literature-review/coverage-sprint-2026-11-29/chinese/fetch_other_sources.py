import requests,re,json,concurrent.futures
from pathlib import Path
from urllib.parse import urljoin,urlencode
from bs4 import BeautifulSoup
from fetch_portal_tocs import get,ROOT,OUT

def editor(t):
 url,year,issue=t;s,meta=get(url,ROOT/'CNJ001'/(year+'_'+issue+'.html'));rr=[]
 if s:
  b=BeautifulSoup(s,'html.parser')
  for a in b.find_all('a',href=True):
   if 'view_abstract.aspx' not in a['href'] or not a.get_text(strip=True) or a.get_text(strip=True) in ['[摘要]','摘要','Abstract']:continue
   rr.append({'venue_id':'CNJ001','journal':'编辑学报','title':a.get_text(' ',strip=True),'year':year,'issue':issue,'url':urljoin(url,a['href']),'authors':'','abstract':'','source_toc_url':url})
 rr=list({x['url']:x for x in rr}.values());meta.update(venue_id='CNJ001',year=year,issue=issue,records_retrieved=len(rr),abstracts_available=0,complete=meta.get('status')==200 and bool(rr))
 return meta,rr

def nap(t):
 year,issue=t;base='https://opaj.napstic.cn/periodical/kjycb';params={'activeYear':year,'activeIssue':issue,'page':1,'prePage':1};url=base+'?'+urlencode(params)
 text,mm=get(url,ROOT/'CNJ008'/(year+'_'+issue+'_1.html'));pages=[mm];rr=[];actual=''
 def parse(s,u):
  b=BeautifulSoup(s,'html.parser');records=[]
  for box in b.select('.article_item'):
   a=box.select_one('h4 a[href*="/periodicalArticle/"]')
   if a:records.append({'venue_id':'CNJ008','journal':'科技与出版','title':a.get_text(' ',strip=True),'year':year,'issue':issue,'url':a['href'],'authors':'','abstract':'','source_toc_url':u})
  nums=[int(x) for x in re.findall(r'\bpage=(\d+)',s)];tag=b.find('meta',attrs={'name':'og:title'});actual=tag.get('content','') if tag else (b.title.get_text() if b.title else '')
  return records,max(nums,default=1),actual
 n=1
 if text:
  r,n,actual=parse(text,url);rr+=r
  for page in range(2,n+1):
   bb=BeautifulSoup(text,'html.parser');u=next((a['href'] for a in bb.find_all('a',href=True) if re.search(r'[?&]page='+str(page)+r'(&|$)',a['href'])),base+'?'+urlencode({'page':page,'titleAuthor':'','activeYear':year,'activeIssue':issue,'prePage':1}));u=re.sub(r'prePage=\d+','prePage='+str(page-1),u);ss,meta=get(u,ROOT/'CNJ008'/(year+'_'+issue+'_sequential_'+str(page)+'.html'));pages.append(meta)
   if ss:rr+=parse(ss,u)[0]
 complete=all(x['status']==200 for x in pages) and bool(rr) and f'{year}年{issue}期' in actual
 urls=[x['url'] for x in rr]
 if len(urls)!=len(set(urls)):complete=False
 return {'venue_id':'CNJ008','year':year,'issue':issue,'actual_page_title':actual,'pages':pages,'advertised_pages':n,'records_retrieved':len(set(urls)),'abstracts_available':0,'complete':complete},list({x['url']:x for x in rr}.values())

def main():
 b=BeautifulSoup((ROOT/'CNJ001_archive.html').read_text(encoding='utf-8'),'html.parser');tasks=[]
 for a in b.find_all('a',href=True):
  m=re.search(r'year_id=(202[2-6])&quarter_id=(\w+)',a['href'])
  if m:tasks.append((urljoin('http://bjxb.cessp.org.cn/ch/reader/issue_browser.aspx',a['href']),*m.groups()))
 tasks=list(dict.fromkeys(tasks))
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:result=list(pool.map(editor,tasks))
 text=(ROOT/'CNJ008_entry.html').read_text(encoding='utf-8');m=re.search(r'var issueList=(\{.*?\});',text,re.S);issues=json.loads(m.group(1));tasks=[(y,n) for y,ns in issues.items() if '2022'<=y<='2026' for n in ns]
 print('EDITOR_DONE',len(result),'NAP_TARGET',len(tasks),flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:result+=list(pool.map(nap,tasks))
 (OUT/'other_issue_manifest.json').write_text(json.dumps([a for a,b in result],ensure_ascii=False,indent=2),encoding='utf-8')
 rr={z['url']:z for a,b in result for z in b}
 (ROOT/'other_records.jsonl').write_text('\n'.join(json.dumps(z,ensure_ascii=False) for z in rr.values())+'\n',encoding='utf-8')
 print('OTHER_FINISH',len(result),len(rr),sum(a['complete'] for a,b in result),flush=True)
if __name__=='__main__':main()
