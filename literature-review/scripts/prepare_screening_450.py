"""Build immutable-source union and evidence packets; never assigns academic decisions."""
import csv, json, re, hashlib, os
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports/2026-11-30-meeting'
WORK = Path(os.environ.get('LOCALAPPDATA', str(Path.home()))) / 'Temp/agentex-screening-450'
WORK.mkdir(parents=True, exist_ok=True)
def rows(path):
    return list(csv.DictReader(path.open(encoding='utf-8-sig', newline='')))
def norm(s):
    return re.sub(r'[^\w]', '', s.casefold())
def doi(s):
    return re.sub(r'^https?://(?:dx\.)?doi.org/', '', s.strip().lower())
def writecsv(path, data):
    keys=list(dict.fromkeys(k for r in data for k in r))
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(data)

master=rows(ROOT/'data/literature_master.csv')
breadth=rows(ROOT/'data/method_breadth_candidates_2026-11-29.csv')
closing={r['pool_id']:r for r in rows(ROOT/'coverage-sprint-2026-11-29/closing/method_evidence_59.csv')}
pilot={r['record_id']:r for r in rows(OUT/'SCREENING_PILOT_40_2026-11-29.csv')}
packets={r['record_id']:{'master':r,'breadth':[],'extra_evidence':[]} for r in master}
universe=[]; merges=[]
for r in master:
    universe.append(dict(record_id=r['record_id'], source_ids=r['record_id'], source_tables='literature_master.csv',
        original_screening_status=r['screening_status'],original_breadth_tier='',work_id=r['work_id'],title=r['title'],
        authors=r['authors'],year=r['volume_year'] or r['online_first_date'] or r['preprint_date'],venue=r['venue'],doi=r['doi'],
        source_url=r['official_url'] or r['metadata_evidence_url'],date_basis=r['date_basis'],date_eligibility=r['date_eligibility'],
        original_reading_status=r['reading_status'],dedup_evidence='master_source_record',review_scope='priority_293',
        related_versions=r['related_versions'],version_caution=''))
for b in breadth:
    matches=[r for r in master if (doi(b['doi']) and doi(r['doi'])==doi(b['doi'])) or norm(b['title'])==norm(r['title'])]
    assert len(matches)<=1,(b['pool_id'],matches)
    if matches:
        m=matches[0]; key=m['record_id'];u=next(r for r in universe if r['record_id']==key)
        evidence='normalized_title_exact'
        if doi(b['doi']) and doi(b['doi'])==doi(m['doi']): evidence+=';nonempty_DOI_exact'
        else: evidence+=';same_venue;source_year_checked;DOI_missing_on_one_or_both'
        u['source_ids']+=';'+b['pool_id'];u['source_tables']+=';method_breadth_candidates_2026-11-29.csv'
        u['original_breadth_tier']=b['tier'];u['dedup_evidence']=evidence
        u['bibliographic_conflicts']='source_year_difference_master_'+u['year']+'_breadth_'+b['year']+';online_first_vs_issue_requires_distinction' if u['year']!=b['year'] else 'none_identified'
        merges.append({'master_id':key,'breadth_id':b['pool_id'],'evidence':evidence,'master_title':m['title'],'breadth_title':b['title'],'master_venue':m['venue'],'breadth_venue':b['journal'],'master_year':u['year'],'breadth_year':b['year']})
        packets[key]['breadth'].append(b)
    else:
        key=b['pool_id'];packets[key]={'master':{},'breadth':[b],'extra_evidence':[]}
        universe.append(dict(record_id=key,source_ids=key,source_tables='method_breadth_candidates_2026-11-29.csv',
            original_screening_status='',original_breadth_tier=b['tier'],work_id='',title=b['title'],authors='unknown',year=b['year'],
            venue=b['journal'],doi=b['doi'],source_url=b['source_url'],date_basis='source_pool_year',date_eligibility='source_pool_2022_onward',
            original_reading_status=b['evidence_level'],dedup_evidence='unique_across_source_tables',review_scope='boundary_157' if b['tier']=='D' else 'priority_293',related_versions='',version_caution=''))
    if b['pool_id'] in closing: packets[key]['extra_evidence'].append({'location':'coverage-sprint-2026-11-29/closing/method_evidence_59.csv#'+b['pool_id'],'content':closing[b['pool_id']]})

# Bibliographic metadata and any registered abstracts already acquired in the breadth pass.
rawbase=Path(os.environ.get('LOCALAPPDATA',''))/'Temp/agentex-coverage-20261129/english/union'
lookup={doi(u['doi']):u for u in universe if u['doi']}
raw_hits=0; abstract_hits=0
for path in rawbase.glob('*.jsonl'):
    for line in path.open(encoding='utf-8'):
        try: r=json.loads(line)
        except ValueError: continue
        u=lookup.get(doi(r.get('DOI','')))
        if not u: continue
        authors='; '.join((' '.join([a.get('given',''),a.get('family','')]).strip() or a.get('name','')) for a in r.get('author',[]))
        if authors and u['authors'] in ('','unknown'): u['authors']=authors
        ab=BeautifulSoup(r.get('abstract',''),'html.parser').get_text(' ',strip=True)
        if ab: abstract_hits+=1
        packets[u['record_id']]['extra_evidence'].append({'location':str(path)+'#DOI='+r['DOI'],'source_url':r.get('URL',''),'abstract':ab,'authors':authors,'evidence_kind':'Crossref_registered_metadata'+('_and_abstract' if ab else '_only')});raw_hits+=1

# Reuse already acquired JASSS HTML; extraction stays explicitly abstract-only.
cache=Path(os.environ.get('LOCALAPPDATA',''))/'Temp/agentex-literature-export'
titlelookup={norm(u['title']):u for u in universe}
html_hits=0
for path in cache.glob('*.html'):
    try: soup=BeautifulSoup(path.read_text(encoding='utf-8',errors='replace'),'html.parser')
    except OSError: continue
    mt=soup.find('meta',attrs={'name':'citation_title'})
    md=soup.find('meta',attrs={'name':'citation_doi'})
    u=lookup.get(doi(md.get('content',''))) if md else None
    if not u and mt: u=titlelookup.get(norm(mt.get('content','')))
    if not u: continue
    ma=soup.find('meta',attrs={'name':'DC.Abstract'})
    ab=ma.get('content','') if ma else ''
    if not ab:
        heading=soup.find(lambda t:t.name in ('h1','h2','h3','h4') and t.get_text(' ',strip=True).lower()=='abstract')
        if not heading: continue
        parts=[]
        for sib in heading.next_siblings:
            if getattr(sib,'name',None) in ('h1','h2','h3','h4'):break
            if getattr(sib,'name',None) in ('p','div'):parts.append(sib.get_text(' ',strip=True))
        ab=' '.join(parts)
    if not ab or len(ab)>14000:continue
    packets[u['record_id']]['extra_evidence'].append({'location':str(path)+'#Abstract','source_url':u['source_url'],'abstract':ab,'evidence_kind':'cached_publisher_abstract'});html_hits+=1

chinese_hits=0
chbase=Path(os.environ.get('LOCALAPPDATA',''))/'Temp/agentex-coverage-20261129'
for path in chbase.glob('chinese*/*.jsonl'):
    for line in path.open(encoding='utf-8'):
        try:r=json.loads(line)
        except ValueError:continue
        u=titlelookup.get(norm(r.get('title','')))
        if not u:continue
        # Repeated cache records are retained as acquisition evidence, not extra studies.
        if r.get('authors') and u['authors'] in ('','unknown'):u['authors']=r['authors']
        ab=BeautifulSoup(r.get('abstract',''),'html.parser').get_text(' ',strip=True)
        if ab:
            packets[u['record_id']]['extra_evidence'].append({'location':str(path)+'#title='+r['title'],'source_url':r.get('url',''),'abstract':ab,'evidence_kind':'cached_chinese_source_abstract'});chinese_hits+=1

for u in universe:
    p=packets[u['record_id']];m=p['master'];card=ROOT/m.get('card_path','')
    # Source card_path may include literature-review prefix.
    if not card.is_file() and m.get('card_path'):card=ROOT.parent/m['card_path']
    if card.is_file():p['reading_card']={'location':str(card.relative_to(ROOT)),'content':card.read_text(encoding='utf-8-sig')}
    if u['record_id'] in pilot:p['pilot']=pilot[u['record_id']]
    p['universe']=u
    if u['record_id'] in ('R012','M051'):u['version_caution']='possible_related_work_R012_M051;not_proven_identical;do_not_count_as_independent_replications'

for u in universe:
    bs=packets[u['record_id']]['breadth']
    u['original_pool_status']=';'.join(b.get('pool_status','') for b in bs) or 'not_in_breadth_pool'
    u['original_pool_evidence_level']=';'.join(b.get('evidence_level','') for b in bs) or 'not_in_breadth_pool'
    u['historical_closing_confirmation_status']=';'.join(closing[b['pool_id']].get('closing_confirmation_status','') for b in bs if b['pool_id'] in closing) or 'not_in_59_closing'
    u['normalized_work_key']='doi:'+doi(u['doi']) if u['doi'] else 'title:'+norm(u['title'])
    u['bibliographic_conflicts']=u.get('bibliographic_conflicts') or 'none_identified_not_full_metadata_audit'
    u['additional_source_urls']=';'.join(dict.fromkeys(b.get('source_url','') for b in bs if b.get('source_url'))) or 'not_recorded'
    u['source_url_role']='historical_source_locator;see_evidence_basis_for_actual_reading_not_necessarily_full_article'
assert len(master)==241 and len(breadth)==219 and len(merges)==10 and len(universe)==450
assert sum(u['review_scope']=='priority_293' for u in universe)==293
writecsv(OUT/'SCREENING_UNIVERSE_2026-11-29.csv',universe)
writecsv(WORK/'dedup_10.csv',merges)
# Round-robin shards retain a mixture of old sources and boundary cases; no thematic quotas.
for i in range(3):
    subset=[packets[u['record_id']] for j,u in enumerate(universe) if j%3==i]
    (WORK/f'evidence_{i+1}.jsonl').write_text('\n'.join(json.dumps(p,ensure_ascii=False) for p in subset),encoding='utf-8')
manifest={'master_sha256':hashlib.sha256((ROOT/'data/literature_master.csv').read_bytes()).hexdigest(),'breadth_sha256':hashlib.sha256((ROOT/'data/method_breadth_candidates_2026-11-29.csv').read_bytes()).hexdigest(),'union':450,'merges':merges,'crossref_hits':raw_hits,'registered_abstract_hits':abstract_hits,'cached_jasss_abstract_hits':html_hits,'cached_chinese_abstract_hits':chinese_hits,'work_directory':str(WORK)}
(WORK/'intake_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in manifest.items() if k!='merges'},ensure_ascii=False))
