# 主题重构质检：外键、方向、年代、重复、证据、相似≠传播、核验状态；三个测试主题
import json, csv, re, collections, sqlite3
D='/mnt/project-files/史实网络/'; B=D+'主题重构/'
TP=json.load(open(D+'data/TP.json'))
P={}
for f in ['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']:
    for t in json.load(open(D+'data/'+f+'.json'))['thinkers']: P.setdefault(t['id'],t)
UNPARSED=[]
def life(pid):
    """从生卒描述取 (最早可能年份, 最晚可能年份)。解析不了的记入 UNPARSED，不猜。"""
    d=(P[pid].get('d','') or '').replace('—','–').replace('-','–')
    m=re.match(r'\s*(?:约|生于)?\s*(\d{3,4})?\s*(?:年)?\s*[?？]?\s*–\s*(?:约)?\s*(\d{3,4})',d)
    if m and (m.group(1) or m.group(2)):
        b=int(m.group(1)) if m.group(1) else None; e=int(m.group(2))
        if b and b>e: UNPARSED.append(f'{pid} {d}'); return (None,None)
        return (b, e)
    m=re.search(r'(?:卒于?|殁于?)\s*(?:约)?\s*(\d{3,4})',d)
    if m: e=int(m.group(1)); return (None, e)
    m=re.search(r'活跃(?:于|期)?\s*(?:约)?\s*(\d{3,4})(?:\s*–\s*(\d{3,4}))?',d)
    if m: a=int(m.group(1)); return (a-40, int(m.group(2) or a)+40)
    m=re.search(r'(\d{1,2})\s*世纪',d)
    if m: c=int(m.group(1)); return ((c-1)*100, c*100)
    UNPARSED.append(f'{pid} {d}'); return (None,None)
W={w['id']:w for w in json.load(open(D+'data/R.json'))['works']}
EL=collections.defaultdict(list)
for l in TP['evidence_links']: EL[l['target_id']].append(l)
EV={e['evidence_id']:e for e in TP['evidence']}
TN={t['topic_id']:t['name_zh'] for t in TP['topics']}
nm=lambda p:P[p]['n'] if p in P else p
iss=collections.defaultdict(list)
for s in TP['strands']:
    a,b=s['source_person_id'],s['target_person_id'];sid=f"{s['strand_id']}（{s['package']} {s['legacy_link_id']}）{nm(a)}→{nm(b)}·{TN.get(s['topic_id'],s['topic_id'])}"
    if s['topic_id'] not in TN: iss['主题不在词表'].append(sid)
    la,lb=life(a),life(b)
    if la[0] and lb[1] and la[0]>lb[1]: iss['方向可疑：源头人物生于接受者去世之后'].append(sid)
    ds=s.get('date_start')
    if isinstance(ds,int) and ((lb[0] and ds<lb[0]-5) or (lb[1] and ds>lb[1]+5)): iss['年代不在接受者生卒之内'].append(f'{sid} {ds} vs {P[b].get("d")}')
    ls=EL[s['strand_id']]
    if not ls: iss['没有证据'].append(sid)
    else:
        nat={l.get('evidence_nature') for l in ls}; pur={l.get('purpose') for l in ls}
        if s['transmission_type'] in ('inferred','unknown') and nat<= {'现代学术研究','编者推断',None}: iss['相似≠传播风险：推测传播且只有现代研究或编者推断'].append(sid)
        if s['relation_type'] in ('继承','发展') and not (pur & {'接触发生','接受方式'}): iss['继承/发展缺少接触或接受方式证据'].append(sid)
    if s['transmission_type'] in ('inferred','unknown'):
        ls2=EL[s['strand_id']]
        if not any(l.get('purpose')=='现代解释' and l.get('evidence_nature')=='现代学术研究' for l in ls2): iss['推测/不明传播没有挂“现代解释”的学术证据（理由须由研究支撑，人工逐条看）'].append(sid)
    if s.get('evidence_strength')=='研究线索': iss['证据强度只到“研究线索”（只有一般参考或推断）'].append(sid)
    # 接受发生时，相关著作是否已经完成：证据所引的是源头人物的著作，而该书成书年晚于接受年
    for l in EL[s['strand_id']]:
        e=EV.get(l['evidence_id'],{}); w=W.get(e.get('work_id'))
        if w and w.get('a')==a and isinstance(w.get('y'),int):
            if isinstance(ds,int) and w['y']>ds+2: iss['接受年早于所引源头著作的成书年'].append(f"{sid} 接受 {ds}，《{w['t']}》{w['y']}")
            elif not isinstance(ds,int) and lb[1] and w['y']>lb[1]: iss['所引源头著作成书晚于接受者去世'].append(f"{sid}《{w['t']}》{w['y']} vs {P[b].get('d')}")
grp=collections.defaultdict(list)
for x in TP['strands']: grp[(x['source_person_id'],x['target_person_id'],x['topic_id'])].append(x)
for k,v in grp.items():
    if len(v)<2: continue
    tag=f"{nm(k[0])}→{nm(k[1])}·{TN.get(k[2],k[2])}：" + '；'.join(f"{x['strand_id']} {x['relation_type']} {x.get('date_start') or '?'}" for x in v)
    types={x['relation_type'] for x in v}; dates=[x.get('date_start') for x in v]
    if len(types)==len(v) and len(set(dates))<len(dates): iss['同一对人同一主题先后关系不同，但年代相同（须写明先后，或连到前后两个立场）'].append(tag)
    elif len(types)<len(v): iss['同一对人同一主题同类关系多条（核对是否应合并）'].append(tag)
for e in TP['evidence']:
    vs=e['verification_status']
    if vs in ('人工核对原典','人工核对研究文献') and '人工：' not in (e.get('verification_note') or ''): iss['人工核对状态没有人工登记（违规）'].append(e['evidence_id'])
    if vs=='AI辅助核对' and not e.get('locator'): iss['AI辅助核对却无具体位置'].append(f"{e['evidence_id']} {e['package']} {(e.get('bibliographic_reference') or '')[:60]}")
    if vs=='AI辅助核对' and not e.get('url') and not e.get('quotation'): iss['AI辅助核对却无链接也无引文'].append(f"{e['evidence_id']} {e['package']}")
for q in TP['positions']:
    if not EL[q['position_id']]: iss['立场没有证据'].append(q['position_id'])
    if q['person_id'] not in P: iss['立场人物不在库'].append(q['position_id'])
    st=q.get('statement') or ''
    if len(st)<50 or len(st)>200: iss['立场陈述不在 50–200 字'].append(f"{q['position_id']} {len(st)}")
# 立场与思想线是否机械对应
pp={(q['person_id'],q['topic_id']) for q in TP['positions']}
leg=TP['legacy'];
for l in leg:
    if l['status']=='待处理': iss['旧记录未处理'].append(l['legacy_id'])
for f in UNPARSED: iss['生卒描述无法解析（未做年代检查）'].append(f)
for e in TP['evidence']:
    pass
sole=collections.defaultdict(list)
for x in TP['strands']:
    tiers={EV.get(l['evidence_id'],{}).get('source_tier') for l in EL[x['strand_id']]}
    if tiers=={'一般参考'}: iss['思想线只有一般参考资料（维基、旧版百科、展览说明等）'].append(f"{x['strand_id']} {nm(x['source_person_id'])}→{nm(x['target_person_id'])}·{TN.get(x['topic_id'])}")
pc=collections.Counter(q['topic_id'] for q in TP['positions']); scn=collections.Counter(x['topic_id'] for x in TP['strands'])
cov=sorted(TP['topics'],key=lambda t:pc[t['topic_id']])
out=['# 主题重构质检报告','',f"数据：{TP['stats']}",'','说明：各项可能重叠，不能相加作为错误总数。凡标“人工逐条看”的，只是筛出可疑记录，没被筛出的不等于合格。','',
 '## 主题覆盖（立场数 ≤3 的主题）','']+[f"- {t['name_zh']}（{t['topic_id']}）：立场 {pc[t['topic_id']]}，思想线 {scn[t['topic_id']]}" for t in cov if pc[t['topic_id']]<=3]+['']
for k,v in iss.items():
    out+= [f'## {k}（{len(v)}）','']+[f'- {x}' for x in v[:60]]+(['- ……'] if len(v)>60 else [])+['']
out+=['# 三个测试主题','']
for t in ['TP_grace','TP_freewill','TP_poverty','TP_christpoverty','TP_eucharist']:
    ps=sorted([q for q in TP['positions'] if q['topic_id']==t],key=lambda q:q.get('date_start') or 9999)
    st=sorted([s for s in TP['strands'] if s['topic_id']==t],key=lambda s:s.get('date_start') or 9999)
    out+=[f'## {TN[t]}：立场 {len(ps)}，思想线 {len(st)}','']
    out+=[f"- 立场 {nm(q['person_id'])} {q.get('date_start') or ''}：{q['short_label']}" for q in ps]
    out+=[f"- 线 {nm(s['source_person_id'])}→{nm(s['target_person_id'])} {s['relation_type']}/{s['transmission_type']} {s.get('date_start') or ''}｜证据 {len(EL[s['strand_id']])}" for s in st]
    out+=['']
open(B+'质检报告.md','w').write('\n'.join(out))
print({k:len(v) for k,v in iss.items()})
# 机器可读：每条思想线的问题标签
FL=collections.defaultdict(list)
for k,v in iss.items():
    for x in v:
        for sid in re.findall(r'ST\d{5}',x): FL[sid].append(k)
json.dump(FL,open(B+'质检-思想线问题.json','w'),ensure_ascii=False,indent=1)
