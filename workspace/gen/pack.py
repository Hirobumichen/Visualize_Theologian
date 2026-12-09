# 把 page/img/*.jpg 按人打包成 page/imgpk/pNN.json（{f: dataURI}，每包约 1.5 MB 原图），img.json 加 p
import json,os,base64
D='/mnt/project-files/史实网络/page/'
J=D+'data/img.json'; img=json.load(open(J))
_X='/mnt/project-files/史实网络/调研增强/img-新增.json'
if os.path.exists(_X):
    for k,v in json.load(open(_X)).items():img.setdefault(k,v)
os.makedirs(D+'imgpk',exist_ok=True)
for f in os.listdir(D+'imgpk'): os.remove(D+'imgpk/'+f)
LIM=1_500_000; k=0; pk={}; sz=0
def flush():
    global k,pk,sz
    if pk: json.dump(pk,open(D+'imgpk/p%02d.json'%k,'w')); k+=1; pk={}; sz=0
for pid in sorted(img):
    tot=sum(os.path.getsize(D+x['f']) for x in img[pid])
    if pk and sz+tot>LIM: flush()
    for x in img[pid]:
        b=open(D+x['f'],'rb').read()
        x.pop('o',None);x.pop('n',None)
        x['p']='imgpk/p%02d.json'%k; pk[x['f']]='data:image/jpeg;base64,'+base64.b64encode(b).decode(); sz+=len(b)
flush()
json.dump(img,open(J,'w'),ensure_ascii=False,separators=(',',':'))
print(k,'packs')
