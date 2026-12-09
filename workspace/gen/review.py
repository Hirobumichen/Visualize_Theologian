"""第二次盲审（人物）：应用 审查/意见-1..8.json。在 deep.py 之后运行。flag 写入 审查/待处理意见.md。"""
import json,glob
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
TH={t['id']:t for e in ERA for t in X[e]['thinkers']}
R=json.load(open(D+'data/R.json'));RT=json.load(open(D+'data/route.json'));NP=json.load(open(D+'data/newplace.json'))
from places import P as PL
W={w['id']:w for w in R['works']}
ok=miss=0;flags=[];bad=[]
for f in sorted(glob.glob(D+'审查/意见-*.json')):
    for x in json.load(open(f)):
        k=x['kind']
        if k=='bio':
            b=TH[x['pid']].get('bio','')
            if b.count(x['old'])==1:TH[x['pid']]['bio']=b.replace(x['old'],x['new']);ok+=1
            else:miss+=1;bad.append(x)
        elif k=='route':
            r=RT.get(x['pid'])
            if not r or x['seg']>=len(r):miss+=1;bad.append(x);continue
            n=x['new']
            if n and n not in PL and n not in NP:
                if x.get('latlon'):NP[n]=[x['latlon'][0],x['latlon'][1],0]
                else:miss+=1;bad.append(x);continue
            r[x['seg']]=n;ok+=1
        elif k=='read':
            m=[r for r in R['readings'] if r['p']==x['pid'] and r['w']==x['w'] and r['y']==x['y']]
            if len(m)!=1:miss+=1;bad.append(x);continue
            s=dict(x['set'])
            if s.pop('delete',False):R['readings'].remove(m[0])
            else:
                if s.get('c')=='史料':s.pop('c');m[0].pop('c',None)
                m[0].update(s)
            ok+=1
        elif k=='work':
            w=W.get(x['w'])
            if not w:miss+=1;bad.append(x);continue
            s=dict(x['set'])
            if 't' in s:s['t']=s['t'].replace('《','').replace('》','')
            w.update(s);ok+=1
        else:flags.append(x)
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
for q in ('data/','page/data/'):json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
json.dump(RT,open(D+'data/route.json','w'),ensure_ascii=False);json.dump(NP,open(D+'data/newplace.json','w'),ensure_ascii=False)
with open(D+'审查/待处理意见.md','w') as fh:
    for x in flags:fh.write(f"- {x.get('pid','')} {TH.get(x.get('pid'),{}).get('n','')}：{x['text']}（{x['why']}）\n")
    for x in bad:fh.write(f"- 未应用 {json.dumps(x,ensure_ascii=False)}\n")
print('review 应用',ok,'未命中',miss,'待处理意见',len(flags))
