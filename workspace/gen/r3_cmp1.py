# 第一轮盲审结果与库内容对照：生卒、QID、事件年份
import json,glob,re,csv,os
B='/mnt/project-files/史实网络/'
T={};E={}
for x in 'ABCDE':
    d=json.load(open(B+'page/data/%s.json'%x))
    for t in d['thinkers']: T[t['id']]=t
    for e in d['events']: E[e['id']]=e
def yrs(s): return [int(m) for m in re.findall(r'(?<!\d)(\d{3,4})(?!\d)',str(s or ''))]
out=[]
for f in sorted(glob.glob(B+'三轮审查/第一轮/结果-*.tsv')):
    pk=os.path.basename(f)[3:-4]
    rows=list(csv.reader(open(f,encoding='utf-8'),delimiter='\t'))
    h=rows[0]
    for r in rows[1:]:
        if not r or r[0].startswith('#') or len(r)<3: continue
        r=dict(zip(h,r)); k=r.get('编号','').strip()
        if k in T:
            t=T[k]; a=yrs(t.get('d')); b=yrs(r.get('生卒'))
            if a and b and any(min(abs(x-y) for y in b)>3 for x in a):
                out.append([pk,k,'生卒',t.get('n'),t.get('d'),r.get('生卒'),r.get('把握（高/中/低）',''),r.get('存疑','')[:200]])
            q=(r.get('QID') or '').strip(); m=re.search(r'Q\d+',q)
            if m and t.get('qid') and m.group(0)!=t['qid']:
                out.append([pk,k,'QID',t.get('n'),t['qid'],q,r.get('把握（高/中/低）',''),r.get('存疑','')[:200]])
            if m and not t.get('qid'):
                out.append([pk,k,'QID补',t.get('n'),'',m.group(0),r.get('把握（高/中/低）',''),''])
        elif k in E:
            e=E[k]; a=yrs(e.get('y')); b=yrs(r.get('年份'))
            if a and b and not (min(b)-2<=a[0]<=max(b)+2):
                out.append([pk,k,'年份',e.get('t'),e.get('y'),r.get('年份'),r.get('把握',''),(r.get('经过','')[:120])])
        elif k: out.append([pk,k,'不在库','','','','',''])
w=csv.writer(open(B+'三轮审查/裁定/第一轮-差异.tsv','w',encoding='utf-8'),delimiter='\t')
w.writerow(['包','编号','项','名','库内','盲审','把握','备注']); w.writerows(out)
from collections import Counter; print(len(out),Counter(o[2] for o in out))
