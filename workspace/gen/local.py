"""地方教会：合并 地方教会/结果-1..8.py（新人物、事件、关系、阶段、行迹、书目、阅读、地名）。
在 deep.py 之后、review.py 之前运行。写 era JSON、S.json、R.json、route.json、data/newplace3.json、data/localT.json。"""
import json,runpy
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜'];EK={e[0]:e for e in ERA}
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
S=json.load(open(D+'data/S.json'));R=json.load(open(D+'data/R.json'));RT=json.load(open(D+'data/route.json'))
PA={'P_severinusN':'P_severinus','P_dorothea':'P_dorothy'}                      # 跨包重复人物
EA={(1,'L_germanus429'):(2,'L_germanus429'),(4,'L_noricum488'):(3,'L_noricum488')}  # 跨包重复事件
def era_y(y):return 'A' if y<590 else 'B' if y<1050 else 'C' if y<1300 else 'D' if y<1450 else 'E'
nxt={k:max(int(v['id'][1:]) for v in X[EK[k]]['events'])+1 for k in EK}
TH={t['id'] for e in ERA for t in X[e]['thinkers']};EV={v['id']:e for e in ERA for v in X[e]['events']}
import glob,os
pk=[runpy.run_path(D+'地方教会/结果-%d.py'%i) for i in range(1,9)]
R2F=sorted(glob.glob(D+'地方教会/第二轮/结果-*.py'))
pk+= [runpy.run_path(f) for f in R2F]
print('第二轮包',[os.path.basename(f) for f in R2F])
RD=R.setdefault('readers',{})
eid={};NP={};LT={};np_=ne=nl=0
for i,d in enumerate(pk,1):
    for k in d['EVENTS']:
        a=EA.get((i,k))
        if a:continue
        y=d['EVENTS'][k]['y'];L=era_y(y);eid[(i,k)]=f'{L}{nxt[L]:03d}';nxt[L]+=1
for (i,k),a in EA.items():eid[(i,k)]=eid[a]
EVK={'规定':'法令','持有':'书目','禁止':'谴责令','焚毁':'谴责令','印行':'印本','抄写':'手稿'}
def P(x):return PA.get(x,x)
def E(i,x):return eid.get((i,x),x)
te=set()
for i,d in enumerate(pk,1):
    for k,v in d['NEWPLACE'].items():NP.setdefault(k,list(v))
    for pid,p in d['PEOPLE'].items():
        if pid in PA:continue
        assert pid not in TH,pid
        lit2=[[l[0],l[1]]+list(l[2:3]) for l in p.get('lit2',[])]
        rec=dict(id=pid,n=p['n'],d=p['d'],role=p['role'],place=p['place'],school=p.get('school',''),works=p.get('works',''),
                 trad=p['trad'],lit=lit2[0][0] if lit2 else '',bio=p['bio'],lit2=lit2,reg=p['reg'],local=1)
        if p.get('qid'):rec['qid']=p['qid']
        if p.get('alias'):rec['alias0']=list(p['alias'])
        if i>8:rec['local']=2
        X[EK[p['era']]]['thinkers'].append(rec);TH.add(pid);np_+=1
        st=[list(s)[:5] for s in p.get('stages',[])]
        S[pid]=st;RT[pid]=[s[4] if len(s)>4 else '' for s in st]
        LT[pid]=[list(t) for t in p.get('T',[])]
    for doc in d.get('DOCS',[]):
        pid=P(doc[0])
        for e in ERA:
            for t in X[e]['thinkers']:
                if t['id']==pid:t.setdefault('docs',[]).append(list(doc[1:6]))
    for k,v in {**d.get('GROUPS',{}),**d.get('READERS',{})}.items():RD.setdefault(k,dict(zip(('n','kind','place','y','s'),v)) if isinstance(v,(list,tuple)) else dict(v))
    for k,v in d['EVENTS'].items():
        id_=E(i,k);L=id_[0];doc=X[EK[L]]
        ex=[o for o in doc['events'] if o['id']==id_]
        if not ex:
            doc['events'].append(dict(id=id_,y=v['y'],t=v['t'],cat=v['cat'],place=v['place'],s=v['s'],src=v.get('src',''),c=v.get('c','确'),lit=v.get('lit',''),d=v.get('d',''),reg=None,local=1 if i<=8 else 2));ne+=1
        for who,r in v.get('people',[]):
            who=P(who)
            if who not in TH or (who,id_) in te:continue
            te.add((who,id_));doc['thinkerEvents'].append(dict(p=who,e=id_,r=r))
    for l in d['LINKS']:
        a,b,r=P(l[0]),P(l[1]),l[2]
        if a not in TH or b not in TH:print('跳过关系',l[:3]);continue
        o=dict(a=a,b=b,r=r,n=l[4] if len(l)>4 else '')
        if len(l)>3 and l[3]:o['topic']=l[3]
        era=next(e for e in ERA if any(t['id']==b for t in X[e]['thinkers']));X[era]['ideaLinks'].append(o);nl+=1
    for l in d['ELINKS']:
        a,b=E(i,l[0]),E(i,l[1])
        allev={v['id'] for e in ERA for v in X[e]['events']}
        if a not in allev or b not in allev:print('跳过事件关系',l[:3]);continue
        X[EK[b[0]]]['eventLinks'].append(dict(a=a,b=b,r=l[2],n=l[3] if len(l)>3 else ''))
    wid={w['id'] for w in R['works']}
    for k,(t,a,y,g,lang,s) in d['NEWWORK'].items():
        if k in wid:continue
        t=t.replace('《','').replace('》','');a=P(a) if isinstance(a,str) else a;au=a if a in TH else None
        R['works'].append(dict(id=k,t=t,a=au,au=None if au else a,y=y if isinstance(y,int) else None,g=g,lang=lang,s=s))
    for r in d['READS']:
        p,w,y,how,n,src,c=(list(r)+['']*7)[:7]
        if isinstance(y,int) and y>1530:print('超出年限',p,w,y);continue
        o=dict(p=P(p),w=w,y=y,how=how,n=n,src=src)
        if c:o['c']=c
        if i>8:o['ev']=EVK.get(how,'');o['sc']='群体' if p.startswith('G_') else '机构' if p.startswith('I_') else '个人'
        if p.startswith(('G_','I_')) and p not in RD:RD[p]=dict(n='',kind=o.get('sc',''),place='',y=str(y),s=n,auto=1)
        R['readings'].append(o)
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
for q in('data/','page/data/'):
    json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0);json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
json.dump(RT,open(D+'data/route.json','w'),ensure_ascii=False)
json.dump(NP,open(D+'data/newplace3.json','w'),ensure_ascii=False);json.dump(LT,open(D+'data/localT.json','w'),ensure_ascii=False)
print('local 新人物',np_,'新事件',ne,'新关系',nl,'新地名',len(NP))
