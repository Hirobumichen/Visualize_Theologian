# 第三轮复核结果 → 裁定-复核.json；需要人工的写 裁定/复核-人工.tsv
import json,csv,re,glob
B='/mnt/project-files/史实网络/'
priv={p['qid']:p for p in json.load(open(B+'三轮审查/裁定/第三轮-对照.json'))}
todo={}
for r in csv.reader(open(B+'三轮审查/裁定/第二轮-待审.tsv',encoding='utf-8'),delimiter='\t'):
    if r[0]!='包':todo.setdefault(r[1],[]).append(r)
X={e:json.load(open(B+'page/data/%s.json'%e)) for e in 'ABCDE'}
S=json.load(open(B+'page/data/S.json'));TR=json.load(open(B+'page/data/T.json'));R=json.load(open(B+'page/data/R.json'))
T={t['id']:t for x in X.values() for t in x['thinkers']};EV={v['id']:v for x in X.values() for v in x['events']}
W={w['id']:w for w in R['works']}
PXY={}
for L in TR.values():
    for p in L:PXY.setdefault(p[2],(p[0],p[1]))
def nm2pid(s):
    s=re.sub(r'（[^）]*\d[^）]*）$','',s.strip())
    c=[k for k,t in T.items() if s in(t['n'],t.get('n0'))] or [k for k,t in T.items() if t['n'].startswith(s) or (t.get('n0') or '')==s]
    if not c:c=[k for k,v in R.get('readers',{}).items() if v.get('n')==s]
    return c[0] if len(c)==1 else None
def ev2id(s):
    s=re.sub(r'（[^）]*）$','',s.strip());c=[k for k,v in EV.items() if v['t']==s];return c[0] if len(c)==1 else None
def w2id(s):
    m=re.search(r'《([^》]+)》',s);t=m.group(1) if m else s.strip()
    c=[k for k,w in W.items() if w['t']==t];return c[0] if len(c)==1 else None
import math
LL={'克利斯':(43.56,16.52),'马亚法里金':(38.14,41.01),'波朗特吕':(47.42,7.08),'博罗夫斯克':(55.21,36.49),'埃波讷':(45.25,4.87),'朔恩斯海姆':(49.84,8.17),'贝特阿贝修院':(36.95,43.55),'特莱普特':(35.0,8.6),'塔兰特':(50.83,-2.11),'狄奥凯撒利亚':(38.45,34.65),'马尔扎凯修院':(35.95,39.0),'埃德萨附近':(37.16,38.79)}
def pr(lat,lon):return [round((lon+25.0)*20*math.cos(math.radians(42)),1),round((68.0-lat)*20,1)]
SF={'年份':0,'标题':1,'内容':2,'出处':3,'地点':4}
ops=[];man=[];stat={}
for f in sorted(glob.glob(B+'三轮审查/第三轮/结果-复核包-*.tsv')):
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if not r or not r[0].startswith('Q'):continue
        r=(r+['']*5)[:5];q,ch,fv,why,conf=[x.strip() for x in r];p=priv[q];k=p['key'];ty=p['ty']
        ch={'成立':p['db']}.get(ch,ch)
        res='保持' if ch==p['db'] else {'删除':'删除','存疑':'存疑'}.get(ch,'改')
        stat[res]=stat.get(res,0)+1
        if res=='保持':continue
        def M(msg):man.append([q,k,ch,fv,why,conf,msg])
        if res=='存疑':ops.append({'op':'mark','k':k,'why':why});M('存疑（已加标注）');continue
        rest=k.split(':',1)[1]
        try:
            if ty=='S':
                pid,i=rest.rsplit(':',1);i=int(i);fld=''
                m=re.match(r'^([^→（]{1,8})→',todo[k][0][3]) if k in todo else None
                if m:fld=m.group(1)
                if res=='删除':ops.append({'op':'sdel','id':pid,'i':i,'chk':S[pid][i][1]});continue
                if fld in SF:
                    v=re.sub(r'^'+fld+'[=＝：:]','',fv);ops.append({'op':'sset','id':pid,'i':i,'f':SF[fld],'chk':S[pid][i][1],'v':v})
                else:
                    pp=fv.split('｜')
                    if len(pp)>=5:
                        for j,x in enumerate(pp[:3]+[re.sub('^出处：','',pp[3]),re.sub('^地点：','',pp[4])]):
                            ops.append({'op':'sset','id':pid,'i':i,'f':j,'chk':S[pid][i][1],'v':x})
                    else:M('阶段整条格式不合')
            elif ty=='T':
                pid,i=rest.rsplit(':',1);i=int(i)
                if res=='删除':ops.append({'op':'tdel','id':pid,'i':i});continue
                pp=fv.split('｜')
                if len(pp)<3:M('行迹格式不合');continue
                v={5:pp[0],6:pp[2]}
                if pp[1]!=TR[pid][i][2]:
                    pl=re.sub(r'（.*?）','',pp[1])
                    if pl in PXY:v.update({0:PXY[pl][0],1:PXY[pl][1],2:pl})
                    elif pl in LL:x_,y_=pr(*LL[pl]);v.update({0:x_,1:y_,2:pl,3:'城镇'})
                    else:M('新地点无坐标：'+pl);continue
                ops.append({'op':'tset','id':pid,'i':i,'v':v})
            elif ty=='LIT':
                pid,i=rest.rsplit(':',1);i=int(i)
                if res=='删除':ops.append({'op':'litdel','id':pid,'i':i});continue
                a,_,b=fv.partition('　论点：');old=T[pid]['lit2'][i]
                ops.append({'op':'litset','id':pid,'i':i,'v':[a.strip(),b.strip() or (old[1] if len(old)>1 else '')]})
            elif ty=='DOC':
                pid,i=rest.rsplit(':',1);i=int(i)
                if res=='删除':ops.append({'op':'docdel','id':pid,'i':i});continue
                pp=fv.split('；')
                if len(pp)<5:pp=pp+T[pid]['docs'][i][len(pp):]
                ops.append({'op':'docset','id':pid,'i':i,'v':pp[:4]+['；'.join(pp[4:])]})
            elif ty in('L','EL'):
                ab,rr=rest.rsplit(':',1);a,b=ab.split('>');kind='p' if ty=='L' else 'e'
                if res=='删除':ops.append({'op':'ldel','kind':kind,'a':a,'b':b,'r':rr});continue
                m=re.match(r'^(.+?)\s*→（(.+?)）→\s*(.+?)(?:　说明：(.*))?$',fv,re.S)
                if not m:M('关系格式不合');continue
                f2=ev2id if ty=='EL' else nm2pid
                na,nb=f2(m.group(1)),f2(m.group(3))
                if {na,nb}!={a,b}:M(f'关系两端对不上 {na} {nb}');continue
                v={'a':na,'b':nb,'r':m.group(2)}
                if m.group(4):v['topic' if ty=='L' else 'n']=m.group(4).strip()
                ops.append({'op':'lset','kind':kind,'a':a,'b':b,'r':rr,'v':v})
            elif ty=='PE':
                pid,e=rest.split(':')
                ops.append({'op':'pedel','p':pid,'e':e} if res=='删除' else {'op':'peset','p':pid,'e':e,'v':re.sub('^角色[=：]','',fv)})
            elif ty=='RD':
                mm=''
                m=re.match(r'^〔(.+?)〕',fv)
                if res=='删除':ops.append({'op':'rdel','k':rest});continue
                v={};bad=''
                for kv in re.split(r'[；;]\s*(?=(?:读者|书|年份|方式|内容|出处)\s*[=＝])',fv):
                    m=re.match(r'^\s*(读者|书|年份|方式|内容|出处)\s*[=＝](.*)$',kv,re.S)
                    if not m:bad=kv;continue
                    f_,x=m.group(1),m.group(2).strip()
                    if f_=='读者':
                        pid=nm2pid(x)
                        if not pid:bad='读者找不到：'+x
                        else:v['p']=pid
                    elif f_=='书':
                        w=w2id(x)
                        if not w:bad='书找不到：'+x
                        else:v['w']=w
                    else:v[{'年份':'y','方式':'how','内容':'n','出处':'src'}[f_]]=x
                if bad or not v:
                    if '删除' in fv and len(fv)<6:ops.append({'op':'rdel','k':rest})
                    else:M('阅读改作人工：'+bad[:40])
                    continue
                if 'y' in v:
                    m=re.search(r'\d{3,4}',v['y']);v['y']=int(m.group()) if m else v['y']
                ops.append({'op':'rset','k':rest,'v':v})
            elif ty=='R1':
                kk,it=rest.split(':')
                if it=='生卒':ops.append({'op':'pset','id':kk,'f':'d','v':fv})
                elif it=='年份':ops.append({'op':'eset','id':kk,'f':'y','v':fv})
                else:
                    m=re.search(r'Q\d+',fv)
                    if m:ops.append({'op':'pset','id':kk,'f':'qid','v':m.group()})
                    else:M('QID')
        except Exception as ex:M('异常 '+repr(ex)[:80])
json.dump(ops,open(B+'三轮审查/裁定/裁定-复核.json','w'),ensure_ascii=False,indent=0)
w=csv.writer(open(B+'三轮审查/裁定/复核-人工.tsv','w',encoding='utf-8'),delimiter='\t');w.writerow(['编号','键','选择','最终值','依据','把握','问题']);w.writerows(man)
from collections import Counter
print(stat,'操作',len(ops),Counter(o['op'] for o in ops),'人工',len(man),Counter(m[6][:6] for m in man))
