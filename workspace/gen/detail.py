"""事件详述：detail_*.py 的 D={事件id:详述} 写入各时代 JSON 的 d 字段。在 lit.py 之后运行。"""
import json, glob, importlib, os
D = '/mnt/project-files/史实网络/data/'
FILES = ['A-教父.json', 'B-修道.json', 'C-改革与教权.json', 'D-危机.json', 'E-改革前夜.json']
ALL = {}
for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.', 'detail_*.py'))):
    ALL.update(importlib.import_module(os.path.basename(m)[:-3]).D)
n = 0; ids = set()
for f in FILES:
    x = json.load(open(D + f))
    for e in x['events']:
        ids.add(e['id'])
        if e['id'] in ALL: e['d'] = ALL[e['id']]; n += 1
    json.dump(x, open(D + f, 'w'), ensure_ascii=False, indent=1)
bad = set(ALL) - ids
assert not bad, bad
print('detail', n, '/', len(ids))
