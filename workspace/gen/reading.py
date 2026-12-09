"""阅读史补充：合并 阅读史/结果-R*.py（READERS、NEWWORK、NEWPLACE、READS、EVENTS、EVENTWORK、ELINKS、CIRC）。
在 local.py 之后运行。写 era JSON、R.json、data/newplace4.json。"""
import json,runpy,glob,os
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜'];EK={e[0]:e for e in ERA}
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
R=json.load(open(D+'data/R.json'))
RD=R.setdefault('readers',{})
def era_y(y):return 'A' if y<590 else 'B' if y<1050 else 'C' if y<1300 else 'D' if y<1450 else 'E'
nxt={k:max(int(v['id'][1:]) for v in X[EK[k]]['events'])+1 for k in EK}
TH={t['id'] for e in ERA for t in X[e]['thinkers']}
NP={};nr=ne=0
FS=sorted(glob.glob(D+'阅读史/结果-R*.py'))
wid={w['id']:w for w in R['works']}
for l in open(D+'阅读史/读者名补.tsv',encoding='utf-8'):
    k,n=l.rstrip('\n').split('\t')[:2]
    if k in RD and not RD[k].get('n'):RD[k]['n']=n;RD[k].pop('auto',None)
WM={'W_rational':'W_rationale'}   # 同书异 id
PK=[(runpy.run_path(f),os.path.basename(f)[3:-3]) for f in FS]
for d,tag in PK:
    for k,v in d.get('NEWPLACE',{}).items():NP.setdefault(k,list(v))
    for k,v in d.get('READERS',{}).items():
        o=dict(zip(('n','kind','place','y','s'),v))
        if k not in RD or RD[k].get('auto'):RD[k]=o
    for k,v in d.get('NEWWORK',{}).items():
        if k in wid or k in WM:continue
        t,a,y,g,lang,s=v;t=t.replace('《','').replace('》','');au=a if a in TH else None
        o=dict(id=k,t=t,a=au,au=None if au else a,y=y if isinstance(y,int) else None,g=g,lang=lang,s=s)
        R['works'].append(o);wid[k]=o
for d,tag in PK:
    eid={}
    for k,v in d.get('EVENTS',{}).items():
        L=era_y(v['y']);eid[k]=f'{L}{nxt[L]:03d}';nxt[L]+=1
    E=lambda x:eid.get(x,x)
    allev={v['id']:v for e in ERA for v in X[e]['events']}
    for k,v in d.get('EVENTS',{}).items():
        id_=eid[k];doc=X[EK[id_[0]]]
        o=dict(id=id_,y=v['y'],t=v['t'],cat=v['cat'],place=v['place'],s=v['s'],src=v.get('src',''),c=v.get('c','确'),lit=v.get('lit',''),d=v.get('d',''),reg=None,local=3)
        doc['events'].append(o);allev[id_]=o;ne+=1
        for who,r in v.get('people',[]):
            if who in TH:doc['thinkerEvents'].append(dict(p=who,e=id_,r=r))
    for a,w in d.get('EVENTWORK',[]):
        w=WM.get(w,w)
        ev=allev.get(E(a))
        if ev and w in wid:ev.setdefault('works',[]);(w in ev['works']) or ev['works'].append(w)
        else:print('跳过事件书目',a,w)
    for l in d.get('ELINKS',[]):
        a,b=E(l[0]),E(l[1])
        if a not in allev or b not in allev:print('跳过事件关系',l[:3]);continue
        X[EK[b[0]]]['eventLinks'].append(dict(a=a,b=b,r=l[2],n=l[3] if len(l)>3 else ''))
    for r in d.get('READS',[]):
        p,w,y,how,ev,sc,q,n,src,c=(list(r)+['']*10)[:10];w=WM.get(w,w)
        if w not in wid or not (p in TH or p in RD):print('跳过阅读',p,w);continue
        if isinstance(y,int) and y>1530:print('超出年限',p,w,y);continue
        o=dict(p=p,w=w,y=y,how=how,n=n,src=src,ev=ev,sc=sc,pk=tag)
        if q:o['q']=q
        if c:o['c']=c
        R['readings'].append(o);nr+=1
    for k,v in d.get('CIRC',{}).items():
        if k in wid:wid[k]['circ']=v
        else:print('跳过流通',k)
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
for q in('data/','page/data/'):json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
json.dump(NP,open(D+'data/newplace4.json','w'),ensure_ascii=False)
print('reading 包',[os.path.basename(f) for f in FS],'阅读',nr,'事件',ne,'读者',len(RD),'地名',len(NP))
