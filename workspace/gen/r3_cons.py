# 一致性包、语言包结果 → 裁定-一致性.json、裁定-语言.json；人工清单
import json,csv,re,glob
B='/mnt/project-files/史实网络/'
X={e:json.load(open(B+'page/data/%s.json'%e)) for e in 'ABCDE'}
T={t['id']:t for x in X.values() for t in x['thinkers']};EV={v['id']:v for x in X.values() for v in x['events']}
REG={t.get('reg') for t in T.values()}|{v.get('reg') for v in EV.values()}
ops=[];man=[]
F={'生平':'bio','经过':'d','摘要':'s','出处':'src','地点':'place','生卒':'d','年份':'y'}
for f in sorted(glob.glob(B+'三轮审查/第三轮/结果-一致性-*.tsv')):
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if not r or r[0] in('编号',) or r[0].startswith('#'):continue
        r=(r+['']*6)[:6];k,it,old,new,why,conf=[x.strip() for x in r]
        isP=k in T;isE=k in EV
        if not(isP or isE):man.append(r+['编号不在库']);continue
        o=T[k] if isP else EV[k];kp='P' if isP else 'E'
        if it=='地区':
            if new in REG:ops.append({'op':'pset' if isP else 'eset','id':k,'f':'reg','v':new})
            else:man.append(r+['地区名不在列表'])
        elif it=='时代':
            m=re.match(r'^([A-E])',new)
            if m:ops.append({'op':'move','kind':kp,'id':k,'to':m.group(1)})
            else:man.append(r+['时代'])
        elif it=='合并':
            if isE and new in EV:ops.append({'op':'emerge','from':k,'to':new})
            else:man.append(r+['人物合并或编号不对'])
        elif it in F:
            fld=F[it] if not(isP and it=='出处') else None
            if fld is None:man.append(r+['人物出处']);continue
            cur=str(o.get(fld) or '')
            if old and old in cur and old!=cur:ops.append({'op':'tfix','k':f'{kp}:{k}:{fld}','old':old,'new':new})
            elif it in('生卒','年份','地点') or old==cur or len(cur)<60:ops.append({'op':'pset' if isP else 'eset','id':k,'f':fld,'v':new})
            else:man.append(r+['原句在库中找不到'])
        else:man.append(r+['需人工'])
json.dump(ops,open(B+'三轮审查/裁定/裁定-一致性.json','w'),ensure_ascii=False,indent=0)
w=csv.writer(open(B+'三轮审查/裁定/一致性-人工.tsv','w',encoding='utf-8'),delimiter='\t');w.writerows(man)
print('一致性 操作',len(ops),'人工',len(man))
# 语言
lops=[];lman=[]
SKIP=re.compile('请核|请裁定|仅提示|事实存疑|供裁定|疑似重复|不一（未改|未改')
for f in sorted(glob.glob(B+'三轮审查/第三轮/结果-语言-*.tsv')):
    pk=f.split('结果-语言-')[1][:-4]
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if not r or r[0]=='键' or r[0].startswith('#'):continue
        r=(r+['']*4)[:4];k,old,new,why=r
        if old==new:lman.append([pk]+r);continue
        if SKIP.search(why):lman.append([pk]+r);continue
        lops.append({'op':'tfix','k':k,'old':old,'new':new})
json.dump(lops,open(B+'三轮审查/裁定/裁定-语言.json','w'),ensure_ascii=False,indent=0)
w=csv.writer(open(B+'三轮审查/裁定/语言-人工.tsv','w',encoding='utf-8'),delimiter='\t');w.writerows(lman)
print('语言 操作',len(lops),'人工',len(lman))
