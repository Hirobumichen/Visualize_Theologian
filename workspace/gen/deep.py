"""人物深化：合并 人物深化/人物-1..8.py（生平 bio、行迹 route、学术研究 lit2、新阅读 reads、qid、肖像 portraits）。
在 errata.py 之后、复制网页数据之前运行。写 era JSON 的人物字段、R.json，另写 data/route.json、data/newplace.json、page/data/portraits.json。"""
import json,importlib.util,glob
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
mods=[]
for i in range(1,9):
    s=importlib.util.spec_from_file_location('m%d'%i,D+'人物深化/人物-%d.py'%i);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);mods.append(m)
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
TH={t['id']:t for e in ERA for t in X[e]['thinkers']}
S=json.load(open(D+'data/S.json'));R=json.load(open(D+'data/R.json'))
P={};NP={};NW={}
for m in mods:
    for k,v in m.P.items():
        assert k in TH,k;assert k not in P,k;P[k]=v
    for k,v in m.NEWPLACE.items():NP.setdefault(k,v)
    for k,v in m.NEWWORK.items():NW.setdefault(k,v)
miss=set(TH)-set(P);assert not miss,miss
from places import BASE as PL,OUT
json.dump({k:v for k,v in NP.items() if k not in PL},open(D+'data/newplace.json','w'),ensure_ascii=False)
# 书目；跨批次同书别号并到一个编号
AL={'W_chald':'W_chaldor','W_chaldean':'W_chaldor','W_isag':'W_isagoge','W_josant':'W_josephus','W_septuag':'W_lxx','W_psal':'W_psalms',
 'W_pomerius':'W_pomer','W_orosius':'W_oros','W_aen':'W_aeneid','W_corpusiuris':'W_cjc','W_corpiur':'W_cjc','W_corpus':'W_cjc','W_lucr':'W_lucretius',
 'W_gosp':'W_gospels','W_liberx':'W_liberextra'}
for k in AL:NW.pop(k,None)
wid={w['id'] for w in R['works']};nw=0
for k,(t,a,y,g,lang,s) in NW.items():
    if k in wid:continue
    t=t.replace('《','').replace('》','');au=a if a in TH else None
    R['works'].append(dict(id=k,t=t,a=au,au=None if au else a,y=y if isinstance(y,int) else None,g=g,lang=lang,s=s));wid.add(k);nw+=1
seen={(r['p'],r['w'],r['y']) for r in R['readings']};nr=0;bad=[]
route={};port={};bl=0
for pid,v in P.items():
    t=TH[pid];t['bio']=v['bio'];t['lit2']=[list(x) for x in v['lit']]
    if v.get('qid'):t['qid']=v['qid']
    if v.get('portraits'):port[pid]=v['portraits'][:5]
    st=S.get(pid,[])
    if len(v['route'])==len(st):route[pid]=v['route']
    else:bl+=1
    for r in v['reads']:
        w,y,how,n,src,c=r;w=AL.get(w,w)
        if w not in wid:bad.append((pid,w));continue
        if (pid,w,y) in seen:continue
        seen.add((pid,w,y));d=dict(p=pid,w=w,y=y,how=how,n=n,src=src)
        if c and c!='史料':d['c']=c
        R['readings'].append(d);nr+=1
assert not bad,bad[:5]
import os
QF=D+'画像/qid补充.json'
if os.path.exists(QF):
    for k,v in json.load(open(QF)).items():
        if k in TH and v:TH[k]['qid']=v
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
for q in ('data/','page/data/'):json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
json.dump(route,open(D+'data/route.json','w'),ensure_ascii=False)
json.dump(port,open(D+'page/data/portraits.json','w'),ensure_ascii=False,indent=0)
print('deep: 人物',len(P),'新地名',len(NP),'新书',nw,'新阅读',nr,'行迹段数不符',bl,'有肖像',len(port),'研究',sum(len(v['lit']) for v in P.values()))
