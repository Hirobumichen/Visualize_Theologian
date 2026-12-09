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

## 思想传播 idea_strand.relation_type

| 中文 | English | 网页颜色 colour |
|---|---|---|
| 继承 | inherits | 绿 green |
| 发展 | develops | 绿 green |
| 修正 | revises | 黄 amber |
| 批判 | criticizes | 红色虚线 dashed red |
| 援引 | cites | 灰 gray |
| 接受未明 | reception unclear | 灰 gray |

方向：source → target，target 在该主题上接受、修正或批判 source。Direction: source → target; the target received, revised or criticized the source on that topic.

## 传播方式 idea_strand.transmission_type

| 值 value | 中文 | English |
|---|---|---|
| direct | 直接（读过原作或亲受） | direct (read the work or was taught in person) |
| indirect | 间接（经中介） | indirect (through an intermediary) |
| inferred | 推测 | inferred |
| unknown | 不明 | unknown |

## 核验状态 evidence.verification_status

| 中文 | English |
|---|---|
| 人工核对原典 | checked by a person against the primary source |
| 人工核对研究文献 | checked by a person against scholarship |
| AI辅助核对 | AI-assisted check (not a human check) |
| 仅完成出处定位 | reference located only |
| 尚未独立核验 | not independently verified |
| 核验发现问题 | problem found on checking |

## 证据性质与解释状态 evidence_link

| 字段 | 中文 | English |
|---|---|---|
| evidence_nature | 直接历史证据 · 间接历史证据 · 现代学术研究 · 编者推断 | direct historical evidence · indirect historical evidence · modern scholarship · editor’s inference |
| interpretation_status | 学界基本公认 · 存在学术争议 · 暂定解释 · 无法确定 | broadly accepted · disputed · provisional · cannot be determined |
| purpose | 接触发生 · 接受方式 · 立场 · 背景 · 现代解释 · 反证 | contact · mode of reception · position · background · modern interpretation · counter-evidence |

## 旧关系去向 legacy_idea_link.status

| 中文 | English |
|---|---|
| 已迁移 | migrated |
| 拆分迁移 | split and migrated |
| 合并迁移 | merged and migrated |
| 转入其他数据系统 | moved to another table (mostly reading history) |
| 待补充证据 | awaiting evidence |
| 存在争议 | disputed |
| 经核验排除 | excluded after checking |

## 人物交往类型 idea_link.relation（1.0 起）

1.0 起 idea_link 只收人物交往：师承、祝圣、庇护、委托、提拔、派遣、通信、赞助、合作、直接论争、亲属、同僚、审判、会面、上诉、辅政、继任、背弃、施洗。下表是旧版（含思想关系）的常见值，仍适用于 `legacy_idea_link.relation`。
From 1.0, idea_link holds personal connections only. The table below lists common values from earlier versions, still used in `legacy_idea_link.relation`.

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
