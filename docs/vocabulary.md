# 词表 / Controlled vocabulary

库中正文为中文。下表给出主要受控取值的英文对照，供英文读者理解字段。自由文本字段（如 `role`、`mode`、`relation` 的少见值）未列全，以最常见的取值为准。
Content is in Chinese. These glosses cover the main controlled values; free-text fields (rarer values of `role`, `mode`, `relation`) are not exhaustive.

全部取值的英文对照（含少见值）见 `data/en/vocab_en.csv`，写法标准见 [translation.md](translation.md)。 / The full list, including rare values, is in `data/en/vocab_en.csv`; conventions in [translation.md](translation.md).

## 时代 era

| 代码 | 中文 | English | 年代 |
|---|---|---|---|
| A | 教父时代 | Patristic age | 303–590 |
| B | 修道时代 | Monastic age | 590–1050 |
| C | 改革与教权时代 | Age of reform and papal power | 1050–1300 |
| D | 危机时代 | Age of crisis | 1300–1450 |
| E | 改革前夜 | Eve of the Reformation | 1450–1517 |

## 可靠性 reliability（字段名 certainty）

| 中文 | English | 用于 | 含义 |
|---|---|---|---|
| 确 | established | event | 史料明确、学界无大争议 |
| 史料 | attested | 关系、阅读 | 有原典或可靠研究直接记载 |
| 有争议 | disputed | 全部 | 学界说法不一，或审查后仍存疑 |
| 推测 | conjectural | 全部 | 史料未直接记载，据上下文推断 |

正文中的标记 / Inline markers:

| 标记 | English | 含义 |
|---|---|---|
| 〔出处待核〕 | source to be verified | 审核者认为出处可信，但未在线看到原文 |
| 〔章次存疑〕 | chapter reference uncertain | 书名可靠，卷章号未对照校勘本 |
| 〔订正：……〕 | correction | 审查发现的订正，待建新条目时处理 |

## 地区 region（17）

| 中文 | English |
|---|---|
| 高卢与法兰西 | Gaul and France |
| 德意志与低地 | Germany and the Low Countries |
| 意大利 | Italy |
| 不列颠与爱尔兰 | Britain and Ireland |
| 伊比利亚 | Iberia |
| 中东欧与波罗的海 | East-Central Europe and the Baltic |
| 君士坦丁堡与小亚细亚 | Constantinople and Asia Minor |
| 巴尔干 | Balkans |
| 埃及 | Egypt |
| 斯堪的纳维亚 | Scandinavia |
| 美索不达米亚与波斯 | Mesopotamia and Persia |
| 高加索 | Caucasus |
| 叙利亚与巴勒斯坦 | Syria and Palestine |
| 罗斯 | Rus' |
| 努比亚与埃塞俄比亚 | Nubia and Ethiopia |
| 中亚印度与中国 | Central Asia, India and China |
| 北非 | North Africa |

## 事件类别 event.category

| 中文 | English |
|---|---|
| 制度 | institutions |
| 思想 | ideas |
| 会议 | councils and synods |
| 政治 | politics |
| 修道 | monasticism |
| 迫害 | persecution |
| 传教 | mission |
| 人物 | persons |
| 分裂 | schism |
| 灾害 | disaster |

## 关系大类 family

| 中文 | English | 用于 |
|---|---|---|
| 传承 | transmission | 人际、事件 |
| 关联 | association | 人际、事件 |
| 对立 | opposition | 人际、事件 |
| 误读 | misreading | 人际 |
| 因果 | causation | 事件 |
| 接受 | reception | 阅读 |

## 人际关系类型 idea_link.relation（常见）

| 中文 | English | 方向 src → dst |
|---|---|---|
| 影响 | influenced | 影响者 → 受影响者 |
| 关联 | associated | — |
| 论敌 | adversary | 被反驳者 → 反驳者 |
| 师承 | teacher of | 师 → 徒 |
| 继承 | developed | 前人 → 继承者 |
| 批判 | criticised by | 被批判者 → 批判者 |
| 支持 | supported by | 被支持者 → 支持者 |
| 被传记 | subject of biography by | 传主 → 作者 |
| 合作 | collaborated | — |
| 被引用 | cited by | 被引者 → 引用者 |
| 委托 | commissioned | 委托者 → 受托者 |
| 提拔 | promoted | 提拔者 → 被提拔者 |
| 对照 | compared / parallel | — |
| 庇护 | protected | 庇护者 → 受庇护者 |
| 赞助 | patron of | 赞助者 → 受赞助者 |
| 祝圣 | consecrated | 祝圣者 → 受祝圣者 |
| 吸收 | absorbed | 被吸收者 → 吸收者 |
| 先例 | precedent for | 先例 → 后例 |
| 被翻译 | translated by | 原作者 → 译者 |
| 派遣 | sent | 派遣者 → 被派遣者 |

## 事件关系类型 event_link.relation（常见）

| 中文 | English |
|---|---|
| 导致 | led to |
| 关联 | related to |
| 先例 | precedent for |
| 时序 | followed by |
| 促成 | contributed to |
| 对照 | compare with |
| 激化 | intensified |
| 记述 | recorded in |

## 阅读方式 reading.mode（常见）

| 中文 | English |
|---|---|
| 持有 | owned / held |
| 规定 | prescribed |
| 印行 | printed |
| 引用 / 引 | quoted |
| 读 / 研读 | read / studied |
| 驳 / 批判 | refuted / criticised |
| 译 / 翻译 | translated |
| 注 / 注释 / 注解 | commented on |
| 遗赠 | bequeathed |
| 吸收 | absorbed |
| 禁止 / 禁 | banned |
| 朗读 / 听 | read aloud / heard |
| 摘编 / 摘录 | excerpted |
| 焚毁 | burned |
| 抄写 / 抄 | copied |
| 讲授 | taught |

## 证据类型 reading.evidence

| 中文 | English |
|---|---|
| 书目 | library catalogue / inventory |
| 印本 | printed edition (incunable) |
| 课程 | curriculum / university statutes |
| 法令 | statute / decree |
| 巡视录 | visitation record |
| 遗嘱 | will |
| 谴责令 | condemnation |
| 自述 | reader's own testimony |
| 手稿 | surviving manuscript |
| 引用 | quotation in reader's work |

## 读者规模 reading.scale / reader.kind

| 中文 | English |
|---|---|
| 个人 | individual |
| 群体 | group (e.g. parish priests of a diocese) |
| 机构 | institution (library, monastery, university) |

## 收录层 person.local_church

| 值 | 中文 | English |
|---|---|---|
| 0 | 思想史主线人物 | core intellectual-history figure |
| 1 | 地方教会建立者（第一轮） | founder of a local church (round 1) |
| 2 | 留下地方教会日常运作档案者（第二轮） | author of routine local-church records (round 2) |

## 地点精度 place.level

| 中文 | English |
|---|---|
| 城镇 | town / site |
| 地区示意 | region (approximate centre) |
