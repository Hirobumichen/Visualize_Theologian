"""合并各时代的思想路径，写 data/S.json。"""
import json,importlib,glob,os
D='/mnt/project-files/史实网络/'
ids=set()
for f in ['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']:
    ids|={t['id'] for t in json.load(open(D+'data/'+f+'.json'))['thinkers']}
S={}
for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.','stages_*.py'))):
    mod=importlib.import_module(os.path.basename(m)[:-3])
    for k,v in mod.S.items():
        assert k in ids,(m,k); S.setdefault(k,[]).extend(v)
for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.','fill_*.py'))):
    for k,d in importlib.import_module(os.path.basename(m)[:-3]).F.items():
        assert k in S,(m,k)
        for i,t in d.items():
            if i<len(S[k]) and not S[k][i][2]: S[k][i][2]=t
json.dump(S,open(D+'data/S.json','w'),ensure_ascii=False,indent=0)
json.dump(S,open(D+'page/data/S.json','w'),ensure_ascii=False,indent=0)
print(len(S),'人',sum(len(v) for v in S.values()),'段')
