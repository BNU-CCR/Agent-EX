"""Freeze twenty source-scoped dispositions from saved manifests and screened rows."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent
SPRINT = OUT.parent
RAW = Path('C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese')


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def truth(x):
    return str(x).lower() in {'true', '1', 'yes'}


def main():
    roster = json.loads((SPRINT/'cssci_screening.json').read_text(encoding='utf-8'))['journals']
    screened = read_csv(OUT/'records_screened.csv')
    groups = defaultdict(list)
    for x in screened:
        groups[x['venue_id']].append(x)
    manifests = {}
    for name in ['portal_issue_manifest.json','cjjc_issue_manifest.json','nssd_issue_manifest.json','other_issue_manifest.json']:
        for x in json.loads((OUT/name).read_text(encoding='utf-8')):
            manifests.setdefault(x['venue_id'], []).append(x)
    extra = {x['venue_id']:x for x in read_csv(SPRINT/'chinese_extra/coverage.csv')}
    portal = {'CNJ003':'cbfx','CNJ009':'qqcm','CNJ015':'whds','CNJ017':'xwxz','CNJ018':'bjzg','CNJ005':'cmgc','CNJ014':'news'}
    nssd = {'CNJ002':'96389X','CNJ004':'86642X','CNJ006':'82254X','CNJ010':'82625A','CNJ011':'84461A','CNJ016':'83042X','CNJ019':'97201X'}
    fields = ['venue_id','journal_title','issn','source','source_url','source_scope','records_retrieved','records_screened','usable_abstracts','missing_abstract','source_result_set_complete','retrieved_records_screened','raw_path','blocked_segment','blocked','screening_basis','notes']
    result = []
    for journal in roster:
        ident=journal['venue_id']; records=groups[ident]; available=sum(truth(x['abstract_available']) for x in records)
        if ident in extra:
            old=extra[ident]
            row={k:old.get(k,'') for k in fields}
            row.update(venue_id=ident,journal_title=journal['title'],source='NSSD public returned-issue set' if ident=='CNJ012' else 'publisher-group reposted TOCs' if ident=='CNJ013' else 'official and public alternate sources attempted',
                       source_url='https://m.ncpssd.cn/journal/details?gch=80902X' if ident=='CNJ012' else 'See ../chinese_extra/source_blockers.json',
                       usable_abstracts=0,blocked=not truth(old['source_result_set_complete']),screening_basis='all acquired titles triaged; selected A/B/C/D assistant metadata adjudication; missing abstracts pending',
                       notes='Extra acquisition merged by source-article ID. Its source scope is not the entire publisher archive.')
            result.append(row)
            continue
        issues=manifests[ident]
        complete=all(x.get('complete') is True for x in issues)
        missing=[str(x['year'])+'#'+str(x['issue']) for x in issues if not x.get('complete')]
        if ident in portal:
            source='CNKI-hosted official journal portal'; source_url=f'https://{portal[ident]}.cbpt.cnki.net/portal/journal/portal/client/index'
            scope=f'All {len(issues)} issue identities exposed by saved official portal index for 2022-2026, including linked supplements; every advertised TOC page followed'
            raw_path=str(RAW/'portal_records.jsonl')
        elif ident in nssd:
            source='NSSD public returned-issue set'; source_url=f'https://m.ncpssd.cn/journal/details?gch={nssd[ident]}'
            scope=f'All {len(issues)} issue identities returned by journal-disclosed getnum API for years2022-2026; regular/priority article links deduplicated by article ID'
            raw_path=str(RAW/'nssd_records.jsonl')
        elif ident=='CNJ007':
            source='Journal official public archive'; source_url='http://cjjc.ruc.edu.cn/CN/article/showOldVolumn.do'
            scope=f'All {len(issues)} 2022+ issue links visible in saved archive response; not a guarantee of every publisher/online-first record'
            raw_path=str(RAW/'cjjc_records.jsonl')
        elif ident=='CNJ001':
            source='Journal official public archive'; source_url='http://bjxb.cessp.org.cn/ch/reader/issue_browser.aspx'
            scope=f'All {len(issues)} 2022+ issue links visible in saved official archive'
            raw_path=str(RAW/'other_records.jsonl')
        else:
            source='National Science and Technology Journal Platform'; source_url='https://opaj.napstic.cn/periodical/kjycb'
            scope=f'{len(issues)} visible2022-2026 issue identities; {sum(x.get("complete") is True for x in issues)} full issue TOC sets closed; one issue partial'
            raw_path=str(RAW/'other_records.jsonl')
        if missing:
            gap='2026#009: advertised4 TOC pages, request page2/page3 return the same article set; only22 unique records obtained from this issue. Two bounded alternative prePage requests still duplicated/skipped. Missing independent page segment unresolved; do not infer zero methods.'
        else:
            gap='No missing pages within the selected saved source set; publisher-only/online-first or records absent from this source remain outside scope.'
        latest=sorted({str(x['issue']) for x in issues if str(x['year'])=='2026'})
        result.append(dict(venue_id=ident,journal_title=journal['title'],issn=journal.get('issn',''),source=source,source_url=source_url,source_scope=scope,
                           records_retrieved=len(records),records_screened=len(records),usable_abstracts=available,missing_abstract=len(records)-available,
                           source_result_set_complete=complete,retrieved_records_screened=bool(records),raw_path=raw_path,blocked_segment=gap,blocked=not complete,
                           screening_basis='deterministic title/available-abstract triage; selected semantic overrides; missing abstracts pending',
                           notes='2026 issue identifiers visible in this source: '+','.join(latest)+'. Source closure is not whole-journal or CNKI database coverage.'))
    assert len(result)==20 and len({x['venue_id'] for x in result})==20
    assert sum(int(x['records_retrieved']) for x in result)==len(screened)
    with (OUT/'coverage.csv').open('w',encoding='utf-8-sig',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=fields);writer.writeheader();writer.writerows(result)
    seed_patterns=[('疫情信息ABM','疫情信息怎样影响疫情演化'),('谁更像人合成被试','模型类型与人格设定对大语言模型复刻传播学实验准确率的影响'),('虚拟代理测试方法边界','虚拟代理测试')]
    checks=[]
    for label,pattern in seed_patterns:
        found=[x for x in screened if pattern in x['title']]
        checks.append(dict(seed=label,retrieved=bool(found),matches=[{k:x[k] for k in ['screen_id','venue_id','title','tier','evidence_level','existing_master_id','existing_sprint_queue_id']} for x in found],scope_note='Checks known seeds only; not evidence of complete recall. Missing seeds remain in prior discovery queue where relevant.'))
        if not found:
            raw_titles=set()
            for line in (RAW/'portal_records.jsonl').read_text(encoding='utf-8').splitlines():
                item=json.loads(line)
                if '虚拟代理测试' in item.get('abstract',''):
                    raw_titles.add(item['title'])
            signal_matches=[x for x in screened if x['title'] in raw_titles]
            checks[-1].update(method_rule_would_match=True,prior_queue_ids=['SPRINT-20261129-026','SPRINT-20261129-028'],
                method_signal_retrieved=bool(signal_matches),method_signal_matches=[{k:x[k] for k in ['screen_id','venue_id','title','tier','evidence_level']} for x in signal_matches],
                gap='One bounded raw-HTML check found neither exact old queue title. The virtual-agent-testing signal occurs in two other retrieved 2025 article abstracts and was correctly classified D, so this is not a lexical-screen or parse omission. Old queue26 (International Journalism2026 inferred from author bibliography) still needs formal year/venue confirmation; old queue28 is in News Reporter whose2022-2025 and most2026 issues remain uncovered. Neither old lead deleted or substituted with the two different articles.')
    (OUT/'seed_checks.json').write_text(json.dumps({'date':'2026-11-29','checks':checks},ensure_ascii=False,indent=2),encoding='utf-8')
    summary=dict(journals=20,source_sets_closed=sum(truth(x['source_result_set_complete']) for x in result),retrieved_sets_triaged=sum(truth(x['retrieved_records_screened']) for x in result),records=len(screened),usable_abstracts=sum(int(x['usable_abstracts']) for x in result),missing_abstracts=sum(int(x['missing_abstract']) for x in result),categories=dict(Counter(x['tier'] for x in screened)),blocked_journals=[x['journal_title'] for x in result if truth(x['blocked'])])
    (OUT/'coverage_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))


if __name__=='__main__':main()
