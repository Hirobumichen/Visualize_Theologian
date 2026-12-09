# 第二轮结果 → 自动采纳操作 + 第三轮待审条目
import json,glob,re,csv,os
B='/mnt/project-files/史实网络/'
ERA=['A','B','C','D','E']
X={e:json.load(open(B+'page/data/%s.json'%e)) for e in ERA}
S=json.load(open(B+'page/data/S.json'));TR=json.load(open(B+'page/data/T.json'));R=json.load(open(B+'page/data/R.json'))
T={t['id']:t for e in ERA for t in X[e]['thinkers']};EV={v['id']:v for e in ERA for v in X[e]['events']}
IL={(l['a'],l['b'],l['r']):l for e in ERA for l in X[e]['ideaLinks']}
ELk={(l['a'],l['b'],l['r']):l for e in ERA for l in X[e]['eventLinks']}
PE={(r['p'],r['e']):r for e in ERA for r in X[e]['thinkerEvents']}
RD={}
for r in R['readings']:RD.setdefault(f"{r['p']}|{r['w']}|{r['y']}",[]).append(r)
def y0(s):
    m=re.search(r'\d{3,4}',str(s or ''));return int(m.group()) if m else None
SF={'年份':0,'标题':1,'内容':2,'出处':3,'地点':4}
auto=[];todo=[]
def cur(k):
    p=k.split(':',1);ty=p[0];rest=p[1]
    try:
        if ty=='S':pid,i=rest.rsplit(':',1);return S[pid][int(i)]
        if ty=='T':pid,i=rest.rsplit(':',1);return TR[pid][int(i)][5:]
        if ty=='LIT':pid,i=rest.rsplit(':',1);return T[pid]['lit2'][int(i)]
        if ty=='DOC':pid,i=rest.rsplit(':',1);return T[pid]['docs'][int(i)]
        if ty=='L':ab,r=rest.rsplit(':',1);a,b=ab.split('>');l=IL[(a,b,r)];return [T[a]['n'],T[a]['d'],'→',T[b]['n'],T[b]['d'],r,l.get('topic') or l.get('n')]
        if ty=='EL':ab,r=rest.rsplit(':',1);a,b=ab.split('>');l=ELk[(a,b,r)];return [a,EV[a]['y'],EV[a]['t'],'→',b,EV[b]['y'],EV[b]['t'],r,l.get('n')]
        if ty=='PE':p_,e=rest.split(':');return [T[p_]['n'],EV[e]['y'],EV[e]['t'],PE[(p_,e)]['r']]
        if ty=='RD':return [{k:v for k,v in r.items()} for r in RD[rest]]
    except Exception as ex:return None
for f in sorted(glob.glob(B+'三轮审查/第二轮/结果-*.tsv')):
    pk=os.path.basename(f)[3:-4]
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if len(r)<2 or r[0].startswith('#') or r[0]=='键' or not r[1].strip():continue
        r=(r+['']*5)[:5];k,j,v,why,conf=[x.strip() for x in r];ty=k.split(':')[0]
        c=cur(k)
        if c is None:todo.append([pk,k,j,v,why,conf,'（库中找不到此键）']);continue
        # 规则 1：阶段出处为空 → 直接补
        m=re.match(r'^出处→(.+)$',v)
        if ty=='S' and j=='需改' and m and not str(c[3] if len(c)>3 else '').strip():
            pid,i=k[2:].rsplit(':',1)
            auto.append({'op':'sset','id':pid,'i':int(i),'f':3,'chk':c[1],'v':m.group(1)+('' if conf.startswith('高') else '〔出处待核〕'),'why':'补空出处 '+pk});continue
        # 规则 2：对称关系 关联/对照，按年份前事在前翻转
        if ty=='EL' and j=='需改' and v.startswith('方向反了') and k.rsplit(':',1)[1] in('关联','对照','时序','记述'):
            ab,rr=k[3:].rsplit(':',1);a,b=ab.split('>')
            ya,yb=y0(EV[a]['y']),y0(EV[b]['y'])
            if rr in('关联','对照','时序') and ya and yb and ya>yb:
                auto.append({'op':'lflip','kind':'e','a':a,'b':b,'r':rr,'why':'前事在前 '+pk});continue
        # 规则 3：批判方向，被批判者（较早者）在前
        if ty=='L' and j=='需改' and '方向' in v and k.endswith(':批判'):
            ab,_=k[2:].rsplit(':',1);a,b=ab.split('>')
            ya,yb=y0(T[a]['d']),y0(T[b]['d'])
            if ya and yb and ya>yb+10:
                auto.append({'op':'lflip','kind':'p','a':a,'b':b,'r':'批判','why':'被批判者在前 '+pk});continue
        # 规则 4：读者即作者的阅读条目删除
        if ty=='RD' and j=='删除' and re.search('本人|自己|作者',why+v):
            auto.append({'op':'rdel','k':k[3:],'why':why[:60]});continue
        todo.append([pk,k,j,v,why,conf,json.dumps(c,ensure_ascii=False)])
json.dump(auto,open(B+'三轮审查/裁定/第二轮-自动.json','w'),ensure_ascii=False,indent=0)
w=csv.writer(open(B+'三轮审查/裁定/第二轮-待审.tsv','w',encoding='utf-8'),delimiter='\t')
w.writerow(['包','键','判定','改成','依据','把握','库中现值']);w.writerows(todo)
from collections import Counter
print('自动',len(auto),Counter(a['op'] for a in auto));print('待审',len(todo),Counter(t[1].split(':')[0] for t in todo))
