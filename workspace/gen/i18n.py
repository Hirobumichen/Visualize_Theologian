#!/usr/bin/env python3
"""英文层：把 data/en/*.csv 合成网页用的 site/data/en.json，并检查覆盖率与过期译文。

用法：python3 workspace/gen/i18n.py [--check]
  --check  只检查，不写文件；有过期译文（中文已改、英文没跟上）时以非零状态退出。

English layer: merges data/en/*.csv into site/data/en.json for the web page,
and reports coverage and stale translations (Chinese changed since translation).
"""
import csv, hashlib, json, os, re, sys, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CSV = os.path.join(ROOT, 'data', 'csv')
EN = os.path.join(ROOT, 'data', 'en')
OUT = os.path.join(ROOT, 'site', 'data', 'en.json')

def rows(path):
    with open(path, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def zh_hash(s):
    return hashlib.sha1((s or '').encode('utf-8')).hexdigest()[:10]

# 一条英文算“机器初译、未审”（页面上标 MT）的条件：方法是 ai/manual 且未审。
# 来自维基百科/维基数据标签的人名、地名（WP/WD）不标 MT。
def is_mt(method, review):
    return (method or '').lower() in ('ai', 'manual', '') and review not in ('已审',)

def main(check_only=False):
    problems = []
    out = {'v': {}, 'pl': {}, 'p': {}, 'w': {}, 'e': {}, 'r': {}, 'd': {},
           'role': {}, 'sch': {}, 'au': {}, 'per': {}}

    # 受控词表：按字段分开（同一个中文词在不同字段英文不同，如“批判”）
    for r in rows(os.path.join(EN, 'vocab_en.csv')):
        if r['en']:
            out['v'].setdefault(r['field'], {})[r['zh']] = r['en']

    for r in rows(os.path.join(EN, 'place_en.csv')):
        if r['name_en']:
            out['pl'][r['name_zh']] = r['name_en']

    persons = {r['id']: r for r in rows(os.path.join(CSV, 'person.csv'))}
    for r in rows(os.path.join(EN, 'person_en.csv')):
        if not r['name_en']:
            continue
        if r['id'] not in persons:
            problems.append(f"person_en: 编号不存在 {r['id']}")
            continue
        mt = 1 if (r['basis'] == 'manual' and r['review'] != '已审') else 0
        alias = [a for a in (r['alias_en'] or '').split('|') if a and a != r['name_en']][:6]
        out['p'][r['id']] = [r['name_en'], alias, mt]

    works = {r['id']: r for r in rows(os.path.join(CSV, 'work.csv'))}
    for r in rows(os.path.join(EN, 'work_en.csv')):
        if not r['title_en']:
            continue
        if r['id'] not in works:
            problems.append(f"work_en: 编号不存在 {r['id']}")
            continue
        orig = r['title_orig'] if r['title_orig'] and r['title_orig'] != r['title_en'] else ''
        out['w'][r['id']] = [r['title_en'], orig, 1 if is_mt(r['method'], r['review']) else 0]

    readers = {r['id']: r for r in rows(os.path.join(CSV, 'reader.csv'))}
    for r in rows(os.path.join(EN, 'reader_en.csv')):
        if r['name_en'] and r['id'] in readers:
            out['r'][r['id']] = [r['name_en'], 1 if is_mt(r['method'], r['review']) else 0]

    for r in rows(os.path.join(EN, 'document_en.csv')):
        if r['title_en']:
            out['d'][r['person'] + '|' + r['title_zh']] = r['title_en']

    kmap = {'person.role': 'role', 'person.school': 'sch', 'work.author_name': 'au', 'person_event.role': 'per'}
    for r in rows(os.path.join(EN, 'label_en.csv')):
        if r['en'] and r['kind'] in kmap:
            out[kmap[r['kind']]][r['zh']] = r['en']

    # 著作的作者名（work.author_name，作者不是库内人物时才用）：先按人物中文名对上英文名
    pz = {}
    for r in rows(os.path.join(EN, 'person_en.csv')):
        if r['name_en']:
            pz[r['name_zh']] = r['name_en']
            pz.setdefault(re.sub(r'（.*?）', '', r['name_zh']), r['name_en'])
    au_miss = set()
    for r in works.values():
        a = r.get('author_name') or ''
        if a and a not in out['au']:
            if a in pz:
                out['au'][a] = pz[a]
            elif not r.get('author'):
                au_miss.add(a)

    # 正文译文：translation.csv。zh_hash 对不上 = 中文改过，英文过期。
    # 事件取 event.csv；主题、立场、思想传播取 site/data/TP.json；人物交往说明取 idea_link.csv（键 src|dst|relation，字段 topic）。
    tables = {'event': {r['id']: r for r in rows(os.path.join(CSV, 'event.csv'))}}
    with open(os.path.join(ROOT, 'site', 'data', 'TP.json'), encoding='utf-8') as f:
        TPJ = json.load(f)
    tables['topic'] = {t['topic_id']: t for t in TPJ['topics']}
    tables['position'] = {t['position_id']: t for t in TPJ['positions']}
    tables['strand'] = {t['strand_id']: t for t in TPJ['strands']}
    tables['idea_link'] = {f"{r['src']}|{r['dst']}|{r['relation']}": r for r in rows(os.path.join(CSV, 'idea_link.csv'))}
    out['tx'] = {}
    stale = []
    for r in rows(os.path.join(EN, 'translation.csv')):
        src = tables.get(r['table'], {}).get(r['row_id'])
        if src is None:
            problems.append(f"translation: 找不到 {r['table']} {r['row_id']}")
            continue
        if zh_hash(src.get(r['field'], '')) != r['zh_hash']:
            stale.append(f"{r['table']} {r['row_id']} {r['field']}")
            continue  # 过期的译文不上页面，页面退回中文
        if r['table'] == 'event' and r['field'] == 'title' and r['en']:
            out['e'][r['row_id']] = [r['en'], 1 if is_mt(r['method'], r['review']) else 0]
        elif r['table'] != 'event' and r['en']:
            out['tx'].setdefault(r['table'], {}).setdefault(r['row_id'], {})[r['field']] = [r['en'], 1 if is_mt(r['method'], r['review']) else 0]

    # 覆盖率
    def cov(name, have, total):
        print(f"  {name:<22}{have:>5} / {total:<5} {100*have/max(1,total):5.1f}%")
    print('英文覆盖率 / coverage')
    cov('人名 persons', len(out['p']), len(persons))
    cov('书名 works', len(out['w']), len(works))
    cov('事件标题 event titles', len(out['e']), len(tables['event']))
    cov('读者 readers', len(out['r']), len(readers))
    def txcov(name, table, field):
        src = tables[table]
        total = sum(1 for v in src.values() if v.get(field))
        have = sum(1 for k, v in src.items() if v.get(field) and field in out['tx'].get(table, {}).get(k, {}))
        cov(name, have, total)
    txcov('主题说明 topic desc', 'topic', 'description')
    txcov('主题范围 scope notes', 'topic', 'scope_note')
    txcov('立场标签 pos. labels', 'position', 'short_label')
    txcov('立场陈述 pos. statements', 'position', 'statement')
    txcov('立场背景 pos. context', 'position', 'context_note')
    txcov('思想传播 strand desc', 'strand', 'description')
    txcov('人物交往 connections', 'idea_link', 'topic')
    places = set()
    for r in rows(os.path.join(CSV, 'place.csv')):
        places.add(r['name'])
    cov('地名 places', len(places & set(out['pl'])), len(places))
    vocab_fields = {
        'tradition': ('person.csv', 'tradition'), 'region': ('person.csv', 'region'),
        'event.category': ('event.csv', 'category'), 'certainty': ('event.csv', 'certainty'),
        'idea_link.relation': ('idea_link.csv', 'relation'), 'event_link.relation': ('event_link.csv', 'relation'),
        'reading.mode': ('reading.csv', 'mode'), 'work.genre': ('work.csv', 'genre'),
        'work.language': ('work.csv', 'language'), 'document.type': ('document.csv', 'type'),
    }
    for fld, (fn, col) in vocab_fields.items():
        vals = collections.Counter(r[col] for r in rows(os.path.join(CSV, fn)) if r[col])
        have = sum(c for v, c in vals.items() if v in out['v'].get(fld, {}))
        cov(fld, have, sum(vals.values()))
    if au_miss:
        print(f"作者名缺英文 {len(au_miss)} 个：", '、'.join(sorted(au_miss)[:30]))
    if stale:
        print(f"过期译文 {len(stale)} 条（中文已改）：", *stale[:20], sep='\n  ')
    for p in problems[:30]:
        print('问题：', p)

    out['meta'] = {'note': 'Generated by workspace/gen/i18n.py from data/en/*.csv. Do not edit by hand.',
                   'stale': len(stale)}
    if not check_only:
        with open(OUT, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
        print('写出', os.path.relpath(OUT, ROOT), os.path.getsize(OUT), 'bytes')
    return 1 if (check_only and stale) else 0

if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv))
