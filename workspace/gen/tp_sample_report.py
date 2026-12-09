# 抽样质量报告：人工结论、AI 盲复核、原 AI 核验状态三方对照
import json, sys, os, math, collections, openpyxl
B='/mnt/project-files/史实网络/主题重构/人工核验/'; N=sys.argv[1] if len(sys.argv)>1 else '1'
ws=openpyxl.load_workbook(B+f'抽样-{N}.xlsx',data_only=True).active
rows=[dict(n=r[0],eid=r[1],claim=r[2],orig=r[8],hv=r[10],how=r[11],who=r[12]) for r in ws.iter_rows(min_row=2,values_only=True) if r[1]]
ai={}
if os.path.exists(B+f'AI复核结果-{N}.json'):
    for x in json.load(open(B+f'AI复核结果-{N}.json')): ai[x['evidence_id']]=x
def ci(k,n):
    if not n: return '—'
    p=k/n; z=1.96; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return f'{p:.0%}（95% 区间 {max(0,c-h):.0%}–{min(1,c+h):.0%}）'
kind=lambda r:r['claim'].split('：')[0]
out=[f'# 抽样质量报告（第 {N} 批，{len(rows)} 条）','']
hum=[r for r in rows if r['hv'] and r['who']]
out+=[f'## 人工核验（已填 {len(hum)} 条）','']
if hum:
    c=collections.Counter(r['hv'] for r in hum); n=len([r for r in hum if r['hv']!='无法核对'])
    out+=[f'- {k}：{v}' for k,v in c.most_common()]
    out+=[f"- 可核对的 {n} 条中，有问题（不支持或出处有误）：{ci(c['不支持']+c['出处有误'],n)}"]
    for g in sorted({kind(r) for r in hum}):
        sub=[r for r in hum if kind(r)==g and r['hv']!='无法核对']; bad=sum(r['hv'] in('不支持','出处有误') for r in sub)
        out.append(f'- {g}：有问题 {ci(bad,len(sub))}')
    for st in sorted({r['orig'] for r in hum}):
        sub=[r for r in hum if r['orig']==st and r['hv']!='无法核对']; bad=sum(r['hv'] in('不支持','出处有误') for r in sub)
        out.append(f'- 原状态“{st}”：有问题 {ci(bad,len(sub))}')
else: out+=['尚未填写。以下只有 AI 复核结果，**未经人工核验**，不能作为数据质量的结论。']
out+=['',f'## AI 盲复核（{len(ai)} 条，非人工）','']
if ai:
    c=collections.Counter(x['verdict'] for x in ai.values()); n=sum(v for k,v in c.items() if k!='无法核对')
    out+=[f'- {k}：{v}' for k,v in c.most_common()]+[f"- 可核对的 {n} 条中，AI 复核认为有问题：{ci(c['不支持']+c['出处有误'],n)}"]
    for st in sorted({r['orig'] for r in rows}):
        sub=[ai[r['eid']] for r in rows if r['orig']==st and r['eid'] in ai and ai[r['eid']]['verdict']!='无法核对']
        out.append(f"- 原状态“{st}”：AI 复核认为有问题 {ci(sum(x['verdict'] in('不支持','出处有误') for x in sub),len(sub))}")
    if hum:
        both=[(r['hv'],ai[r['eid']]['verdict']) for r in hum if r['eid'] in ai]
        g=lambda v:'好' if v in('支持','部分支持') else '坏' if v in('不支持','出处有误') else '无'
        agree=sum(g(a)==g(b) for a,b in both); out.append(f'- 与人工结论一致：{ci(agree,len(both))}')
    out+=['','### AI 复核认为有问题的条目','']+[f"- {r['n']}. {r['eid']} {r['claim']}｜{ai[r['eid']]['verdict']}：{ai[r['eid']].get('how','')[:120]}" for r in rows if r['eid'] in ai and ai[r['eid']]['verdict'] in('不支持','出处有误')]
open(B+f'抽样质量报告-{N}.md','w').write('\n'.join(out)); print('\n'.join(out[:12]))
