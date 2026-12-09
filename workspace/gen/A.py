from lib import *
import json
B=json.load(open(__file__.rsplit('/',1)[0]+'/A_base.json') if '/' in __file__ else open('A_base.json'))
save("A","教父时代",[303,590],[],[],[],[],[],"A-教父.json",["A-教父.json","B-修道.json","C-改革与教权.json","D-危机.json","E-改革前夜.json"],base=B)
