# 人工核验抽样：分层随机抽样，生成核验表（xlsx）与 AI 独立复核包（json）
import json, random, collections, openpyxl, sys
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Alignment, Font, PatternFill
D='/mnt/project-files/史实网络/'; B=D+'主题重构/'; N=sys.argv[1] if len(sys.argv)>1 else '1'
TP=json.load(open(D+'data/TP.json'))
P={}
for f in ['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']:
    for t in json.load(open(D+'data/'+f+'.json'))['thinkers']: P.setdefault(t['id'],t['n'])
EV={e['evidence_id']:e for e in TP['evidence']}; ST={s['strand_id']:s for s in TP['strands']}; PO={q['position_id']:q for q in TP['positions']}
LG={l['legacy_id']:l for l in TP['legacy']}; TN={t['topic_id']:t['name_zh'] for t in TP['topics']}
def claim(l):
    t=l['target_id']
    if l['target_type']=='strand': s=ST[t]; return f"思想传播：{P.get(s['source_person_id'])} → {P.get(s['target_person_id'])}｜{TN.get(s['topic_id'])}｜{s['relation_type']}（{s['transmission_type']}）", s['description']
    if l['target_type']=='position': q=PO[t]; return f"立场：{P.get(q['person_id'])}｜{TN.get(q['topic_id'])}｜{q['short_label']}", q['statement']
    g=LG[t]; k=g['idea_link_keep'] or {}; return f"人物交往：{P.get(g['source'])} — {P.get(g['target'])}｜{k.get('type')}", k.get('desc')
random.seed(20261209+int(N))
done=set()
import glob,csv
for f in glob.glob(B+'人工核验/抽样-*.xlsx'):
    ws=openpyxl.load_workbook(f).active
    for r in ws.iter_rows(min_row=2,values_only=True): done.add(r[1])
QUOTA={'strand':30,'position':40,'idea_link':10}
sample=[]
for tt,q in QUOTA.items():
    pool=[l for l in TP['evidence_links'] if l['target_type']==tt and l['evidence_id'] not in done]
    strata=collections.defaultdict(list)
    for l in pool: strata[(EV[l['evidence_id']]['verification_status'],EV[l['evidence_id']]['package'])].append(l)
    keys=list(strata); random.shuffle(keys); picked=[]
    while len(picked)<q and keys:
        for k in list(keys):
            if len(picked)>=q: break
            if strata[k]: picked.append(strata[k].pop(random.randrange(len(strata[k]))))
            else: keys.remove(k)
    sample+=picked
wb=openpyxl.Workbook(); ws=wb.active; ws.title='核验表'
H=['序号','evidence_id','对象','对象说明','证据书目','位置','引文','链接','AI 核验状态','AI 核验说明','【人工】结论','【人工】核验方式','【人工】审阅人','【人工】日期','【人工】备注']
ws.append(H)
pack=[]
for i,l in enumerate(sample,1):
    e=EV[l['evidence_id']]; c,d=claim(l)
    ws.append([i,e['evidence_id'],c,d,e['bibliographic_reference'],e.get('locator'),e.get('quotation'),e.get('url'),e['verification_status'],e.get('verification_note'),None,None,None,None,None])
    pack.append(dict(n=i,evidence_id=e['evidence_id'],claim=c,detail=d,bib=e['bibliographic_reference'],locator=e.get('locator'),quotation=e.get('quotation'),url=e.get('url')))
dv1=DataValidation(type='list',formula1='"支持,部分支持,不支持,出处有误,无法核对"',allow_blank=True)
dv2=DataValidation(type='list',formula1='"人工核对原典,人工核对研究文献"',allow_blank=True)
ws.add_data_validation(dv1); ws.add_data_validation(dv2)
dv1.add(f'K2:K{len(sample)+1}'); dv2.add(f'L2:L{len(sample)+1}')
for c,w in zip('ABCDEFGHIJKLMNO',[5,10,34,50,40,14,30,24,12,36,12,16,12,12,30]): ws.column_dimensions[c].width=w
for row in ws.iter_rows():
    for cell in row: cell.alignment=Alignment(wrap_text=True,vertical='top')
for cell in ws[1]: cell.font=Font(bold=True)
for col in 'KLMNO':
    for r in range(2,len(sample)+2): ws[f'{col}{r}'].fill=PatternFill('solid',fgColor='FFF7D6')
ws.freeze_panes='C2'
wb.save(B+f'人工核验/抽样-{N}.xlsx')
json.dump(pack,open(B+f'人工核验/AI复核包-{N}.json','w'),ensure_ascii=False,indent=1)
print(len(sample),collections.Counter(l['target_type'] for l in sample),collections.Counter(EV[l['evidence_id']]['verification_status'] for l in sample))
