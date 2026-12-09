"""第二轮盲审裁定：读 盲审材料/第二轮/裁定.json，在 reading.py 之后运行。
op: pset(人物字段) eset(事件字段) text(全文替换，书名号内也换) rset(阅读记录字段，按 p|w|y 定位) rdel(删阅读记录) wset(书目字段)"""
import json
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
R=json.load(open(D+'data/R.json'))
T={t['id']:t for e in ERA for t in X[e]['thinkers']};EV={v['id']:v for e in ERA for v in X[e]['events']};W={w['id']:w for w in R['works']}
ops=json.load(open(D+'盲审材料/第二轮/裁定.json'))
ok=0;bad=[]
def key(r):return f"{r['p']}|{r['w']}|{r['y']}"
for o in ops:
    op=o['op']
    if op=='pset':
        t=T.get(o['id'])
        if t is None:bad.append(o);continue
        t[o['f']]=o['v'];ok+=1
    elif op=='eset':
        v=EV.get(o['id'])
        if v is None:bad.append(o);continue
        v[o['f']]=o['v'];ok+=1
    elif op=='wset':
        w=W.get(o['id'])
        if w is None:bad.append(o);continue
        if o['f'].startswith('circ.'):w.setdefault('circ',{})[o['f'][5:]]=o['v']
        else:w[o['f']]=o['v']
        ok+=1
    elif op in('rset','rdel'):
        hit=[r for r in R['readings'] if key(r)==o['k']]
        if not hit:bad.append(o);continue
        if op=='rdel':R['readings']=[r for r in R['readings'] if key(r)!=o['k']]
        else:
            for r in hit:r[o['f']]=o['v']
        ok+=1
    elif op=='text':
        c=0
        def walk(z):
            global c
            if isinstance(z,dict):
                for k,v in z.items():
                    if isinstance(v,str) and o['old'] in v:z[k]=v.replace(o['old'],o['new']);c+=1
                    else:walk(v)
            elif isinstance(z,list):
                for i,v in enumerate(z):
                    if isinstance(v,str) and o['old'] in v:z[i]=v.replace(o['old'],o['new']);c+=1
                    else:walk(v)
        for z in list(X.values())+[R]:walk(z)
        if c:ok+=1
        else:bad.append(o)
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
for q in('data/','page/data/'):json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
open(D+'盲审材料/第二轮/未命中.txt','w').write('\n'.join(json.dumps(b,ensure_ascii=False) for b in bad))
print('blind2 应用',ok,'未命中',len(bad))
