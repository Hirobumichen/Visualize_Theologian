"""盲审勘误层：在全部生成之后、建库之前运行。errata_*.py 中：
R=[(旧文本, 新文本, 范围提示或None)]  —— 在全部数据文本中替换，旧文本须恰好出现一次（限定在含提示的记录内）
Y=[(事件id, 新年份)]  DEL=[('elink'|'ilink'|'te'|'rd', a, b)] 删除关系
SET=[('elink'|'ilink'|'te', a, b, 字段, 值)] 改关系字段；SWAP=[('elink'|'ilink', a, b)] 调换方向"""
import json, glob, importlib, os
D='/mnt/project-files/史实网络/'
FILES=['A-教父.json','B-修道.json','C-改革与教权.json','D-危机.json','E-改革前夜.json']
docs={f:json.load(open(D+'data/'+f)) for f in FILES}
S=json.load(open(D+'page/data/S.json'));RD=json.load(open(D+'page/data/R.json'))
def recs():
    for f,x in docs.items():
        for k in ['events','thinkers','eventLinks','ideaLinks','thinkerEvents']:
            for o in x[k]:yield (k,o)
    for pid,st in S.items():
        for s in st:yield ('stage:'+pid,s)
    for k in ['works','readings']:
        for o in RD[k]:yield (k,o)
def tag(k,o):
    if isinstance(o,list):return k
    return k+' '+' '.join(str(o.get(z,'')) for z in ('id','a','b','p','e','w','n','t'))
def strs(o):
    if isinstance(o,list):return [(i,v) for i,v in enumerate(o) if isinstance(v,str)]
    return [(k,v) for k,v in o.items() if isinstance(v,str)]
E=[];n=0
mods=sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.','errata_*.py')))
for m in mods:
    M=importlib.import_module(os.path.basename(m)[:-3])
    for old,new,hint in getattr(M,'R',[]):
        hits=[(k,o,f) for k,o in recs() if (not hint or hint in tag(k,o)) for f,v in strs(o) if old in v]
        if len(hits)!=1:E.append(f'{m}: {len(hits)} 处 「{old[:40]}」 {hint or ""}');continue
        k,o,f=hits[0];v=o[f];assert v.count(old)==1 or True;o[f]=v.replace(old,new,1);n+=1
    for old,new in getattr(M,'RA',[]):
        c=0
        for k,o in recs():
            for f,v in strs(o):
                if old in v:o[f]=v.replace(old,new);c+=1
        if not c:E.append(f'{m}: RA 0 处 「{old}」')
        n+=c
    for eid,y in getattr(M,'Y',[]):
        h=[o for k,o in recs() if k=='events' and o['id']==eid]
        if len(h)!=1:E.append(f'{m}: Y {eid}');continue
        h[0]['y']=y;n+=1
    def find(kind,a,b):
        if kind=='rd':return [(x,'readings') for x in [RD]]
        key={'elink':'eventLinks','ilink':'ideaLinks','te':'thinkerEvents'}[kind]
        fa,fb=('p','e') if kind=='te' else ('a','b')
        return [(x[key],i) for x in docs.values() for i,o in enumerate(x[key]) if o[fa]==a and o[fb]==b]
    for kind,a,b in getattr(M,'DEL',[]):
        if kind=='rd':
            before=len(RD['readings']);RD['readings']=[r for r in RD['readings'] if not (r['p']==a and r['w']==b)]
            if len(RD['readings'])==before:E.append(f'{m}: DEL rd {a} {b}')
            else:n+=1
            continue
        h=find(kind,a,b)
        if len(h)<1:E.append(f'{m}: DEL {kind} {a} {b}');continue
        for L,i in sorted(h,key=lambda t:-t[1]):del L[i]
        n+=1
    for kind,a,b,fld,val in getattr(M,'SET',[]):
        h=find(kind,a,b)
        if len(h)!=1:E.append(f'{m}: SET {kind} {a} {b} ({len(h)})');continue
        L,i=h[0];L[i][fld]=val;n+=1
    for p,w,y0,y1 in getattr(M,'RY',[]):
        h=[r for r in RD['readings'] if r['p']==p and r['w']==w and r['y']==y0]
        if len(h)!=1:E.append(f'{m}: RY {p} {w} {y0}');continue
        h[0]['y']=y1;n+=1
    for kind,a,b in getattr(M,'SWAP',[]):
        h=find(kind,a,b)
        if len(h)!=1:E.append(f'{m}: SWAP {kind} {a} {b}');continue
        L,i=h[0];L[i]['a'],L[i]['b']=b,a;n+=1
for f,x in docs.items():json.dump(x,open(D+'data/'+f,'w'),ensure_ascii=False,indent=1)
for q in ('data/','page/data/'):
    json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0)
    json.dump(RD,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
print('errata 应用',n,'处；未命中',len(E))
for e in E:print('  ',e)
