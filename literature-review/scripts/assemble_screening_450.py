"""Join explicitly authored reviews to the union. Scores never assign dispositions."""
import csv,json,hashlib,os,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports/2026-11-30-meeting'
WORK=Path(os.environ['LOCALAPPDATA'])/'Temp/agentex-screening-450'
DATE='2026-11-29'
DECISIONS=['重点候选','试纳入','待核','背景','排除']
def readcsv(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def writecsv(p,data):
    keys=list(dict.fromkeys(k for r in data for k in r))
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(data)
universe=readcsv(OUT/f'SCREENING_UNIVERSE_{DATE}.csv')
pilots={r['record_id']:r for r in readcsv(OUT/f'SCREENING_PILOT_40_{DATE}.csv')}
master={r['record_id']:r for r in readcsv(ROOT/'data/literature_master.csv')}
evidence={}
reviews=[]
for i in (1,2,3):
    reviews += [json.loads(l) for l in (WORK/f'review_{i}.jsonl').open(encoding='utf-8-sig') if l.strip()]
    for l in (WORK/f'evidence_{i}.jsonl').open(encoding='utf-8'):
        p=json.loads(l);evidence[p['universe']['record_id']]=p
assert len(reviews)==450 and len({r['record_id'] for r in reviews})==450
byid={r['record_id']:r for r in reviews}
assert set(byid)=={r['record_id'] for r in universe}
allrows=[]
for u in universe:
    r=dict(u);r.update(byid[u['record_id']]);m=master.get(r['record_id'],{});p=evidence[r['record_id']]
    r['publication_year']=re.search(r'\d{4}',r['year']).group()
    r['first_online_date']=m.get('online_first_date','') or 'unknown'
    r['preprint_date']=m.get('preprint_date','') or 'not_recorded'
    r['document_type']=m.get('document_type','') or 'source_pool_article_identity_not_rechecked'
    r['disciplinary_home']=m.get('disciplinary_home','') or 'unknown:not_coded_in_source_pool'
    r['historical_core_level']=m.get('core_level','') or 'not_applicable'
    r['historical_method_tier']=m.get('method_relevance_tier','') or 'not_applicable'
    r['pilot_recommendation']=pilots.get(r['record_id'],{}).get('pilot_recommendation','not_in_pilot')
    r['date_qualification_caution']=m.get('date_basis','') if m.get('date_eligibility') in ('date_pending','ineligible') else 'none_additional;retain_source_date_status'
    r['available_abstract_count']=str(sum(bool(x.get('abstract')) for x in p['extra_evidence']))
    r['existing_card_reused']='yes' if 'reading_card' in p else 'no'
    level=r['evidence_level'].casefold()
    r['evidence_basis_group']=('existing_fulltext_card_reused' if 'reading_card' in p else
        'mixed_abstract_summary_or_metadata' if 'summary_or_metadata' in level else
        'metadata_or_abstract_pending' if level=='metadata' or any(t in level for t in ('metadata_only','title_metadata','abstract_pending','volume_year','publication_list','university_list','national_literature')) else
        'abstract_or_selected_excerpt' if 'abstract' in level or 'publisher_title' in level else
        'prior_content_summary_or_partial_text')
    r['review_date']=DATE
    r['review_status']='AI_evidence_based_proposal;human_adjudication_required'
    r['review_unit']='bibliographic_record;not_proven_independent_study'
    reasons=[]
    if r['screening_recommendation']=='重点候选':reasons.append('重点候选：比较学术贡献与最终分享价值')
    if r['screening_recommendation']=='待核' and r['human_review_priority']=='high':reasons.append('高价值待核：对象/资格/贡献缺口')
    if r['original_screening_status']=='included' and r['screening_recommendation']!='重点候选':reasons.append('旧included与新优先判断不同：不改历史状态')
    if r['original_screening_status'] in ('candidate','frontier','excluded') and r['screening_recommendation']=='重点候选':reasons.append('旧非纳入条目建议提升')
    if r['pilot_override_proposal'] not in ('not_applicable','none','not_applicable:not_in_pilot','not_applicable:new_seed','not_in_pilot','不适用','无','无；与试筛一致') and r['record_id'] in pilots and r['screening_recommendation']!=r['pilot_recommendation']:reasons.append('试筛异议：须人工复核新增证据')
    if r['human_review_priority']=='high' and not reasons:reasons.append('逐篇指定的高优先复核')
    r['priority_queue_reason']='; '.join(reasons) or 'not_in_priority_queue'
    assert r['screening_recommendation'] in DECISIONS
    if r['record_id'] in pilots and r['screening_recommendation']!=r['pilot_recommendation']:
        assert r['pilot_override_proposal'] not in ('','none','not_applicable'),r['record_id']
    allrows.append(r)
writecsv(OUT/f'SCREENING_REVIEW_ALL_{DATE}.csv',allrows)
priority=[r for r in allrows if r['priority_queue_reason']!='not_in_priority_queue']
# Work queue only; not a final academic rank and not ordered by diagnostic score.
priority.sort(key=lambda r:(0 if r['screening_recommendation']=='重点候选' else 1,r['record_id']))
writecsv(OUT/f'SCREENING_REVIEW_PRIORITY_{DATE}.csv',priority)
seeds=json.loads((ROOT/'scripts/screening_seed_records_2026_11_29.json').read_text(encoding='utf-8'))
for s in seeds:
    assert not any(s['doi'].casefold()==u['doi'].casefold() for u in universe if u['doi']),s['record_id']
    s['review_scope']='new_seed_not_in_450';s['review_date']=DATE;s['review_status']='AI_evidence_based_proposal;human_adjudication_required'
writecsv(OUT/f'SCREENING_NEW_SEEDS_{DATE}.csv',seeds)
descriptive=[]
for dimension in ['source_tables','review_scope','original_screening_status','screening_recommendation','publication_year','disciplinary_home','historical_method_tier','evidence_basis_group']:
    groups={r[dimension] for r in allrows}
    for value in sorted(groups):
        group=[r for r in allrows if r[dimension]==value]
        descriptive.append(dict(dimension=dimension,value=value or 'not_applicable',record_count=len(group),
            key_candidates=sum(r['screening_recommendation']=='重点候选' for r in group),
            provisional_include=sum(r['screening_recommendation']=='试纳入' for r in group),
            scope='original_450_records_only',note='descriptive_existing_fields;not_thematic_quotas;discipline_unknown_not_inferred_from_venue'))
writecsv(OUT/f'SCREENING_DESCRIPTIVE_COUNTS_{DATE}.csv',descriptive)
intake=json.loads((WORK/'intake_manifest.json').read_text(encoding='utf-8'))
stats={'baseline':len(allrows),'source_master':241,'source_breadth':219,'duplicates':10,'priority_method_scope':293,'boundary_scope':157,
       'dispositions':dict(Counter(r['screening_recommendation'] for r in allrows)),
       'old_included':dict(Counter(r['screening_recommendation'] for r in allrows if r['original_screening_status']=='included')),
       'priority_queue':len(priority),'new_seeds':len(seeds),'seed_dispositions':dict(Counter(r['screening_recommendation'] for r in seeds)),
       'evidence_levels':dict(Counter(r['evidence_level'] for r in allrows)),
       'pilot_overrides':[r['record_id'] for r in allrows if r['record_id'] in pilots and r['screening_recommendation']!=r['pilot_recommendation']],
       'records_with_actual_cached_abstract':sum(int(r['available_abstract_count'])>0 for r in allrows),
       'cards_reused':sum(r['existing_card_reused']=='yes' for r in allrows),
       'unknown_authors':sum(r['authors'] in ('','unknown') for r in allrows),
       'source_hashes':{k:v for k,v in intake.items() if k.endswith('_sha256')},
       'dedup_pairs':intake['merges']}
(WORK/'assembled_stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(stats,ensure_ascii=False,indent=2))
