# 补核结果 → 裁定-补核.json（在 compact 之后套用，键指向压缩后的数据）
import json,csv,glob,re
B='/mnt/project-files/史实网络/'
pk={}
for f in glob.glob(B+'三轮审查/补核/补核包-*.tsv'):
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if r[0]!='键':pk[r[0]]=r
S=json.load(open(B+'page/data/S.json'))
ops=[{'op':'compact'}];man=[]
SPECIAL={'S:P_gregNy:1':3,'S:P_estifanos:1':4}
for f in sorted(glob.glob(B+'三轮审查/补核/结果-补核包-*.tsv')):
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t'):
        if not r or r[0]=='键' or r[0].startswith('#'):continue
        r=(r+['']*5)[:5];k,j,v,why,conf=[x.strip() for x in r]
        p=pk.get(k)
        if not p:man.append(r+['不在包']);continue
        ty=k.split(':')[0];rest=k.split(':',1)[1];task=p[4]
        if task=='核实出处':
            pid,i=rest.rsplit(':',1);i=int(i);chk=S[pid][i][1]
            if j=='成立':ops.append({'op':'sset','id':pid,'i':i,'f':3,'chk':chk,'v':p[3]})
            elif j=='改':ops.append({'op':'sset','id':pid,'i':i,'f':3,'chk':chk,'v':re.sub('^出处[=：]','',v)})
            elif j=='删除':ops.append({'op':'sset','id':pid,'i':i,'f':3,'chk':chk,'v':''})
            continue
        # 存疑类
        if j=='成立':ops.append({'op':'unmark','k':k});continue
        if j=='存疑':continue
        if ty=='S':
            pid,i=rest.rsplit(':',1);i=int(i);chk=S[pid][i][1]
            if j=='删除':ops.append({'op':'sdel','id':pid,'i':i,'chk':chk});continue
            if k in SPECIAL:ops.append({'op':'sset','id':pid,'i':i,'f':SPECIAL[k],'chk':chk,'v':v})
            else:
                pp=v.split('｜')
                if len(pp)>=3:
                    for jj,x in enumerate(pp[:3]):ops.append({'op':'sset','id':pid,'i':i,'f':jj,'chk':chk,'v':x})
                    ops.append({'op':'unmark','k':k})
                else:man.append(r+['阶段格式'])
        elif ty=='T':
            pid,i=rest.rsplit(':',1);i=int(i)
            if j=='删除':ops.append({'op':'tdel','id':pid,'i':i})
            else:
                pp=v.split('｜');ops.append({'op':'tset','id':pid,'i':i,'v':{5:pp[0],6:pp[2]}})
        elif ty=='LIT':
            pid,i=rest.rsplit(':',1);a,_,b=v.partition('　论点：')
            ops.append({'op':'litset','id':pid,'i':int(i),'v':[a.strip(),b.strip()]})
        elif ty=='RD':
            vv={}
            for kv in re.split(r'[；;]\s*(?=(?:读者|书|年份|方式|内容|出处)\s*[=＝])',v):
                m=re.match(r'^\s*(年份|方式|内容|出处)\s*[=＝](.*)$',kv,re.S)
                if m:vv[{'年份':'y','方式':'how','内容':'n','出处':'src'}[m.group(1)]]=m.group(2).strip()
            if 'y' in vv:vv['y']=int(re.search(r'\d{3,4}',vv['y']).group())
            if j=='删除':ops.append({'op':'rdel','k':rest})
            else:ops.append({'op':'rset','k':rest,'v':vv});ops.append({'op':'unmark','k':k})
        else:man.append(r+['人工'])
json.dump(ops,open(B+'三轮审查/裁定/裁定-补核.json','w'),ensure_ascii=False,indent=0)
print(len(ops),man)
