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
# 抽样核验表（xlsx）：只有填了审阅人、核验方式和结论的行才采用
import openpyxl
HUMAN_RESULTS = []
for f in sorted(glob.glob(B + '人工核验/抽样-*.xlsx')):
    ws = openpyxl.load_workbook(f, data_only=True).active
    for row in ws.iter_rows(min_row=2, values_only=True):
        eid, verdict, how, who, date, note = row[1], row[10], row[11], row[12], row[13], row[14]
        if not (eid and verdict and who): continue
        HUMAN_RESULTS.append(dict(file=os.path.basename(f), evidence_id=eid, verdict=verdict, how=how, reviewer=who, date=str(date or ''), note=note or ''))
        if verdict in ('支持', '部分支持') and how in HUMAN:
            human[eid] = dict(status=how, reviewer=who, date=str(date or ''), note=f'{verdict}；{note or ""}')
        elif verdict in ('不支持', '出处有误'):
            human[eid] = dict(status='核验发现问题', reviewer=who, date=str(date or ''), note=f'{verdict}；{note or ""}')
strands, positions, evidence, elinks, newtopics = [], [], [], [], []
DROP = set()
SRC = {}  # src_ref（包:ref）→ 编号，供深化包引用已有记录
REVISE, DROPEV, DROPLINK, BOUNDS = [], set(), [], []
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
            verification_status=vs, verification_note=e.get('verification_note'), checked_date=e.get('checked_date'), package=pkg, src_ref=f"{pkg}:{e['ref']}"))
        SRC[f"{pkg}:{e['ref']}"] = eid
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
        sid = 'ST%05d' % (len(strands) + 1); ref[s['ref']] = sid; SRC[f"{pkg}:{s['ref']}"] = sid
        strands.append(dict(strand_id=sid, source_person_id=s['source'], target_person_id=s['target'], topic_id=tp(s.get('topic'), s['ref']),
            relation_type=s['relation_type'], transmission_type=s['transmission_type'], description=s.get('description'),
            date_start=s.get('date_start'), date_end=s.get('date_end'), date_precision=s.get('date_precision') or 'unknown',
            source_position_id=None, target_position_id=None, interpretation_tags=s.get('tags') or '', legacy_link_id=s.get('legacy'), package=pkg, src_ref=f"{pkg}:{s['ref']}"))
    for q in m.get('POSITIONS', []):
        if q.get('person') not in people: log.append(f'{pkg} {q["ref"]} 人物 {q.get("person")} 不在库'); continue
        pid = 'PO%05d' % (len(positions) + 1); ref[q['ref']] = pid; SRC[f"{pkg}:{q['ref']}"] = pid
        sl = q.get('short_label') or ''
        if len(re.sub(r'[^一-鿿]', '', sl)) > 15: log.append(f'{pkg} {q["ref"]} short_label 超过 15 字')
        w = q.get('work'); wid = w if w in works else None
        positions.append(dict(position_id=pid, person_id=q['person'], topic_id=tp(q.get('topic'), q['ref']), short_label=sl, statement=q.get('statement'),
            date_start=q.get('date_start'), date_end=q.get('date_end'), date_precision=q.get('date_precision') or 'unknown',
            context_note=q.get('context'), work_id=wid, work_title=None if wid else w, package=pkg, src_ref=f"{pkg}:{q['ref']}"))
    for k in m.get('LINKS', []):
        e, t = ref.get(k.get('evidence')) or SRC.get(k.get('evidence')), ref.get(k.get('target')) or SRC.get(k.get('target'))
        if str(k.get('target', '')).startswith('LL'): continue
        if not e or not t: log.append(f'{pkg} 证据链接 {k.get("evidence")}→{k.get("target")} 找不到对象'); continue
        elinks.append(dict(evidence_id=e, target_type='strand' if t.startswith('ST') else 'position', target_id=t, purpose=k.get('purpose'),
            evidence_nature=k.get('nature'), interpretation_status=k.get('interpretation')))
    for l in m.get('LEGACY', []):
        x = LS.get(l.get('legacy_id'))
        if not x: log.append(f'{pkg} 旧记录 {l.get("legacy_id")} 不存在'); continue
        if x['package'] and not pkg.startswith('后续'): log.append(f'{pkg} 旧记录 {l["legacy_id"]} 已由 {x["package"]} 处理，后者为准？保留先到的')
        else:
            st = l.get('status')
            if st not in LSTAT: log.append(f'{pkg} {l["legacy_id"]} 状态 {st} 无效'); st = '待补充证据'
            k = l.get('idea_link_keep')
            if k:
                k = dict(k); k['type'] = str(k.get('type', '')).replace('NEW:', '')
                k.update(OVR.get(f'{pkg}:{l["legacy_id"]}', {}))
            if k and k.get('type') not in PERS_T: log.append(f'{pkg} {l["legacy_id"]} 人际类型 {k.get("type")} 不在表中')
            if pkg.startswith('后续') and x['package']:
                # 后续包覆盖前一轮：旧的思想线若被列入 drop_strands 则删除
                prev = x['package']
                if k is None and l.get('keep_previous_link', True): k = x['idea_link_keep']
                x['status_note'] = (x['status_note'] + '｜' if x['status_note'] else '') + f'[{prev}] → [{pkg}]'
                DROP.update(l.get('drop_strands', []))
                x['strands'] = [s for s in x['strands'] if s not in l.get('drop_strands', [])]
            x.update(status=st, strands=x['strands'] + [ref[s] for s in l.get('strands', []) if s in ref], idea_link_keep=k,
                     status_note=(x['status_note'] + '｜' if x['status_note'] else '') + l.get('note', '') if pkg.startswith('后续') else l.get('note', ''),
                     merged_into=l.get('merged_into'), package=pkg, moved_to=l.get('moved_to'))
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
    for r in m.get('REVISE', []): REVISE.append((pkg, r))
    if m.get('BOUNDARY'): BOUNDS.append((pkg, m['BOUNDARY']))
    DROPEV.update(m.get('DROP_EVIDENCE', []))
    DROPLINK += [(pkg, x) for x in m.get('DROP_LINKS', [])]
    for n in m.get('NEWTOPIC', []):
        if n.get('name_zh') in TNAME: continue
        newtopics.append((pkg, 'NEWTOPIC', json.dumps(n, ensure_ascii=False)))
# 深化包：修改或删除已有思想线、立场（按 src_ref），撤下证据或证据链接
SF = {'relation_type', 'transmission_type', 'description', 'date_start', 'date_end', 'date_precision', 'interpretation_tags', 'topic_id'}
PF = {'short_label', 'statement', 'date_start', 'date_end', 'date_precision', 'context_note', 'topic_id'}
BYID = {x['strand_id']: x for x in strands}; BYID.update({q['position_id']: q for q in positions})
for pkg, r in REVISE:
    oid = SRC.get(r.get('target')); o = BYID.get(oid)
    if not o: log.append(f'{pkg} REVISE 找不到 {r.get("target")}'); continue
    if r.get('drop'):
        if oid.startswith('ST'): DROP.add(oid)
        else: positions[:] = [q for q in positions if q['position_id'] != oid]
        log.append(f'{pkg} 删除 {oid}（{r.get("target")}）：{r.get("why", "")}'); continue
    ok = SF if oid.startswith('ST') else PF
    for k, v in (r.get('set') or {}).items():
        if k not in ok: log.append(f'{pkg} REVISE {oid} 字段 {k} 不可改'); continue
        if k == 'topic_id' and v not in TID: log.append(f'{pkg} REVISE {oid} 主题 {v} 不在词表'); continue
        o[k] = v
    o['revised_by'] = (o.get('revised_by', '') + ' ' + pkg).strip()
dev = {SRC.get(x) for x in DROPEV}
evidence[:] = [e for e in evidence if e['evidence_id'] not in dev]
for pkg, x in DROPLINK:
    e, t = SRC.get(x.get('evidence')), SRC.get(x.get('target'))
    n0 = len(elinks); elinks[:] = [l for l in elinks if not (l['evidence_id'] == e and l['target_id'] == t)]
    if len(elinks) == n0: log.append(f'{pkg} DROP_LINKS 没有命中 {x}')
elinks[:] = [l for l in elinks if l['evidence_id'] not in dev]
DROPID = {x['strand_id'] for x in strands if x['src_ref'] in DROP or x['strand_id'] in DROP}
strands = [x for x in strands if x['strand_id'] not in DROPID]
elinks = [x for x in elinks if x['target_id'] not in DROPID]
_POS = {q['position_id'] for q in positions}
elinks = [x for x in elinks if x['target_type'] != 'position' or x['target_id'] in _POS]
for l in LS.values(): l['strands'] = [s for s in l['strands'] if s not in DROPID]

# 思想线与立场关联：同人同主题的立场按年代匹配（只连接已有立场，不由思想线推出立场）
PP = collections.defaultdict(list)
for q in positions: PP[(q['person_id'], q['topic_id'])].append(q)
def pick(qs, y, before):
    if len(qs) == 1 or y is None: return qs[0]
    dated = [q for q in qs if isinstance(q.get('date_start'), int)]
    if not dated: return qs[0]
    if before:
        prior = [q for q in dated if q['date_start'] <= y]
        return max(prior, key=lambda q: q['date_start']) if prior else min(dated, key=lambda q: q['date_start'])
    return min(dated, key=lambda q: abs(q['date_start'] - y))
for x in strands:
    y = x['date_start'] if isinstance(x.get('date_start'), int) else None
    a = PP.get((x['source_person_id'], x['topic_id'])); b = PP.get((x['target_person_id'], x['topic_id']))
    if a: x['source_position_id'] = pick(a, y, True)['position_id']
    if b: x['target_position_id'] = pick(b, y, False)['position_id']
    x['position_link_basis'] = '同人同主题，按年代自动匹配' if (a or b) else None
# 阅读记录与思想传播：接受者读过（或引、注、驳、译、抄）源头人物的书
RW = {w['id']: w for w in R['works']}
SR = []
for x in strands:
    for r in R['readings']:
        w = RW.get(r['w'])
        if w and r['p'] == x['target_person_id'] and w.get('a') == x['source_person_id']:
            SR.append(dict(strand_id=x['strand_id'], reader=r['p'], work_id=r['w'], work_title=w['t'], year=r.get('y'), mode=r.get('how'), note=r.get('n'), source=r.get('src'), reliability=r.get('c') or ''))
# 人工核验覆盖（只认人工核验目录里有审阅人署名的记录）
for e in evidence:
    h = human.get(e['evidence_id'])
    if h: e.update(verification_status=h['status'], verification_note=(e['verification_note'] or '') + f'｜人工：{h["reviewer"]} {h.get("date","")} {h.get("note","")}')
# 主题边界：核心问题、立场所答的问题（facet）、立场兼属的其他主题（主题重构/主题边界*.json，后读覆盖先读）
for f, bd in [(f, json.load(open(f))) for f in sorted(glob.glob(B + '主题边界*.json'))] + BOUNDS:
    TPX = {t['topic_id']: t for t in topics}; PX = {q['position_id']: q for q in positions}
    for k, v in bd.get('topics', {}).items():
        if k in TPX: TPX[k].update({kk: vv for kk, vv in v.items() if kk in ('core_question', 'facets', 'boundary_note')})
        else: log.append(f'{f} 主题 {k} 不在词表')
    for k, v in bd.get('positions', {}).items():
        k = SRC.get(k, k)
        if k not in PX: log.append(f'{f} 立场 {k} 不存在'); continue
        if 'facet' in v:
            fs = TPX.get(PX[k]['topic_id'], {}).get('facets') or []
            if v['facet'] != '核心问题' and v['facet'] not in fs: log.append(f'{f} 立场 {k} 的 facet {v["facet"]} 不在该主题 facets 中')
            PX[k]['facet'] = v['facet']
        if 'also_topics' in v: PX[k]['also_topics'] = [t for t in v['also_topics'] if t in TPX and t != PX[k]['topic_id']]
# 证据来源等级：原典 / 学术研究 / 学术工具书 / 一般参考（网络百科、1907–14 年《天主教百科全书》等旧版工具书、展览说明、博客）
GEN_URL = re.compile(r'wikipedia\.org|newadvent\.org/cathen|catholic\.com/encyclopedia|britannica\.com|blogspot\.|exhibitions?\.|wordpress\.com|orthodoxwiki|ordinariate|kwx\.liehendr')
GEN_BIB = re.compile(r'Wikipedia|维基|Catholic Encyclopedia(?!.*New Catholic)|天主教百科全书|展览|exhibition|Dictionary of National Biography \(18|DNB 18|博客|blog', re.I)
REF_URL = re.compile(r'plato\.stanford\.edu|deutsche-biographie|konziliengeschichte|hls-dhs-dss|iranicaonline|gedsh|treccani|encyclopedia\.com|pinakes|medieval\.bodleian|data\.mgh\.de/databases|jewishvirtuallibrary|unive\.it/project/rap')
def tier(e):
    u, b, st = e.get('url') or '', e.get('bibliographic_reference') or '', e.get('source_type') or ''
    if st in ('原典', '原典译本'): return '原典'
    if GEN_URL.search(u) or GEN_BIB.search(b): return '一般参考'
    if st == '工具书' or REF_URL.search(u): return '学术工具书'
    return '学术研究'
for e in evidence: e['source_tier'] = tier(e)
# 思想线证据强度：有原典的接触/接受证据＝文本依据；有学术研究或学术工具书＝研究支持；否则＝研究线索
EVX = {e['evidence_id']: e for e in evidence}
LK = collections.defaultdict(list)
for l in elinks: LK[l['target_id']].append(l)
for x in strands:
    ls = [(l, EVX.get(l['evidence_id'], {})) for l in LK[x['strand_id']] if l.get('purpose') != '反证']
    text = any(e.get('source_tier') == '原典' and l.get('purpose') in ('接触发生', '接受方式') and l.get('evidence_nature') in ('直接历史证据', '间接历史证据') for l, e in ls)
    sch = any(e.get('source_tier') in ('原典', '学术研究', '学术工具书') and l.get('evidence_nature') != '编者推断' for l, e in ls)
    if text and x['transmission_type'] != 'inferred': x['evidence_strength'] = '文本依据'
    elif sch: x['evidence_strength'] = '研究支持'
    else: x['evidence_strength'] = '研究线索'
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
    human_verified=sum(e['verification_status'] in HUMAN for e in evidence), human_reviewed_rows=len(HUMAN_RESULTS),
    ai_assisted=sum(e['verification_status'] == 'AI辅助核对' for e in evidence),
    pending_legacy=sum(l['status'] in ('待处理', '待补充证据') for l in leg),
    evidence_by_tier=dict(collections.Counter(e['source_tier'] for e in evidence)), strand_strength=dict(collections.Counter(x['evidence_strength'] for x in strands)),
    people_with_positions=len({q['person_id'] for q in positions}), topics=len(topics), newtopic_requests=len(newtopics))
json.dump(HUMAN_RESULTS, open(B + '人工核验/人工结果汇总.json', 'w'), ensure_ascii=False, indent=1)
stats.update(strands_with_source_position=sum(1 for x in strands if x['source_position_id']), strands_with_target_position=sum(1 for x in strands if x['target_position_id']), strands_with_reading=len({r['strand_id'] for r in SR}), strand_reading_links=len(SR))
out = dict(strand_readings=SR, domains=domains, topics=topics, topic_relations=trel, strands=strands, positions=positions, evidence=evidence,
           evidence_links=elinks, legacy=leg, stats=stats)
json.dump(out, open(D + 'data/TP.json', 'w'), ensure_ascii=False)
json.dump(out, open(D + 'page/data/TP.json', 'w'), ensure_ascii=False, separators=(',', ':'))
open(B + '合并日志.txt', 'w').write('\n'.join(log + [f'新主题申请 {p} {w} {t}' for p, w, t in newtopics]))
print('topics', stats)
