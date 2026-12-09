# 生成“内容深化”包：复核-Q（质检筛出的思想线 + 无具体位置的证据）、主题-（按主题编纂）、边界-（核心问题与立场归属）
import json, glob, collections
D='/mnt/project-files/史实网络/'; B=D+'主题重构/'; O=B+'包/深化/'
TP=json.load(open(D+'data/TP.json')); FL=json.load(open(B+'质检-思想线问题.json'))
P={}
for f in glob.glob(D+'data/[A-E]-*.json'):
    for t in json.load(open(f))['thinkers']: P.setdefault(t['id'],t)
W={w['id']:w for w in json.load(open(D+'data/R.json'))['works']}
person=lambda i:dict(id=i,name=P[i]['n'],life=P[i].get('d'),works=P[i].get('works')) if i in P else dict(id=i)
EV={e['evidence_id']:e for e in TP['evidence']}; EL=collections.defaultdict(list)
for l in TP['evidence_links']: EL[l['target_id']].append(l)
TN={t['topic_id']:t for t in TP['topics']}
def evs(oid): return [dict(evidence_src_ref=EV[l['evidence_id']]['src_ref'],purpose=l['purpose'],nature=l['evidence_nature'],interpretation=l['interpretation_status'],
    **{k:EV[l['evidence_id']].get(k) for k in ('source_type','source_tier','bibliographic_reference','locator','quotation','url','verification_status','verification_note')}) for l in EL[oid] if l['evidence_id'] in EV]
def strand(x,flags=None):
    return dict(src_ref=x['src_ref'],current_id=x['strand_id'],source=person(x['source_person_id']),target=person(x['target_person_id']),topic=x['topic_id'],topic_name=TN[x['topic_id']]['name_zh'],
        relation_type=x['relation_type'],transmission_type=x['transmission_type'],description=x['description'],date_start=x['date_start'],date_end=x['date_end'],date_precision=x['date_precision'],
        tags=x['interpretation_tags'],evidence_strength=x.get('evidence_strength'),qa_flags=flags or [],evidence=evs(x['strand_id']))
def pos(q): return dict(src_ref=q['src_ref'],current_id=q['position_id'],person=person(q['person_id']),topic=q['topic_id'],short_label=q['short_label'],statement=q['statement'],
    date_start=q['date_start'],date_end=q['date_end'],context=q['context_note'],work=q['work_id'] or q['work_title'],also_topics=q.get('also_topics',[]),evidence=evs(q['position_id']))
# 复核包
fl=sorted(FL,key=lambda s:s)
S={x['strand_id']:x for x in TP['strands']}
items=[strand(S[s],FL[s]) for s in fl if s in S]
noloc=[e for e in TP['evidence'] if e['verification_status']=='AI辅助核对' and not e.get('locator')]
inQ={s['current_id'] for s in items}
nl_items=[]
for e in noloc:
    tg=[l for l in TP['evidence_links'] if l['evidence_id']==e['evidence_id']]
    if any(l['target_id'] in inQ for l in tg): continue
    nl_items.append(dict(evidence_src_ref=e['src_ref'],**{k:e.get(k) for k in ('source_type','source_tier','bibliographic_reference','quotation','url','verification_note')},used_for=[dict(target=l['target_id'],purpose=l['purpose']) for l in tg]))
n=3; ch=[items[i::n] for i in range(n)]
for i,c in enumerate(ch,1):
    json.dump(dict(package=f'深化-Q{i}',task='复核质检筛出的思想线',strands=c,evidence_without_locator=nl_items[i-1::n]),open(O+f'深化-Q{i}.json','w'),ensure_ascii=False,indent=1)
# 主题编纂包
GROUPS={'G1':['TP_grace','TP_freewill','TP_predest','TP_semipel','TP_originalsin','TP_justification'],'E1':['TP_eucharist'],'P1':['TP_poverty','TP_christpoverty']}
CAND={'G1':['P_augustine','P_pelagius','P_caelestius','P_julianE','P_cassian','P_prosper','P_vincent','P_caesarius','P_fulgentius','P_gottschalk','P_hincmar','P_ratramnus','P_eriugena','P_anselm','P_bernard','P_abelard','P_lombard','P_aquinas','P_bonaventure','P_scotus','P_ockham','P_bradwardine','P_gregoryR','P_wyclif','P_hus','P_biel','P_staupitz','P_erasmus','P_luther','P_gerson','P_kempis'],
 'E1':['P_ambrose','P_augustine','P_paschasius','P_ratramnus','P_berengar','P_lanfranc','P_lombard','P_aquinas','P_bonaventure','P_scotus','P_ockham','P_wyclif','P_repingdon','P_hus','P_jakoubek','P_biel','P_luther','P_bessarion','P_markE','P_eudesS','P_juliana'],
 'P1':['P_francis','P_clare','P_bonaventure','P_olivi','P_ubertino','P_angelo','P_michaelC','P_ockham','P_johnXXII','P_aquinas','P_williamSA','P_pecham','P_marsilius','P_wyclif','P_fitzralph','P_valdes','P_bernardino']}
for g,ts in GROUPS.items():
    ps=[pos(q) for q in TP['positions'] if q['topic_id'] in ts or set(q.get('also_topics',[]))&set(ts)]
    st=[strand(x,FL.get(x['strand_id'])) for x in TP['strands'] if x['topic_id'] in ts]
    rel=[r for r in TP['topic_relations'] if r['topic_a'] in ts or r['topic_b'] in ts]
    cand=[dict(person(c),in_db=c in P,positions_here=sum(1 for q in TP['positions'] if q['person_id']==c and q['topic_id'] in ts)) for c in CAND[g]]
    json.dump(dict(package=f'深化-主题{g}',task='按主题编纂',topics=[TN[t] for t in ts],topic_relations=rel,positions=ps,strands=st,candidate_people=cand),open(O+f'深化-主题{g}.json','w'),ensure_ascii=False,indent=1)
# 边界包
done={t for ts in GROUPS.values() for t in ts}
rest=[t for t in TP['topics'] if t['topic_id'] not in done]
byd=collections.defaultdict(list)
for t in rest: byd[t['domain_id']].append(t)
doms=sorted(byd); parts=[[],[],[]]
for i,d in enumerate(doms): min(parts,key=lambda p:sum(sum(1 for q in TP['positions'] if q['topic_id']==t['topic_id']) for t in p)).extend(byd[d])
for i,pt in enumerate(parts,1):
    ids={t['topic_id'] for t in pt}
    json.dump(dict(package=f'深化-边界{i}',task='主题核心问题与立场归属',topics=pt,topic_relations=[r for r in TP['topic_relations'] if r['topic_a'] in ids or r['topic_b'] in ids],
        positions=[dict(current_id=q['position_id'],src_ref=q['src_ref'],person=P.get(q['person_id'],{}).get('n'),topic=q['topic_id'],short_label=q['short_label'],statement=q['statement'],date=q['date_start']) for q in TP['positions'] if q['topic_id'] in ids],
        all_topics=[dict(id=t['topic_id'],name=t['name_zh'],description=t['description']) for t in TP['topics']]),open(O+f'深化-边界{i}.json','w'),ensure_ascii=False,indent=1)
    print(i,len(pt),sum(1 for q in TP['positions'] if q['topic_id'] in ids))
print('Q',[len(c) for c in ch],len(nl_items))
for g in CAND: print(g,[c for c in CAND[g] if c not in P])
