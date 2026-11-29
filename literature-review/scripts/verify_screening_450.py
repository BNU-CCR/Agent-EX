"""Integrity checks for screening delivery; does not certify human scholarly agreement."""
import csv,json,hashlib,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports/2026-11-30-meeting'
DATE='2026-11-29'
SOURCE_HASHES={'data/literature_master.csv':'2b4572280ea1a8f61076434f106869079bbf4eeaf8f300308bbeab6673c99ccc','data/method_breadth_candidates_2026-11-29.csv':'e992cdb8bf697d480d7d53b9b2b33777058e704ed2c71ecb4971b8c8683359f9'}
def read(name):return list(csv.DictReader((OUT/name).open(encoding='utf-8-sig',newline='')))
for name,expected in SOURCE_HASHES.items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,('source_changed',name)
u=read(f'SCREENING_UNIVERSE_{DATE}.csv');a=read(f'SCREENING_REVIEW_ALL_{DATE}.csv');p=read(f'SCREENING_REVIEW_PRIORITY_{DATE}.csv');s=read(f'SCREENING_NEW_SEEDS_{DATE}.csv')
assert len(u)==len(a)==450 and len({r['record_id'] for r in a})==450
assert {r['record_id'] for r in u}=={r['record_id'] for r in a}
source_ids=[v for r in u for v in r['source_ids'].split(';')]
assert len(source_ids)==460 and len(set(source_ids))==460
master=list(csv.DictReader((ROOT/'data/literature_master.csv').open(encoding='utf-8-sig')))
breadth=list(csv.DictReader((ROOT/'data/method_breadth_candidates_2026-11-29.csv').open(encoding='utf-8-sig')))
assert set(source_ids)=={r['record_id'] for r in master}|{r['pool_id'] for r in breadth}
assert sum(';' in r['source_ids'] for r in u)==10
assert len({doi for doi in [r['doi'].casefold().strip() for r in u if r['doi']]})==sum(bool(r['doi']) for r in u),'duplicate_nonempty_DOI_within_union'
assert Counter(r['review_scope'] for r in a)=={'priority_293':293,'boundary_157':157}
required=['record_id','title','authors','year','venue','research_object','simulation_execution','research_question','simulation_method','core_findings','academic_contribution','distinctiveness','representativeness_reason','relevance_0to3','representativeness_0to3','contribution_0to3','narrative_value_0to3','screening_recommendation','specific_reason','evidence_basis','evidence_level','pending_questions','human_review_priority','pilot_override_proposal']
decisions={'重点候选','试纳入','待核','背景','排除'}
for r in a+s:
    for key in required:assert str(r.get(key,'')).strip(),(r['record_id'],'empty',key)
    assert r['screening_recommendation'] in decisions
    for key in ['relevance_0to3','representativeness_0to3','contribution_0to3','narrative_value_0to3']:
        assert str(r[key]) in ('0','1','2','3','unknown','pending'),(r['record_id'],key,r[key])
assert len(s)==7 and len({r['record_id'] for r in s})==7
assert not ({r['record_id'] for r in s}&{r['record_id'] for r in a})
doi=lambda v:re.sub(r'^https?://(?:dx\.)?doi.org/','',v.casefold().strip())
norm=lambda v:re.sub(r'[^\w]','',v.casefold())
assert not ({doi(r['doi']) for r in s if r['doi']}&{doi(r['doi']) for r in a if r['doi']})
assert not ({norm(r['title']) for r in s}&{norm(r['title']) for r in a})
assert len({r['record_id'] for r in p})==len(p)
assert {r['record_id'] for r in p}<={r['record_id'] for r in a}
assert {r['record_id'] for r in a if r['priority_queue_reason']!='not_in_priority_queue'}=={r['record_id'] for r in p}
original={r['record_id']:r['screening_status'] for r in master}
assert sum(v=='included' for v in original.values())==79
for r in a:
    if r['record_id'] in original:assert r['original_screening_status']==original[r['record_id']]
pilot={r['record_id']:r for r in read(f'SCREENING_PILOT_40_{DATE}.csv')}
overrides=[]
for r in a:
    if r['record_id'] in pilot and r['screening_recommendation']!=pilot[r['record_id']]['pilot_recommendation']:
        assert len(r['pilot_override_proposal'])>25,r['record_id'];overrides.append(r['record_id'])
for name in ['SCREENING_GAPS_AND_SEEDS','SCREENING_REVIEW_SUMMARY']:
    assert (OUT/f'{name}_{DATE}.md').stat().st_size>1000
descriptive=read(f'SCREENING_DESCRIPTIVE_COUNTS_{DATE}.csv')
for dimension in {r['dimension'] for r in descriptive}:
    assert sum(int(r['record_count']) for r in descriptive if r['dimension']==dimension)==450,dimension
result={'status':'PASS_integrity_only','baseline':450,'source_records':460,'duplicate_pairs':10,'new_seeds':7,'total_records_after_targeted_gaps':457,
        'decisions_baseline':dict(Counter(r['screening_recommendation'] for r in a)),
        'decisions_seeds':dict(Counter(r['screening_recommendation'] for r in s)),
        'priority_queue':len(p),'pilot_decision_overrides':overrides,'source_hashes_preserved':True,
        'old_included':dict(Counter(r['screening_recommendation'] for r in a if r['original_screening_status']=='included'))}
print(json.dumps(result,ensure_ascii=False,indent=2))
