# 地点 → 地图坐标。输出 page/data/G.json {原地名串: [x, y, 级别, 主地名]}；级别 0 城镇 1 地区示意；图外/泛指不上图
import json,re,math
from places import P,OUT,VAGUE
M=json.load(open('/mnt/project-files/史实网络/page/data/map.json'))
L0,L1,B0,B1=M['box'];K=M['k'];CX=M['cx']
D='/mnt/project-files/史实网络/'
FILES=['A-教父.json','B-修道.json','C-改革与教权.json','D-危机.json','E-改革前夜.json']
def toks(s):return [q.strip().rstrip('？?') for q in re.split(r'[/、，,→—–\-与和]',s or '') if q.strip()]
G={};miss={};rows=[]
for f in FILES:
    x=json.load(open(D+'data/'+f))
    for o in x['events']+x['thinkers']:
        s=o.get('place') or ''
        if s in G or s in miss:continue
        hit=[t for t in toks(s) if t in P]
        if not hit:miss[s]=OUT.get(s) or '泛指，未上图';continue
        t=hit[0];lat,lon,lv=P[t]
        if '?' in s or '？' in s:lv=max(lv,1)
        G[s]=[round((lon-L0)*K*CX,1),round((B1-lat)*K,1),lv,t]+([hit[1]] if len(hit)>1 else [])
json.dump({'g':G,'miss':miss},open(D+'page/data/G.json','w'),ensure_ascii=False,separators=(',',':'))
with open(D+'data/places.csv','w',encoding='utf-8-sig') as fh:
    fh.write('name,lat,lon,level\n')
    for k,(a,b,l) in sorted(P.items()):fh.write(f'{k},{a},{b},{"地区示意" if l else "城镇"}\n')
print('geo',len(G),'上图',len(miss),'未上图:',' '.join(miss))
