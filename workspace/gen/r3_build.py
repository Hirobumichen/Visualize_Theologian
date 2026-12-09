# 生成第三轮复核包（双候选、不标来源）、一致性包、语言通读包
import json,csv,re,os,hashlib,random
B='/mnt/project-files/史实网络/';O=B+'三轮审查/第三轮/';os.makedirs(O,exist_ok=True)
ERA='ABCDE'
X={e:json.load(open(B+'page/data/%s.json'%e)) for e in ERA}
S=json.load(open(B+'page/data/S.json'));TR=json.load(open(B+'page/data/T.json'));R=json.load(open(B+'page/data/R.json'))
T={t['id']:t for e in ERA for t in X[e]['thinkers']};EV={v['id']:v for e in ERA for v in X[e]['events']}
W={w['id']:w for w in R['works']};RDR=R.get('readers',{})
IL={(l['a'],l['b'],l['r']):l for e in ERA for l in X[e]['ideaLinks']}
ELk={(l['a'],l['b'],l['r']):l for e in ERA for l in X[e]['eventLinks']}
PE={(r['p'],r['e']):r for e in ERA for r in X[e]['thinkerEvents']}
def pn(p):
    if p in T:return f"{T[p]['n']}（{T[p]['d']}）"
    if p in RDR:return RDR[p].get('n',p)
    return p
def wn(w):
    if w not in W:return w
    a=W[w].get('a') or '';a=T[a]['n'] if a in T else a
    return f"《{W[w]['t']}》"+(f"（{a}）" if a and a!='None' else '')
def rd_txt(r):return f"读者：{pn(r['p'])}｜书：{wn(r['w'])}｜年份：{r['y']}｜方式：{r.get('how','')}｜内容：{r.get('n','')}｜出处：{r.get('src','')}"
SF={'年份':0,'标题':1,'内容':2,'出处':3,'地点':4}
rows=[]
for p,k,j,v,why,conf,c in csv.reader(open(B+'三轮审查/裁定/第二轮-待审.tsv',encoding='utf-8'),delimiter='\t'):
    if p=='包':continue
    ty=k.split(':')[0];rest=k.split(':',1)[1];c=json.loads(c)
    m=re.match(r'^([^→（]{1,8})→(.*)$',v,re.S);fld=m.group(1) if m else ''
    alt='删除此条' if j=='删除' else (v if j=='需改' else '')
    if ty=='S':
        pid,i=rest.rsplit(':',1);s=c
        q=f"{pn(pid)} 的思想阶段：{s[0]}｜{s[1]}"
        if fld in SF:
            q+=f"。问：此阶段的【{fld}】应是什么？"
            a=str(s[SF[fld]]) or '（空）'
            if j=='需改':alt=m.group(2)
        else:
            q+='。问：此阶段是否成立？';a=f"{s[0]}｜{s[1]}｜{s[2]}｜出处：{s[3] if len(s)>3 else ''}｜地点：{s[4] if len(s)>4 else ''}"
    elif ty=='T':
        pid,i=rest.rsplit(':',1)
        q=f"{pn(pid)} 的行迹点。问：此人此时是否在此地、所记是否正确？";a=f"{c[0]}｜{TR[pid][int(i)][2]}｜{c[1]}"
    elif ty=='LIT':
        pid,i=rest.rsplit(':',1);q=f"{pn(pid)} 名下的研究文献。问：这条书目的作者、题名、出版信息与所述论点是否准确？";a=f"{c[0]}　论点：{c[1] if len(c)>1 else ''}"
    elif ty=='DOC':
        pid,i=rest.rsplit(':',1);q=f"{pn(pid)} 名下的档案（名；类型；年代；校勘本；内容）。问：是否准确？";a='；'.join(map(str,c))
    elif ty in('L','EL'):
        ab,r=rest.rsplit(':',1);a_,b_=ab.split('>')
        nm=(lambda x:f"{EV[x]['t']}（{EV[x]['y']}）") if ty=='EL' else pn
        note=(IL if ty=='L' else ELk)[(a_,b_,r)];note=note.get('topic') or note.get('n') or ''
        conv='约定：甲 →（类型）→ 乙 表示乙怎样对待甲；师承=师→徒；批判=被批判者→批判者；被传记=传主→作者。' if ty=='L' else '约定：事件关系从前因指向后果；关联、对照、时序从先发生的事指向后发生的事；记述=被记述者→记述者。'
        q=f"{'人物' if ty=='L' else '事件'}关系。{conv}问：下面这条关系的类型、方向是否正确，这层关系是否成立？"
        a=f"{nm(a_)} →（{r}）→ {nm(b_)}　说明：{note}"
        if j=='需改' and v.startswith('方向反了'):alt=f"{nm(b_)} →（{r}）→ {nm(a_)}"+v[4:]
    elif ty=='PE':
        p_,e=rest.split(':');q=f"人物参与事件。问：此人是否参与了这件事，角色是否恰当？";a=f"{pn(p_)} 在「{EV[e]['t']}」（{EV[e]['y']}）中：{PE[(p_,e)]['r']}"
    elif ty=='RD':
        q='阅读记录（读者读过、持有、被规定读或被禁止读某书）。问：所记是否正确？';a='　〔另一条〕'.join(rd_txt(r) for r in c)
    rows.append({'key':k,'ty':ty,'q':q,'A':a,'B':alt,'why':why if j=='存疑' else '','src':'第二轮 '+p,'conf':conf})
# 第一轮差异
for p,k,it,n,dbv,bv,conf,note in csv.reader(open(B+'三轮审查/裁定/第一轮-差异.tsv',encoding='utf-8'),delimiter='\t'):
    if p=='包' or it=='不在库':continue
    lab={'生卒':'生卒年','年份':'发生年份','QID':'维基数据编号','QID补':'维基数据编号'}[it]
    q=f"{n}（{k}）。问：【{lab}】应是什么？"
    rows.append({'key':f'R1:{k}:{it}','ty':'R1','q':q,'A':dbv or '（空）','B':bv,'why':'','src':'第一轮 '+p,'conf':conf})
# 编号、随机 A/B
random.seed(20261208);priv=[];packs=[[],[],[],[]]
for i,r in enumerate(rows):
    qid='Q%03d'%(i+1);sw=random.random()<.5 and r['B']
    c1,c2=(r['B'],r['A']) if sw else (r['A'],r['B'])
    priv.append({'qid':qid,'key':r['key'],'ty':r['ty'],'db':'B' if sw else 'A','A':c1,'B':c2,'src':r['src'],'conf':r['conf']})
    packs[i*4//len(rows)].append([qid,r['q'],c1,c2 or '（无另一说）',r['why']])
for n,pk in enumerate(packs,1):
    w=csv.writer(open(O+f'复核包-{n}.tsv','w',encoding='utf-8'),delimiter='\t');w.writerow(['编号','问题','说法A','说法B','疑点']);w.writerows(pk)
json.dump(priv,open(B+'三轮审查/裁定/第三轮-对照.json','w'),ensure_ascii=False,indent=0)
print('复核',len(rows),[len(p) for p in packs])
# 一致性包：库内容 vs 第一轮盲审，并排
import glob
def load1(pat):
    d={}
    for f in sorted(glob.glob(B+'三轮审查/第一轮/'+pat)):
        rr=list(csv.reader(open(f,encoding='utf-8'),delimiter='\t'));h=rr[0]
        for r in rr[1:]:
            if r and not r[0].startswith('#'):d[r[0].strip()]=dict(zip(h,r))
    return d
P1=load1('结果-人物-*.tsv');E1=load1('结果-事件-*.tsv')
pp=[];ee=[]
for k,b in P1.items():
    if k not in T:continue
    t=T[k];st='；'.join(f"{s[0]} {s[1]}" for s in S.get(k,[]))
    pp.append([k,t['n'],f"生卒：{t['d']}｜地点：{t.get('place','')}｜生平：{t.get('bio','')}｜阶段：{st}｜档案：{'；'.join('，'.join(map(str,d[:4])) for d in t.get('docs',[]))}",
      f"生卒：{b.get('生卒','')}｜身份与任职：{b.get('身份与任职','')}｜档案：{b.get('档案（名；类型；年代；校勘本，多份用 ｜ 分隔）','')}｜存疑：{b.get('存疑','')}"])
for k,b in E1.items():
    if k not in EV:continue
    v=EV[k]
    ee.append([k,v['t'],f"年份：{v['y']}｜地点：{v['place']}｜摘要：{v['s']}｜经过：{v.get('d','')}｜出处：{v.get('src','')}",
      f"年份：{b.get('年份','')}｜地点：{b.get('地点','')}｜经过：{b.get('经过','')}｜出处：{b.get('史料出处','')}"])
def split(L,n):
    tot=sum(len(str(x)) for x in L);out=[[]];acc=0
    for x in L:
        if acc>tot/n*len(out) and len(out)<n:out.append([])
        out[-1].append(x);acc+=len(str(x))
    return out
for nm,L,n in(('一致性-人物',pp,4),('一致性-事件',ee,2)):
    for i,part in enumerate(split(L,n),1):
        w=csv.writer(open(O+f'{nm}-{i}.tsv','w',encoding='utf-8'),delimiter='\t');w.writerow(['编号','名','库中','独立核查']);w.writerows(part)
print('一致性',len(pp),len(ee))
# 语言包
def lang(e):
    L=[]
    for t in X[e]['thinkers']:
        p=t['id']
        for f in('bio','note','works','role'):
            if t.get(f):L.append([f'P:{p}:{f}',t[f]])
        for i,x in enumerate(t.get('lit2') or []):
            if len(x)>1 and x[1]:L.append([f'LIT:{p}:{i}',x[1]])
        for i,s in enumerate(S.get(p,[])):
            L.append([f'S:{p}:{i}',f'{s[1]}｜{s[2]}'])
        for i,d in enumerate(t.get('docs',[])):
            if len(d)>4 and d[4]:L.append([f'DOC:{p}:{i}',d[4]])
    for v in X[e]['events']:
        for f in('t','s','d','note'):
            if v.get(f):L.append([f'E:{v["id"]}:{f}',v[f]])
    for l in X[e]['ideaLinks']:
        x=l.get('topic') or l.get('n')
        if x:L.append([f"L:{l['a']}>{l['b']}:{l['r']}",x])
    for l in X[e]['eventLinks']:
        if l.get('n'):L.append([f"EL:{l['a']}>{l['b']}:{l['r']}",l['n']])
    return L
LP={}
for e in ERA:
    parts=split(lang(e),2 if e in 'ABCD' else 1)
    for i,part in enumerate(parts,1):LP[e+(str(i) if len(parts)>1 else '')]=part
L=[]
for w_ in R['works']:
    if w_.get('s'):L.append([f"W:{w_['id']}:s",w_['s']])
    if (w_.get('circ') or {}).get('note'):L.append([f"W:{w_['id']}:circ",w_['circ']['note']])
for k,v in RDR.items():
    if v.get('s'):L.append([f'RDR:{k}:s',v['s']])
for r in R['readings']:
    if r.get('n'):L.append([f"RD:{r['p']}|{r['w']}|{r['y']}",r['n']])
for i,part in enumerate(split(L,2),1):LP['R'+str(i)]=part
for k,part in LP.items():
    w=csv.writer(open(O+f'语言-{k}.tsv','w',encoding='utf-8'),delimiter='\t');w.writerow(['键','文字']);w.writerows(part)
