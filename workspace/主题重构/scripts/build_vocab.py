# 由 topics_draft.py 生成主题词表 CSV（topic_domain / topic / topic_relation）
import csv
B='/mnt/project-files/史实网络/主题重构/'
exec(open(B+'topics_draft.py').read())
SCOPE = {
 'TP_method':'主要用于 15–16 世纪人文学者对经院方法的批评；12 世纪辩证法之争归 TP_logic 或 TP_faithreason。',
 'TP_exitus':'“exitus–reditus”是现代学者概括托马斯《神学大全》结构的用语；早期用于新柏拉图式的流出与复归图式时写原话。',
 'TP_sonorigin':'“同质”“相似本质”等是 4 世纪才定型的用语；尼西亚以前的作者只记“如何理解圣子”，不要用后来的派别名称给他们归类。',
 'TP_christnatures':'“一性论”是对手的称呼，叙利亚与科普特传统自称米亚菲西派；记录时写原话，派别名放别名。',
 'TP_filioque':'9 世纪佛提乌之前，拉丁作者讲“从父和子”多不针对东方，不要倒推为东西对立。',
 'TP_essenergies':'14 世纪帕拉马斯之争的用语；早期东方作者只可作“相关”，不作“立场”。',
 'TP_hesychasm':'只收 13–15 世纪围绕静修祈祷方法与非受造之光的争论；一般的默观归 TP_contemplation。',
 'TP_immaculate':'12 世纪以后才成为明确问题；此前对马利亚圣洁的议论归 TP_mariology。',
 'TP_justification':'“因信称义”是 16 世纪的提法；中世纪材料只记称义、成义与功德的原话，不要以宗教改革的标准判定“先驱”。',
 'TP_conciliar':'14–15 世纪的理论；早期公会议的权威问题归 TP_tradition 或 TP_papal。',
 'TP_purgatory':'“炼狱”作为名词约在 12 世纪后期定型；此前只记“死后涤罪”“为亡者祈祷”。',
 'TP_universals':'12 世纪的“唯名论”与 14 世纪奥卡姆一派不是同一回事，立场里要写清是哪一种。',
 'TP_reform':'“格列高利改革”是现代史学名称；立场写当时的口号（教会自由、反买卖圣职等）。',
 'TP_poverty':'同 TP_christpoverty 区分：此处是修会与神职的财产实践，那里是关于基督与使徒的教义命题。',
 'TP_christpoverty':'1320 年代若望二十二世与方济会之争的核心命题；一般的贫穷理想归 TP_poverty。',
 'TP_devotio':'“新虔敬”是 14 世纪末起的运动名；早期“效法基督”的说法只作相关。',
 'TP_easternchurch':'用于各东方教会对自身传统的界定，不等于基督论立场本身（那归 TP_christnatures）。',
 'TP_heresy':'记录的是“怎样界定和处置异端”的主张；被指为异端的教义本身归各自主题。',
 'TP_twopowers':'“两剑论”是 11 世纪后的比喻；格拉修斯的“两种权力”可收，但不要把后来的教宗至上论倒推给他。',
 'TP_classical':'“人文主义”是 19 世纪的说法；14–15 世纪写 studia humanitatis。',
 'TP_eucharist':'“变体”一词 12 世纪才出现，1215 年进入会议文献；之前的争论（9 世纪、11 世纪）写原话。',
}
REL = [  # (a, b, 类型)  类型：上位（a 是 b 的上位）/相关；历史派生须有证据，初稿不收
 ('TP_trinity','TP_sonorigin','上位'),('TP_trinity','TP_spirit','上位'),('TP_trinity','TP_filioque','上位'),
 ('TP_christnatures','TP_theotokos','上位'),('TP_christnatures','TP_christwill','上位'),('TP_christnatures','TP_christsoul','上位'),
 ('TP_mariology','TP_immaculate','上位'),('TP_grace','TP_semipel','上位'),('TP_eschatology','TP_joachimism','上位'),('TP_eschatology','TP_apocalypse','相关'),
 ('TP_grace','TP_freewill','相关'),('TP_grace','TP_predest','相关'),('TP_originalsin','TP_grace','相关'),('TP_justification','TP_grace','相关'),
 ('TP_poverty','TP_christpoverty','相关'),('TP_poverty','TP_mendicant','相关'),('TP_property','TP_poverty','相关'),('TP_monasticrule','TP_monreform','相关'),
 ('TP_contemplation','TP_hesychasm','相关'),('TP_essenergies','TP_hesychasm','相关'),('TP_mysticism','TP_discernment','相关'),('TP_divnames','TP_platonism','相关'),
 ('TP_universals','TP_logic','相关'),('TP_aristotle','TP_intellect','相关'),('TP_aristotle','TP_creation','相关'),('TP_faithreason','TP_aristotle','相关'),
 ('TP_papal','TP_conciliar','相关'),('TP_papal','TP_twopowers','相关'),('TP_twopowers','TP_investiture','上位'),('TP_twopowers','TP_empire','相关'),
 ('TP_penance','TP_indulgence','相关'),('TP_penance','TP_purgatory','相关'),('TP_sacvalidity','TP_ordination','相关'),('TP_eucharist','TP_communion','相关'),
 ('TP_bibletext','TP_vernacular','相关'),('TP_senses','TP_alexantioch','上位'),('TP_heresy','TP_tolerance','相关'),('TP_mission','TP_tolerance','相关'),
 ('TP_churchdef','TP_predest','相关'),('TP_godexist','TP_faithreason','相关'),('TP_incarnmotive','TP_atonement','相关'),('TP_willintellect','TP_freewill','相关'),('TP_exitus','TP_apokatastasis','相关'),('TP_exitus','TP_creation','相关'),('TP_evil','TP_creation','相关'),('TP_apologetics','TP_classical','相关'),('TP_method','TP_logic','相关'),('TP_method','TP_faithreason','相关'),('TP_sacredspace','TP_icons','相关'),('TP_holyland','TP_senses','相关'),('TP_religionpolity','TP_twopowers','相关'),('TP_ordeal','TP_canonlaw','相关'),('TP_translation','TP_bibletext','相关'),('TP_translation','TP_vernacular','相关'),
]
ids={t[0] for t in T}
assert all(a in ids and b in ids for a,b,_ in REL)
w=lambda fn,rows,h: csv.writer(open(B+fn,'w',newline='',encoding='utf-8-sig')).writerows([h]+rows)
w('topic_domain.csv',[list(d) for d in DOMAINS],['domain_id','name_zh','name_en'])
w('topic.csv',[[t[0],t[1],t[2],t[3],t[4],t[5],t[6],SCOPE.get(t[0],'')] for t in T],
  ['topic_id','name_zh','name_en','name_original','domain_id','aliases','description','scope_note'])
w('topic_relation.csv',[['TR%03d'%(i+1),a,b,r,'','初稿'] for i,(a,b,r) in enumerate(REL)],['rel_id','topic_a','topic_b','rel_type','evidence_id','status'])
print(len(T),'topics',len(REL),'relations')
