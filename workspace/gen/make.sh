#!/bin/sh
# 全流程：生成 B–E → 定大传统 → 同步网页数据 → 建库
set -e
cd "$(dirname "$0")"
for e in A B C D E; do python3 $e.py >/dev/null; done
python3 trad.py | tail -1
python3 lit.py
python3 detail.py
python3 note.py
python3 enote.py
python3 stages.py
python3 R.py
python3 errata.py
python3 deep.py
python3 local.py
python3 review.py
python3 litfix.py
python3 fix.py pre
python3 reading.py
python3 blind2.py
python3 region.py
D=/mnt/project-files/史实网络
cp $D/data/A-教父.json $D/page/data/A.json; cp $D/data/B-修道.json $D/page/data/B.json; cp $D/data/C-改革与教权.json $D/page/data/C.json; cp $D/data/D-危机.json $D/page/data/D.json; cp $D/data/E-改革前夜.json $D/page/data/E.json
python3 mapbase.py >/dev/null; python3 geo.py
python3 itin.py
python3 fix.py trk
python3 rename.py
python3 lang.py
python3 r3apply.py
python3 topics.py
python3 build_db.py | tail -3
python3 pack.py
python3 -c "p='/mnt/project-files/史实网络/page/data/img.json';s=open(p).read();open(p,'w').write(s.replace('嘉勒','克拉拉'))"
