"""给每位人物、每个事件定一个地区（reg）。人物已有 reg 的（地方教会新人）不动；其余按主要活动地的第一个地名的坐标判断。"""
import json
from places import P
D='/mnt/project-files/史实网络/'
ERA=['A-教父','B-修道','C-改革与教权','D-危机','E-改革前夜']
REGS=['不列颠与爱尔兰','高卢与法兰西','伊比利亚','意大利','德意志与低地','斯堪的纳维亚','中东欧与波罗的海','罗斯','巴尔干','君士坦丁堡与小亚细亚','高加索','叙利亚与巴勒斯坦','埃及','努比亚与埃塞俄比亚','北非','美索不达米亚与波斯','中亚印度与中国']
def reg(la,lo):
    if lo>=63 or (lo>=52 and la>=38 and la<47):return '中亚印度与中国'
    if lo<-11 and la>62:return '斯堪的纳维亚'
    if la>49.8 and -11<lo<1.8:return '不列颠与爱尔兰'
    if la>=60 and lo<32:return '斯堪的纳维亚'
    if lo>=28 and la>=46.5:return '罗斯'
    if la>54.5 and 20<=lo<28:return '中东欧与波罗的海'
    if la>54.5 and lo<20:return '斯堪的纳维亚'
    if 38.3<la<44 and 40.2<lo<50.5:return '高加索'
    if la<22 and 20<lo<43.5:return '努比亚与埃塞俄比亚'
    if 22<=la<31.7 and 25<=lo<35:return '埃及'
    if 29<la<37.5 and 34<=lo<40.5:return '叙利亚与巴勒斯坦'
    if lo>=40.5 and la<40:return '美索不达米亚与波斯'
    if 35.8<la<42.3 and 26<=lo<40.5 and not(lo<28.5 and la>40.5):return '君士坦丁堡与小亚细亚'
    if 34.5<la<35.8 and 32<lo<34.7:return '君士坦丁堡与小亚细亚'
    if lo<25 and 20<la<37.4 and not(la>36.5 and 12.2<lo<15.7) and not(35.7<la<36.2 and 14<lo<14.7) and not(lo<-1 and la>35.9) and not(lo>18 and la>34.5):return '北非'
    if 36.4<la<47.1 and 6.6<lo<13.9+(45.5-la)*0.93:return '意大利'
    if lo>12 and 35.7<la<38.5 and lo<16:return '意大利'
    if lo<25 and 20<la<37.5 and not(lo<-1 and la>35.9) and not(lo>18 and la>34.5):return '北非'
    if la<42.9 or (la<43.8 and lo<-1.8):
        if lo<3.4:return '伊比利亚'
    if 34.5<la<45.8 and 19.5<=lo<29:return '巴尔干'
    if 34.5<la<42.3 and lo>=19:return '巴尔干'
    if 42.3<la<46.6 and 13.5<lo<19.5:return '中东欧与波罗的海'
    if la<51.1 and lo<(7.5 if la<48.6 else 6.3) and not(la>49.5 and lo>2.5):return '高卢与法兰西'
    if (48.5<la<51.2 and 12.1<lo<19) or (la>49 and lo>14.6) or (45.7<la<48.6 and lo>16.6):return '中东欧与波罗的海'
    return '德意志与低地'
def of(place):
    for nm in (place or '').split('/'):
        nm=nm.strip()
        if nm in P:return reg(P[nm][0],P[nm][1])
    return '多地'
if __name__=='__main__':
    X={e:json.load(open(D+'data/'+e+'.json')) for e in ERA}
    import collections;c=collections.Counter()
    for e in ERA:
        for t in X[e]['thinkers']:
            if t.get('reg') not in REGS:t['reg']=of(t['place'])
            c[t['reg']]+=1
        for v in X[e]['events']:
            if v.get('reg') not in REGS:v['reg']=of(v['place'])
        json.dump(X[e],open(D+'data/'+e+'.json','w'),ensure_ascii=False,indent=1)
    print('region',dict(c))
