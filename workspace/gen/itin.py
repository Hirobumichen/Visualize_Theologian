"""行迹：给每段思想路径配地点。从该段标题与说明里找已知地名（取最先出现、最长的城镇名，地区名次之），
找不到则沿用上一段，再找不到用人物的主要地点。输出 page/data/T.json {人物id: [[x,y,地名,级别,是否推断], ...]}，
同时把地名写进 S.json 每段的第 5 项。"""
import json,re
from places import P
D='/mnt/project-files/史实网络/'
M=json.load(open(D+'page/data/map.json'));L0,L1,B0,B1=M['box'];K=M['k'];CX=M['cx']
S=json.load(open(D+'data/S.json'))
TH={}
for f in ['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']:
    for t in json.load(open(D+'data/'+f+'.json'))['thinkers']:TH[t['id']]=t
names=sorted(P,key=len,reverse=True)
SKIP={'罗马'}  # “罗马”常指教廷或帝国，需上下文；仍参与但优先级低
def find(txt):
    hits=[]
    for n in names:
        i=txt.find(n)
        if i>=0 and not any(n in h for _,h in hits):hits.append((i,n))
    if not hits:return None
    town=[h for h in hits if P[h[1]][2]==0 and h[1] not in SKIP] or [h for h in hits if P[h[1]][2]==0] or hits
    return min(town)[1]
def main_place(t):
    for q in re.split(r'[/、，,→—–\-与和]',t.get('place','')):
        q=q.strip().rstrip('？?')
        if q in P:return q
RT=json.load(open(D+'data/route.json'))
T={};nf=nh=nr=0
for pid,st in S.items():
    prev=main_place(TH.get(pid,{})) if pid in TH else None
    out=[]
    rt=RT.get(pid)
    for i,s in enumerate(st):
        txt=(s[1] or '')+' '+(s[2] or '')
        if rt:n=rt[i] if rt[i] in P else None;inf=0
        else:n=find(txt);inf=0
        if rt and n:nr+=1
        elif n:nf+=1
        else:n=prev;inf=1;nh+=1
        prev=n or prev
        while len(s)<4:s.append('')
        s[4:]=[n or '']
        if n:
            lat,lon,lv=P[n];out.append([round((lon-L0)*K*CX,1),round((B1-lat)*K,1),n,lv,inf])
        else:out.append(None)
    T[pid]=out
for q in ('data/','page/data/'):json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0)
json.dump(T,open(D+'page/data/T.json','w'),ensure_ascii=False,separators=(',',':'))
# 按生平重建的行迹（行迹重建/结果-N.py）覆盖地图路线
import importlib.util
NT={}
for b in range(1,9):
    sp=importlib.util.spec_from_file_location('r%d'%b,D+'行迹重建/结果-%d.py'%b);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    for pid,lst in m.T.items():
        out=[]
        for yt,y,n,why,c in lst:
            if n not in P:continue
            lat,lon,lv=P[n];out.append([round((lon-L0)*K*CX,1),round((B1-lat)*K,1),n,lv,1 if c else 0,yt,why])
        NT[pid]=out
import os
if os.path.exists(D+'data/localT.json'):
    for pid,lst in json.load(open(D+'data/localT.json')).items():
        out=[]
        for yt,y,n,why,c in lst:
            if n not in P:print('行迹缺地名',pid,n);continue
            lat,lon,lv=P[n];out.append([round((lon-L0)*K*CX,1),round((B1-lat)*K,1),n,lv,1 if c else 0,yt,why])
        NT[pid]=out
json.dump(NT,open(D+'page/data/T.json','w'),ensure_ascii=False,separators=(',',':'))
print('itin 生平行迹',len(NT),'人',sum(map(len,NT.values())),'点')
print('itin 调研行迹',nr,'段；文中找到',nf,'段；沿用推断',nh,'段')
