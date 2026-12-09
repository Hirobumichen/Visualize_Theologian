# 人名格式：常见译名（天主教译名）。正文不改。台湾写法记入 alias。
# 在 fix.py trk 之后、build_db 之前运行。
import json,re,sys
D='/mnt/project-files/史实网络'
sys.path.insert(0,D+'/修订/译名')
from tokens import TOK
from override import OV
PATS=[(re.compile(g if g else re.escape(o)),n) for o,n,g,c,t in TOK]
TV={n:t for o,n,g,c,t in TOK if t}
def conv(s):
  for p,n in PATS:s=p.sub(n,s)
  return s
def split(n):
  m=re.match(r'^(.*?)（(.*)）$',n)
  return (m.group(1),m.group(2)) if m else (n,'')
CK={}
for i,l in enumerate(open(D+'/修订/译名/核对结果.tsv',encoding='utf-8')):
  if i==0:continue
  c=l.rstrip('\n').split('\t')
  CK[c[0]]=c
AJ={}
for i,l in enumerate(open(D+'/修订/译名/裁定-盲审.tsv',encoding='utf-8')):
  if i==0 or not l.strip():continue
  c=(l.rstrip('\n')+'\t\t\t').split('\t');AJ[c[0]]=c
for pid,c in AJ.items():
  base=CK.get(pid,[pid,'','','','','','',''])[:]
  base[2]=c[1];base[3]=c[2] or (base[3] if c[1] else '')
  CK[pid]=base
MZ={}
for i,l in enumerate(open(D+'/修订/译名/名从主人.tsv',encoding='utf-8')):
  if i==0 or not l.strip():continue
  c=l.rstrip('\n').split('\t');MZ[c[0]]=(c[1],c[2])
def fmt(pid,n):
  core,par=split(n)
  r=CK.get(pid)
  if r and not r[2].strip() and r[3].strip():return n,None,r[3].strip()
  if not r or not r[2].strip():return n,None,None
  cc,_=split(r[2].strip())
  if cc==core:return n,None,None
  tw=re.split('（|\\(',r[3].strip())[0].strip()
  if tw==cc:tw=''
  short=cc
  if '的' in core and '的' in cc and core.rsplit('的',1)[0]==cc.rsplit('的',1)[0]:short=cc.rsplit('的',1)[1]
  return core+'（'+short+('；'+par if par else '')+'）',cc,tw
table=[]
def doera(d,rec):
  for t in d['thinkers']:
    o=t.get('n0') or t['n']
    al=[]
    if t['id'] in MZ:
      o,old=MZ[t['id']];al.append(old);t['n0']=o;t['n']=o
    new,cc,tw=fmt(t['id'],o)
    for k in ('alias','cath'):t.pop(k,None)
    if tw:al.insert(0,tw)
    if cc:
      t['n0']=o;t['n']=new;t['cath']=cc
    al+=[a for a in t.get('alias0',[]) if a not in al]
    if al:t['alias']=al
    if rec:
      r=CK.get(t['id'])
      table.append((t['id'],o,cc or '',tw or '',(r[6] if r else ''),(r[5] if r else ''),t['n']))
P=D+'/page/data/'
for k in 'ABCDE':
  d=json.load(open(P+k+'.json'));doera(d,True)
  json.dump(d,open(P+k+'.json','w'),ensure_ascii=False,separators=(',',':'))
# 名从主人：正文里的旧全称换成新名（书名号内不换；旧名须≥5字、不是别人名字的一部分）
import glob
allnames=[(t['id'],t.get('n0') or t['n']) for k in 'ABCDE' for t in json.load(open(P+k+'.json'))['thinkers']]
REP=[]
for pid,(new,old) in MZ.items():
  core=re.sub('（.*','',new)
  if len(old)<5 or any(old in n for i,n in allnames if i!=pid):continue
  REP.append((re.escape(old),core))
REP+=[('雅列','亚雷德'),('蒂莫西','提摩泰奥斯'),('大纳尔西斯','大内尔谢斯'),('科伦巴(?!努)','科尔姆·基勒')]
REP=[(re.compile(o),n) for o,n in REP]
def sub(x):
  if isinstance(x,str):
    parts=re.split('(《[^》]*》)',x)
    for i in range(0,len(parts),2):
      for o,n in REP:parts[i]=o.sub(n,parts[i])
    return ''.join(parts)
  if isinstance(x,list):return [sub(v) for v in x]
  if isinstance(x,dict):return {k:(v if k in ('n','n0','alias','cath','id') else sub(v)) for k,v in x.items()}
  return x
nrep=0
for f in glob.glob(P+'*.json'):
  if f.endswith('img.json'):continue
  raw=open(f).read();d=sub(json.loads(raw))
  out=json.dumps(d,ensure_ascii=False,separators=(',',':'))
  if out!=json.dumps(json.loads(raw),ensure_ascii=False,separators=(',',':')):nrep+=1;open(f,'w').write(out)
print('名从主人: 改名',len(MZ),'正文替换规则',len(REP),'改动文件',nrep)
SRC={'A':'A-教父','B':'B-修道','C':'C-改革与教权','D':'D-危机','E':'E-改革前夜'}
for k,f in SRC.items():
  q=D+'/data/'+f+'.json';d=json.load(open(q));doera(d,False);json.dump(d,open(q,'w'),ensure_ascii=False,indent=1)
with open(D+'/修订/译名/人名对照表.tsv','w') as fo:
  fo.write('编号\t常见译名\t天主教译名（大陆）\t台湾天主教写法\t把握\t备注\t显示为\n')
  for r in table:fo.write('\t'.join(r)+'\n')
print('rename: 加注天主教名',sum(1 for r in table if r[2]))
