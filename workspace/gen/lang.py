"""语言习惯统一：中文与阿拉伯数字之间加空格（只处理叙述性字段）。在 rename.py 之后、build_db 之前运行。"""
import json,re
D='/mnt/project-files/史实网络/'
A=re.compile(r'([一-鿿])(\d)');B=re.compile(r'(\d)([一-鿿])')
n=0
WORDS=[('文献在保加利亚落地','文献在保加利亚扎根'),('道明会','多明我会'),('嘉勒会','克拉拉会'),('方济各会','方济会')]
import glob
for f in glob.glob(D+'data/*.json')+glob.glob(D+'page/data/[A-ET].json')+[D+'page/data/S.json',D+'page/data/R.json']:
    if f.endswith(('map.json','G.json','img.json','portraits.json')):continue
    raw=open(f).read();new=raw
    for a,b in WORDS:new=new.replace(a,b)
    if new!=raw:open(f,'w').write(new)
def fx(s):
    global n
    if not isinstance(s,str):return s
    t=B.sub(r'\1 \2',A.sub(r'\1 \2',s))
    if t!=s:n+=1
    return t
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
for q in ['data/'+e+'.json' for e in ERA]+['page/data/'+k+'.json' for k in 'ABCDE']:
    d=json.load(open(D+q))
    for t in d['thinkers']:
        for k in ('bio','works','note','role'):
            if k in t:t[k]=fx(t[k])
        for dd in t.get('docs',[]):
            dd[0]=fx(dd[0])
            if len(dd)>4:dd[4]=fx(dd[4])
    for e in d['events']:
        for k in ('t','s','d','note'):
            if k in e:e[k]=fx(e[k])
    for l in d.get('ideaLinks',[])+d.get('eventLinks',[]):
        if 'n' in l:l['n']=fx(l['n'])
    json.dump(d,open(D+q,'w'),ensure_ascii=False,**({'indent':1} if q.startswith('data/') else {'separators':(',',':')}))
for q in ('data/','page/data/'):
    S=json.load(open(D+q+'S.json'))
    for v in S.values():
        for s in v:
            for i in (1,2):
                if len(s)>i:s[i]=fx(s[i])
    json.dump(S,open(D+q+'S.json','w'),ensure_ascii=False,indent=0)
    R=json.load(open(D+q+'R.json'))
    for r in R['readings']:r['n']=fx(r.get('n',''))
    for w in R['works']:
        if w.get('s'):w['s']=fx(w['s'])
    for v in R.get('readers',{}).values():
        if v.get('s'):v['s']=fx(v['s'])
    json.dump(R,open(D+q+'R.json','w'),ensure_ascii=False,indent=0)
print('lang 改动字段',n)
