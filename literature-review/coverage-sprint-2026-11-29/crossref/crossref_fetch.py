#!/usr/bin/env python3
"""Crossref journal-works metadata snapshot. No PDFs or per-article analysis."""
import argparse, concurrent.futures, datetime as dt, email.utils, hashlib, json
import os, pathlib, random, threading, time, urllib.error, urllib.parse, urllib.request

FIELDS = "DOI,title,author,container-title,ISSN,published,published-online,published-print,issued,volume,issue,page,type,abstract,URL".split(",")
UA = "AgentEXLiteratureReview/1.0 (public bibliographic metadata research)"
UTC = dt.timezone.utc
def now(): return dt.datetime.now(UTC).isoformat(timespec="seconds")
def atomic(path, obj):
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    os.replace(tmp,path)

class Fetcher:
    def __init__(self,args):
        self.args=args; self.root=pathlib.Path(args.out); self.root.mkdir(parents=True,exist_ok=True)
        for name in ("journals","checkpoints"): (self.root/name).mkdir(exist_ok=True)
        self.lock=threading.RLock(); self.rate_lock=threading.Lock()
        self.next_request=0.; self.cooldown=0.; self.started=time.monotonic()
        self.deadline=self.started+args.max_seconds if args.max_seconds else float("inf")
        self.entries={}; self.start_utc=now()
        prior_path=self.root/"manifest.json"
        prior=json.loads(prior_path.read_text()) if prior_path.exists() else {}
        self.prior_manifest={s["issn"]:s for s in prior.get("journals",[])}
        self.filter=f"from-pub-date:{args.start},until-pub-date:{args.end}"
        self.universe=json.loads(pathlib.Path(args.universe).read_text())["journals"]
        if args.limit: self.universe=self.universe[:args.limit]
        self.log=self.root/"events.jsonl"
    def event(self,kind,**data):
        obj={"at":now(),"event":kind,**data}
        with self.lock:
            with self.log.open("a",encoding="utf-8") as f:f.write(json.dumps(obj,ensure_ascii=False)+"\n")
        if kind in {"complete","failed","checkpoint_pause","run_start","run_finish"}:
            print(json.dumps(obj,ensure_ascii=False),flush=True)
    def rate_wait(self):
        while True:
            with self.rate_lock:
                delay=max(self.next_request,self.cooldown)-time.monotonic()
                if delay<=0:
                    self.next_request=time.monotonic()+0.27 # <= 4 requests/s; max 4 workers.
                    return
            if time.monotonic()>=self.deadline:raise TimeoutError("run_time_budget")
            time.sleep(min(delay,0.5))
    def request(self,issn,cursor,rows):
        params={"filter":self.filter,"cursor":cursor,"rows":rows,"select":",".join(FIELDS)}
        url=f"https://api.crossref.org/journals/{urllib.parse.quote(issn,safe='')}/works?"+urllib.parse.urlencode(params)
        for attempt in range(self.args.retries+1):
            if time.monotonic()>=self.deadline:raise TimeoutError("run_time_budget")
            self.rate_wait();start=time.monotonic()
            try:
                req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/json"})
                with urllib.request.urlopen(req,timeout=self.args.timeout) as response:
                    payload=json.load(response); status=response.status
                    headers={k:v for k,v in response.headers.items() if k.lower().startswith(("x-rate","x-api"))}
                msg=payload.get("message")
                if status!=200 or payload.get("status")!="ok" or not isinstance(msg,dict):
                    raise ValueError("Unexpected Crossref response shape")
                self.event("request_ok",issn=issn,attempt=attempt+1,rows_requested=rows,
                           item_count=len(msg.get("items",[])),total_results=msg.get("total-results"),
                           elapsed_seconds=round(time.monotonic()-start,2),rate_headers=headers)
                return msg
            except urllib.error.HTTPError as exc:
                reason=f"HTTP {exc.code}"
                retry=exc.code in (429,500,502,503,504)
                delay=min(2**attempt,8)+random.random()/4
                if exc.code==429:
                    ra=exc.headers.get("Retry-After")
                    if ra:
                        try:delay=max(0,float(ra))
                        except ValueError:
                            try:delay=max(0,(email.utils.parsedate_to_datetime(ra)-dt.datetime.now(UTC)).total_seconds())
                            except Exception:pass
                    with self.rate_lock:self.cooldown=max(self.cooldown,time.monotonic()+delay)
                self.event("request_error",issn=issn,attempt=attempt+1,error=reason,retry=retry and attempt<self.args.retries,wait_seconds=round(delay,2))
                if not retry or attempt>=self.args.retries:raise
            except (OSError,TimeoutError,ValueError,json.JSONDecodeError) as exc:
                if str(exc)=="run_time_budget":raise
                reason=f"{type(exc).__name__}: {str(exc)[:200]}";delay=min(2**attempt,8)+random.random()/4
                self.event("request_error",issn=issn,attempt=attempt+1,error=reason,retry=attempt<self.args.retries,wait_seconds=round(delay,2))
                if attempt>=self.args.retries:raise
            if time.monotonic()+delay>=self.deadline:raise TimeoutError("run_time_budget")
            time.sleep(delay)
        raise RuntimeError("request exhausted")
    def save(self,state):
        atomic(self.root/"checkpoints"/(state["issn"]+".json"),state)
        with self.lock:
            self.entries[state["issn"]]=dict(state)
            self.manifest_locked()
    def manifest_locked(self):
        entries=[self.entries[j["issn"]] for j in self.universe if j["issn"] in self.entries]
        complete=[s for s in entries if s["status"]=="complete"]
        observed=[s for s in entries if s.get("total_results_initial") is not None]
        summary={
            "journals_targeted":len(self.universe),"journals_with_manifest_entry":len(entries),
            "journals_complete":len(complete),"journals_failed":sum(s["status"]=="failed" for s in entries),
            "journals_partial_or_pending":len(self.universe)-len(complete),
            "records_saved_sum":sum(s.get("records_saved",0) for s in entries),
            "advertised_records_known_sum":sum(s.get("total_results_initial") or 0 for s in entries),
            "journals_with_advertised_total":len(observed),
            "rough_total_estimate_from_observed_mean":round(sum(s["total_results_initial"] for s in observed)/len(observed)*len(self.universe)) if observed else None,
            "abstracts_available_sum":sum(s.get("abstracts_available",0) for s in entries),
            "elapsed_seconds_this_run":round(time.monotonic()-self.started,1)
        }
        summary["abstract_availability_rate"]=round(summary["abstracts_available_sum"]/summary["records_saved_sum"],4) if summary["records_saved_sum"] else 0
        atomic(self.root/"manifest.json",{
            "schema_version":"1.0","started_this_run":self.start_utc,"updated_at":now(),
            "universe_file":str(pathlib.Path(self.args.universe).resolve()),
            "universe_sha256":hashlib.sha256(pathlib.Path(self.args.universe).read_bytes()).hexdigest(),
            "endpoint":"https://api.crossref.org/journals/{ISSN}/works","filter":self.filter,"select":FIELDS,
            "user_agent":UA,"workers":self.args.workers,"rows_requested":self.args.rows,"timeout_seconds":self.args.timeout,
            "max_retries":self.args.retries,"max_seconds_this_run":self.args.max_seconds,
            "scope":"Crossref current registered records for each queried primary ISSN and requested publication-date filter. Not WoS, not all journal publications; absent/unregistered records and missing abstracts remain outside this collection.",
            "completion_rule":"Cursor reached a short/empty final page (or absent next cursor), and unique saved records agree with final API total. Count mismatch is separately flagged.",
            "date_rule":"Requested publication-date filter is an API retrieval rule. Keep published-online/print/issued separately; final first-official-publication eligibility is a later local screen.",
            "summary":summary,"journals":entries})
    def fetch(self,index,j):
        issn=j["issn"]; cp=self.root/"checkpoints"/(issn+".json"); data=self.root/"journals"/(issn+".jsonl")
        if cp.exists():
            state=json.loads(cp.read_text())
            if state["filter"]!=self.filter:raise ValueError("Checkpoint date filter differs")
            prior=self.prior_manifest.get(issn,{})
            data_ok=data.exists() and data.stat().st_size==state.get("data_bytes",-1)
            if state.get("status")=="complete" and prior.get("status")=="complete" and data_ok and prior.get("records_saved")==state.get("records_saved"):
                self.save(state);return state
            if not data.exists() or data.stat().st_size<state.get("data_bytes",0):
                self.event("checkpoint_data_missing_restart",issn=issn,previous_status=state.get("status"))
                state=None
        else:
            state=None
        if state is None:
            state={"universe_position":index,"title":j["title"],"issn":issn,"eissn":j.get("eissn"),
                   "filter":self.filter,"status":"pending","started_at":None,"updated_at":now(),
                   "data_file":str(data.relative_to(self.root)),"next_cursor":"*","data_bytes":0,"pages":[],
                   "total_results_initial":None,"total_results_final":None,"records_saved":0,"unique_doi":0,
                   "records_without_doi":0,"abstracts_available":0,"abstract_availability_rate":0,
                   "duplicate_records_skipped":0}
        if time.monotonic()>=self.deadline:
            state["status"]="pending_time_budget" if not state["records_saved"] else "partial_time_budget"
            self.save(state);return state
        seen=set();without=set()
        if data.exists():
            with data.open("r+b") as f:f.truncate(state.get("data_bytes",0))
            for line in data.read_text(encoding="utf-8").splitlines():
                rec=json.loads(line);doi=rec.get("DOI","").lower().strip()
                (seen if doi else without).add(doi if doi else hashlib.sha256(line.encode()).hexdigest())
        state["status"]="running";state["started_at"]=state["started_at"] or now();self.save(state)
        try:
            cursor=state.get("next_cursor") or "*"
            while True:
                if time.monotonic()>=self.deadline:raise TimeoutError("run_time_budget")
                msg=self.request(issn,cursor,self.args.rows);items=msg.get("items",[])
                total=msg.get("total-results");next_cursor=msg.get("next-cursor")
                if state["total_results_initial"] is None:state["total_results_initial"]=total
                state["total_results_final"]=total
                appended=0;ab=0;no_doi=0
                with data.open("ab") as f:
                    for item in items:
                        rec={k:item[k] for k in FIELDS if k in item}
                        doi=str(rec.get("DOI","")).strip().lower()
                        enc=json.dumps(rec,ensure_ascii=False,separators=(",",":"))
                        key=doi or hashlib.sha256(enc.encode()).hexdigest();bank=seen if doi else without
                        if key in bank:state["duplicate_records_skipped"]+=1;continue
                        bank.add(key);f.write((enc+"\n").encode());appended+=1
                        no_doi+=not bool(doi);ab+=bool(str(rec.get("abstract","")).strip())
                    f.flush();os.fsync(f.fileno());state["data_bytes"]=f.tell()
                state["records_saved"]+=appended;state["unique_doi"]=len(seen)
                state["records_without_doi"]+=no_doi;state["abstracts_available"]+=ab
                state["abstract_availability_rate"]=round(state["abstracts_available"]/state["records_saved"],4) if state["records_saved"] else 0
                state["pages"].append({"page":len(state["pages"])+1,"at":now(),"items_returned":len(items),"new_records_saved":appended,"total_results":total})
                state["next_cursor"]=next_cursor;state["updated_at"]=now()
                exhausted=len(items)<self.args.rows or not next_cursor
                if exhausted:
                    state["status"]="complete" if total is None or state["records_saved"]==total else "cursor_exhausted_count_mismatch"
                    state["finished_at"]=now();self.save(state)
                    self.event("complete",issn=issn,title=j["title"],status=state["status"],records=state["records_saved"],advertised_total=total,abstracts=state["abstracts_available"]);return state
                self.save(state)
                # Crossref may return the same cursor string; continue until a short page.
                if not appended:raise RuntimeError("full page without new records; checkpoint retained")
                cursor=next_cursor
        except Exception as exc:
            budget=str(exc)=="run_time_budget"
            state["status"]=("partial_time_budget" if state["records_saved"] else "pending_time_budget") if budget else "failed"
            state["last_error"]=f"{type(exc).__name__}: {str(exc)[:300]}";state["updated_at"]=now();self.save(state)
            self.event("checkpoint_pause" if budget else "failed",issn=issn,status=state["status"],records=state["records_saved"],error=state["last_error"]);return state
    def run(self):
        self.event("run_start",journals=len(self.universe),workers=self.args.workers,rows=self.args.rows,max_seconds=self.args.max_seconds)
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.args.workers) as pool:
            futures=[pool.submit(self.fetch,i,j) for i,j in enumerate(self.universe,1)]
            for f in concurrent.futures.as_completed(futures):
                try:f.result()
                except Exception as exc:self.event("worker_error",error=f"{type(exc).__name__}: {str(exc)[:300]}")
        with self.lock:self.manifest_locked()
        summary=json.loads((self.root/"manifest.json").read_text())["summary"]
        self.event("run_finish",**summary)
        return 0 if summary["journals_complete"]==len(self.universe) else 2

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--universe",default=str(pathlib.Path(__file__).resolve().parent.parent/"ssci_universe_jcr2025_2026.json"))
    parser.add_argument("--out",default=str(pathlib.Path(__file__).resolve().parent))
    parser.add_argument("--start",default="2022-01-01");parser.add_argument("--end",default="2026-11-29")
    parser.add_argument("--workers",type=int,default=4);parser.add_argument("--rows",type=int,default=1000)
    parser.add_argument("--timeout",type=int,default=30);parser.add_argument("--retries",type=int,default=3)
    parser.add_argument("--max-seconds",type=int,default=170,help="0 means no run deadline; saved checkpoints resume automatically.")
    parser.add_argument("--limit",type=int,default=0,help="Only first N journals for a trial; 0 means all.")
    args=parser.parse_args()
    if not 1<=args.workers<=4:parser.error("workers must be 1–4")
    if not 1<=args.rows<=1000:parser.error("rows must be 1–1000")
    raise SystemExit(Fetcher(args).run())
if __name__=="__main__":main()

