"""三轮审查裁定：读 三轮审查/裁定/裁定-*.json 与 第二轮-自动.json，在 lang.py 之后运行，data/ 与 page/data/ 两份都改。
op: sset(阶段第 f 项) tset(行迹) lflip/lset/ldel(关系 kind=p/e) peset/pedel litset/litdel docset rset/rdel/radd pset/eset tfix(某键文字内替换)"""
import json,glob,os,re,sys
if os.environ.get("NO_R3"):sys.exit(0)
D='/mnt/project-files/史实网络/'
ERA=[('A-教父','A'),('B-修道','B'),('C-改革与教权','C'),('D-危机','D'),('E-改革前夜','E')]
ops=json.load(open(D+'三轮审查/裁定/第二轮-自动.json'))
for n in['一致性','复核','人工','语言','统一','补核','后续']:
    f=D+'三轮审查/裁定/裁定-'+n+'.json'
    if os.path.exists(f):ops+=json.load(open(f))
def key(r):return f"{r['p']}|{r['w']}|{r['y']}"
def run(q,eras):
    X={e:json.load(open(D+q+f+'.json')) for f,e in eras}
    X={e:X[e] for f,e in eras}
    S=json.load(open(D+q+'S.json'));R=json.load(open(D+q+'R.json'))
    TR=json.load(open(D+'page/data/T.json')) if q=='page/data/' else None
    T={t['id']:t for x in X.values() for t in x['thinkers']};EV={v['id']:v for x in X.values() for v in x['events']}
    W={w['id']:w for w in R['works']}
    ok=0;bad=[]
    for o in ops:
        op=o['op'];hit=True
        try:
            if op=='sset':
                st=S[o['id']][o['i']]
                if o.get('chk') and st[1]!=o['chk']:
                    m=[s for s in S[o['id']] if s[1]==o['chk']];st=m[0] if m else st
                if st is None:hit=False
                else:
                    while len(st)<=o['f']:st.append('')
                    st[o['f']]=o['v']
            elif op=='sdel':
                st=S[o['id']][o['i']]
                if st[1]!=o.get('chk',st[1]):hit=False
                else:S[o['id']][o['i']]=None
            elif op=='tdel':
                if TR is not None:TR[o['id']][o['i']]=None
            elif op=='docdel':T[o['id']]['docs'][o['i']]=None
            elif op=='move':
                arr='thinkers' if o['kind']=='P' else 'events';hit=False
                for e,x in X.items():
                    for v in x[arr]:
                        if v['id']==o['id'] and e!=o['to']:
                            x[arr].remove(v);X[o['to']][arr].append(v);hit=True;break
                    if hit:break
            elif op=='pmerge':
                fr,to=o['from'],o['to'];hit=fr in T and to in T
                if hit:
                    f_,t_=T[fr],T[to]
                    al=t_.get('alias') or []
                    for nm in [f_.get('n0') or f_['n']]+(f_.get('alias') or []):
                        if nm not in al and nm!=t_.get('n0'):al.append(nm)
                    t_['alias']=al
                    for k in('lit2','docs'):
                        L_=t_.get(k) or []
                        for x in f_.get(k) or []:
                            if x not in L_:L_.append(x)
                        if L_:t_[k]=L_
                    if not t_.get('qid') and f_.get('qid'):t_['qid']=f_['qid']
                    for x in X.values():
                        x['thinkers']=[t for t in x['thinkers'] if t['id']!=fr]
                        for l in x['ideaLinks']:
                            if l['a']==fr:l['a']=to
                            if l['b']==fr:l['b']=to
                        seen=set();x['ideaLinks']=[l for l in x['ideaLinks'] if l['a']!=l['b'] and not((l['a'],l['b'],l['r']) in seen or seen.add((l['a'],l['b'],l['r'])))]
                        for r in x['thinkerEvents']:
                            if r['p']==fr:r['p']=to
                        seen=set();x['thinkerEvents']=[r for r in x['thinkerEvents'] if not((r['p'],r['e']) in seen or seen.add((r['p'],r['e'])))]
                    st=S.get(to,[]);ti={(s[0],s[1]) for s in st}
                    for s in S.pop(fr,[]):
                        if (s[0],s[1]) not in ti and not any(s[0]==z[0] for z in st):st.append(s)
                    S[to]=st
                    for r in R['readings']:
                        if r['p']==fr:r['p']=to
                    for w_ in R['works']:
                        if w_.get('a')==fr:w_['a']=to
                    if TR is not None and fr in TR:
                        L_=TR.setdefault(to,[]);ky={(p[2],p[5]) for p in L_}
                        L_+= [p for p in TR.pop(fr) if (p[2],p[5]) not in ky]
            elif op=='emerge':
                # o['from'] 并入 o['to']：删事件，改指所有引用
                fr,to=o['from'],o['to'];hit=fr in EV and to in EV
                if hit:
                    for w_ in EV[fr].get('works',[]):
                        EV[to].setdefault('works',[]);(w_ in EV[to]['works']) or EV[to]['works'].append(w_)
                    for x in X.values():
                        x['events']=[v for v in x['events'] if v['id']!=fr]
                        for l in x['eventLinks']:
                            if l['a']==fr:l['a']=to
                            if l['b']==fr:l['b']=to
                        x['eventLinks']=[l for l in x['eventLinks'] if l['a']!=l['b']]
                        seen=set();nl=[]
                        for l in x['eventLinks']:
                            kk=(l['a'],l['b'],l['r'])
                            if kk not in seen:seen.add(kk);nl.append(l)
                        x['eventLinks']=nl
                        for r in x['thinkerEvents']:
                            if r['e']==fr:r['e']=to
                        seen=set();x['thinkerEvents']=[r for r in x['thinkerEvents'] if not((r['p'],r['e']) in seen or seen.add((r['p'],r['e'])))]
                    for k,v in o.get('v',{}).items():EV[to][k]=v
            elif op=='tset':
                if TR is not None:
                    p=TR[o['id']][o['i']]
                    for k,v in o['v'].items():p[int(k)]=v
            elif op in('lflip','lset','ldel'):
                arr='ideaLinks' if o['kind']=='p' else 'eventLinks';hit=False
                for x in X.values():
                    L=x[arr]
                    for l in list(L):
                        if l['a']==o['a'] and l['b']==o['b'] and l['r']==o['r']:
                            hit=True
                            if op=='ldel':L.remove(l)
                            elif op=='lflip':l['a'],l['b']=l['b'],l['a']
                            else:
                                for k,v in o['v'].items():l[k]=v
            elif op in('peset','pedel'):
                hit=False
                for x in X.values():
                    for r in list(x['thinkerEvents']):
                        if r['p']==o['p'] and r['e']==o['e']:
                            hit=True
                            if op=='pedel':x['thinkerEvents'].remove(r)
                            else:r['r']=o['v']
            elif op=='litset':T[o['id']]['lit2'][o['i']]=o['v']
            elif op=='litdel':T[o['id']]['lit2'][o['i']]=None
            elif op=='docset':T[o['id']]['docs'][o['i']]=o['v']
            elif op=='pset':T[o['id']][o['f']]=o['v']
            elif op=='eset':EV[o['id']][o['f']]=o['v']
            elif op=='wset':W[o['id']][o['f']]=o['v']
            elif op in('rset','rdel'):
                hit=[r for r in R['readings'] if key(r)==o['k'] and (not o.get('m') or o['m'] in (r.get('n') or '')+(r.get('src') or ''))]
                if op=='rdel':R['readings']=[r for r in R['readings'] if not any(r is h for h in hit)]
                else:
                    for r in hit:
                        for k_,v_ in o['v'].items():
                            if k_.endswith('+'):r[k_[:-1]]=(r.get(k_[:-1]) or '')+v_
                            else:r[k_]=v_
                hit=bool(hit)
            elif op=='rdedup':
                hit=[r for r in R['readings'] if key(r)==o['k']]
                if len(hit)>1:
                    drop=hit[1:];R['readings']=[r for r in R['readings'] if not any(r is d for d in drop)]
                hit=bool(hit)
            elif op=='wadd':
                hit=o['v']['id'] not in W
                if hit:R['works'].append(dict(o['v']));W[o['v']['id']]=R['works'][-1]
            elif op=='rdradd':R['readers'][o['id']]=o['v']
            elif op=='rdrset':R['readers'][o['id']].update(o['v'])
            elif op=='mark':
                ty,rest=o['k'].split(':',1);M='〔有争议〕';hit=False
                if ty=='S':p,i=rest.rsplit(':',1);s_=S[p][int(i)];s_[2]=(s_[2] or '')+M;hit=True
                elif ty=='T':
                    if TR is not None:p,i=rest.rsplit(':',1);t_=TR[p][int(i)];t_[6]=(t_[6] or '')+M
                    hit=True
                elif ty=='LIT':p,i=rest.rsplit(':',1);l_=T[p]['lit2'][int(i)];l_[1]=(l_[1] if len(l_)>1 else '')+'〔书目或论点有疑〕';hit=True
                elif ty=='RD':
                    for r in R['readings']:
                        if key(r)==rest:r['c']='有争议';hit=True
                elif ty in('L','EL'):
                    ab,rr=rest.rsplit(':',1);a_,b_=ab.split('>')
                    for x in X.values():
                        for l in x['ideaLinks' if ty=='L' else 'eventLinks']:
                            if l['a']==a_ and l['b']==b_ and l['r']==rr:l['c']='有争议';hit=True
                elif ty=='PE':hit=True
            elif op=='compact':
                for t in T.values():
                    for f in('lit2','docs'):
                        if t.get(f):t[f]=[x for x in t[f] if x is not None]
                for k in S:S[k]=[x for x in S[k] if x is not None]
                if TR is not None:
                    for k in TR:TR[k]=[x for x in TR[k] if x is not None]
            elif op=='unmark':
                ty,rest=o['k'].split(':',1);hit=True
                if ty=='S':p,i=rest.rsplit(':',1);s_=S[p][int(i)];s_[2]=(s_[2] or '').replace('〔有争议〕','')
                elif ty=='T':
                    if TR is not None:p,i=rest.rsplit(':',1);t_=TR[p][int(i)];t_[6]=(t_[6] or '').replace('〔有争议〕','')
                elif ty=='LIT':p,i=rest.rsplit(':',1);l_=T[p]['lit2'][int(i)];l_[1]=l_[1].replace('〔书目或论点有疑〕','')
                elif ty=='RD':
                    for r in R['readings']:
                        if key(r)==rest and r.get('c')=='有争议':r['c']='史料'
                elif ty in('L','EL'):
                    ab,rr=rest.rsplit(':',1);a_,b_=ab.split('>')
                    for x in X.values():
                        for l in x['ideaLinks' if ty=='L' else 'eventLinks']:
                            if l['a']==a_ and l['b']==b_ and l['r']==rr and l.get('c')=='有争议':l['c']='史料'
            elif op=='rnote':
                hit=False
                for r in R['readings']:
                    if key(r)==o['k']:r['n']=(r.get('n') or '')+o['v'];hit=True;break
            elif op=='gtext':
                rx=re.compile(o['re']);cnt=[0]
                SKIPK={'n0','cath','alias','alias0','id','qid','a','b','p','w','e','src','lit'}
                def walk(z):
                    if isinstance(z,dict):
                        for k,v in z.items():
                            if k in SKIPK or (k=='n' and ('id' in z or 'kind' in z)):continue
                            if isinstance(v,str):
                                nv=rx.sub(o['v'],v)
                                if nv!=v:z[k]=nv;cnt[0]+=1
                            else:walk(v)
                    elif isinstance(z,list):
                        for i,v in enumerate(z):
                            if isinstance(v,str):
                                nv=rx.sub(o['v'],v)
                                if nv!=v:z[i]=nv;cnt[0]+=1
                            else:walk(v)
                for z in list(X.values())+[S,R]+([TR] if TR is not None else []):walk(z)
                hit=cnt[0]>0
            elif op=='tfix':
                hit=tfix(o,T,EV,S,R,W,X)
            else:hit=False
        except (KeyError,IndexError,TypeError):hit=False
        if hit:ok+=1
        else:bad.append(o)
    for v in EV.values():
        if isinstance(v.get('y'),str):
            m=re.search(r'\d{3,4}',v['y']);s_=v['y'].strip()
            if m:
                v['y']=int(m.group())
                if not re.fullmatch(r'\d{3,4}',s_):v['note']=('年代：'+s_+('。'+v['note'] if v.get('note') else ''))
    for w_ in R['works']:
        c=w_.get('circ')
        if c and c.get('note'):
            c['note']=re.sub(r'首印 ?(\S+?) ?(\d{4})',r'\2 年首印于\1',c['note']);c['note']=re.sub(r'^1501 年前 0 版[；，]?','',c['note'])
    for t in T.values():
        for f in('lit2','docs'):
            if t.get(f):t[f]=[x for x in t[f] if x is not None]
    for k in S:S[k]=[x for x in S[k] if x is not None]
    if TR is not None:
        for k in TR:TR[k]=[x for x in TR[k] if x is not None]
    for f,e in eras:json.dump(X[e],open(D+q+f+'.json','w'),ensure_ascii=False,indent=1)
    json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0);json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
    if TR is not None:json.dump(TR,open(D+'page/data/T.json','w'),ensure_ascii=False)
    return ok,bad
def tfix(o,T,EV,S,R,W,X):
    k=o['k'];ty,rest=k.split(':',1);old,new=o['old'],o['new']
    def rep(obj,f):
        if isinstance(obj.get(f) if isinstance(obj,dict) else obj[f],str) and old in (obj[f]):obj[f]=obj[f].replace(old,new,1);return True
        return False
    if ty=='P':p,f=rest.rsplit(':',1);return rep(T[p],f)
    if ty=='E':e,f=rest.rsplit(':',1);return rep(EV[e],f)
    if ty=='S':
        p,i=rest.rsplit(':',1);s=S[p][int(i)]
        if '｜' in old:
            j=f'{s[1]}｜{s[2]}'
            if old in j:j=j.replace(old,new,1);s[1],_,s[2]=j.partition('｜');return True
            return False
        return rep(s,1) or rep(s,2)
    if ty=='LIT':p,i=rest.rsplit(':',1);return rep(T[p]['lit2'][int(i)],1)
    if ty=='DOC':p,i=rest.rsplit(':',1);return rep(T[p]['docs'][int(i)],4)
    if ty in('L','EL'):
        ab,r=rest.rsplit(':',1);a,b=ab.split('>')
        for x in X.values():
            for l in x['ideaLinks' if ty=='L' else 'eventLinks']:
                if l['a']==a and l['b']==b and l['r']==r:
                    for f in('topic','n'):
                        if rep(l,f):return True
        return False
    if ty=='W':w,f=rest.rsplit(':',1);return rep(W[w],'s') if f=='s' else rep(W[w]['circ'],'note')
    if ty=='RDR':kk,f=rest.rsplit(':',1);return rep(R['readers'][kk],'s')
    if ty=='RD':
        for r in R['readings']:
            if key(r)==rest and rep(r,'n'):return True
    return False
a=run('data/',ERA);b=run('page/data/',[(e,e) for _,e in ERA])
open(D+'三轮审查/裁定/未命中.txt','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in b[1]))
print('r3apply data',a[0],len(a[1]),'page',b[0],len(b[1]))
