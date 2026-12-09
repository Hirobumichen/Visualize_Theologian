# 生成地图底图：Natural Earth 50m 陆地/河流/湖泊，裁到欧洲—地中海—近东，输出 page/data/map.json
import json,math
NE='/mnt/project-files/史实网络/gen/'  # Natural Earth 50m geojson
L0,L1,B0,B1=-25.0,125.0,5.0,68.0
K=20;CX=math.cos(math.radians(42))
def pr(lon,lat):return ((lon-L0)*K*CX,(B1-lat)*K)
def clip(ring):
    def cl(pts,inside,inter):
        out=[]
        for i in range(len(pts)):
            a,b=pts[i-1],pts[i]
            if inside(b):
                if not inside(a):out.append(inter(a,b))
                out.append(b)
            elif inside(a):out.append(inter(a,b))
        return out
    def ix(x):return lambda a,b:(x,a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0]))
    def iy(y):return lambda a,b:(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]),y)
    p=ring
    for ins,it in [(lambda q:q[0]>=L0,ix(L0)),(lambda q:q[0]<=L1,ix(L1)),(lambda q:q[1]>=B0,iy(B0)),(lambda q:q[1]<=B1,iy(B1))]:
        if not p:break
        p=cl(p,ins,it)
    return p
def path(ring,close=True):
    pts=[pr(*q) for q in ring];s=[];last=None
    for x,y in pts:
        r=(round(x,1),round(y,1))
        if r!=last:s.append(r);last=r
    if len(s)<2:return ''
    return 'M'+'L'.join(f'{x:g},{y:g}' for x,y in s)+('Z' if close else '')
def polys(g):
    t=g['type'];c=g['coordinates']
    return [c] if t=='Polygon' else c if t=='MultiPolygon' else []
def inb(q):return L0-1<=q[0]<=L1+1 and B0-1<=q[1]<=B1+1
land=[];lake=[];riv=[]
for f in json.load(open(NE+'land50.json'))['features']:
    for pg in polys(f['geometry']):
        for ring in pg:
            r=clip(ring)
            if len(r)>2:land.append(path(r))
for f in json.load(open(NE+'lakes.json'))['features']:
    for pg in polys(f['geometry']):
        r=clip(pg[0])
        if len(r)>2:lake.append(path(r))
for f in json.load(open(NE+'rivers.json'))['features']:
    if f['properties'].get('scalerank',9)>6:continue
    g=f['geometry'];ls=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    for l in ls:
        seg=[q for q in l if inb(q)]
        if len(seg)>1:riv.append(path(seg,False))
W,H=pr(L1,B0)
out={'w':round(W),'h':round(H),'box':[L0,L1,B0,B1],'k':K,'cx':CX,'land':' '.join(land),'lake':' '.join(lake),'river':' '.join(riv)}
json.dump(out,open('/mnt/project-files/史实网络/page/data/map.json','w'),ensure_ascii=False,separators=(',',':'))
print(out['w'],out['h'],len(land),len(lake),len(riv),sum(len(out[k]) for k in ('land','lake','river')))
