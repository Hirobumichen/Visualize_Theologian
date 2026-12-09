# 主题重构质检：外键、方向、年代、重复、证据、相似≠传播、核验状态；三个测试主题
import json, csv, re, collections, sqlite3
D='/mnt/project-files/史实网络/'; B=D+'主题重构/'
TP=json.load(open(D+'data/TP.json'))
P={}
for f in ['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']:
    for t in json.load(open(D+'data/'+f+'.json'))['thinkers']: P.setdefault(t['id'],t)
def life(pid):
    d=P[pid].get('d','');n=[int(x) for x in re.findall(r'\d{3,4}',d)]
    if not n: c=re.search(r'(\d+)世纪',d); return ((int(c.group(1))-1)*100,int(c.group(1))*100) if c else (None,None)
    if re.match(r'\s*\?',d): return (None, n[-1])
    return (n[0]-20 if '活跃' in d else n[0], n[-1] if len(n)>1 else n[0]+60)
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
    if s['transmission_type'] in ('inferred','unknown') and not re.search(r'因|据|推|可能|未|不明|无法|没有',s.get('description') or ''): iss['推测/不明却未写理由'].append(sid)
dup=collections.Counter((s['source_person_id'],s['target_person_id'],s['topic_id']) for s in TP['strands'])
for k,v in dup.items():
    if v>1: iss['同一对人同一主题多条（核对是否应合并）'].append(f'{nm(k[0])}→{nm(k[1])}·{TN.get(k[2],k[2])} ×{v}')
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
out=['# 主题重构质检报告','',f"数据：{TP['stats']}",'']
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
