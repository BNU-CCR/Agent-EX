"""Only for controlled workstation. Keep this output outside the repository."""
import sys, json, gzip, zipfile, hashlib
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'2026-12-27-social-identity-analysis/reproducibility'))
# Loaded only during controlled reconstruction.

def need(ok):
    if not ok:
        raise ValueError('controlled linkage failed')

def validate(row,m):
    need(row['run']==m['run_id'] and row['seed']==int(m['matched_seed']) and row['cell']==m['cell_id'])

def check_post(events,p,who):
    need(p['u']!=who and -1<=p['o']<len(events))
    if p['o']>=0:
        src=events[p['o']]
        need(src['p'] and (src['u'],src['y'],src['a'])==(p['u'],p['x'],p['t']))

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def main(root,out,worker,parts):
    import group_analysis as ga
    old=root/'2026-12-10/phase1-results-analysis/round2'
    ga.checked(old/'run_text.py','8ee6009c181e9cf25d5f865b04b752667cb8232922b4ff42c60e078ae39fb148')
    sys.path.insert(0,str(old))
    import run_text as rt
    need(root.resolve()==rt.V.resolve() and not out.resolve().is_relative_to(Path(__file__).resolve().parents[3]))
    inventory=ga.checked(old.parent/'tables/run_inventory.csv','f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165')
    jobs=[e for e in rt.reader(inventory) if e['paired_D']=='1']
    need(len(jobs)==len(set(t['run_id'] for t in jobs))==72)
    src={run:(d,pins,n) for d,pins,run,h,n in ga.sources(root) if int(h)==60}
    qm=ga.checked(old.parent/'qwen/full-v1/input_run_coverage.csv','9dea49f48b20b402fc9d7b6bcc459af0bfaa520582336dfd6c21ffebcf75e649')
    qhash={(r['topic_key'],r['matched_seed'],r['cell_id'],r['horizon']):r['text_sha256'] for r in rt.reader(qm)}
    gpins=rt.jread(rt.G/'FILE_MANIFEST.json')['members']
    dest=out/'runs'
    dest.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(rt.ZIP) as arch:
        for j,t in enumerate(jobs[worker::parts]):
            model,topic,seed,cell,h=[t[a] for a in rt.SCHEMA]
            run=t['run_id']
            d,pins,n=src[run]
            key='-'.join([model,topic,seed,cell])
            file=dest/(key+'.json.gz')
            receipt=out/(key+'.sha256')
            if file.exists():
                need(receipt.read_text().strip()==sha(file))
                continue
            init=rt.jread(ga.checked(d/'initial.json',pins['initial.json']))
            obj=dict(run=run,model=model,topic=topic,seed=int(seed),cell=cell,
                     groups=init.get('groups',init.get('memberships')),edges=init.get('edges',init.get('exposure_edges')))
            validate(obj,init.get('meta',init))
            k=(topic,seed,cell,h)
            proof={}
            it=rt.qwen(t,{k:(pins,qhash[k])},proof) if model=='Qwen' else rt.gemma(arch,out,t,gpins,proof)
            ref=defaultdict(list)
            for f in rt.reader(d/'feed.csv.gz'):
                ref[int(f['ordinal'])].append((int(f['display_slot']),f['post_id'],int(float(f['publication_ordinal'] or -1))))
            ev=[];first={};cur={}
            for o,u,x,y,b,a,posts,*_ in it:
                need(o==len(ev) and b and a)
                first.setdefault(u,[x,b])
                need(cur.get(u,[x,b])==[x,b])
                cur[u]=[y,a]
                z={v['id']:v for v in posts}
                feed=[]
                for slot,pid,po in sorted(ref.get(o,[])):
                    v=z[pid]
                    need(slot==len(feed))
                    post=dict(id=pid,u=v['source'],x=v['stance'],t=v['text'],o=po)
                    feed.append(post)
                need(len(feed)==len(posts))
                ev.append(dict(u=u,x=x,y=y,b=b,a=a,f=feed))
            need(len(ev)==30000 and len(first)==500 and sum(len(e['f']) for e in ev)==n)
            need({u:v[0] for u,v in first.items()}==init['initial_stances'])
            for i,r in enumerate(rt.reader(d/'events.csv.gz')):
                e=ev[i]
                e['p']=rt.yes(r['published'])
                for p in e['f']:
                    need(p['o']<i)
                    check_post(ev,p,e['u'])
                    if p['o']==-1:
                        need(first[p['u']]==[p['x'],p['t']])
            obj.update(initial=first,events=ev,proof=proof)
            temp=file.with_suffix('.part')
            with gzip.open(temp,'wt',encoding='utf8',compresslevel=2) as f:
                json.dump(obj,f,ensure_ascii=False,separators=(',',':'))
            receipt.write_text(sha(temp))
            temp.rename(file)
            print(worker,j,model,topic,seed,cell,flush=True)
if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
