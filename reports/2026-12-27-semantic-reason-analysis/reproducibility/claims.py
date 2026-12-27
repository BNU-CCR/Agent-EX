"""Closed-vocabulary proposition grammar. Single input, no stance, event or feed identifiers."""
import re
from functools import lru_cache

RULES = {
'retirement':"""
pension 1 cost 缓解|减轻|降低|分担~养老|社保|基金&养老|社保~压力|负担|可持续
aging 1 causal 应对|适应|缓解|面对~老龄|人口结构|老年化&人口老龄|人口结构~加剧|加快|变化|压力
supply 1 consequence 缓解|补充|增加|维持|保障~劳动[力人]|人力资源&劳动力~短缺|不足
longevity 1 factual 寿命|健康年限~延长|增长|提高
talent 1 consequence 利用|发挥|保留~经验|技能|人才
adjust 1 feasibility 适应|顺应|应对|符合~社会变化|社会发展|社会变迁|时代发展|现实需求&社会变化|社会发展~要求|需要|调整|适应
share 1 value 延长|继续|增加|更多|共同|分担~承担.{0,5}责任|分担.{0,4}责任|保障责任|工作责任&工作阶段|在职~分担|共同承担
longer 1 value 应当|适当|有必要|可以|应该|合理|主张|倾向于|需要~延长工作|延长个人.{0,3}工作|延长劳动&延长.{0,6}工作阶段~合理|有利|必要|合适|可行
burden -1 consequence 增加|加重|延长~工作负担|劳动负担|身体负担|个人负担&身体|健康|体力~吃不消|难以|受损|下降|负担|承受
youth -1 consequence 挤压|挤占|影响|减少~青年|年轻人|就业机会&青年|年轻人~就业压力|就业困难
life -1 value 保障|尊重|保留|优先|重视|留出|保护~个人生活|退休生活|个人.{0,4}规划|个人时间|晚年生活|生活安排|个人安排&个人生活|生活安排|个人.{0,4}规划~优先|尊重|保障|重要|受到影响|打乱
early -1 value 保留|允许|尊重|保障|希望|倾向|应有|应当|应该~较早|提前退休|早点退休|提早退休&较早退出|提前退休~选择|重要|权利|空间|机会
care -1 consequence 照顾|照料|照护|陪伴~家人|子女|家庭|父母|老人&退休|时间~照料|照护|照顾家
stable -1 value 保持|维持|保留|稳定|尊重|不宜改变~现有界线|原有界线|现行.{0,5}界限|原有.{0,4}划分|原有.{0,4}安排|现有.{0,4}划分|原有.{0,4}界限&界线|界限|预期~稳定|不宜|保持
flex 0 condition 弹性退休|灵活退休|弹性安排|自主退休|自愿退休|灵活选择|弹性选择|自主选择退休&根据|考虑|尊重|结合~个体差异|个人意愿|身体状况|职业差异|不同职业|不同工种|不同人群&一刀切|不宜统一|不能一概
transition 0 feasibility 渐进|逐步|过渡~适应|缓冲|准备|冲击|平稳
""",
'gm-market-support':"""
choice 1 value 消费者|购买者|公众|个人|人们~选择权|自主选择|自由选择|自行选择|选择自由|自行决定|自主决定&保留|保障|提供|尊重|保护|扩大|赋予|享有|拥有|维护~选择权|选择空间|选择自由|自主选择|自主权|选择余地
know 1 value 知情权|知情选择|知情下选择|知情的选择&标识|标注~知情|明白|辨别|区分|了解|透明度|清楚知道
voluntary 1 value 不等于|不意味着|并非|不是|不代表~强制|必须购买|一定要购买|强迫&可选择不买|可以不买|可以不购买
variety 1 consequence 增加|丰富|提供|扩大|更多|多样~产品选择|产品种类|供给选择|市场选择|供给渠道|多样性|多元选择|市场供应|产品供应&供给|供应|产品~多样化|多元化
certified 1 authority 已通过|经过严格|通过了|通过安全|符合国家~评估|审批|审查|安全标准|检验
evidence_safe 1 factual 没有证据|尚无证据|无充分证据|没有科学证据~有害|不安全|危害&科学|研究~安全性.{0,5}证实|与.{0,6}一样安全
notban 1 value 不应|不宜|不必|不该|无需|没有必要~排除|禁止|一律限制|直接拒绝|一概拒绝|一刀切&技术身份|技术路线~不应|不该|不足以
burden -1 cost 负担|责任|成本~转嫁|转移|交给|过重|过多|过大|转给|个人承担&个人|消费者~承担.{0,6}责任|承担.{0,6}负担|理解成本|理解负担|判断负担|辨别负担|自行承担
label_limit -1 feasibility 仅靠|仅凭|单靠|只靠|单凭|仅依靠|仅依赖~标识|标签|标注&标识|标签|标注~不足以|难以|无法|不能完全|并不保证|并不能|不能保证|不等于|不能替代
risk -1 uncertainty 潜在|未知|长期|健康|环境|不可预见~风险|隐患|危害|影响不明&安全性|安全问题|健康影响~存疑|不确定|尚未|争议|不明|担忧
gate 0 condition 准入前|入市前|上市前~审查|评估|判断|把关|监管|审核&严格|加强|强化|完善|确保|需要|必须~监管|审查|评估|把关|审核|监测|安全检测&监管|审查|检测~到位|充分|有效|前提
public 0 value 公共|政府|监管部门~承担.{0,5}责任|把关责任|判断责任|准入责任|审查责任&公共责任|公共判断~优先|重要|不能|前置
caution 0 condition 审慎准入|谨慎准入|审慎原则|预防原则|从严准入&市场准入|食品安全~从严|优先|慎重|审慎
""",
'genai-net-job-loss':"""
create -1 consequence 创造|带来|催生|产生|开辟|形成|涌现|衍生~新.{0,4}岗位|新.{0,4}工作|新.{0,4}职业|就业机会&新岗位|新职业~出现|涌现|增加|产生
demand -1 causal 引发|带来|催生|激发|刺激|创造|产生~新需求|新的需求|更多需求|新产业|新行业|新服务
augment -1 causal 增强|提高|提升|改善~效率|生产力|劳动生产率|工作能力&人机协作|人机协同|人机合作|人机互补|互补效应
limits -1 feasibility 难以|不能|无法|不易~完全替代|完全取代|全面取代|取代人类|替代人类|替代所有&仍需|离不开~人工|人类|人的
offset -1 causal 新增|创造|新岗位~可以弥补|能够弥补|足以抵消|可以抵消|可能抵消|可能超过|多于减少|超过减少
automation 1 causal 替代|取代|自动化~部分|重复|基础|常规|低技能|现有|传统|简单|原有|大量|标准化&重复|常规|低技能|传统|现有|部分|标准化~替代|取代|自动化
speed 1 causal 替代|减少|取代|淘汰~速度.{0,6}快|快于|速度.{0,4}高于&创造|新增|新岗位~滞后|缓慢|跟不上|速度慢
short 1 consequence 短期|短时间|初期~减少|替代|冲击|失业|取代|压缩|净损失&减少|替代~短期内更
insufficient 1 causal 难以|不足以|不能|未必能|无法~弥补|抵消|填补|吸收|补偿
reduce 1 causal 节省|减少|降低|压缩~人力需求|用工需求|劳动力需求|人工需求|人力成本&效率~减少.{0,5}需求|减少用工
sectors 0 uncertainty 不同领域|不同行业|各行业|行业之间~不同|差异|不一|相反|不均
uncertain 0 uncertainty 难以|无法|很难|不能准确|尚不能~预测|判断|预估|确定|断言&净影响|净效应|净减少|净变化|就业影响|岗位变化~不确定|不明确|尚不明|不清楚
training 0 condition 需要|取决于|依赖~再培训|技能提升|转型|技能转换|政策|适应能力&技能错配|再培训
"""}
COND=re.compile('如果|只有|除非|需要|前提|取决于|必须|条件下|有赖于|确保|倘若')
OPPOSE=re.compile('不认同|不接受|不赞同|不同意|不认可|反驳|驳斥|说法不成立|论点不成立')
CITE=re.compile('有人|成员|观点|帖[子文]|意见|对方|他人|讨论者|用户')
SOC=re.compile('(?:多数|普遍|大部分|一致|共识).{0,9}(?:支持|认可|认为|赞同|反对|倾向|同意|意见|看法|观点)|(?:支持|反对|认同).{0,5}(?:占多数|者较多)|大家都认为|形成共识')
def compile_rules(s):
    for line in s.strip().splitlines():
        name,d,fn,pattern=line.split()
        def expr(p):
            return '.{0,10}?'.join('(?:'+v+')' for v in p.split('~'))
        yield name,int(d),fn,re.compile('|'.join(expr(p) for p in pattern.split('&')))
BOOK={t:list(compile_rules(s)) for t,s in RULES.items()}

def extract(topic,text,strict=False):
    if topic=='retirement-policy-support':
        topic='retirement'
    result={}
    for c in re.finditer('[^，,；;。！？!?、：:]+',text):
        s=c[0]
        if '是否' in s or re.search('能否|未可知|不一定能',s):
            continue
        for name,d,fn,rule in BOOK[topic]:
            m=rule.search(s)
            if not m or name in result:
                continue
            pre=s[max(0,m.start()-6):m.start()]
            if re.search('(?:并非|不能|未能|不会|无法|没有|难以|并不|不足以|不应|不必|未必|否认|不可|不太可能|不可能)(?:再|会|够|有效|带来|能|明显|有助于)?$',pre):
                continue
            if name in ('create','automation','choice','know','pension','share','longer','adjust','life','early','stable','augment') and re.search('不应|不能|无法|并非|不足以|不会|不再|难以|不等于|不能保证',m[0]):
                continue
            if strict and (len(m[0])>11 or re.search('可能|担心|担忧|或许|但|然而|认为|有人|声称',s)):
                continue
            start=c.start()+m.start()
            end=c.start()+m.end()
            context=text[max(0,c.start()-14):c.end()]
            result[name]=dict(start=start,end=end,direction=d,function=fn,
                              conditional=bool(COND.search(s)),hedged=bool(re.search('可能|或许|未必|也许',s)),
                              use='rebut' if OPPOSE.search(context) else 'mention' if CITE.search(s) and not re.search('我认为|我也|认同|认可|同意|赞同',s) else 'assert')
    return result
