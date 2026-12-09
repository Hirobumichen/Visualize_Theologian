"""校验：年代倒置、生卒矛盾、阅读时间、思想路径年份、重复。输出可疑项清单。"""
import sqlite3,re,json
db=sqlite3.connect('/mnt/project-files/史实网络/db/教会史网络.sqlite') if False else None
import os
D='/mnt/project-files/史实网络/'
p=[q for q in [D+'db/教会史网络.sqlite',D+'教会史网络.sqlite'] if os.path.exists(q)]
db=sqlite3.connect(p[0]);c=db.cursor()
out=[]
def P(*a):out.append(' '.join(str(x) for x in a))
CAUSAL='导致|促成|先例|激化|吸收|影响|引发|催生'
for a,b,r,ya,yb,ta,tb in c.execute(f"SELECT l.src,l.dst,l.relation,e1.year,e2.year,e1.title,e2.title FROM event_link l JOIN event e1 ON e1.id=l.src JOIN event e2 ON e2.id=l.dst"):
    if re.search(CAUSAL,r) and ya>yb:P('[事件因果倒置]',a,b,r,ya,'>',yb,ta,'→',tb)
for pid,n,b,d,fl,e,y,t,role in c.execute("SELECT p.id,p.name,p.born,p.died,p.floruit,e.id,e.year,e.title,pe.role FROM person_event pe JOIN person p ON p.id=pe.person JOIN event e ON e.id=pe.event"):
    if b and y<b-1 and not re.search('先驱|被纪念|被引|身后|遗|被追|封圣|平反|传记|记述|文本|著作|被谴责|被判',role or ''):P('[人物早于出生]',pid,n,b,d,'|',e,y,t,role)
    if d and y>d+1 and not re.search('身后|遗|被|封圣|平反|追|著作|文本|影响|先驱|传记|引',role or ''):P('[人物死后参与]',pid,n,b,d,'|',e,y,t,role)
LINE='师承|父子|兄弟|叔侄|祝圣|提拔|派遣|合作|委托|授权|庇护|赞助|支持'
for a,b,r,ba,da,bb,db_,na,nb in c.execute("SELECT l.src,l.dst,l.relation,p1.born,p1.died,p2.born,p2.died,p1.name,p2.name FROM idea_link l JOIN person p1 ON p1.id=l.src JOIN person p2 ON p2.id=l.dst"):
    if re.search(LINE,r) and da and bb and bb>da+1:P('[直接关系但不同时代]',na,'→',nb,r,da,'<',bb)
    if re.search('继承|吸收|影响|引用|翻译|批判|驳',r) and ba and db_ and ba>db_+5 and not re.search('被',r):P('[方向可疑：先人受后人影响]',na,'→',nb,r,'a生',ba,'b卒',db_)
for rd,w,y,how,b,d,n,wy,wt in c.execute("SELECT r.reader,r.work,r.year,r.mode,p.born,p.died,p.name,w.year,w.title FROM reading r JOIN person p ON p.id=r.reader JOIN work w ON w.id=r.work"):
    if b and y<b+8:P('[阅读早于读者成年]',n,b,d,y,how,wt)
    if d and y>d:P('[阅读晚于读者去世]',n,b,d,y,how,wt)
    if wy and y<wy:P('[阅读早于成书]',n,y,wt,wy)
for pid,seq,yrs,tt,b,d,n in c.execute("SELECT s.person,s.seq,s.years,s.title,p.born,p.died,p.name FROM stage s JOIN person p ON p.id=s.person"):
    ns=[int(x) for x in re.findall(r'\d{3,4}',yrs or '')]
    if ns and b and min(ns)<b-1 and not re.search('前|身后',tt):P('[思想路径早于出生]',n,b,d,yrs,tt)
    if ns and d and max(ns)>d+1 and not re.search('身后|死后|遗|影响',tt):P('[思想路径晚于去世]',n,b,d,yrs,tt)
for t,k in c.execute("SELECT title,COUNT(*) FROM event GROUP BY title HAVING COUNT(*)>1"):P('[重复事件]',t,k)
for n,k in c.execute("SELECT name,COUNT(*) FROM person GROUP BY name HAVING COUNT(*)>1"):P('[重名人物]',n,k)
for a,b,k in c.execute("SELECT src,dst,COUNT(*) FROM event_link GROUP BY 1,2 HAVING COUNT(*)>1"):P('[重复事件关系]',a,b,k)
for a,b,k in c.execute("SELECT src,dst,COUNT(*) FROM idea_link GROUP BY 1,2 HAVING COUNT(*)>1"):P('[重复思想关系]',a,b,k)
for i,y,e,s,en in c.execute("SELECT e.id,e.year,e.era,r.start,r.end FROM event e JOIN era r ON r.id=e.era"):
    if y<s-15 or y>en+20:P('[事件年份超出时代]',i,y,e,s,en)
for i,n,b,d in c.execute("SELECT id,name,born,died FROM person"):
    if b and d and (d-b>100 or d<b):P('[生卒异常]',i,n,b,d)
print('\n'.join(out));print('共',len(out),'条')
