"""Describe the saved academic proposals without changing them or imposing quotas."""
import csv,json
from pathlib import Path
from collections import Counter,defaultdict
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'reports/2026-11-30-meeting';DATE='2026-11-29'
def read(name):return list(csv.DictReader((OUT/name).open(encoding='utf-8-sig')))
a=read(f'SCREENING_REVIEW_ALL_{DATE}.csv');s=read(f'SCREENING_NEW_SEEDS_{DATE}.csv');p=read(f'SCREENING_REVIEW_PRIORITY_{DATE}.csv')
byid={r['record_id']:r for r in a};counts=Counter(r['screening_recommendation'] for r in a);combined=counts+Counter(r['screening_recommendation'] for r in s)
def table(headers,rows):
    clean=lambda v:str(v).replace('|','／').replace('\n',' ')
    return '|'+ '|'.join(headers)+'|\n|'+'|'.join('---' for _ in headers)+'|\n'+''.join('|'+ '|'.join(clean(v) for v in row)+'|\n' for row in rows)
parts=['# 第二轮全量文献遴选报告\n',
f'判断截止：2026-11-29（Asia/Shanghai）；输入分支同步至`e40ac3d`。**450条原池已逐条复筛，新增7项定向补漏，共457条工作记录。建议暂定保留{combined["重点候选"]+combined["试纳入"]}项，其中重点候选{combined["重点候选"]}、试纳入{combined["试纳入"]}；这是AI辅助学术建议，未宣布人工正式纳入，也未确定30篇。**\n',
'## 数量与范围\n',
table(['集合','重点候选','试纳入','待核','背景','排除','总数'],[
['原450条']+[counts[k] for k in ['重点候选','试纳入','待核','背景','排除']]+[450],
['新增作品']+[Counter(r['screening_recommendation'] for r in s)[k] for k in ['重点候选','试纳入','待核','背景','排除']]+[7],
['合计']+[combined[k] for k in ['重点候选','试纳入','待核','背景','排除']]+[457]]),
'241条主库＋219条广度源记录−10项跨表重复＝450条。全部460个源ID留在统一索引，10项对账见查漏报告。优先范围293条（241主库＋52广度A/B/C新增）；边界157条另行逐篇复核。R012/M051的实质版本关系仍未解决，因此这些是**书目工作记录数，不是独立作品/实验数**；去重没有把尚不确定的版本强行合并。\n',
'正向建议数高于80—120的参考规模。原因是先按实际问题与贡献保留了大量有辨识度的传统ABM和经验模拟，而没有按主题配额或分数截断；其中试纳入是比较候选，不意味着每项都值得在有限篇幅详细叙述。下一步比较贡献重叠、证据边界及叙事不可替代性，允许继续压缩，也允许保留必要差异，不能为了100或30机械删除。\n',
 '来源、处置、既有候选功能、发表学科、年份和证据层级的完整描述统计另存[分组统计表](SCREENING_DESCRIPTIVE_COUNTS_2026-11-29.csv)。使用逐篇证据支持的既有disciplinary_home及功能字段，广度来源未编码学科则明确unknown，不能从期刊名直接推断。此表是事后描述，不是预设研究路径。年份保留卷期口径，M012的2027卷期/2026正式在线及M047日期待核另列，不能据年份表否定资格。\n',
 table(['既有证据组（非效度等级）','记录数'],[[k,v] for k,v in sorted(Counter(r['evidence_basis_group'] for r in a).items())]),
table(['复核范围','重点候选','试纳入','待核','背景','排除'],[[label]+[Counter(r['screening_recommendation'] for r in a if r['review_scope']==scope)[k] for k in ['重点候选','试纳入','待核','背景','排除']] for scope,label in [('priority_293','优先293条'),('boundary_157','边界157条')]]),
'## 实际核查了什么\n',
'完整读取本轮任务、协议与40篇校准表，逐篇使用原主库研究问题/结果/方法证据、59项广度收尾材料、已有正文阅读卡及可取得的摘要。工作按稳定ID分成三个混合分片，各150条；三份均逐项形成学术判断，合并后交叉核对对象、处置理由、待核和历史冲突。这是AI分工及复核，**不是两名人类盲态筛选或PRISMA查全认证**。\n',
f'450条中有{sum(int(r["available_abstract_count"])>0 for r in a)}条可复用实际缓存摘要，{sum(r["existing_card_reused"]=="yes" for r in a)}条复用了已有正文阅读卡；二者交叉，不能相加当阅读量。来源包括132次JASSS正式页面摘要匹配、110次Crossref登记摘要匹配及42次中文来源摘要匹配（中文含多缓存重复），均不是新增作品数量。没有批量获取PDF，没有重新开展代码、参数、补充材料或复现审计。\n',
'证据没有摘要或只有期目时，研究发现、贡献等明确记pending；边界上已确定为HRI/真实平台测试者可给有据的范围判断，而没有捏造结果。作者、DOI、首发日无法取得时保留unknown/空原值及待核，不能将字段齐全误当书目事实已齐。'+f'目前作者unknown有{sum(r["authors"] in ("","unknown") for r in a)}条。\n',
'40篇校准样本逐一对照后，本轮处置均未提出异议；保留原pilot推荐，`pilot_override_proposal`明确无变更。校准样本刻意包含重要研究，不代表全池比例：校准27/40为重点，而全池'+f'{counts["重点候选"]}/450为重点。这不是按校准比例训练或抽签外推。\n',
'## 原79篇如何重新定位\n',
'历史79篇仍是原79篇，源表未改。新的学术判断为36重点候选、38试纳入、5背景，未把已读全文当作核心重要性的充分条件。\n',
table(['ID','转背景的原纳入文献','理由'],[[r['record_id'],r['title'],r['specific_reason']] for r in a if r['original_screening_status']=='included' and r['screening_recommendation']=='背景']),
'38项转一般试纳入的完整ID：'+', '.join(r['record_id'] for r in a if r['original_screening_status']=='included' and r['screening_recommendation']=='试纳入')+'。这里的“降低优先级”指相对重点讲述的价值，不否定其研究质量，也不表示旧79当时的全文/资格判断错误。逐篇理由如下。\n',
table(['ID','论文','为何暂作一般试纳入'],[[r['record_id'],r['title'],r['specific_reason']] for r in a if r['original_screening_status']=='included' and r['screening_recommendation']=='试纳入']),
'## 应优先提升的旧候选与广度条目\n',
'旧candidate中有39项、frontier中1项进入重点比较；广度独立新增中9项进入重点。以下列出会明显改变综述重心的例子；完整名单可按ALL表的历史状态＋新处置筛选。\n',
table(['ID','研究','提升理由'],[[byid[k]['record_id'],byid[k]['title'],byid[k]['specific_reason']] for k in ['M082','M088','M090','M098','M103','M111','M117','M119','M123','M136','M149','M154','M163','M170','EN09','CN019','BREADTH-4e8f69bb5fdc','BREADTH-3101275dbaab','BREADTH-8ed445a941de']]),
'边界D类没有整批排除。`BREADTH-dc41c02b3b55` *Exploratory models of human-AI teams* 有明确的人类信任数字孪生与经验团队资料，提升为试纳入。相反，部分叫“agent-based testing”的研究实际在真实平台投放探针，不应与内生人工社会混计。\n',
'## 查漏带来的判断变化\n',
'新增7项的完整题录、方法、发现、贡献、证据和待核已另列[新增作品表](SCREENING_NEW_SEEDS_2026-11-29.csv)及[查漏报告](SCREENING_GAPS_AND_SEEDS_2026-11-29.md)。Argyle补合成样本的正向方法起点；Mou补跨层次综述；Ashokkumar补实验效应预测及效应高估；Park补真实访谈/问卷锚定并保留经济行为失败；GovSim补共同资源合作机制；EconAgent和社会运动混合模拟补经济与传播场景。Aher已在M040，未重复新增。\n',
'形成的学术判断：社会模拟的进展不宜只按模型/平台复杂度叙述。多篇传统研究已经从真人实验、登记、纵向关系或质性资料导出和检验规则，并比较多个可以产生相似宏观结果的机制；LLM扩展了行为表示，但静态分布吻合、处理效应相关、互动机制与长期群体效度仍是不同命题。这个判断来自逐篇结果，不预先把论文塞入固定研究路径，也没有规定每条路径篇数。\n',
'## 保留给人工判断的边界\n',
table(['记录','具体争点与最小下一步'],[
['R012 / M051','疑似同作不同版本；比较研究问题、数据与作者版本声明，先不要计两次独立验证。'],
['R019 Social Simulacra','重要社区原型先例，但本轮可用内容不足；补最小作者摘要，确认原型评价与社会行为贡献。'],
['CN002；CN005；CN008；CN013','有直接模拟线索但缺足够文章内容；先核摘要/对象及方法，不把题名转成发现。'],
['BREADTH-6e309406fe06；BREADTH-ea44f56b303f','模拟平台究竟是给真人用的实验界面，还是内生人工社会？这一对象差异决定准入。'],
['BREADTH-de6837320994 (CASSCO)','两情景是可运行计算模型还是概念演示？已有摘要不足确认执行结果。'],
['BREADTH-c8e13abf1c32','思维链民意模拟只有题录；补正式摘要再判行为合成贡献。'],
['BREADTH-aad606fe2aa8；BREADTH-056f6874fbbd','媒体并购反事实、出版演化博弈可能是非ABM但实质相关的社会经济模型，不能按方法名称误排。'],
['M047；BREADTH-7e309f11805d','分别涉及2027卷期未知首发、2021/2022首发边界；学术价值与日期资格分别判断。'],
['BREADTH-641efb4061dd','灾害响应训练是否提供实际社会模型方法贡献？不把演练名称直接等同社会模拟。']]),
f'共{counts["待核"]}项待核，均有具体问题。其余虚拟网红、一般HRI及工程线索的未知内容继续保留，低优先不等于不存在；避免将人工时间集中在已明显偏离的材料。\n',
'## 交付、字段与下一步\n',
table(['文件','用途'],[
['SCREENING_UNIVERSE_2026-11-29.csv','450行索引；460源ID、旧状态、日期、版本及10项去重证据。'],
['SCREENING_REVIEW_ALL_2026-11-29.csv','450行逐篇多维判断，可导入Notion；方法、问题、贡献、证据与处置分列。'],
['SCREENING_REVIEW_PRIORITY_2026-11-29.csv',f'{len(p)}行人工审查队列，含重点、实质高价值待核、旧79与新建议差异；不是最终排名或30篇。'],
['SCREENING_GAPS_AND_SEEDS_2026-11-29.md','定向查漏、10项合并对账、版本/日期争议及来源访问限制。'],
['SCREENING_REVIEW_SUMMARY_2026-11-29.md','本报告，说明数量、变更、证据边界与讨论点。'],
['SCREENING_NEW_SEEDS_2026-11-29.csv','附加7行新增作品，原450基线不扩大。']]),
'CSV为UTF-8带BOM，每行稳定ID；逗号和换行按CSV标准引号处理。`screening_recommendation`可筛选重要性，四项0—3诊断分数不相加排序；`simulation_method`与`research_question`支持方法/问题筛选，`venue`支持期刊筛选。unknown、pending、not_applicable分别保留。`review_scope`分开293/157，新增7在单独CSV；`source_ids`保留别名，`priority_queue_reason`解释人工队列缘由。发表记录、研究任务、真人数、模拟主体数与独立实验均不混为一项总数。\n',
'验证由`literature-review/scripts/verify_screening_450.py`执行：450索引一一对应、460源ID覆盖、10合并、字段非空/允许未知、5种处置、优先队列子集、7新增去重及两原始CSV SHA256不变。验证只检查交付结构和历史保护，不认证每项学术结论已经人工同意。摘要/卡证据定位保留正式URL与仓库材料；临时原始缓存不进入Git。\n',
'下一项具体任务是与用户及ChatGPT讨论并记录：①5项旧included转背景是否认可；②在90项重点候选与150项一般试纳入间，哪些贡献可互相替代、哪些有不可替代的机制/经验增量；③预印本是否与正式论文并列，Park/Mou/EN04等版本用哪一份；④优先解决会改变准入的模拟平台、微观模拟/形式模型和日期边界。**人工确认实际保留集合后再归纳研究路径、选择约30篇并更新第三节；本轮不提前改正文。**\n']
(OUT/f'SCREENING_REVIEW_SUMMARY_{DATE}.md').write_text('\n'.join(parts),encoding='utf-8')
print('Summary written from saved CSV counts:',dict(combined),'priority',len(p))
