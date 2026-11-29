import requests,concurrent.futures,json,hashlib,time
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(r"C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese")
SOURCES={
"CNJ003":"https://cbfx.cbpt.cnki.net/portal/journal/portal/client/index",
"CNJ004":"https://cbkx.whu.edu.cn/jwk3/cbkx/CN/article/showOldVolumn.do",
"CNJ007":"https://cjjc.ruc.edu.cn/CN/article/showOldVolumn.do",
"CNJ009":"https://qqcm.cbpt.cnki.net/portal/journal/portal/client/index",
"CNJ015":"https://whds.cbpt.cnki.net/portal/journal/portal/client/index",
"CNJ017":"https://xwxz.cbpt.cnki.net/portal/journal/portal/client/index",
"CNJ018":"https://bjzg.cbpt.cnki.net/portal/journal/portal/client/index",
"CNJ020":"https://www.cjstp.cn/CN/article/showOldVolumn.do",
"CNJ006":"https://ncpssd.cn/journal/details?gch=82254X&langType=1&nav=1",
"CNJ016":"https://m.ncpssd.cn/journal/details?gch=83042X&langType=1&nav=1&num=4&years=2025",
"CNJ014":"https://www.ixinwenjie.com/",
"CNJ010":"https://www.cucp.com.cn/Period/Info/5"
}
def fetch(a):
 id,url=a;start=time.time();x={"venue_id":id,"url":url}
 try:
  r=requests.get(url,timeout=18);r.encoding=r.apparent_encoding
  path=ROOT/(id+"_entry.html");path.write_text(r.text,encoding="utf-8")
  b=BeautifulSoup(r.text,"html.parser")
  x.update(status=r.status_code,final_url=r.url,bytes=len(r.content),sha256=hashlib.sha256(r.content).hexdigest(),title=b.title.get_text() if b.title else "",links=[{"text":z.get_text(" ",strip=True),"href":z.get("href")} for z in b.find_all("a",href=True)],scripts=[z.get("src") for z in b.find_all("script",src=True)],text=b.get_text(" ",strip=True)[:1500],raw_path=str(path))
 except Exception as e:x.update(status="error",error=repr(e))
 x["seconds"]=round(time.time()-start,2);return x
if __name__=="__main__":
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:r=list(pool.map(fetch,SOURCES.items()))
 (ROOT/"entry_probe.json").write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding="utf-8")
 for x in r:print(x["venue_id"],x["status"],x.get("title"),len(x.get("links",[])),x.get("error",""))
