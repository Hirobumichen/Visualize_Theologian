# 报告：立场包 position-2

线程：主题重构:立场包 position-2　日期：2026-12-09
结果文件：`结果-position-2.py`（POSITIONS 60 条、EVIDENCE 61 条、LINKS 61 条；LEGACY、STRANDS、NEWTOPIC 为空）

## 一、总体情况

- 30 人中 23 人建立了立场，共 60 条；7 人查不到可以归于本人的文本，没有建立立场（见第三节）。
- 每条立场至少一条证据，绝大多数是本人著作的原文或公版译文，都是这轮实际读到相应段落后才写的。
- 核验状态：`AI辅助核对` 60 条，`仅完成出处定位` 1 条（许达提乌斯的一篇研究论文，只查到书目）。**没有任何“人工核对”。**
- 解释状态：学界基本公认 53，存在学术争议 8。证据性质：直接历史证据 50，现代学术研究 6（阿尔昆 2 条用 Page 1909 的引述；雷卡尔德 3 条用 Ferreiro 2025 辞书条目；许达提乌斯 1 条论文），间接历史证据 5（论敌或传记作者的转述：多纳图 2、安东尼 2、西蒙 1）。
- 没有查看任何 strand 包或 结果/ 目录里的其他文件。`topic_candidates_from_links` 只用来留意可能的议题，立场都按本人文本另行确定。
- 没有新增主题（NEWTOPIC 为空），全部用 topic.csv 已有 id。没有编造年份：写作年代不明的立场把 `date_precision` 填为 `unknown` 或 `century`。

| 人物 | 条数 | 主题 |
|---|---|---|
| 勒兰的文森特 | 2 | TP_tradition（准则；教义增长，分两条） |
| 多纳图 | 2 | TP_twopowers、TP_spirit |
| 行奇迹者格列高利 | 3 | TP_classical、TP_penance、TP_trinity |
| 聂斯托利 | 2 | TP_theotokos、TP_christnatures |
| 居鲁士的狄奥多勒 | 2 | TP_christnatures（430/431 与 447/448 两个时期） |
| 格列高利一世 | 6 | TP_pastoral、TP_senses、TP_purgatory、TP_icons、TP_mission、TP_papal |
| 尊者比德 | 3 | TP_history、TP_liturgy、TP_episcopate |
| 约克的阿尔昆 | 2 | TP_adoptionism、TP_mission |
| 帕特里克 | 3 | TP_mission、TP_trinity、TP_penance |
| 尤利安皇帝 | 3 | TP_apologetics、TP_classical、TP_poor |
| 普罗提诺 | 4 | TP_evil、TP_creation、TP_divnames、TP_contemplation |
| 提科尼乌斯 | 3 | TP_rulesexeg、TP_churchdef、TP_justification |
| 叙利亚的以法莲 | 2 | TP_faithreason、TP_mariology |
| 马里乌斯·维克托里努斯 | 3 | TP_sonorigin、TP_trinity、TP_justification |
| 本都的埃瓦格里乌斯 | 3 | TP_virtue、TP_contemplation、TP_apokatastasis |
| 鲁斯佩的富尔根提乌斯 | 3 | TP_predest、TP_salvoutside、TP_originalsin |
| 许达提乌斯 | 2 | TP_heresy、TP_history |
| 布拉加的马丁 | 3 | TP_magic、TP_mission、TP_virtue |
| 塞维利亚的利安德 | 2 | TP_monasticrule、TP_churchdef |
| 雷卡尔德一世 | 3 | TP_trinity、TP_liturgy、TP_religionpolity |
| 安东尼 | 2 | TP_discernment、TP_virtue |
| 韦南修斯·福尔图纳图斯 | 1 | TP_atonement |
| 西蒙·巴尔·萨巴厄 | 1 | TP_religionpolity |

## 二、用到的资料库

- New Advent（NPNF/ANF 公版译本）：文森特、行奇迹者格列高利、狄奥多勒、格列高利一世《牧职规章》与书信集、以法莲、哲罗姆《名人传》、亚他那修《安东尼传》、索佐门。
- tertullian.org：奥普塔图斯 1917 年译本、尤利安 Wright 译本（书信与《驳加利利人》）、格列高利《对话录》1911 年版。
- archive.org 全文：PL 8（维克托里努斯）、PL 65（富尔根提乌斯）、PL 72（利安德）、Burkitt 1894 年《规则书》、《约伯记道德论》1844 年英译、Loeb 版比德《致埃格伯特书》、Page 1909《阿尔昆书信》、MacKenna 译《九章集》电子版。
- The Latin Library：许达提乌斯《编年史》、布拉加的马丁两部著作、福尔图纳图斯《王旗前进》。
- 其他：Early Church Texts（聂斯托利致西里尔第二书英译）、confessio.ie（帕特里克，皇家爱尔兰学院超文本版译文）、ldysinger.com（埃瓦格里乌斯希英对照，译者声明公版）、Internet Medieval Sourcebook（比德《英吉利教会史》）、Lexikon der Konzilien 网络版（Ferreiro 2025，托莱多第三次会议条）、OpenAlex（只用于查书目）。
- 有意没用的：archive.org 上一套 147 卷《The Fathers of the Church》扫描件，看来是未经授权的版权译本，没有引用；《Iberian Fathers》（FC 62）是借阅受限本，没有绕过限制去读。

## 三、没有建立立场的 7 人

| 人物 | 原因 | 以后可补的方向 |
|---|---|---|
| 帕拉迪乌斯（P_palladius） | 没有著作存世，只有普罗斯珀编年史的两句记载，记录的是派遣这件事，不是他的主张 | 只适合留在人物与事件里 |
| 科尔姆·基勒（P_columba） | 《至高的创造者》作者归属有争议；阿多姆南的传记讲的是神迹与行事，不是立场 | 若采信归属，可补 TP_creation，须先查归属研究 |
| 阿尔勒的霍诺拉图斯（P_honoratus） | 书信全佚；希拉里《霍诺拉图斯传》是颂词 | 只适合放在修道史事件中 |
| 帖撒罗尼迦的阿科利乌斯（P_acholius） | 没有著作存世；巴西尔、安布罗斯的信是写给他的，苏格拉底与索佐门只记他为狄奥多西施洗 | 可在事件或人际关系里记录 |
| 启蒙者格里戈尔（P_gregillum） | 《格列高利的教导》公认是 5 世纪托名作品，不能当作本人立场 | 不建议补 |
| 萨哈克·帕尔捷夫（P_sahak） | 礼仪与教规均为托名，科留恩记载的是他主持译经的行动 | 译经可在著作或事件里体现 |
| 卡什卡尔的亚伯拉罕（P_abrahamK） | 他的十二条规章确实存在（Vööbus 1960《Syriac and Arabic Documents》收录），但这轮只找到借阅受限本，没能读到条文 | 拿到 Vööbus 本或 Chabot 1898 拉丁译文后，可补 TP_monasticrule、TP_eremitic |

## 四、把握不大或需要留意的地方

1. **转述性证据**：多纳图的两条（奥普塔图斯、哲罗姆都是论敌）、安东尼的两条（亚他那修笔下的讲话，可能和他七封书信里的思想不一样）、西蒙的一条（5 世纪希腊教会史），证据性质都标为“间接历史证据”，安东尼和西蒙的解释状态标为“存在学术争议”。多纳图《论圣灵》被指为“阿里乌派”，这只是哲罗姆的说法。
2. **真伪与作者归属有争议的文本**：行奇迹者格列高利的《信经》只由尼撒的格列高利传下来；尤利安书信 22（致阿尔萨基乌斯）有学者认为是伪作（Van Nuffelen 2002，这轮没读原文）；格列高利一世《对话录》的作者曾受 F. Clark 质疑；《论信仰致彼得》中世纪托名奥古斯丁流传，现在归富尔根提乌斯；《论祷告》托名尼鲁斯流传。这些都写进了 context 或 verification_note。
3. **雷卡尔德三条**只依据 Ferreiro 的辞书条目，没能读到 Vives 本的会议原文。“从父和子”是否为后来插入，条目里写明有争议，立场中也照写。
4. **OCR 文本**：PL 8、65、72、Burkitt、Loeb 比德和 Page 的引文出自 archive.org 的 OCR，错字已按上下文还原。少数栏号或页码是根据相邻页眉推出来的，已在 locator 里写“前后”，或在 verification_note 里说明。利安德讲道引文中的 germinatis 可能是 OCR 误读，没能对照校勘本。富尔根提乌斯《致莫尼姆斯》只注了栏号，没有章号。
5. **编号体系**：格列高利书信用 NPNF 编号，Norberg 编号只作参考，没有核对；以法莲诗用 NPNF 编号，和 Beck 本不一致；许达提乌斯用的是 Latin Library 本，没有核对 Burgess 的条目编号。
6. **术语倒推**：格列高利《对话录》4.39 的英译用了 “Purgatory”，立场里改写成“涤罪之火（purgatorius ignis）”；提科尼乌斯和维克托里努斯的“称义”“唯有信”都注明不应按 16 世纪的争论理解；雷卡尔德的“从父和子”注明针对的是阿里乌派。
7. **概括性背景句**，例如埃瓦格里乌斯八念经卡西安传入拉丁世界、马丁取材塞涅卡、维克托里努斯的三元结构来自新柏拉图主义，都是一般学术认识，这轮没有查到具体页码，只放在立场背景里，没有单独作证。
8. **删掉的说法**：后世常说布拉加的马丁倡导用序数称呼一周各日（葡萄牙语的星期名称），但《论纠正乡民》本文中没有读到这句话，所以没有写进立场。
