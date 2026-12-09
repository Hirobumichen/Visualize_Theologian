"""文献核对结果（文献核对/结果-*.json）：改正书目，附核对链接。在 review.py 之后运行。"""
import json,glob
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
O={t['id']:t for e in ERA for t in X[e]['thinkers']};O.update({v['id']:v for e in ERA for v in X[e]['events']})
n=fx=0
for f in sorted(glob.glob(D+'文献核对/结果-*.json')):
    for x in json.load(open(f)):
        oid,k=x['id'].split('#');o=O[oid];v=x['verdict']
        ref=x['ref']
        if v=='notfound' and oid=='C062':ref='Anne J. Duggan, “Conciliar Law 1123–1215”, in The History of Medieval Canon Law in the Classical Period (2008)；Gert Melville、Johannes Helmrath 编, The Fourth Lateran Council: Institutional Reform and Spiritual Renewal (Affalterbach: Didymos, 2017)'
        if k=='lit':
            if v!='ok':o['lit']=ref;fx+=1
        else:
            it=o['lit2'][int(k)]
            if v!='ok':it[0]=ref;fx+=1
            if x.get('claim') and v!='ok':it[1]=x['claim']
            url=(x.get('url') or '').split(' ')[0]
            while len(it)<3:it.append('')
            it[2]=url
        n+=1
for e in ERA:json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
print('litfix 核对',n,'改正',fx)
