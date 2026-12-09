"""裁定修订层：应用 史实网络/修订/裁定-*.json。
python3 fix.py pre  —— litfix 之后、cp 之前：改人物/事件/关系/阶段/书目/阅读/路线
python3 fix.py trk  —— itin 之后：改 page/data/T.json 行迹点
每条 {"op":..., "t":目标, ...}；目标写法：
  th:P_x  ev:A046  te:P_x|A046  il:P_a|P_b  el:A001|A002  st:P_x:序号  wk:W_x  rd:P_x|W_x|年份  tk:P_x:序号
op: text(old,new: 目标记录内任一字符串字段里恰好一处) / set(f,v) / del / add(kind:te|il|el|rd|wk|st, rec, at?) /
    swap(il|el) / ra(old,new: 全库替换，限译名统一) / route(seg,new,latlon?)
stage 记录是列表 [年份, 标题, 说明, 出处, 地点]，set 的 f 用 0–4；tk 记录是 [x,y,地名,lv,推测,年份文字,事由]。"""
import json,glob,sys
D='/mnt/project-files/史实网络/'
mode=sys.argv[1]
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
ops=[(f,o) for f in sorted(glob.glob(D+'修订/裁定-*.json')) for o in json.load(open(f))]
ok=0;bad=[]
if mode=='pre':
    X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
    S=json.load(open(D+'page/data/S.json'));R=json.load(open(D+'data/R.json'))
    RT=json.load(open(D+'data/route.json'));NP=json.load(open(D+'data/newplace.json'))
    def L(k):return [x[k] for x in X.values()]
    def find(t):
        k,_,v=t.partition(':')
        if k=='th':return [(l,i) for l in L('thinkers') for i,o in enumerate(l) if o['id']==v]
        if k=='ev':return [(l,i) for l in L('events') for i,o in enumerate(l) if o['id']==v]
        if k in('te','il','el'):
            a,b=v.split('|');key={'te':'thinkerEvents','il':'ideaLinks','el':'eventLinks'}[k];fa,fb=('p','e') if k=='te' else ('a','b')
            return [(l,i) for l in L(key) for i,o in enumerate(l) if o[fa]==a and o[fb]==b]
        if k=='st':
            p,i=v.rsplit(':',1);i=int(i);st=S.get(p,[]);return [(st,i)] if i<len(st) else []
        if k=='wk':return [(R['works'],i) for i,o in enumerate(R['works']) if o['id']==v]
        if k=='rd':
            p,w,y=v.split('|');return [(R['readings'],i) for i,o in enumerate(R['readings']) if o['p']==p and o['w']==w and str(o['y'])==y]
        return []
    def era_of(o):
        for e in ERA:
            if any(t['id']==o for t in X[e]['thinkers']) or any(t['id']==o for t in X[e]['events']):return X[e]
    for f,o in ops:
        op=o['op'];t=o.get('t','')
        if t.startswith('tk:'):continue
        try:
            if op=='ra':
                c=0
                def walk(z):
                    global c
                    if isinstance(z,dict):
                        for k,v in z.items():
                            if isinstance(v,str) and o['old'] in v:z[k]=v.replace(o['old'],o['new']);c+=1
                            else:walk(v)
                    elif isinstance(z,list):
                        for k,v in enumerate(z):
                            if isinstance(v,str) and o['old'] in v:z[k]=v.replace(o['old'],o['new']);c+=1
                            else:walk(v)
                for z in list(X.values())+[S,R]:walk(z)
                if c:ok+=1
                else:bad.append((f,o,'ra 0 处'))
                continue
            if op=='wmerge':
                fr,to=o['from'],o['to']
                if not any(w['id']==to for w in R['works']) or not any(w['id']==fr for w in R['works']):bad.append((f,o,'无此书'));continue
                for r in R['readings']:
                    if r['w']==fr:r['w']=to
                R['works']=[w for w in R['works'] if w['id']!=fr]
                seen=set();keep=[]
                for r in R['readings']:
                    k=(r['p'],r['w'],r['y'])
                    if k in seen:continue
                    seen.add(k);keep.append(r)
                R['readings']=keep;ok+=1;continue
            if op=='route':
                p=o['t'].split(':',1)[1];r=RT.get(p);n=o['new']
                if not r or o['seg']>=len(r):bad.append((f,o,'无此段'));continue
                if o.get('latlon') and n not in NP:NP[n]=[o['latlon'][0],o['latlon'][1],0]
                r[o['seg']]=n;ok+=1;continue
            if op=='add':
                k=o['kind'];rec=o['rec']
                if k=='st':
                    _,p,*ix=t.split(':');S.setdefault(p,[]);at=int(o.get('at',ix[0] if ix else len(S[p])));S[p].insert(at,rec)
                    r=RT.setdefault(p,[]);r.insert(min(at,len(r)),rec[4] if len(rec)>4 else '')
                elif k=='rd':R['readings'].append(rec)
                elif k=='wk':R['works'].append(rec)
                else:
                    key={'te':'thinkerEvents','il':'ideaLinks','el':'eventLinks'}[k];anchor=rec.get('p') or rec.get('b')
                    (era_of(anchor) or X[ERA[0]])[key].append(rec)
                ok+=1;continue
            h=find(t)
            if len(h)!=1:bad.append((f,o,f'命中 {len(h)}'));continue
            l,i=h[0];rec=l[i]
            if op=='del':
                del l[i]
                if t.startswith('st:'):
                    p=t.split(':')[1]
                    if p in RT and i<len(RT[p]):del RT[p][i]
                ok+=1
            elif op=='set':
                fld=o['f'];fld=int(fld) if isinstance(rec,list) else fld
                if o['v'] is None and isinstance(rec,dict):rec.pop(fld,None)
                else:rec[fld]=o['v']
                ok+=1
            elif op=='swap':rec['a'],rec['b']=rec['b'],rec['a'];ok+=1
            elif op=='text':
                ks=range(len(rec)) if isinstance(rec,list) else list(rec)
                hits=[k for k in ks if isinstance(rec[k],str) and o['old'] in rec[k]]
                if len(hits)!=1 or rec[hits[0]].count(o['old'])!=1:bad.append((f,o,f'文本命中 {len(hits)}'));continue
                rec[hits[0]]=rec[hits[0]].replace(o['old'],o['new']);ok+=1
            else:bad.append((f,o,'未知 op'))
        except Exception as ex:bad.append((f,o,repr(ex)))
    for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
    for q in('data/','page/data/'):
        json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0);json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
    json.dump(RT,open(D+'data/route.json','w'),ensure_ascii=False);json.dump(NP,open(D+'data/newplace.json','w'),ensure_ascii=False)
else:
    T=json.load(open(D+'page/data/T.json'))
    from places import P as PL
    for f,o in ops:
        t=o.get('t','')
        if not t.startswith('tk:'):continue
        p,_,i=t[3:].rpartition(':');i=int(i);tr=T.get(p,[])
        if o['op']=='add':bad.append((f,o,'tk add 不支持：改 行迹重建/结果-N.py'));continue
        if i>=len(tr):bad.append((f,o,'无此点'));continue
        if o['op']=='del':del tr[i];ok+=1
        elif o['op']=='set':tr[i][int(o['f'])]=o['v'];ok+=1
        elif o['op']=='text':
            hits=[k for k,v in enumerate(tr[i]) if isinstance(v,str) and o['old'] in v]
            if len(hits)!=1:bad.append((f,o,'文本命中 %d'%len(hits)));continue
            tr[i][hits[0]]=tr[i][hits[0]].replace(o['old'],o['new']);ok+=1
    for f,o in ops:
        if o['op']=='ra':
            for tr in T.values():
                for pt in tr:
                    for k,v in enumerate(pt):
                        if isinstance(v,str) and o['old'] in v:pt[k]=v.replace(o['old'],o['new'])
    json.dump(T,open(D+'page/data/T.json','w'),ensure_ascii=False,separators=(',',':'))
print('fix',mode,'应用',ok,'未命中',len(bad))
with open(D+'修订/未命中-%s.txt'%mode,'w') as fh:
    for f,o,w in bad:fh.write(f'{f.split("/")[-1]}\t{w}\t{json.dumps(o,ensure_ascii=False)}\n')
