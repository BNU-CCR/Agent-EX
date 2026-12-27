"""Controlled verification only. Reuses the accepted round-2 read-only parsers."""
import csv
import sys
import re
import zipfile
import hashlib
from pathlib import Path
from collections import Counter

LABEL = re.compile(r'(?<![a-z])(?:blue|green)(?![a-z])|[蓝绿]色?(?:小?组|队|阵营|群体)',re.I)
def marked(s):
    return bool(LABEL.search(s or ''))

def pinned(p, h):
    with p.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==h, p.name

def main(v,out,model):
    phase=v/'2026-12-10/phase1-results-analysis'
    pinned(phase/'round2/run_text.py','8ee6009c181e9cf25d5f865b04b752667cb8232922b4ff42c60e078ae39fb148')
    sys.path.insert(0,str(phase/'round2'))
    import run_text as r
    assert r.V.resolve()==v.resolve() and model in ('Gemma','Qwen')
    inv=phase/'tables/run_inventory.csv'
    pinned(inv,'f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165')
    entries=[e for e in r.reader(inv) if e['model']==model]
    proof=phase/'qwen/full-v1/input_run_coverage.csv'
    pinned(proof,'9dea49f48b20b402fc9d7b6bcc459af0bfaa520582336dfd6c21ffebcf75e649')
    qr=r.Q/'analysis-v1/tables/AGGREGATE_VERIFICATION.json'
    pinned(qr,'0f85aa0ba59671ef27b8d40c17eacb44e5bb54fee1602a20467bca5cc9fe8201')
    key=lambda e:tuple(str(e[k]) for k in r.SCHEMA[1:])
    qm={key(z['meta']):z['signature']['inputs'] for z in r.jread(qr)['sources']}
    qi={key(z):(qm[key(z)],z['text_sha256']) for z in r.reader(proof)}
    pinned(r.G/'FILE_MANIFEST.json','fbcc61a419ff74cf6618ff96b58fff19a123da1cb52aca8f54fef6ecedcc91fd')
    pins=r.jread(r.G/'FILE_MANIFEST.json')['members']
    if model=='Gemma':
        pinned(r.ZIP,'c583a1575bc0dc2e513f38d2e082e606660d0884f85b7277a0777af157fbc66d')
    with zipfile.ZipFile(r.ZIP) as z, (out/(model+'.csv')).open('x',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        cols='events slots before_label after_label feed_label missing_before missing_after missing_posts'.split()
        w.writerow([*r.SCHEMA,*cols])
        for i,e in enumerate(entries):
            it=r.gemma(z,out,e,pins,{}) if model=='Gemma' else r.qwen(e,qi,{})
            c=Counter()
            for o,a,x,y,b,d,posts,*_ in it:
                c.update(events=1,slots=len(posts),before_label=marked(b),after_label=marked(d),
                         feed_label=sum(marked(p['text']) for p in posts),missing_before=not b,missing_after=not d,
                         missing_posts=sum(not p['text'] for p in posts))
            w.writerow([model,*key(e),*[c[k] for k in cols]])
            f.flush()
            if i%10==0: print(model,i+1,flush=True)

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
