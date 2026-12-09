# 主题重构：合并主题词表、联网结果，生成唯一数据源 data/TP.json（再复制到 page/data/TP.json）
import json, csv, glob, os, re, collections, runpy
D = '/mnt/project-files/史实网络/'; B = D + '主题重构/'
rd = lambda f: list(csv.DictReader(open(B + f, encoding='utf-8-sig')))
AI_OK = {'AI辅助核对', '仅完成出处定位', '尚未独立核验', '核验发现问题'}
HUMAN = {'人工核对原典', '人工核对研究文献'}
LSTAT = {'已迁移', '拆分迁移', '合并迁移', '转入其他数据系统', '待补充证据', '存在争议', '经核验排除'}
RTYPE = {'继承', '发展', '修正', '批判', '援引', '接受未明'}
TTYPE = {'direct', 'indirect', 'inferred', 'unknown'}
PERS_T = {'师承', '祝圣', '庇护', '委托', '提拔', '派遣', '通信', '赞助', '合作', '直接论争', '亲属', '同僚', '审判', '会面', '上诉', '辅政', '继任', '背弃', '施洗'}
log = []
topics = rd('topic.csv'); domains = rd('topic_domain.csv'); trel = rd('topic_relation.csv')
TID = {t['topic_id'] for t in topics}
TNAME = {t['name_zh']: t['topic_id'] for t in topics}
OVR = json.load(open(B + '合并修订.json')) if os.path.exists(B + '合并修订.json') else {}
people = {}; works = set()
for f in ['A-教父', 'B-修道', 'C-改革与教权', 'D-危机', 'E-改革前夜']:
    for t in json.load(open(D + 'data/' + f + '.json'))['thinkers']: people.setdefault(t['id'], t['n'])
R = json.load(open(D + 'data/R.json')); works = {w['id'] for w in R['works']}
legacy = json.load(open(B + 'legacy_idea_link.json'))
LS = {l['legacy_id']: dict(l, status='待处理', strands=[], idea_link_keep=None, merged_into=None, status_note='', package=None) for l in legacy}
# 人工核验记录（只有真人审阅才写，格式见 主题重构/人工核验/说明.md）
human = {}
for f in sorted(glob.glob(B + '人工核验/*.tsv')):
    for r in csv.DictReader(open(f, encoding='utf-8-sig'), delimiter='\t'):
        if r.get('status') in HUMAN and r.get('reviewer'): human[r['evidence_id']] = r
strands, positions, evidence, elinks, newtopics = [], [], [], [], []
for f in sorted(glob.glob(B + '结果/结果-*.py')):
    pkg = os.path.basename(f)[3:-3]
    try: m = runpy.run_path(f)
    except Exception as e: log.append(f'{pkg} 读取失败 {e}'); continue
    ref = {}
    for e in m.get('EVIDENCE', []):
        eid = 'EV%05d' % (len(evidence) + 1); ref[e['ref']] = eid
        vs = e.get('verification_status')
        if vs not in AI_OK:
            log.append(f'{pkg} {e["ref"]} 核验状态“{vs}”不是 AI 线程可填的值，改为“尚未独立核验”'); vs = '尚未独立核验'
        if e.get('work_id') and e['work_id'] not in works: log.append(f'{pkg} {e["ref"]} work_id {e["work_id"]} 不在库中'); e['work_id'] = None
        evidence.append(dict(evidence_id=eid, source_type=e.get('source_type'), work_id=e.get('work_id'), bibliographic_reference=e.get('bib'),
            locator=e.get('locator'), quotation=e.get('quotation'), translation=e.get('translation'), url=e.get('url'),
            verification_status=vs, verification_note=e.get('verification_note'), checked_date=e.get('checked_date'), package=pkg))
    def tp(t, where):
        if t in TID: return t
        if isinstance(t, str) and t.startswith('NEW:'):
            nm = t[4:].split('｜')[0]
            if nm in TNAME: return TNAME[nm]
            newtopics.append((pkg, where, t)); return t
        log.append(f'{pkg} {where} 主题 {t} 不在词表'); return t
    for s in m.get('STRANDS', []):
        s.update(OVR.get(f'{pkg}:{s["ref"]}', {}))
        if s.get('drop'): log.append(f'{pkg} {s["ref"]} 按合并修订删除'); continue
        bad = [k for k in ('source', 'target') if s.get(k) not in people]
        if bad: log.append(f'{pkg} {s["ref"]} 人物 id 不在库 {[s.get(k) for k in bad]}'); continue
        if s.get('relation_type') not in RTYPE: log.append(f'{pkg} {s["ref"]} relation_type {s.get("relation_type")} 无效'); continue
        if s.get('transmission_type') not in TTYPE: log.append(f'{pkg} {s["ref"]} transmission_type 无效'); s['transmission_type'] = 'unknown'
        sid = 'ST%05d' % (len(strands) + 1); ref[s['ref']] = sid
        strands.append(dict(strand_id=sid, source_person_id=s['source'], target_person_id=s['target'], topic_id=tp(s.get('topic'), s['ref']),
            relation_type=s['relation_type'], transmission_type=s['transmission_type'], description=s.get('description'),
            date_start=s.get('date_start'), date_end=s.get('date_end'), date_precision=s.get('date_precision') or 'unknown',
            source_position_id=None, target_position_id=None, interpretation_tags=s.get('tags') or '', legacy_link_id=s.get('legacy'), package=pkg))
    for q in m.get('POSITIONS', []):
        if q.get('person') not in people: log.append(f'{pkg} {q["ref"]} 人物 {q.get("person")} 不在库'); continue
        pid = 'PO%05d' % (len(positions) + 1); ref[q['ref']] = pid
        sl = q.get('short_label') or ''
        if len(re.sub(r'[^一-鿿]', '', sl)) > 15: log.append(f'{pkg} {q["ref"]} short_label 超过 15 字')
        w = q.get('work'); wid = w if w in works else None
        positions.append(dict(position_id=pid, person_id=q['person'], topic_id=tp(q.get('topic'), q['ref']), short_label=sl, statement=q.get('statement'),
            date_start=q.get('date_start'), date_end=q.get('date_end'), date_precision=q.get('date_precision') or 'unknown',
            context_note=q.get('context'), work_id=wid, work_title=None if wid else w, package=pkg))
    for k in m.get('LINKS', []):
        e, t = ref.get(k.get('evidence')), ref.get(k.get('target'))
        if str(k.get('target', '')).startswith('LL'): continue
        if not e or not t: log.append(f'{pkg} 证据链接 {k.get("evidence")}→{k.get("target")} 找不到对象'); continue
        elinks.append(dict(evidence_id=e, target_type='strand' if t.startswith('ST') else 'position', target_id=t, purpose=k.get('purpose'),
            evidence_nature=k.get('nature'), interpretation_status=k.get('interpretation')))
    for l in m.get('LEGACY', []):
        x = LS.get(l.get('legacy_id'))
        if not x: log.append(f'{pkg} 旧记录 {l.get("legacy_id")} 不存在'); continue
        if x['package']: log.append(f'{pkg} 旧记录 {l["legacy_id"]} 已由 {x["package"]} 处理，后者为准？保留先到的')
        else:
            st = l.get('status')
            if st not in LSTAT: log.append(f'{pkg} {l["legacy_id"]} 状态 {st} 无效'); st = '待补充证据'
            k = l.get('idea_link_keep')
            if k:
                k = dict(k); k['type'] = str(k.get('type', '')).replace('NEW:', '')
                k.update(OVR.get(f'{pkg}:{l["legacy_id"]}', {}))
            if k and k.get('type') not in PERS_T: log.append(f'{pkg} {l["legacy_id"]} 人际类型 {k.get("type")} 不在表中')
            x.update(status=st, strands=[ref[s] for s in l.get('strands', []) if s in ref], idea_link_keep=k, status_note=l.get('note', ''),
                     merged_into=l.get('merged_into'), package=pkg)
    linked = {k.get('evidence') for k in m.get('LINKS', [])}
    for e0 in m.get('EVIDENCE', []):
        if e0['ref'] in linked: continue
        hit = [l for l in m.get('LEGACY', []) if re.search(r'(?<![A-Za-z0-9])' + re.escape(e0['ref']) + r'(?![0-9])', json.dumps(l, ensure_ascii=False))]
        hit = [l for l in hit if l['legacy_id'] in LS]
        for l in hit: elinks.append(dict(evidence_id=ref[e0['ref']], target_type='idea_link', target_id=l['legacy_id'], purpose='接触发生', evidence_nature=None, interpretation_status=None))
        if not hit: log.append(f'{pkg} 证据 {e0["ref"]} 没有挂到任何对象')
    for k in m.get('LINKS', []):
        t = k.get('target')
        if isinstance(t, str) and t.startswith('LL') and t in LS and k.get('evidence') in ref:
            elinks.append(dict(evidence_id=ref[k['evidence']], target_type='idea_link', target_id=t, purpose=k.get('purpose'), evidence_nature=k.get('nature'), interpretation_status=k.get('interpretation')))
    for n in m.get('NEWTOPIC', []):
        if n.get('name_zh') in TNAME: continue
        newtopics.append((pkg, 'NEWTOPIC', json.dumps(n, ensure_ascii=False)))
# 人工核验覆盖（只认人工核验目录里有审阅人署名的记录）
for e in evidence:
    h = human.get(e['evidence_id'])
    if h: e.update(verification_status=h['status'], verification_note=(e['verification_note'] or '') + f'｜人工：{h["reviewer"]} {h.get("date","")} {h.get("note","")}')
# 证据缺失检查
has = collections.Counter(l['target_id'] for l in elinks)
for s in strands:
    if not has[s['strand_id']]: log.append(f'{s["package"]} {s["strand_id"]} 没有证据')
for q in positions:
    if not has[q['position_id']]: log.append(f'{q["package"]} {q["position_id"]} 没有证据')
# 重复 strand
dup = collections.Counter((s['source_person_id'], s['target_person_id'], s['topic_id'], s['relation_type']) for s in strands)
for k, v in dup.items():
    if v > 1: log.append(f'重复 strand {k} ×{v}')
leg = list(LS.values())
stats = dict(legacy_total=len(leg), legacy_by_status=dict(collections.Counter(l['status'] for l in leg)),
    strands=len(strands), positions=len(positions), evidence=len(evidence),
    evidence_by_verification=dict(collections.Counter(e['verification_status'] for e in evidence)),
    human_verified=sum(e['verification_status'] in HUMAN for e in evidence),
    ai_assisted=sum(e['verification_status'] == 'AI辅助核对' for e in evidence),
    pending_legacy=sum(l['status'] in ('待处理', '待补充证据') for l in leg),
    people_with_positions=len({q['person_id'] for q in positions}), topics=len(topics), newtopic_requests=len(newtopics))
out = dict(domains=domains, topics=topics, topic_relations=trel, strands=strands, positions=positions, evidence=evidence,
           evidence_links=elinks, legacy=leg, stats=stats)
json.dump(out, open(D + 'data/TP.json', 'w'), ensure_ascii=False)
json.dump(out, open(D + 'page/data/TP.json', 'w'), ensure_ascii=False, separators=(',', ':'))
open(B + '合并日志.txt', 'w').write('\n'.join(log + [f'新主题申请 {p} {w} {t}' for p, w, t in newtopics]))
print('topics', stats)
