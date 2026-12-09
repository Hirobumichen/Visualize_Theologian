import glob,pprint,re
POS=[];EV=[];LK=[];NEWT=[]
D='2026-12-09'
def ev(key,stype,bib,loc,quote,trans,url,status,note,work=None):
    EV.append(dict(ref=key,source_type=stype,work_id=work,bib=bib,locator=loc,quotation=quote,translation=trans,url=url,verification_status=status,verification_note=note,checked_date=D))
def pos(key,person,topic,label,stmt,ds,de,prec,ctx,work,evs):
    assert len(label)<=15,(key,label,len(label))
    POS.append(dict(ref=key,person=person,topic=topic,short_label=label,statement=stmt,date_start=ds,date_end=de,date_precision=prec,context=ctx,work=work))
    for e in evs:
        e=list(e)
        LK.append(dict(evidence=e[0],target=key,purpose=e[1] if len(e)>1 else '立场',nature=e[2] if len(e)>2 else '直接历史证据',interpretation=e[3] if len(e)>3 else '学界基本公认'))
for f in sorted(glob.glob('/tmp/p4/parts/*.py')):
    exec(open(f).read())
# renumber
emap={};qmap={}
for i,e in enumerate(EV,1): emap[e['ref']]='E%d'%i; e['ref']=emap[e['ref']]
for i,p in enumerate(POS,1): qmap[p['ref']]='Q%d'%i; p['ref']=qmap[p['ref']]
for l in LK: l['evidence']=emap[l['evidence']]; l['target']=qmap[l['target']]
used={l['evidence'] for l in LK}
for e in EV: assert e['ref'] in used, e['ref']
for p in POS: assert 50<=len(p['statement'])<=230,(p['ref'],p['person'],len(p['statement']))
import csv
tids={r['topic_id'] for r in csv.DictReader(open('/mnt/project-files/史实网络/主题重构/topic.csv',encoding='utf-8-sig'))}
for p in POS: assert p['topic'] in tids,(p['ref'],p['topic'])
allowed={'AI辅助核对','仅完成出处定位','尚未独立核验','核验发现问题'}
for e in EV: assert e['verification_status'] in allowed
out='# 结果-position-4  生成于 %s\n'%D
out+='LEGACY = []\nSTRANDS = []\n'
for name,v in [('POSITIONS',POS),('EVIDENCE',EV),('LINKS',LK),('NEWTOPIC',NEWT)]:
    out+=name+' = '+pprint.pformat(v,width=200,sort_dicts=False)+'\n'
import sys
open(sys.argv[1],'w').write(out)
from collections import Counter
print(len(POS),len(EV),len(LK)); print(Counter(p['person'] for p in POS))
print(Counter(e['verification_status'] for e in EV))
