"""事件关系说明：enote_*.py 的 K={'事件a|事件b':说明} 填入空白的 eventLinks.n。在 note.py 之后运行。"""
import json, glob, importlib, os
D = '/mnt/project-files/史实网络/data/'
FILES = ['A-教父.json', 'B-修道.json', 'C-改革与教权.json', 'D-危机.json', 'E-改革前夜.json']
K = {}
for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.', 'enote_*.py'))):
    K.update(importlib.import_module(os.path.basename(m)[:-3]).K)
used = set(); n = 0; tot = 0; has = 0
for f in FILES:
    x = json.load(open(D + f))
    for l in x['eventLinks']:
        tot += 1; k = l['a'] + '|' + l['b']
        if k in K:
            used.add(k)
            if not l.get('n'): l['n'] = K[k]; n += 1
        has += bool(l.get('n'))
    json.dump(x, open(D + f, 'w'), ensure_ascii=False, indent=1)
bad = set(K) - used
assert not bad, bad
print('enote', n, '; 有说明', has, '/', tot)
