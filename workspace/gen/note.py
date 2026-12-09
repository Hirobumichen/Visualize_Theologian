"""思想关系说明：note_*.py 的 K={'a|b':说明} 填入空白的 ideaLinks.n。在 detail.py 之后运行。"""
import json, glob, importlib, os
D = '/mnt/project-files/史实网络/data/'
FILES = ['A-教父.json', 'B-修道.json', 'C-改革与教权.json', 'D-危机.json', 'E-改革前夜.json']
K = {}
for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__) or '.', 'note_*.py'))):
    K.update(importlib.import_module(os.path.basename(m)[:-3]).K)
used = set(); n = 0; tot = 0
for f in FILES:
    x = json.load(open(D + f))
    for l in x['ideaLinks']:
        tot += 1
        k = l['a'][2:] + '|' + l['b'][2:]
        if k in K:
            used.add(k)
            if not l.get('n'): l['n'] = K[k]; n += 1
    json.dump(x, open(D + f, 'w'), ensure_ascii=False, indent=1)
bad = set(K) - used
assert not bad, bad
print('note', n, '; 有说明', sum(1 for f in FILES for l in json.load(open(D + f))['ideaLinks'] if l.get('n')), '/', tot)
