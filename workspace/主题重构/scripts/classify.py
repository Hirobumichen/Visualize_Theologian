# 第二、三阶段：旧关系初步分类 + 自由文字主题映射。结果只是工作起点，不是史学判断。
import json, csv, re, collections, os
B = '/mnt/project-files/史实网络/主题重构/'
exec(open(B+'topics_draft.py').read())
L = json.load(open(B+'legacy_idea_link.json'))
PERS = {'师承','祝圣','庇护','委托','提拔','派遣','赞助','合作','盟友','决裂','兄弟/师承','友人','同道','舅甥/师承','同僚','兄弟/同工','求认可','先庇护后追究','恩主','授权','父子','背弃','转投','通信争论'}
IDEA = {'影响','继承','批判','吸收','先继承后批判','内部批判','隐性批判','误读','被引用','被审视','传播','重新诠释','思想影响','激进发挥','被误用','被评论'}
TEXT = {'被传记','被翻译','记述'}
UND = {'关联','支持','论敌','对照','先例','同情','同时代并行','被攻击','被归罪','放弃'}
# 旧类型 → 候选 relation_type（仅候选）
RT = {'继承':'继承','影响':'接受未明','思想影响':'接受未明','吸收':'发展','批判':'批判','内部批判':'批判','隐性批判':'批判',
      '先继承后批判':'继承+批判','被引用':'援引','传播':'接受未明','重新诠释':'发展','激进发挥':'发展','误读':'接受未明','被误用':'接受未明','被评论':'援引','被审视':'援引'}
TAG = {'误读':'疑似误读','被误用':'疑似误读','重新诠释':'重新诠释','激进发挥':'重新诠释'}
# 补充关键词 → 主题
EXTRA = {'释经':'TP_senses','寓意':'TP_senses','圣子从属':'TP_sonorigin','阿里乌':'TP_sonorigin','亚略':'TP_sonorigin','尼西亚':'TP_sonorigin','同质':'TP_sonorigin',
 '护教':None,'恩典':'TP_grace','自由意志':'TP_freewill','原罪':'TP_originalsin','预定':'TP_predest','称义':'TP_justification','佩拉纠':'TP_grace','白拉奇':'TP_grace',
 '三一':'TP_trinity','三位一体':'TP_trinity','圣灵':'TP_spirit','和子':'TP_filioque','圣餐':'TP_eucharist','圣体':'TP_eucharist','变体':'TP_eucharist',
 '圣像':'TP_icons','毁像':'TP_icons','一性':'TP_christnatures','二性':'TP_christnatures','基督论':'TP_christnatures','聂斯多':'TP_theotokos','一志':'TP_christwill',
 '贫穷':'TP_poverty','托钵':'TP_mendicant','修道':'TP_monasticrule','会规':'TP_monasticrule','隐修':'TP_eremitic','沙漠':'TP_eremitic','修院改革':'TP_monreform','克吕尼':'TP_monreform','熙笃':'TP_monreform',
 '静修':'TP_hesychasm','神秘':'TP_mysticism','神视':'TP_mysticism','默观':'TP_contemplation','灵修':'TP_contemplation','新虔敬':'TP_devotio','效法基督':'TP_devotio',
 '共相':'TP_universals','唯名':'TP_universals','亚里士多德':'TP_aristotle','柏拉图':'TP_platonism','狄奥尼修斯':'TP_platonism','逻辑':'TP_logic','辩证':'TP_logic','理智':'TP_intellect','阿威罗伊':'TP_aristotle',
 '本体论':'TP_godexist','光照':'TP_illumination','意志':'TP_willintellect','人文':'TP_classical','古典':'TP_classical','大学':'TP_education','学校':'TP_education','史学':'TP_history','编年':'TP_history','教会史':'TP_history',
 '教宗':'TP_papal','教皇':'TP_papal','首席':'TP_papal','公会议':'TP_conciliar','会议至上':'TP_conciliar','异端':'TP_heresy','宗教裁判':'TP_heresy','裁判所':'TP_heresy','主教':'TP_episcopate','都主教':'TP_episcopate','教省':'TP_episcopate',
 '改革':'TP_reform','格列高利改革':'TP_reform','封圣':'TP_saints','圣髑':'TP_saints','圣徒':'TP_saints','传教':'TP_mission','皈依':'TP_mission','分裂':'TP_schism','合一':'TP_schism',
 '教会法':'TP_canonlaw','教令':'TP_canonlaw','法学':'TP_canonlaw','叙任':'TP_investiture','两剑':'TP_twopowers','教权':'TP_twopowers','王权':'TP_twopowers','帝国':'TP_empire','皇帝':'TP_empire',
 '十字军':'TP_justwar','战争':'TP_justwar','统治权':'TP_property','高利':'TP_usury','补赎':'TP_penance','告解':'TP_penance','赎罪券':'TP_indulgence','洗礼':'TP_baptism','多纳图':'TP_sacvalidity',
 '独身':'TP_ordination','买卖圣职':'TP_ordination','婚姻':'TP_marriage','礼仪':'TP_liturgy','复活节':'TP_liturgy','讲道':'TP_pastoral','牧灵':'TP_pastoral','牧职':'TP_pastoral',
 '末世':'TP_eschatology','千禧':'TP_eschatology','敌基督':'TP_eschatology','焦阿基诺':'TP_joachimism','约阿希姆':'TP_joachimism','炼狱':'TP_purgatory','复归':'TP_apokatastasis','神化':'TP_deification',
 '无染':'TP_immaculate','圣母':'TP_mariology','马利亚':'TP_mariology','补赎论':'TP_atonement','神何以成人':'TP_incarnmotive','道成肉身':'TP_incarnmotive','俗语':'TP_vernacular','翻译圣经':'TP_vernacular','武加大':'TP_bibletext','希伯来':'TP_bibletext',
 '犹太':'TP_jewish','伊斯兰':'TP_islam','古兰':'TP_islam','穆罕默德':'TP_islam','启示录':'TP_apocalypse','否定神学':'TP_divnames','神名':'TP_divnames','能量':'TP_essenergies','帕拉马斯':'TP_essenergies',
 '世界永恒':'TP_creation','创造':'TP_creation','创世':'TP_creation','预知':'TP_providence','神意':'TP_providence','灵魂':'TP_soul','教会论':'TP_churchdef','平信徒':'TP_lay','贝居安':'TP_lay','女性':'TP_women',
 '苦修':'TP_asceticism','贞洁':'TP_sexuality','童贞':'TP_sexuality','巫术':'TP_magic','占星':'TP_magic','魔法':'TP_magic','宇宙':'TP_natphil','自然哲学':'TP_natphil','教父权威':'TP_tradition','唯独圣经':'TP_tradition',
 '高卢':'TP_nationalchurch','国事诏书':'TP_nationalchurch','什一':'TP_churchproperty','教产':'TP_churchproperty','济贫':'TP_poor','慈善':'TP_poor','德性':'TP_virtue','宽容':'TP_tolerance'}
EXTRA2 = {'受生':'TP_sonorigin','是否有开始':'TP_sonorigin','西尔米乌姆':'TP_sonorigin','本质不同':'TP_sonorigin','撒伯里乌':'TP_trinity','三神论':'TP_trinity','认识神的本质':'TP_essenergies',
 '未被承受':'TP_christsoul','善的缺乏':'TP_creation','内省上升':'TP_contemplation','上升':'TP_contemplation','驳基督徒':'TP_classical','驳尤利安':'TP_classical','胜利女神':'TP_twopowers',
 '混合体':'TP_churchdef','圣事效力':'TP_sacvalidity','施行者':'TP_sacvalidity','修订圣经':'TP_bibletext','译经':'TP_bibletext','罗马书 5:12':'TP_originalsin','反异教':'TP_history',
 '处死':'TP_tolerance','两性':'TP_christnatures','上帝之母':'TP_theotokos','十二绝罚':'TP_christnatures','一个本性':'TP_christnatures','米亚菲西':'TP_christnatures','罗马首座':'TP_papal',
 '宗教政策':'TP_twopowers','马丁崇拜':'TP_saints','殉道者崇拜':'TP_saints','圣人敬礼':'TP_saints','守贞':'TP_sexuality','教阶':'TP_episcopate','景教':'TP_easternchurch','也里可温':'TP_easternchurch',
 '马拉巴尔':'TP_easternchurch','科普特':'TP_easternchurch','叙利亚语':'TP_easternchurch','格言集':'TP_classical','约伯记道德论':'TP_senses','道德论':'TP_senses','惠特比':'TP_liturgy','计时':'TP_liturgy',
 '649 拉特兰':'TP_christwill','787 会议':'TP_icons','加洛林书':'TP_icons','废黜':'TP_twopowers','戈特沙尔克':'TP_predest','拉特兰努斯':'TP_eucharist','爱留根纳':'TP_eucharist','1054':'TP_schism',
 '先知':'TP_mysticism','教规':'TP_canonlaw','教区法令':'TP_pastoral','牧养':'TP_pastoral','重婚':'TP_marriage','信仰寻求理解':'TP_faithreason','问题方法':'TP_logic','双城':'TP_history','历史神学':'TP_history',
 '语录注':'TP_education','伦理学':'TP_aristotle','清贫':'TP_poverty','向穆斯林':'TP_islam','巴塞罗那辩论':'TP_jewish','塔木德':'TP_jewish','辞位':'TP_papal','检举':'TP_heresy','拟人':'TP_natphil',
 '教会自由':'TP_twopowers','形式唯一':'TP_soul','虔修':'TP_devotio','修院产业':'TP_churchproperty','拉特兰会议':'TP_reform','鲍格米勒':'TP_heresy','圣职纪律':'TP_ordination','圣殿骑士':'TP_heresy',
 '真福直观':'TP_beatific','辨别神灵':'TP_discernment','安全通行证':'TP_heresy','献土':'TP_twopowers','裁判手册':'TP_heresy','异教徒权利':'TP_salvoutside','信仰与理性':'TP_faithreason',
 '神圣单纯':'TP_simplicity','单纯':'TP_simplicity','补赎说':'TP_atonement','救赎':'TP_atonement','因信':'TP_justification','功德':'TP_justification','半佩拉纠':'TP_semipel','奥朗日':'TP_semipel','马赛':'TP_semipel',
 '圣杯':'TP_communion','同领':'TP_communion','重洗':'TP_baptism','预定者':'TP_churchdef','王权神授':'TP_kingship','涂油':'TP_kingship','同意':'TP_constitutional','代表':'TP_constitutional','绝对能力':'TP_potentia',
 '谎':'TP_lying','起誓':'TP_lying','誓言':'TP_lying','强迫':'TP_tolerance','正典':'TP_canon','次经':'TP_canon','安提阿学派':'TP_alexantioch','字面':'TP_senses','光的形而上学':'TP_natphil','无限':'TP_natphil'}
EXTRA2.update({'神圣之光':'TP_essenergies','共同生活':'TP_devotio','威克里夫派':'TP_heresy','罗拉德派':'TP_heresy','瓦勒度派':'TP_heresy','卡特里派':'TP_heresy','塔博尔派':'TP_heresy','斯特里戈尔尼克':'TP_heresy',
 '巡视':'TP_pastoral','新约文本':'TP_bibletext','诗篇注':'TP_senses','内心祈祷':'TP_contemplation','共住制':'TP_eremitic','修院规章':'TP_monasticrule','女修院典章':'TP_monasticrule','论首要原理':'TP_apokatastasis',
 '新奇教义':'TP_heresy','流溢的神性之光':'TP_mysticism','神之友':'TP_mysticism','内在敬虔':'TP_devotio','驳经院神学':'TP_faithreason','经院神学':'TP_logic','安息日':'TP_liturgy','协和诸说':'TP_platonism',
 '分界诏书':'TP_mission','为改宗者辩护':'TP_mission','忏悔':'TP_penance','教理':'TP_pastoral','玫瑰传奇':'TP_women','名媛传':'TP_women','驳奥卡姆':'TP_universals','柳利学说':'TP_logic','手抄优于印刷':'TP_education'})
for k, v in EXTRA2.items(): EXTRA.setdefault(k, v)
KW = {}
for t in T:
    for w in [t[1]] + [a for a in t[5].split('｜') if a]:
        if len(w) >= 2: KW[w] = t[0]
for k, v in EXTRA.items():
    if v: KW.setdefault(k, v)
KWS = sorted(KW, key=len, reverse=True)
def topics(text):
    found, s = [], text or ''
    for w in KWS:
        if w in s:
            if KW[w] not in found: found.append(KW[w])
            s = s.replace(w, '　')
    return found
out, st = [], collections.Counter()
for r in L:
    rel, tx = r['relation'], r['topic_text'] or ''
    tps = topics(tx) + [x for x in topics(r['note']) if x not in topics(tx)][:0]
    if rel in PERS: cat = '混合' if tps and rel in ('师承','通信争论','决裂') else '人际'
    elif rel in IDEA: cat = '思想'
    elif rel in TEXT: cat = '文本（先查著作与阅读系统）'
    else: cat = '无法自动确定'
    nt = topics(r['note']) if not tps else []
    o = dict(legacy_id=r['legacy_id'], era=r['era'], source=r['source'], target=r['target'], relation=rel, topic_text=tx,
             category_candidate=cat, topic_candidates='｜'.join(tps), topic_from_note='｜'.join(nt),
             relation_type_candidate=RT.get(rel, '' if cat=='人际' else '待定'), tag_candidate=TAG.get(rel,''),
             split_candidate='是' if len(tps) > 1 and cat != '人际' else '', note=r['note'])
    out.append(o); st[cat] += 1
json.dump(out, open(B+'stage2_classify.json','w'), ensure_ascii=False, indent=0)
with open(B+'stage2_classify.csv','w',newline='',encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
wt = sum(1 for o in out if o['topic_text']); mp = sum(1 for o in out if o['topic_text'] and o['topic_candidates'])
um = collections.Counter(o['topic_text'] for o in out if o['topic_text'] and not o['topic_candidates'])
tc = collections.Counter(t for o in out for t in o['topic_candidates'].split('｜') if t)
print(st); print('有主题文字', wt, '已映射', mp, '拆分候选', sum(1 for o in out if o['split_candidate']))
print('未用主题', [t[0] for t in T if t[0] not in tc])
print('未映射样例', len(um)); print('、'.join(list(um)[:200]))
