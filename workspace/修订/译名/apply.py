import re,sys
sys.path.insert(0,'/mnt/project-files/史实网络/修订/译名')
from tokens import TOK
PATS=[(re.compile(g if g else re.escape(o)),n) for o,n,g,c,t in TOK]
def conv(s):
  for p,n in PATS:s=p.sub(n,s)
  return s
