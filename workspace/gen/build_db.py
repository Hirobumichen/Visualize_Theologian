"""把 史实网络/data/*.json 汇成 SQLite 数据库和 CSV。
用法: python3 build_db.py  （输出到 /mnt/project-files/史实网络/db/）"""
import json, sqlite3, csv, os, re, glob
D = '/mnt/project-files/史实网络/'
OUT = D + 'db/'
os.makedirs(OUT, exist_ok=True)
FILES = ['A-教父.json', 'B-修道.json', 'C-改革与教权.json', 'D-危机.json', 'E-改革前夜.json']
FAM = {}
for r in '导致 促成 激化 中断'.split(): FAM[r] = '因果'
for r in '先例 继承 师承 传播 被翻译 被传记 兄弟/师承 叔侄/师承 吸收 影响 被引用 父子 合作 赞助 庇护 支持 委托 提拔 派遣 授权'.split(): FAM[r] = '传承'
for r in '论敌 批判 决裂 内部批判 隐性批判 通信争论 先继承后批判 反对 背弃 被攻击 被审视 被归罪 放弃 求认可 被评论 转投'.split(): FAM[r] = '对立'
for r in '误读 重新诠释 重新诠释'.split(): FAM[r] = '误读'

def fam(r):
    if r in FAM: return FAM[r]
    if '批判' in r or '论敌' in r or '反' in r: return '对立'
    if '承' in r or '引' in r or '影响' in r: return '传承'
    return '关联'

def years(d):
    n = [int(x) for x in re.findall(r'\d{3,4}', d or '')]
    b = e = None
    if '活跃' in (d or ''):
        return None, None, (n[0] if n else None)
    m = re.split(r'[–—-]', re.sub(r'(\d)\s*[–—-]\s*(\d{1,2})(?!\d)', r'\1', d or ''), 1)
    if len(m) == 2 and n:
        pb = re.findall(r'\d{3,4}', m[0]); pe = re.findall(r'\d{3,4}', m[1])
        return (int(pb[0]) if pb else None), (int(pe[0]) if pe else None), None
    if len(n) >= 2: b, e = n[0], n[1]
    elif len(n) == 1:
        if re.match(r'^\D*\?', d): e = n[0]
        else: b = n[0]
    return b, e, None

SCHEMA = '''
CREATE TABLE era(id TEXT PRIMARY KEY, name TEXT, start INT, end INT);
CREATE TABLE event(id TEXT PRIMARY KEY, era TEXT REFERENCES era(id), year INT, title TEXT, category TEXT, place TEXT,
  summary TEXT, primary_source TEXT, certainty TEXT, note TEXT, scholarship TEXT, detail TEXT, region TEXT);
CREATE TABLE person(id TEXT PRIMARY KEY, era TEXT, name TEXT, dates TEXT, born INT, died INT, floruit INT, role TEXT,
  place TEXT, school TEXT, tradition TEXT, works TEXT, note TEXT, scholarship TEXT, bio TEXT, wikidata TEXT, region TEXT, local_church INT);
CREATE TABLE person_lit(person TEXT REFERENCES person(id), seq INT, reference TEXT, argument TEXT);
CREATE TABLE portrait(person TEXT REFERENCES person(id), seq INT, commons_file TEXT);
CREATE TABLE event_link(src TEXT REFERENCES event(id), dst TEXT REFERENCES event(id), relation TEXT, family TEXT, note TEXT, certainty TEXT, era TEXT);
CREATE TABLE idea_link(src TEXT REFERENCES person(id), dst TEXT REFERENCES person(id), relation TEXT, family TEXT, topic TEXT, certainty TEXT, era TEXT);
CREATE TABLE stage(person TEXT REFERENCES person(id), seq INT, years TEXT, title TEXT, detail TEXT, source TEXT, place TEXT);
CREATE TABLE work(id TEXT PRIMARY KEY, title TEXT, author TEXT REFERENCES person(id), author_name TEXT, year INT, genre TEXT, language TEXT, note TEXT);
CREATE TABLE reading(reader TEXT, work TEXT REFERENCES work(id), year INT, mode TEXT, family TEXT, note TEXT, source TEXT, certainty TEXT, evidence TEXT, scale TEXT, quantity TEXT);
CREATE TABLE reader(id TEXT PRIMARY KEY, name TEXT, kind TEXT, place TEXT, years TEXT, note TEXT);
CREATE TABLE document(person TEXT, title TEXT, type TEXT, years TEXT, edition TEXT, content TEXT);
CREATE TABLE circulation(work TEXT, manuscripts TEXT, mss_source TEXT, incunabula TEXT, inc_source TEXT, vernacular TEXT, vern_source TEXT, peak TEXT, note TEXT);
CREATE VIEW v_reading AS SELECT r.year, p.name AS reader, r.mode, w.title, COALESCE(a.name,w.author_name) AS author, r.note, r.certainty
  FROM reading r JOIN person p ON p.id=r.reader JOIN work w ON w.id=r.work LEFT JOIN person a ON a.id=w.author ORDER BY w.id, r.year;
CREATE TABLE place(name TEXT PRIMARY KEY, lat REAL, lon REAL, level TEXT);
CREATE TABLE person_event(person TEXT REFERENCES person(id), event TEXT REFERENCES event(id), role TEXT);
CREATE TABLE topic_domain(domain_id TEXT PRIMARY KEY, name_zh TEXT, name_en TEXT);
CREATE TABLE topic(topic_id TEXT PRIMARY KEY, name_zh TEXT, name_en TEXT, name_original TEXT, domain_id TEXT REFERENCES topic_domain(domain_id), aliases TEXT, description TEXT, scope_note TEXT, core_question TEXT, facets TEXT, boundary_note TEXT);
CREATE TABLE topic_relation(rel_id TEXT PRIMARY KEY, topic_a TEXT REFERENCES topic(topic_id), topic_b TEXT REFERENCES topic(topic_id), rel_type TEXT, evidence_id TEXT, status TEXT);
CREATE TABLE position(position_id TEXT PRIMARY KEY, person_id TEXT REFERENCES person(id), topic_id TEXT REFERENCES topic(topic_id), short_label TEXT, statement TEXT, date_start INT, date_end INT, date_precision TEXT, context_note TEXT, work_id TEXT REFERENCES work(id), work_title TEXT, package TEXT, facet TEXT, also_topics TEXT, src_ref TEXT);
CREATE TABLE idea_strand(strand_id TEXT PRIMARY KEY, source_person_id TEXT REFERENCES person(id), target_person_id TEXT REFERENCES person(id), topic_id TEXT REFERENCES topic(topic_id), relation_type TEXT, transmission_type TEXT, description TEXT, date_start INT, date_end INT, date_precision TEXT, source_position_id TEXT REFERENCES position(position_id), target_position_id TEXT REFERENCES position(position_id), interpretation_tags TEXT, legacy_link_id TEXT, package TEXT, position_link_basis TEXT, evidence_strength TEXT, src_ref TEXT);
CREATE TABLE strand_reading(strand_id TEXT REFERENCES idea_strand(strand_id), reader TEXT REFERENCES person(id), work_id TEXT REFERENCES work(id), year INT, mode TEXT, note TEXT, source TEXT, reliability TEXT);
CREATE TABLE evidence(evidence_id TEXT PRIMARY KEY, source_type TEXT, work_id TEXT REFERENCES work(id), bibliographic_reference TEXT, locator TEXT, quotation TEXT, translation TEXT, url TEXT, verification_status TEXT, verification_note TEXT, checked_date TEXT, package TEXT, source_tier TEXT, src_ref TEXT);
CREATE TABLE evidence_link(evidence_id TEXT REFERENCES evidence(evidence_id), target_type TEXT, target_id TEXT, purpose TEXT, evidence_nature TEXT, interpretation_status TEXT);
CREATE TABLE legacy_idea_link(legacy_id TEXT PRIMARY KEY, era TEXT, source TEXT, target TEXT, relation TEXT, topic_text TEXT, note TEXT, reliability TEXT, data_version TEXT, status TEXT, status_note TEXT, strand_ids TEXT, idea_link_keep TEXT, merged_into TEXT, package TEXT, moved_to TEXT);
CREATE VIEW v_event_chain AS
  SELECT l.src, a.year AS src_year, a.title AS src_title, l.relation, l.dst, b.year AS dst_year, b.title AS dst_title, l.note, l.certainty
  FROM event_link l JOIN event a ON a.id=l.src JOIN event b ON b.id=l.dst;
CREATE VIEW v_idea_chain AS
  SELECT l.src, a.name AS src_name, l.relation, l.family, l.dst, b.name AS dst_name, l.topic, l.certainty
  FROM idea_link l JOIN person a ON a.id=l.src JOIN person b ON b.id=l.dst;
'''

def main():
    p = OUT + '教会史网络.sqlite'
    if os.path.exists(p): os.remove(p)
    db = sqlite3.connect(p)
    db.executescript(SCHEMA)
    trad = json.load(open(D + 'data/traditions.json')) if os.path.exists(D + 'data/traditions.json') else {}
    for f in FILES:
        x = json.load(open(D + 'data/' + f))
        era = x['era']
        db.execute('INSERT INTO era VALUES(?,?,?,?)', (era, x['eraName'], x['range'][0], x['range'][1]))
        for e in x['events']:
            db.execute('INSERT INTO event VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)', (e['id'], era, e['y'], e['t'], e['cat'], e['place'], e['s'], e['src'], e['c'], e.get('note'), e.get('lit'), e.get('d'), e.get('reg')))
        for t in x['thinkers']:
            b, d, fl = years(t['d'])
            db.execute('INSERT INTO person VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (t['id'], era, t['n'], t['d'], b, d, fl, t['role'], t['place'], t.get('school'), trad.get(t.get('school'), t.get('trad')), t.get('works'), t.get('note'), t.get('lit'), t.get('bio'), t.get('qid'), t.get('reg'), t.get('local',0)))
            for i, lx in enumerate(t.get('lit2') or []): db.execute('INSERT INTO person_lit VALUES(?,?,?,?)', (t['id'], i + 1, lx[0], lx[1]))
        for l in x['eventLinks']:
            db.execute('INSERT INTO event_link VALUES(?,?,?,?,?,?,?)', (l['a'], l['b'], l['r'], fam(l['r']), l.get('n'), l.get('c', '史料'), era))
        if not os.path.exists(D+'data/TP.json'):
          for l in x['ideaLinks']:
            db.execute('INSERT INTO idea_link VALUES(?,?,?,?,?,?,?)', (l['a'], l['b'], l['r'], fam(l['r']), l.get('topic') or l.get('n'), l.get('c', '史料'), era))
        for t in x['thinkers']:
            for dd in t.get('docs',[]):db.execute('INSERT INTO document VALUES(?,?,?,?,?,?)',(t['id'],*[(list(dd)+['']*5)[i] for i in range(5)]))
        for r in x['thinkerEvents']:
            db.execute('INSERT INTO person_event VALUES(?,?,?)', (r['p'], r['e'], r['r']))
    S=json.load(open(D+'data/S.json')) if os.path.exists(D+'data/S.json') else {}
    for pid,st in S.items():
        for i,x in enumerate(st):
            db.execute('INSERT INTO stage VALUES(?,?,?,?,?,?,?)',(pid,i+1,x[0],x[1],x[2],x[3] if len(x)>3 else None,x[4] if len(x)>4 else None))
    if os.path.exists(D+'data/R.json'):
        R=json.load(open(D+'data/R.json'))
        for w in R['works']:
            db.execute('INSERT INTO work VALUES(?,?,?,?,?,?,?,?)',(w['id'],w['t'],w['a'],w.get('au'),w['y'],w['g'],w['lang'],w.get('s')))
        for r in R['readings']:
            db.execute('INSERT INTO reading VALUES(?,?,?,?,?,?,?,?,?,?,?)',(r['p'],r['w'],r['y'],r['how'],'对立' if re.search('驳|批判|焚|禁|没收|控告|质疑',r['how']) else '接受',r.get('n'),r.get('src'),r.get('c','史料'),r.get('ev'),r.get('sc'),r.get('q')))
        for k,v in R.get('readers',{}).items():db.execute('INSERT INTO reader VALUES(?,?,?,?,?,?)',(k,v.get('n'),v.get('kind'),v.get('place'),str(v.get('y','')),v.get('s')))
        for w in R['works']:
            c=w.get('circ')
            if c:
                g=lambda k:(list(c.get(k) or [None,None])+[None,None])[:2]
                db.execute('INSERT INTO circulation VALUES(?,?,?,?,?,?,?,?,?)',(w['id'],*map(lambda x:None if x is None else str(x),g('mss')+g('inc')+g('vern')),c.get('peak'),c.get('note')))
    for pid, fs in json.load(open(D + 'page/data/img.json')).items():
        for i, f in enumerate(fs): db.execute('INSERT INTO portrait VALUES(?,?,?)', (pid, i + 1, f['src'] + '｜' + f['cap']))
    from places import P as PL
    for k,(a,b,l) in PL.items():db.execute('INSERT INTO place VALUES(?,?,?,?)',(k,a,b,'地区示意' if l else '城镇'))
    if os.path.exists(D+'data/TP.json'):
        TP=json.load(open(D+'data/TP.json'))
        def ins(tb,rows,cols):
            for r in rows: db.execute(f'INSERT INTO {tb} VALUES({",".join("?"*len(cols))})',['｜'.join(r[c]) if isinstance(r.get(c),list) else r.get(c) for c in cols])
        ins('topic_domain',TP['domains'],['domain_id','name_zh','name_en'])
        ins('topic',TP['topics'],['topic_id','name_zh','name_en','name_original','domain_id','aliases','description','scope_note','core_question','facets','boundary_note'])
        ins('topic_relation',TP['topic_relations'],['rel_id','topic_a','topic_b','rel_type','evidence_id','status'])
        ins('position',TP['positions'],['position_id','person_id','topic_id','short_label','statement','date_start','date_end','date_precision','context_note','work_id','work_title','package','facet','also_topics','src_ref'])
        ins('idea_strand',TP['strands'],['strand_id','source_person_id','target_person_id','topic_id','relation_type','transmission_type','description','date_start','date_end','date_precision','source_position_id','target_position_id','interpretation_tags','legacy_link_id','package','position_link_basis','evidence_strength','src_ref'])
        ins('strand_reading',TP.get('strand_readings',[]),['strand_id','reader','work_id','year','mode','note','source','reliability'])
        ins('evidence',TP['evidence'],['evidence_id','source_type','work_id','bibliographic_reference','locator','quotation','translation','url','verification_status','verification_note','checked_date','package','source_tier','src_ref'])
        ins('evidence_link',TP['evidence_links'],['evidence_id','target_type','target_id','purpose','evidence_nature','interpretation_status'])
        for l in TP['legacy']:
            k=l.get('idea_link_keep')
            if k and l['status']!='经核验排除':
                a,b=(l['target'],l['source']) if k.get('reverse') else (l['source'],l['target'])
                db.execute('INSERT INTO idea_link VALUES(?,?,?,?,?,?,?)',(a,b,k['type'],'对立' if k['type'] in ('直接论争','审判','背弃') else '人际',k.get('desc'),l['reliability'],l['era']))
            db.execute('INSERT INTO legacy_idea_link VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(l['legacy_id'],l['era'],l['source'],l['target'],l['relation'],l['topic_text'],l['note'],l['reliability'],l['data_version'],l['status'],l.get('status_note'),'｜'.join(l['strands']),json.dumps(l['idea_link_keep'],ensure_ascii=False) if l['idea_link_keep'] else None,l.get('merged_into'),l.get('package'),l.get('moved_to')))
    db.commit()
    for tb in ['era', 'event', 'person', 'event_link', 'idea_link', 'person_event', 'stage', 'work', 'reading', 'place', 'person_lit', 'portrait', 'reader', 'document', 'circulation', 'topic_domain', 'topic', 'topic_relation', 'position', 'idea_strand', 'evidence', 'evidence_link', 'legacy_idea_link', 'strand_reading']:
        cur = db.execute(f'SELECT * FROM {tb}')
        with open(OUT + tb + '.csv', 'w', newline='', encoding='utf-8-sig') as fh:
            w = csv.writer(fh); w.writerow([c[0] for c in cur.description]); w.writerows(cur)
    for q in ['SELECT COUNT(*) FROM event', 'SELECT COUNT(*) FROM person', 'SELECT COUNT(*) FROM event_link', 'SELECT COUNT(*) FROM idea_link', 'SELECT COUNT(*) FROM stage', 'SELECT COUNT(*) FROM reading', 'SELECT family,COUNT(*) FROM idea_link GROUP BY 1']:
        print(q, db.execute(q).fetchall())
    print('orphans', db.execute('SELECT COUNT(*) FROM idea_link WHERE src NOT IN (SELECT id FROM person) OR dst NOT IN (SELECT id FROM person)').fetchone())
    db.close()
    import shutil
    os.makedirs(D+'page/db',exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.csv'): shutil.copy(OUT+f, D+'page/db/'+f)

if __name__ == '__main__':
    main()
