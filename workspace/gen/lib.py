import json
D='/mnt/project-files/史实网络/'
def T(id,n,d,role,place,school,works,note=None):
    o=dict(id=id,n=n,d=d,role=role,place=place,school=school,works=works)
    if note:o['note']=note
    return o
def lk(t):
    o=dict(a=t[0],b=t[1],r=t[2])
    if len(t)>3 and t[3]:o['n']=t[3]
    if len(t)>4:o['c']=t[4]
    return o
def il(t):
    o=dict(a=t[0],b=t[1],r=t[2])
    if len(t)>3 and t[3]:o['topic']=t[3]
    if len(t)>4:o['c']=t[4]
    return o
def build(E):
    ev=[]
    for t in E:
        o=dict(id=t[0],y=t[1],t=t[2],cat=t[3],place=t[4],s=t[5],src=t[6],c=t[7])
        if len(t)>8:o['note']=t[8]
        ev.append(o)
    return ev
def save(era,name,rng,E,L,P,IL,TE,fn,prev,base=None):
    import importlib
    try:
        X=importlib.import_module('extra_'+era)
        E=E+X.E;L=L+X.L;P=P+X.P;IL=IL+X.IL;TE=TE+X.TE
    except ModuleNotFoundError: pass
    ev=build(E)
    if base:
        ev=base['events']+ev
        P=base['thinkers']+P
    d=dict(era=era,eraName=name,range=rng,events=ev,eventLinks=(base['eventLinks'] if base else [])+[lk(t) for t in L],thinkers=P,ideaLinks=(base['ideaLinks'] if base else [])+[il(t) for t in IL],thinkerEvents=(base['thinkerEvents'] if base else [])+[dict(p=a,e=b,r=c) for a,b,c in TE])
    allE=list(ev);allP=list(P)
    prev=[f for f in prev if f!=fn]
    for f in prev:
        x=json.load(open(D+'data/'+f));allE+=x['events'];allP+=x['thinkers']
    eids={e['id'] for e in allE};pids={p['id'] for p in allP}
    assert len(eids)==len(allE),'dup event id'
    ids=[q['id'] for q in allP]
    print('dup thinkers',[p['id'] for p in P if ids.count(p['id'])>1])
    bad=[l for l in d['eventLinks'] if l['a'] not in eids or l['b'] not in eids]+[l for l in d['ideaLinks'] if l['a'] not in pids or l['b'] not in pids]+[x for x in d['thinkerEvents'] if x['p'] not in pids or x['e'] not in eids]
    print('bad',bad)
    linked={l['a'] for l in d['eventLinks']}|{l['b'] for l in d['eventLinks']}
    print('unlinked',[e['id'] for e in ev if e['id'] not in linked])
    ii={l['a'] for l in d['ideaLinks']}|{l['b'] for l in d['ideaLinks']}
    print('lone',[p['id'] for p in P if p['id'] not in ii])
    print({k:len(v) for k,v in d.items() if isinstance(v,list)})
    from trad import tradOf
    for t in P: t['trad']=tradOf(t)
    if not bad:
        json.dump(d,open(D+'data/'+fn,'w'),ensure_ascii=False,indent=1)
        json.dump(d,open(D+'page/data/'+era+'.json','w'),ensure_ascii=False,indent=1)
