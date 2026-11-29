"""Breadth-first, metadata-only triage. Never promotes a record to the master.

Run after acquisition, or rerun while more complete ISSN files arrive. Raw
abstracts stay outside Git. Category labels denote candidates, not inclusion.
"""
from __future__ import annotations
import argparse, collections, csv, datetime as dt, hashlib, html, json, re, unicodedata
from pathlib import Path

HERE=Path(__file__).resolve().parent
SPRINT=HERE.parent
LR=SPRINT.parent
RAW=Path('C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/english')

def norm(s): return ''.join(c for c in unicodedata.normalize('NFKC',str(s)).casefold() if c.isalnum())
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',str(s)))).strip()
def textvalue(x): return clean(' '.join(x) if isinstance(x,list) else x or '')
def datepart(x):
    a=x.get('date-parts',[[]])[0] if isinstance(x,dict) else []
    return '-'.join(str(v).zfill(4 if i==0 else 2) for i,v in enumerate(a))
def firstdate(r):
    real=[datepart(r.get(k)) for k in ['published-online','published-print']]
    real=[x for x in real if x]
    return min(real) if real else datepart(r.get('published')) or datepart(r.get('issued'))
def window(d):
    if not d:return 'pending_date'
    if d[:4]<'2022':return 'outside_before_2022'
    if d[:4]>'2026':return 'outside_after_cutoff'
    if len(d)>=10 and d>'2026-11-29':return 'outside_after_cutoff'
    return 'in_window_year_or_date'

PAT={
 'A_direct':r'\bagent[ -]based\b|\bmulti[ -]?agent\b|\bABM\b|\bsocial simulat\w*|\bartificial societ\w*|\bopinion dynamics\b|\bgenerative agents?\b',
 'B_synthetic':r'\bsynthetic (?:participant|respondent|subject|sample|data|population|opinion)\w*|\bsilicon sampl\w*|\bin silico\b|\bsimulat\w* (?:survey|respondent|participant|human)|\breplicat\w* (?:human|experiment)|\bsurvey simulat\w*',
 'C_formal':r'\b(?:computational|formal|mathematical|simulation|computer) model\w*|\bsystem dynamics\b|\bevolutionary game\b|\bdrift[ -]diffusion\b|\bcomputational experiment\w*|\bcomputer simulat\w*|\bSIR (?:model|infect)\w*|\bmerger simulation\b',
 'D_boundary':r'\bagent[ -]based test\w*|\bvirtual agent\w*|\balgorithm(?:ic)? audit\w*|\bsocial robots?\b|\bhuman[ -]robot\b|\bdigital twin\w*|\bvirtual (?:human|influencer|assistant)\w*',
 'LLM':r'\blarge language model\w*|\bLLMs?\b|\bChatGPT\b|\bgenerative AI\b|\bGPT[ -]?[345]\b',
 'B_context':r'\brepresent\w*|\bvalid\w*|\breplicat\w*|\bpersonas?\b|\bpersonality\b|\bsimulat\w*|\bsynthetic\b|\bsurvey\b|\bpublic opinion\b|\bbias\b',
 'C_context':r'\bmethod\w*|\bframework\b|\bagenda\b|\bguidance\b|\bguideline\w*|\bevaluation\b|\bguardrail\w*|\bcomputational social science\b|\bcomputational communication\b',
}
RX={k:re.compile(v,re.I) for k,v in PAT.items()}
RULE_VERSION='2026-11-29-v1.1'
FIELDS=['screen_id','doi','title','venue','canonical_issns','year','first_metadata_date','date_status','document_type','abstract_available','evidence_level','triage_category','triage_status','trigger_groups','trigger_excerpt','rationale','master_record_id','discovery_queue_ids','source_url','raw_relative_files','semantic_review_status']

def classify(title,abstract):
    whole=title+' '+abstract
    hits={k:[m.group(0) for m in rx.finditer(whole)] for k,rx in RX.items()}
    triggers=[k for k,v in hits.items() if v]
    if hits['D_boundary']:
        cat,reason='D','Virtual/testing/auditing/robot boundary; not automatically a social society model.'
    elif hits['A_direct']:
        cat,reason='A','Explicit ABM/multi-agent/social or opinion-dynamics method signal; candidate pending semantic scope check.'
    elif hits['B_synthetic']:
        cat,reason='B','Synthetic-subject/data/replication signal; ascertain LLM/human relevance during semantic triage.'
    elif hits['LLM'] and hits['B_context']:
        cat,reason='B','Language model with simulation/representation/validity context; candidate, not proof of synthetic-person validity.'
    elif hits['C_formal']:
        cat,reason='C','Explicit formal/computational/dynamic-model signal; distinguish substantive simulation from ordinary statistical models.'
    elif hits['LLM'] and hits['C_context']:
        cat,reason='C','Adjacent LLM-method context; may be agenda or measurement rather than simulation.'
    elif not abstract:
        cat,reason='U','Title inspected without target-method signal; absent abstract prevents abstract-level disposition.'
    else:
        cat,reason='E','No target-method signal in title and available abstract under declared lexicon; automated negative, not exhaustiveness proof.'
    excerpt=''
    for k in triggers:
        if k not in ['LLM','B_context','C_context'] or not excerpt:
            mm=RX[k].search(whole)
            if mm:excerpt=whole[max(0,mm.start()-55):mm.end()+150];break
    return cat,reason,triggers,excerpt

def writer(path,rows,fields=FIELDS):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--raw',type=Path,default=RAW);args=ap.parse_args()
    HERE.mkdir(exist_ok=True)
    universe=json.loads((SPRINT/'acquisition/issn_alias_universe.json').read_text(encoding='utf-8'))['journals']
    endpoints={x['issn']:x for x in universe}
    master=list(csv.DictReader((LR/'data/literature_master.csv').open(encoding='utf-8-sig')))
    md={x['doi'].casefold().strip():x['record_id'] for x in master if x['doi']}
    mt={norm(x['title']):x['record_id'] for x in master}
    queue=json.loads((SPRINT/'discovery_queue.json').read_text(encoding='utf-8'))['records']
    qd=collections.defaultdict(list);qt=collections.defaultdict(list)
    for x in queue:
        if x.get('doi'):qd[x['doi'].casefold().strip()].append(x['queue_id'])
        qt[norm(x['title'])].append(x['queue_id'])
    bank={}; filelog=[]
    for issn,j in endpoints.items():
        cp=args.raw/'checkpoints'/f'{issn}.json';f=args.raw/'journals'/f'{issn}.jsonl'
        if not cp.exists() or not f.exists():continue
        state=json.loads(cp.read_text(encoding='utf-8'))
        if state.get('status')!='complete':continue
        n=0
        for line in f.open(encoding='utf-8'):
            x=json.loads(line);doi=str(x.get('DOI','')).casefold().strip();title=textvalue(x.get('title'))
            key=doi or 'title:'+norm(title);n+=1
            if key not in bank:bank[key]={'record':x,'journals':set(),'files':set()}
            b=bank[key];b['journals'].add(j['canonical_issn']);b['files'].add(f'journals/{issn}.jsonl')
            if len(textvalue(x.get('abstract')))>len(textvalue(b['record'].get('abstract'))):b['record']=x
        filelog.append({'issn':issn,'canonical_issn':j['canonical_issn'],'title':j['title'],'records':n,'checkpoint_records':state['records_saved'],'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
        if n!=state['records_saved']:raise ValueError((issn,n,state['records_saved']))
    overrides={}
    ov=HERE/'semantic_overrides.csv'
    if ov.exists():
        overrides={x['doi'].casefold().strip() or 'title:'+norm(x['title']):x for x in csv.DictReader(ov.open(encoding='utf-8-sig'))}
    rows=[]
    for i,(key,b) in enumerate(sorted(bank.items()),1):
        x=b['record'];doi=str(x.get('DOI','')).casefold().strip();title=textvalue(x.get('title'));abstract=textvalue(x.get('abstract'))
        d=firstdate(x);ds=window(d);cat,reason,triggers,excerpt=classify(title,abstract)
        if ds.startswith('outside_'):cat,reason='E','Publication metadata places earliest explicit online/print date outside the frozen window.'
        if doi.endswith('.supp') or x.get('type')=='component' or title.casefold().startswith(('supplemental material','supplementary material')):
            cat,reason='E','Supplementary component DOI, not an independent article candidate.'
        status='candidate_for_semantic_check' if cat in 'ABCD' else ('pending_absent_abstract' if cat=='U' else 'screened_no_target_signal')
        semantic='automated_rule_triage_only'
        if key in overrides:
            o=overrides[key];cat=o['category'];reason=o['reason'];semantic=o.get('evidence_basis','agent_semantic_review_title_only')
            status='candidate_only_not_included' if cat in 'ABCD' else ('pending_absent_abstract' if cat=='U' else 'excluded_at_metadata_level')
        row=dict(zip(FIELDS,[f'CRS-{i:05d}',doi,title,textvalue(x.get('container-title')),';'.join(sorted(b['journals'])),d[:4],d,ds,x.get('type',''),bool(abstract),'title_and_registered_abstract' if abstract else 'title_metadata_only',cat,status,';'.join(triggers),excerpt,reason,md.get(doi) or mt.get(norm(title),''),';'.join(sorted(set(qd.get(doi,[])+qt.get(norm(title),[])))),'https://doi.org/'+doi if doi else x.get('URL',''),';'.join(sorted(b['files'])),semantic]))
        rows.append(row)
    writer(HERE/'crossref_records_screened.csv',rows)
    pool=[x for x in rows if x['triage_category'] in 'ABCD']
    writer(HERE/'crossref_method_candidates.csv',pool)
    # A compact register preserves discovery leads that an incomplete Crossref
    # deposit set does not contain; it never fills the raw collection retroactively.
    categories={'direct_simulation_or_method_example':'A','synthetic_subject_validity':'B','adjacent_formal_or_interaction_methods':'C','methodological_context':'C','boundary_or_metadata_only':'D'}
    qrows=[]
    bydoi={x['doi']:x for x in rows if x['doi']};bytitle={norm(x['title']):x for x in rows}
    for x in queue:
        doi=str(x.get('doi') or '').casefold().strip();hit=bydoi.get(doi) or bytitle.get(norm(x['title']))
        qrows.append({'queue_id':x['queue_id'],'title':x['title'],'venue':x['venue'],'doi':doi,'year':x.get('window_year') or x.get('source_year'),'category':categories.get(x['category'],'D'),'prior_high_priority':x.get('high_value_next_reading',False),'master_record_id':md.get(doi) or mt.get(norm(x['title']),''),'crossref_screen_id':hit['screen_id'] if hit else '', 'crossref_retrieval_status':'matched_retrieved' if hit else 'not_in_retrieved_snapshot','evidence_level':x['evidence_level'],'relevance':x['relevance'],'source_url':';'.join(x['source_urls']),'status':'candidate_only_no_master_update'})
    writer(HERE/'discovery_queue_crosswalk.csv',qrows,list(qrows[0]))
    per=[]
    for issn in sorted({x['canonical_issn'] for x in universe}):
        z=[x for x in rows if issn in x['canonical_issns'].split(';')]
        per.append({'canonical_issn':issn,'records_title_screened':len(z),'with_abstract':sum(x['abstract_available'] for x in z),'without_abstract':sum(not x['abstract_available'] for x in z),'A':sum(x['triage_category']=='A' for x in z),'B':sum(x['triage_category']=='B' for x in z),'C':sum(x['triage_category']=='C' for x in z),'D':sum(x['triage_category']=='D' for x in z),'E':sum(x['triage_category']=='E' for x in z),'pending_absent_abstract':sum(x['triage_category']=='U' for x in z),'existing_master_matches':sum(bool(x['master_record_id']) for x in z)})
    writer(HERE/'english_screening_by_journal.csv',per,list(per[0]))
    summary={'as_of':'2026-11-29','rule_version':RULE_VERSION,'stage':'breadth_metadata_screen_only','completed_issn_files':len(filelog),'canonical_journals_with_records':sum(x['records_title_screened']>0 for x in per),'raw_endpoint_records':sum(x['records'] for x in filelog),'unique_doi_or_title_records':len(rows),'abstract_available':sum(x['abstract_available'] for x in rows),'categories':dict(collections.Counter(x['triage_category'] for x in rows)),'candidate_semantically_reviewed':sum(x['semantic_review_status'].startswith('agent') for x in pool),'candidate_rule_only':sum(not x['semantic_review_status'].startswith('agent') for x in pool),'master_matched_records':sum(bool(x['master_record_id']) for x in rows),'discovery_queue_matches':sum(bool(x['crossref_screen_id']) for x in qrows),'scope':'All successfully retrieved records receive title triage; registered abstracts used where present. U means missing abstract unresolved, E automated negatives are not a human exhaustive exclusion. Categories are candidates, never master inclusion. DOI union across aliases.','date_rule':'Earliest explicit online or print metadata date, fallback published/issued. Partial 2026 dates remain year-level provisional. Earliest pre-2022 dates outside, even if issue year >=2022.','no_raw_abstract_commit':True,'inputs':filelog}
    (HERE/'screening_manifest.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in summary.items() if k!='inputs'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
