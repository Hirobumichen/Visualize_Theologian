# 深化-边界1 结果（2026-12-09）。只改主题边界与立场归属，不新增立场、思想线、证据；未改任何立场文字。
# 以判断为主，未联网补证。facet 均取本主题 facets 或“核心问题”；also_topics 均为词表已有主题。
STRANDS = []
POSITIONS = []
EVIDENCE = []
LINKS = []
REVISE = []
DROP_EVIDENCE = []
DROP_LINKS = []
NEWTOPIC = []
BOUNDARY = {
 "topics": {
  "TP_trinity": {
   "core_question": "父、子、灵既是一神，又凭什么区分为三位？",
   "facets": [
    "信经式认信与跨语言表述",
    "对三一信仰的外部否定"
   ],
   "boundary_note": "只收回答“一与三怎样同时成立”的主张，包括本质与位格的用语、关系、合一的构成。子与父的关系归 TP_sonorigin，圣灵的神性归 TP_spirit，圣灵从谁发出归 TP_filioque；“神的属性是否与本质同一”归 TP_simplicity。只复述信经而不讨论一与三如何成立的，归“信经式认信与跨语言表述”。"
  },
  "TP_sonorigin": {
   "core_question": "子与父是什么关系：子是永恒受生还是有开端，与父本质相同、相似还是不同？",
   "facets": [
    "尼西亚用语的接受与诠释"
   ],
   "boundary_note": "尼西亚以前的作者只写他怎样理解子的受生与地位，不套“同质派”“相似派”等后来的派别名。三位如何为一归 TP_trinity；基督的神人二性（道成肉身以后）归 TP_christnatures。"
  },
  "TP_spirit": {
   "core_question": "圣灵是否与父、子同为神，应否同受敬拜？",
   "facets": [],
   "boundary_note": "圣灵从父发出还是从父和子发出归 TP_filioque；圣灵在信徒中的工作归 TP_grace 或 TP_deification。"
  },
  "TP_filioque": {
   "core_question": "圣灵是只从父发出，还是从父和子（或经由子）发出？",
   "facets": [
    "信经能否增添“和子”",
    "“经由子”与“和子”能否调和"
   ],
   "boundary_note": "只收对发出问题本身和信经增添问题的主张。以和子句为条件的东西教会合一谈判，主张重点在合一条件的，归 TP_schism，并在 also_topics 中加 TP_filioque。9 世纪以前的拉丁“从父和子”不要写成针对东方。"
  },
  "TP_essenergies": {
   "core_question": "神的本质与能量是否有实在区分，人所分有、所见的光是不是非受造的神？",
   "facets": [
    "静修之争中的阵营与庇护"
   ],
   "boundary_note": "14 世纪帕拉马斯之争的问题。静修祈祷的方法与身体姿势归 TP_hesychasm；早期东方教父“由作为认识神”的说法归 TP_divnames，只作相关。只能证明某人站在哪一派、不能复述其论证的，归“静修之争中的阵营与庇护”。"
  },
  "TP_divnames": {
   "core_question": "人的名称与概念能否言说神的本质？肯定与否定的言说各有什么地位？",
   "facets": [],
   "boundary_note": "神的属性彼此及与本质是否有别归 TP_simplicity；能否证明神存在归 TP_godexist；14 世纪本质与能量之分归 TP_essenergies。"
  },
  "TP_godexist": {
   "core_question": "能否单凭理性证明神存在？若能，从什么出发证明？",
   "facets": [],
   "boundary_note": "信仰与理性的一般关系归 TP_faithreason；论证中关于神的本质只是“存在本身”的部分，可在 also_topics 中加 TP_simplicity。"
  },
  "TP_simplicity": {
   "core_question": "神的诸属性与神的本质是否同一，彼此有没有实在的区别？",
   "facets": [],
   "boundary_note": "三位之间的区别归 TP_trinity；帕拉马斯的本质与能量之分归 TP_essenergies；人能否用名称言说神归 TP_divnames。本主题暂无以它为主主题的立场，相关立场以 also_topics 挂入。"
  },
  "TP_providence": {
   "core_question": "神的预知与掌管怎样与世界的偶然、人的自由并存？",
   "facets": [
    "神意及于何处"
   ],
   "boundary_note": "神对个人得救的拣选归 TP_predest；人的意志本身是否自由、能否行善归 TP_freewill 与 TP_grace。"
  },
  "TP_creation": {
   "core_question": "世界有没有时间上的开端？神怎样使世界存在？",
   "facets": [
    "世界有始能否证明",
    "可见世界是否出于另一造物者"
   ],
   "boundary_note": "万物出于神又归于神的整体图式归 TP_exitus；恶的来源归 TP_evil；自然哲学中的宇宙结构归 TP_natphil。"
  },
  "TP_potentia": {
   "core_question": "神能做的事与神实际定下的秩序是否有别？神的能力受不受已发生之事与矛盾的限制？",
   "facets": [],
   "boundary_note": "“绝对能力／规定能力”的术语 13 世纪才定型；此前的作者（如达米亚尼）只写他讨论的具体问题，不套术语。"
  },
  "TP_evil": {
   "core_question": "恶是否实有？若不是实体，它从何而来？",
   "facets": [],
   "boundary_note": "原罪的传递归 TP_originalsin；恶能否被神预定归 TP_predest；把可见世界归于恶的造物者的二元论，主主题归 TP_creation，同时挂本主题。"
  },
  "TP_exitus": {
   "core_question": "万物怎样出于神，又怎样回归于神？",
   "facets": [],
   "boundary_note": "“exitus–reditus”是现代概括；早期新柏拉图式的流出与复归写原话。万物最终是否全部得救归 TP_apokatastasis；世界有无开端归 TP_creation。本主题暂无以它为主主题的立场。"
  },
  "TP_papal": {
   "core_question": "罗马主教对整个教会有什么权力，这权力从何而来？",
   "facets": [
    "教宗权力的界限与纠正",
    "教宗的产生与去职",
    "教宗与公会议的上下",
    "对俗世与非信徒的权力"
   ],
   "boundary_note": "公会议是否高于教宗，主张以会议为主语的归 TP_conciliar，以教宗为主语、禁止上诉于会议的留在本主题“教宗与公会议的上下”并挂 TP_conciliar。教权与王权的一般关系归 TP_twopowers；叙任权归 TP_investiture。"
  },
  "TP_conciliar": {
   "core_question": "公会议的权威是否高于教宗？",
   "facets": [
    "谁有权召集、解散公会议"
   ],
   "boundary_note": "14–15 世纪的问题。早期公会议的权威归 TP_tradition；为东西合一召开会议的主张归 TP_schism；同意与代表的政治理论归 TP_constitutional。"
  },
  "TP_churchdef": {
   "core_question": "教会是什么：有圣职统属的可见团体，还是预定者、圣徒的团体？",
   "facets": [
    "教会的普世性与列族合一"
   ],
   "boundary_note": "谁属于教会、教会外能否得救归 TP_salvoutside；预定论本身归 TP_predest；教会的首领问题同时挂 TP_papal。"
  },
  "TP_schism": {
   "core_question": "教会合一以什么为条件？离开合一的人及其所行之事处于什么地位？",
   "facets": [
    "东西教会合一的条件与途径",
    "分裂者所行祝圣与职位的效力"
   ],
   "boundary_note": "圣事是否因施行者不配而失效的一般问题归 TP_sacvalidity；和子句本身归 TP_filioque；教宗首席本身归 TP_papal。"
  },
  "TP_heresy": {
   "core_question": "什么算异端，应由谁、用什么手段处置？",
   "facets": [
    "认定异端的标准与程序",
    "刑罚、强制与世俗权力",
    "以讲道和榜样劝回"
   ],
   "boundary_note": "被指为异端的教义本身归各自主题；宗教宽容与强制的一般原则（不限于异端，如对异教徒、犹太人）归 TP_tolerance。"
  },
  "TP_episcopate": {
   "core_question": "主教怎样产生？主教与都主教、牧首、修院之间是什么统属关系？",
   "facets": [
    "主教的选立",
    "都主教与教省的统属",
    "修院与主教管辖"
   ],
   "boundary_note": "罗马主教的普世权力归 TP_papal；修会内部规章归 TP_monasticrule；叙任权之争归 TP_investiture。"
  },
  "TP_reform": {
   "core_question": "教会应改革什么、以什么为标准、由谁来改？",
   "facets": [
    "神职的生活与圣俸",
    "改革的途径与发起者"
   ],
   "boundary_note": "修院内部改革归 TP_monreform；教会财产归 TP_churchproperty；会议与教宗孰高归 TP_conciliar。立场写当时的口号，不用“格列高利改革”等现代名称。"
  },
  "TP_lay": {
   "core_question": "不受圣职、不入修会的平信徒，在讲道、读经与追求圣洁上能做到什么？",
   "facets": [
    "平信徒讲道",
    "在俗生活能否成圣",
    "平信徒自发的宗教团体"
   ],
   "boundary_note": "女性的灵性权威归 TP_women；俗语圣经归 TP_vernacular；使徒贫穷运动本身归 TP_poverty。"
  },
  "TP_women": {
   "core_question": "女性能否讲道、写作神学、拥有灵性权威？",
   "facets": [
    "讲道与公开发言",
    "以异象与神命为据的权威",
    "写作与公共论辩"
   ],
   "boundary_note": "神秘经验本身归 TP_mysticism，辨别异象真伪归 TP_discernment；贞洁与婚姻归 TP_sexuality。"
  },
  "TP_saints": {
   "core_question": "怎样认定一个人是圣徒？敬礼圣人与圣髑的界限在哪里？",
   "facets": [
    "圣髑敬礼的正当性",
    "圣德的标志",
    "封圣的权威"
   ],
   "boundary_note": "圣像归 TP_icons；圣所与圣物是否必要归 TP_sacredspace；马利亚归 TP_mariology。"
  },
  "TP_mission": {
   "core_question": "应怎样使异教民族归信？可不可以强迫？",
   "facets": [
    "旧有习俗：改造还是革除",
    "先教导还是先施洗",
    "传教的使命与授权"
   ],
   "boundary_note": "强迫信教的一般原则同时挂 TP_tolerance；对犹太人归 TP_jewish，对穆斯林的认识归 TP_islam；十字军归 TP_justwar。"
  },
  "TP_tradition": {
   "core_question": "信仰的权威标准在哪里：圣经、教父的共识、会议还是教宗？教义能否发展？",
   "facets": [
    "教义能否发展",
    "如何对待教父之间的分歧"
   ],
   "boundary_note": "圣经正典的范围归 TP_canon；释经方法归 TP_senses、TP_rulesexeg；经院辩证法作为方法归 TP_method。"
  },
  "TP_easternchurch": {
   "core_question": "卡尔西顿之后的各东方教会，以什么界定自己传统的来源与正当性？",
   "facets": [
    "与其他教会的分歧性质"
   ],
   "boundary_note": "基督论本身归 TP_christnatures；与罗马的合一谈判归 TP_schism。"
  }
 },
 "positions": {
  "position-1:Q12": {
   "facet": "核心问题"
  },
  "position-1:Q38": {
   "facet": "核心问题"
  },
  "position-1:Q60": {
   "facet": "核心问题"
  },
  "position-1:Q64": {
   "facet": "核心问题"
  },
  "position-2:Q7": {
   "facet": "信经式认信与跨语言表述",
   "also_topics": [
    "TP_sonorigin"
   ]
  },
  "position-2:Q24": {
   "facet": "信经式认信与跨语言表述"
  },
  "position-2:Q39": {
   "facet": "核心问题",
   "also_topics": [
    "TP_platonism"
   ]
  },
  "position-2:Q54": {
   "facet": "信经式认信与跨语言表述",
   "also_topics": [
    "TP_sonorigin",
    "TP_religionpolity"
   ]
  },
  "position-3:Q51": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-4:Q13": {
   "facet": "信经式认信与跨语言表述",
   "also_topics": [
    "TP_translation",
    "TP_easternchurch"
   ]
  },
  "position-4:Q25": {
   "facet": "对三一信仰的外部否定"
  },
  "position-4:Q64": {
   "facet": "核心问题"
  },
  "position-6:Q36": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-1:Q15": {
   "facet": "核心问题"
  },
  "position-1:Q19": {
   "facet": "核心问题"
  },
  "position-1:Q20": {
   "facet": "核心问题"
  },
  "position-1:Q44": {
   "facet": "尼西亚用语的接受与诠释"
  },
  "position-1:Q52": {
   "facet": "核心问题"
  },
  "position-1:Q93": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-2:Q38": {
   "facet": "核心问题",
   "also_topics": [
    "TP_platonism"
   ]
  },
  "position-1:Q11": {
   "facet": "核心问题",
   "also_topics": [
    "TP_liturgy"
   ]
  },
  "position-1:Q61": {
   "facet": "核心问题",
   "also_topics": [
    "TP_trinity"
   ]
  },
  "position-2:Q4": {
   "facet": "核心问题"
  },
  "position-3:Q35": {
   "facet": "核心问题"
  },
  "position-3:Q54": {
   "facet": "核心问题",
   "also_topics": [
    "TP_schism"
   ]
  },
  "position-7:Q33": {
   "facet": "“经由子”与“和子”能否调和",
   "also_topics": [
    "TP_schism"
   ]
  },
  "position-7:Q47": {
   "facet": "核心问题",
   "also_topics": [
    "TP_easternchurch"
   ]
  },
  "position-7:Q53": {
   "facet": "信经能否增添“和子”",
   "also_topics": [
    "TP_schism"
   ]
  },
  "position-8:Q43": {
   "facet": "“经由子”与“和子”能否调和",
   "also_topics": [
    "TP_schism",
    "TP_tradition"
   ]
  },
  "position-10:Q54": {
   "facet": "静修之争中的阵营与庇护",
   "also_topics": [
    "TP_hesychasm"
   ]
  },
  "position-7:Q22": {
   "facet": "核心问题",
   "also_topics": [
    "TP_hesychasm"
   ]
  },
  "position-8:Q30": {
   "facet": "核心问题"
  },
  "position-9:Q46": {
   "facet": "核心问题"
  },
  "position-9:Q48": {
   "facet": "静修之争中的阵营与庇护"
  },
  "position-1:Q13": {
   "facet": "核心问题",
   "also_topics": [
    "TP_essenergies"
   ]
  },
  "position-1:Q80": {
   "facet": "核心问题"
  },
  "position-1:Q94": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-2:Q31": {
   "facet": "核心问题",
   "also_topics": [
    "TP_platonism"
   ]
  },
  "position-3:Q34": {
   "facet": "核心问题",
   "also_topics": [
    "TP_exitus"
   ]
  },
  "position-5:Q28": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-7:Q13": {
   "facet": "核心问题"
  },
  "position-4:Q38": {
   "facet": "核心问题",
   "also_topics": [
    "TP_faithreason"
   ]
  },
  "position-5:Q8": {
   "facet": "核心问题",
   "also_topics": [
    "TP_faithreason"
   ]
  },
  "position-5:Q25": {
   "facet": "核心问题",
   "also_topics": [
    "TP_simplicity"
   ]
  },
  "position-1:Q40": {
   "facet": "核心问题",
   "also_topics": [
    "TP_freewill"
   ]
  },
  "position-5:Q30": {
   "facet": "神意及于何处"
  },
  "position-8:Q12": {
   "facet": "核心问题",
   "also_topics": [
    "TP_freewill",
    "TP_predest"
   ]
  },
  "position-9:Q7": {
   "facet": "核心问题",
   "also_topics": [
    "TP_freewill",
    "TP_grace"
   ]
  },
  "position-2:Q30": {
   "facet": "核心问题",
   "also_topics": [
    "TP_platonism"
   ]
  },
  "position-4:Q40": {
   "facet": "世界有始能否证明",
   "also_topics": [
    "TP_faithreason",
    "TP_aristotle"
   ]
  },
  "position-4:Q52": {
   "facet": "世界有始能否证明",
   "also_topics": [
    "TP_aristotle"
   ]
  },
  "position-5:Q24": {
   "facet": "核心问题",
   "also_topics": [
    "TP_aristotle"
   ]
  },
  "position-5:Q26": {
   "facet": "核心问题"
  },
  "position-5:Q29": {
   "facet": "世界有始能否证明",
   "also_topics": [
    "TP_faithreason"
   ]
  },
  "position-6:Q29": {
   "facet": "核心问题",
   "also_topics": [
    "TP_aristotle"
   ]
  },
  "position-9:Q64": {
   "facet": "可见世界是否出于另一造物者",
   "also_topics": [
    "TP_evil"
   ]
  },
  "position-3:Q39": {
   "facet": "核心问题"
  },
  "position-1:Q9": {
   "facet": "核心问题"
  },
  "position-1:Q41": {
   "facet": "核心问题"
  },
  "position-1:Q82": {
   "facet": "核心问题"
  },
  "position-2:Q29": {
   "facet": "核心问题",
   "also_topics": [
    "TP_platonism"
   ]
  },
  "position-3:Q32": {
   "facet": "核心问题",
   "also_topics": [
    "TP_predest"
   ]
  },
  "position-1:Q54": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-10:Q21": {
   "facet": "教宗与公会议的上下",
   "also_topics": [
    "TP_conciliar"
   ]
  },
  "position-10:Q35": {
   "facet": "核心问题"
  },
  "position-10:Q39": {
   "facet": "对俗世与非信徒的权力",
   "also_topics": [
    "TP_mission"
   ]
  },
  "position-2:Q17": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-3:Q9": {
   "facet": "教宗权力的界限与纠正"
  },
  "position-3:Q13": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-3:Q17": {
   "facet": "核心问题",
   "also_topics": [
    "TP_liturgy"
   ]
  },
  "position-3:Q50": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-4:Q35": {
   "facet": "教宗权力的界限与纠正"
  },
  "position-4:Q57": {
   "facet": "核心问题",
   "also_topics": [
    "TP_twopowers"
   ]
  },
  "position-5:Q16": {
   "facet": "教宗权力的界限与纠正",
   "also_topics": [
    "TP_churchproperty"
   ]
  },
  "position-5:Q47": {
   "facet": "教宗的产生与去职",
   "also_topics": [
    "TP_schism"
   ]
  },
  "position-5:Q56": {
   "facet": "对俗世与非信徒的权力",
   "also_topics": [
    "TP_mission",
    "TP_tolerance"
   ]
  },
  "position-5:Q65": {
   "facet": "核心问题",
   "also_topics": [
    "TP_easternchurch"
   ]
  },
  "position-6:Q16": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-7:Q4": {
   "facet": "教宗权力的界限与纠正",
   "also_topics": [
    "TP_churchdef"
   ]
  },
  "position-7:Q38": {
   "facet": "教宗权力的界限与纠正",
   "also_topics": [
    "TP_reform",
    "TP_women"
   ]
  },
  "position-8:Q7": {
   "facet": "核心问题",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-8:Q27": {
   "facet": "教宗与公会议的上下",
   "also_topics": [
    "TP_conciliar"
   ]
  },
  "position-8:Q37": {
   "facet": "教宗的产生与去职"
  },
  "position-8:Q64": {
   "facet": "教宗与公会议的上下",
   "also_topics": [
    "TP_conciliar"
   ]
  },
  "position-10:Q20": {
   "facet": "核心问题"
  },
  "position-7:Q12": {
   "facet": "核心问题",
   "also_topics": [
    "TP_constitutional"
   ]
  },
  "position-7:Q26": {
   "facet": "核心问题",
   "also_topics": [
    "TP_churchdef"
   ]
  },
  "position-8:Q8": {
   "facet": "谁有权召集、解散公会议",
   "also_topics": [
    "TP_twopowers",
    "TP_constitutional"
   ]
  },
  "position-8:Q42": {
   "facet": "核心问题",
   "also_topics": [
    "TP_papal"
   ]
  },
  "position-9:Q9": {
   "facet": "核心问题",
   "also_topics": [
    "TP_schism"
   ]
  },
  "position-9:Q12": {
   "facet": "核心问题"
  },
  "position-2:Q34": {
   "facet": "核心问题",
   "also_topics": [
    "TP_rulesexeg"
   ]
  },
  "position-2:Q53": {
   "facet": "教会的普世性与列族合一",
   "also_topics": [
    "TP_mission"
   ]
  },
  "position-7:Q3": {
   "facet": "核心问题",
   "also_topics": [
    "TP_predest",
    "TP_papal"
   ]
  },
  "position-7:Q8": {
   "facet": "核心问题",
   "also_topics": [
    "TP_predest",
    "TP_papal"
   ]
  },
  "position-9:Q39": {
   "facet": "核心问题"
  },
  "position-1:Q55": {
   "facet": "核心问题",
   "also_topics": [
    "TP_salvoutside",
    "TP_churchdef"
   ]
  },
  "position-10:Q55": {
   "facet": "东西教会合一的条件与途径"
  },
  "position-5:Q48": {
   "facet": "分裂者所行祝圣与职位的效力",
   "also_topics": [
    "TP_sacvalidity"
   ]
  },
  "position-7:Q34": {
   "facet": "东西教会合一的条件与途径",
   "also_topics": [
    "TP_filioque"
   ]
  },
  "position-7:Q54": {
   "facet": "东西教会合一的条件与途径",
   "also_topics": [
    "TP_filioque",
    "TP_liturgy"
   ]
  },
  "position-8:Q41": {
   "facet": "东西教会合一的条件与途径",
   "also_topics": [
    "TP_filioque",
    "TP_papal"
   ]
  },
  "position-8:Q70": {
   "facet": "核心问题"
  },
  "position-9:Q47": {
   "facet": "东西教会合一的条件与途径",
   "also_topics": [
    "TP_translation"
   ]
  },
  "position-1:Q85": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_tolerance"
   ]
  },
  "position-10:Q17": {
   "facet": "认定异端的标准与程序"
  },
  "position-10:Q41": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_jewish",
    "TP_religionpolity"
   ]
  },
  "position-10:Q44": {
   "facet": "认定异端的标准与程序"
  },
  "position-2:Q47": {
   "facet": "认定异端的标准与程序",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-4:Q47": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_tolerance"
   ]
  },
  "position-5:Q52": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_tolerance"
   ]
  },
  "position-6:Q8": {
   "facet": "认定异端的标准与程序",
   "also_topics": [
    "TP_lay"
   ]
  },
  "position-6:Q13": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_religionpolity",
    "TP_tolerance"
   ]
  },
  "position-6:Q44": {
   "facet": "以讲道和榜样劝回",
   "also_topics": [
    "TP_poverty",
    "TP_pastoral"
   ]
  },
  "position-6:Q46": {
   "facet": "认定异端的标准与程序",
   "also_topics": [
    "TP_tolerance"
   ]
  },
  "position-6:Q55": {
   "facet": "认定异端的标准与程序"
  },
  "position-8:Q26": {
   "facet": "认定异端的标准与程序"
  },
  "position-8:Q33": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_tolerance"
   ]
  },
  "position-8:Q65": {
   "facet": "核心问题"
  },
  "position-8:Q67": {
   "facet": "刑罚、强制与世俗权力",
   "also_topics": [
    "TP_twopowers"
   ]
  },
  "position-9:Q27": {
   "facet": "认定异端的标准与程序"
  },
  "position-1:Q58": {
   "facet": "核心问题",
   "also_topics": [
    "TP_churchdef"
   ]
  },
  "position-2:Q20": {
   "facet": "都主教与教省的统属"
  },
  "position-3:Q14": {
   "facet": "都主教与教省的统属",
   "also_topics": [
    "TP_reform"
   ]
  },
  "position-3:Q24": {
   "facet": "都主教与教省的统属",
   "also_topics": [
    "TP_canonlaw",
    "TP_papal"
   ]
  },
  "position-4:Q7": {
   "facet": "都主教与教省的统属",
   "also_topics": [
    "TP_liturgy"
   ]
  },
  "position-4:Q32": {
   "facet": "主教的选立",
   "also_topics": [
    "TP_twopowers"
   ]
  },
  "position-7:Q52": {
   "facet": "修院与主教管辖",
   "also_topics": [
    "TP_nationalchurch"
   ]
  },
  "position-8:Q28": {
   "facet": "都主教与教省的统属",
   "also_topics": [
    "TP_nationalchurch"
   ]
  },
  "position-8:Q31": {
   "facet": "主教的选立",
   "also_topics": [
    "TP_twopowers"
   ]
  },
  "position-8:Q34": {
   "facet": "主教的选立",
   "also_topics": [
    "TP_schism",
    "TP_nationalchurch"
   ]
  },
  "position-9:Q21": {
   "facet": "修院与主教管辖",
   "also_topics": [
    "TP_monreform",
    "TP_reform"
   ]
  },
  "position-10:Q36": {
   "facet": "改革的途径与发起者"
  },
  "position-5:Q32": {
   "facet": "核心问题",
   "also_topics": [
    "TP_women"
   ]
  },
  "position-6:Q41": {
   "facet": "神职的生活与圣俸",
   "also_topics": [
    "TP_churchproperty"
   ]
  },
  "position-7:Q43": {
   "facet": "神职的生活与圣俸",
   "also_topics": [
    "TP_poverty",
    "TP_churchproperty"
   ]
  },
  "position-8:Q20": {
   "facet": "核心问题",
   "also_topics": [
    "TP_poverty",
    "TP_papal"
   ]
  },
  "position-9:Q19": {
   "facet": "改革的途径与发起者",
   "also_topics": [
    "TP_episcopate"
   ]
  },
  "position-9:Q22": {
   "facet": "神职的生活与圣俸"
  },
  "position-9:Q53": {
   "facet": "神职的生活与圣俸",
   "also_topics": [
    "TP_pastoral"
   ]
  },
  "position-10:Q10": {
   "facet": "在俗生活能否成圣",
   "also_topics": [
    "TP_devotio"
   ]
  },
  "position-3:Q52": {
   "facet": "在俗生活能否成圣",
   "also_topics": [
    "TP_saints"
   ]
  },
  "position-5:Q40": {
   "facet": "平信徒讲道",
   "also_topics": [
    "TP_poverty"
   ]
  },
  "position-6:Q10": {
   "facet": "平信徒自发的宗教团体",
   "also_topics": [
    "TP_mendicant",
    "TP_poverty"
   ]
  },
  "position-9:Q3": {
   "facet": "在俗生活能否成圣"
  },
  "position-10:Q15": {
   "facet": "核心问题",
   "also_topics": [
    "TP_magic"
   ]
  },
  "position-7:Q29": {
   "facet": "以异象与神命为据的权威",
   "also_topics": [
    "TP_mysticism"
   ]
  },
  "position-9:Q16": {
   "facet": "以异象与神命为据的权威",
   "also_topics": [
    "TP_discernment"
   ]
  },
  "position-9:Q37": {
   "facet": "讲道与公开发言",
   "also_topics": [
    "TP_lay"
   ]
  },
  "position-9:Q50": {
   "facet": "写作与公共论辩"
  },
  "position-1:Q32": {
   "facet": "圣髑敬礼的正当性"
  },
  "position-1:Q50": {
   "facet": "圣髑敬礼的正当性",
   "also_topics": [
    "TP_sacredspace"
   ]
  },
  "position-3:Q46": {
   "facet": "圣德的标志"
  },
  "position-3:Q47": {
   "facet": "圣德的标志",
   "also_topics": [
    "TP_asceticism"
   ]
  },
  "position-5:Q49": {
   "facet": "封圣的权威",
   "also_topics": [
    "TP_papal"
   ]
  },
  "position-6:Q21": {
   "facet": "圣德的标志"
  },
  "position-10:Q38": {
   "facet": "传教的使命与授权",
   "also_topics": [
    "TP_papal"
   ]
  },
  "position-10:Q43": {
   "facet": "先教导还是先施洗",
   "also_topics": [
    "TP_tolerance",
    "TP_islam"
   ]
  },
  "position-2:Q16": {
   "facet": "旧有习俗：改造还是革除",
   "also_topics": [
    "TP_sacredspace"
   ]
  },
  "position-2:Q22": {
   "facet": "先教导还是先施洗",
   "also_topics": [
    "TP_tolerance",
    "TP_churchproperty"
   ]
  },
  "position-2:Q23": {
   "facet": "传教的使命与授权",
   "also_topics": [
    "TP_eschatology"
   ]
  },
  "position-2:Q50": {
   "facet": "旧有习俗：改造还是革除",
   "also_topics": [
    "TP_pastoral"
   ]
  },
  "position-3:Q15": {
   "facet": "传教的使命与授权"
  },
  "position-4:Q1": {
   "facet": "先教导还是先施洗",
   "also_topics": [
    "TP_pastoral"
   ]
  },
  "position-4:Q19": {
   "facet": "传教的使命与授权"
  },
  "position-6:Q20": {
   "facet": "旧有习俗：改造还是革除",
   "also_topics": [
    "TP_religionpolity"
   ]
  },
  "position-8:Q56": {
   "facet": "核心问题",
   "also_topics": [
    "TP_liturgy"
   ]
  },
  "position-2:Q1": {
   "facet": "核心问题"
  },
  "position-2:Q2": {
   "facet": "教义能否发展"
  },
  "position-4:Q71": {
   "facet": "如何对待教父之间的分歧",
   "also_topics": [
    "TP_method"
   ]
  },
  "position-8:Q60": {
   "facet": "核心问题"
  },
  "position-7:Q48": {
   "facet": "核心问题"
  },
  "position-7:Q49": {
   "facet": "与其他教会的分歧性质",
   "also_topics": [
    "TP_christnatures",
    "TP_schism"
   ]
  }
 }
}
