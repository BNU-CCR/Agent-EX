"""Breadth pass: deterministic title/available-abstract triage; no human/double-screen claim."""
import csv,json,re,html,unicodedata,collections,hashlib
from pathlib import Path
from urllib.parse import urlparse,parse_qs
OUT=Path(__file__).resolve().parent
SPRINT=OUT.parent
RAW=Path(r'C:/Users/Bai Yuexi/AppData/Local/Temp/agentex-coverage-20261129/chinese')
BASE=SPRINT.parent

def norm(x):return re.sub(r'[^\w]','',unicodedata.normalize('NFKC',x or '')).lower()
master=list(csv.DictReader((BASE/'data/literature_master.csv').open(encoding='utf-8-sig')))
master_titles={norm(x['title']):x['record_id'] for x in master}
queue=json.loads((SPRINT/'discovery_queue.json').read_text(encoding='utf-8'))['records']
queue_titles={norm(x['title']):x['queue_id'] for x in queue}
legacy={norm(x['title']):x for x in json.loads((SPRINT/'cssci_screening.json').read_text(encoding='utf-8'))['new_leads']}

# Concrete method signals; generic multi-stakeholder discourse and figurative 'replication' are not ABM.
A=re.compile(r'\bABM\b|NetLogo|人工社会|社会仿真|社会模拟|基于主体(?:的)?(?:模型|建模|仿真|模拟)|基于行动者(?:的)?(?:模型|建模|仿真|模拟)|主体.{0,8}建模|(?:多智能体|多主体).{0,18}(?:模拟|仿真)|agent.based',re.I)
B=re.compile(r'(?:合成|硅基|虚拟)(?:被试|参与者|受访者)|硅基样本|合成样本|谁更像.?人|(?:大语言模型|大模型|LLM).{0,18}(?:复刻|复现|合成样本)|(?:复刻|复现).{0,18}(?:传播学实验|人类行为|真人)',re.I)
C=re.compile(r'演化博弈|系统动力学|形式模型|数学模型|数理模型|计算决策|计算模型|计算实验|计算模拟|马尔可夫|微观模拟|仿真实验|数值仿真|模型仿真|动态仿真|仿真模型|计算机模拟|计算机仿真|simulation',re.I)
D=re.compile(r'算法审计|虚拟代理测试|多智能体|(?:智能体|虚拟代理).{0,20}(?:工作流|流程|新闻|编辑|出版)',re.I)
EXTRA=re.compile(r'数字孪生|(?:智能体|agent).{0,20}(?:仿真|模拟)|(?:仿真|模拟).{0,20}(?:智能体|agent)',re.I)
allrows=[]
for name in ['portal_records.jsonl','cjjc_records.jsonl','nssd_records.jsonl','other_records.jsonl']:
 f=RAW/name
 if f.exists():allrows.extend(json.loads(z) for z in f.read_text(encoding='utf-8').splitlines() if z.strip())
# Source-record identity, not URL query decorations, is the NSSD deduplication key.
rr={}
for x in allrows:
 ident=x.get('source_record_id') or parse_qs(urlparse(x['url']).query).get('id',[x['url']])[0]
 rr[(x['venue_id'],ident)]=x
processed=[];candidates=[]
for i,x in enumerate(rr.values(),1):
 title=x['title'];ab=x.get('abstract','');text=html.unescape(title+' '+ab);tags=[]
 for name,pat in [('A',A),('B',B),('C',C),('D',D),('extra',EXTRA)]:
  if pat.search(text):tags.append(name)
 if 'B' in tags:tier='B';reason='合成参与者／实验复刻／人类表示效度线索；区别于闭环人工社会'
 elif 'D' in tags and any(t in text for t in ['算法审计','虚拟代理测试']):tier='D';reason='真实平台审计或虚拟代理测试；不自动算主体间内生互动'
 elif 'A' in tags:tier='A';reason='题名或摘要明确人工社会／ABM／主体仿真方法线索，保留直接方法候选'
 elif 'C' in tags:tier='C';reason='形式模型、数值仿真或计算建模相邻方法；与ABM分层'
 elif 'D' in tags or 'extra' in tags:tier='D';reason='智能体／数字孪生或工作流相邻线索，目标社会过程需进一步判断'
 else:tier='E' if ab else 'U';reason='可用题名／摘要未见目标方法线索' if ab else '题名未见目标方法线索；摘要缺失，保留待查而非无关定论'
 # Focused assistant semantic adjudication of concrete lexical false positives.
 overrides={norm('知识资源视角下“知沟”演化机制研究——基于糖域模型仿真的方法'):('A','官方公共题录明确糖域模型仿真与知沟演化，暂定直接模拟候选；摘要及实际主体模型细节待核'),norm('中国广告产业的时空特征和影响因素研究——基于31个省区市1999—2019年面板数据的实证分析'):('E','摘要为面板资料统计分析；马尔可夫链等词不证明人工社会或仿真研究；助理语义复判'),norm('流动的隐私边界何在：在线健康信息的表露机制研究'):('E','摘要以隐私表露的经验机制分析为主，未证实目标社会模拟方法；助理语义复判'),norm('大模型驱动的社会仿真实验室：人工智能时代传播研究的理论想象与路径建构'):('C','仅题录支持社会仿真实验室的理论／议程讨论，不当作已运行的主体模拟；摘要待补'),norm('基于演化博弈的互联网广告流量欺诈现象的仿真实验与治理启示'):('A','正式摘要明确用NetLogo构造广告流量交易行动者模型并运行六项仿真实验，非仅演化博弈关键词'),norm('疫情信息怎样影响疫情演化：一个计算实验模型'):('A','正式摘要明确ABM人工社会与病毒／信息／干预条件交互，直接模拟先例'),norm('集体把关：竞争传播环境和意见交互阈值的作用'):('A','正式摘要明确NetLogo多主体仿真及竞争传播／交互阈值操纵；复用CN019'),norm('谁更像“人”?模型类型与人格设定对大语言模型复刻传播学实验准确率的影响'):('B','正式摘要为四LLM及人格条件复刻真人传播实验；合成被试有效性，非多主体互动'),norm('从1到N：中国电视节目演化博弈论'):('C','题名有演化博弈形式化线索；是否研究／评论及是否实际仿真待摘要核实，暂留邻近候选'),norm('新媒体管理“首违不罚”制度的哲理分析与数学模型'):('C','题名明确数学模型先例但仅题录，暂列形式化邻近层，不声称ABM或数值仿真'),norm('Sora驱动下的融合出版新技术新业态新模式分析'):('E','摘要讨论出版技术与内容生成，不是合成被试／人类实验复刻；助理语义复判'),norm('国产现实主义游戏批判——概念、文体、模式以及时间性'):('D','游戏作为数值社会表征的批评，非作者实做ABM；方法边界，助理语义复判'),norm('《意——数字孪生空间设计》(环境空间设计)'):('E','设计作品而非社会模拟研究；助理题名复判'),norm('《“阅读之灯·数字孪生”之主效果图》等'):('E','设计作品而非社会模拟研究；助理题名复判')}
 overrides[norm('5G时代新闻传播学在线实践教学的国际经验')]=('D','摘要建议虚拟仿真实验与混合式教学，属于教育训练应用／方法边界，不是作者实施的社会过程模拟')
 if norm(title) in overrides:tier,reason=overrides[norm(title)]
 existing=master_titles.get(norm(title),'');q=queue_titles.get(norm(title),'')
 row={k:x.get(k,'') for k in ['venue_id','journal','title','year','issue','url','authors','source_toc_url']}
 row.update(screen_id=f'CN-BREADTH-{i:05d}',tier=tier,reason=reason,evidence_level='abstract' if ab else 'metadata',abstract_available=bool(ab),screening_basis=('agent_semantic_review_title_abstract' if ab else 'agent_semantic_review_metadata_with_abstract_pending') if norm(title) in overrides else 'rule_title_and_available_abstract',signals=';'.join(tags),existing_master_id=existing,existing_sprint_queue_id=q,disposition=('existing_master' if existing else 'existing_sprint_queue' if q else 'new_candidate' if tier in 'ABCD' else 'abstract_pending' if tier=='U' else 'screened_no_method_signal'),abstract_followup='not_required_for_this_breadth_stage' if ab else 'pending_missing_abstract',doi='')
 if tier in 'ABCD':
  old=legacy.get(norm(title),{});row['doi']=old.get('doi') or ''
  candidates.append(row)
 processed.append(row)
# Integrate the independently acquired three-journal supplement by stable source ID.
extra=SPRINT/'chinese_extra/records_screened.csv'
if extra.exists():
 for x in csv.DictReader(extra.open(encoding='utf-8-sig')):
  title=x['title'];tier=x['category'];existing=x.get('existing_master_id') or master_titles.get(norm(title),'');q=x.get('existing_discovery_queue_id') or queue_titles.get(norm(title),'')
  row={k:x.get(k,'') for k in ['venue_id','journal','title','year','issue','url','authors','source_toc_url']}
  row.update(screen_id=x['candidate_id'],tier=tier,reason=x['relevance'],evidence_level='metadata',abstract_available=False,
   screening_basis='agent_semantic_review_metadata_with_abstract_pending' if tier in 'ABCD' else 'rule_title_only_abstract_pending',
   signals=x.get('method_category',''),existing_master_id=existing,existing_sprint_queue_id=q,
   disposition='existing_master' if existing else 'existing_sprint_queue' if q else 'new_candidate' if tier in 'ABCD' else 'abstract_pending',
   abstract_followup='pending_missing_abstract',doi=x.get('doi',''))
  processed.append(row)
  if tier in 'ABCD':candidates.append(row)
for name,rows in [('records_screened.csv',processed),('candidates.csv',candidates)]:
 if rows:
  with (OUT/name).open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
summary={'date':'2026-11-29','records_input':len(allrows),'extra_records':504 if extra.exists() else 0,'records_unique':len(processed),'abstracts_available':sum(x['abstract_available'] for x in processed),'tier_counts':dict(collections.Counter(x['tier'] for x in processed)),'candidate_count':len(candidates),'candidate_dispositions':dict(collections.Counter(x['disposition'] for x in candidates)),'screening_scope':'deterministic screening of every retrieved title and available abstract; selected method candidates receive assistant semantic adjudication; missing abstracts remain pending; no human or independent double screening','raw_files':[str(RAW/x) for x in ['portal_records.jsonl','cjjc_records.jsonl','nssd_records.jsonl','other_records.jsonl'] if (RAW/x).exists()],'extra_evidence':'../chinese_extra/screening_manifest.json'}
(OUT/'screening_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
for x in candidates:print(x['screen_id'],x['venue_id'],x['tier'],x['title'],x['existing_master_id'] or x['existing_sprint_queue_id'])
