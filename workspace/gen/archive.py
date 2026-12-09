# 版本归档：python3 archive.py "说明"  → 史实网络/版本/<时间>/（manifest.json、数据库、CSV 压缩包）并追加 版本/CHANGELOG.md
import json, sys, os, hashlib, glob, zipfile, datetime, shutil, csv
D='/mnt/project-files/史实网络/'; V=D+'版本/'
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6))); tag=now.strftime('%Y%m%d-%H%M')
msg=sys.argv[1] if len(sys.argv)>1 else ''
out=V+tag+'/'; os.makedirs(out,exist_ok=True)
sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()
files={os.path.relpath(f,D+'page/'):sha(f) for f in sorted(glob.glob(D+'page/index.html')+glob.glob(D+'page/data/*.json')+glob.glob(D+'page/db/*.csv'))}
counts={os.path.basename(f)[:-4]:sum(1 for _ in csv.reader(open(f,encoding='utf-8-sig')))-1 for f in sorted(glob.glob(D+'page/db/*.csv'))}
tp=json.load(open(D+'data/TP.json'))['stats'] if os.path.exists(D+'data/TP.json') else {}
man=dict(tag=tag,time=now.isoformat(timespec='minutes'),message=msg,table_rows=counts,topic_stats=tp,files=files)
json.dump(man,open(out+'manifest.json','w'),ensure_ascii=False,indent=1)
db=glob.glob(D+'db/*.sqlite')
for f in db: shutil.copy(f,out)
with zipfile.ZipFile(out+'csv.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in glob.glob(D+'page/db/*.csv'): z.write(f,os.path.basename(f))
prev=sorted(d for d in os.listdir(V) if d[:2]=='20' and d!=tag)
diff=''
if prev:
    pm=json.load(open(V+prev[-1]+'/manifest.json'))['table_rows']
    ch=[f'{k} {pm.get(k,0)}→{v}' for k,v in counts.items() if pm.get(k)!=v]
    diff='；'.join(ch) or '表行数无变化'
with open(V+'CHANGELOG.md','a') as f: f.write(f"\n## {tag}\n{msg}\n- 行数变化：{diff or '（首个归档）'}\n")
print('归档',out,diff)
