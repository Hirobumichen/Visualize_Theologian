# 字段说明 / Data schema

所有 CSV 为 UTF-8（带 BOM，便于 Excel 直接打开），表头为英文。`data/church_history.sqlite` 含同名的表，另有三个视图（`v_reading`、`v_event_chain`、`v_idea_chain`）。受控取值的中英对照见 [vocabulary.md](vocabulary.md)。

All CSV files are UTF-8 (with BOM, so Excel opens them correctly) with English headers. `data/church_history.sqlite` contains the same tables plus three views (`v_reading`, `v_event_chain`, `v_idea_chain`). Controlled values are glossed in [vocabulary.md](vocabulary.md).

**编号规则 / ID conventions**：人物 `P_…`，事件 `A001`–`E…`（首字母为时代），书 `W_…`，群体读者 `G_…`，机构读者 `I_…`，主题 `TP_…`，思想传播 `ST…`，领域 `D1`–`D10`。People `P_…`; events start with their era letter (`A001`); works `W_…`; group readers `G_…`; institutional readers `I_…`; topics `TP_…`; transmission lines `ST…`; domains `D1`–`D10`.

**关系方向 / Direction of links**：`src → dst` 表示“dst 如何对待 src”。师承为师 → 徒，批判为被批判者 → 批判者，被传记为传主 → 作者，事件为前事 → 后事。`src → dst` means "how dst relates to src": teacher → pupil, criticised → critic, subject → biographer, earlier event → later event.

---

## era 时代 / Eras

| 字段 field | 中文说明 | English | 示例 example |
|---|---|---|---|
| id | 时代代码 | Era code | `A` |
| name | 时代名 | Era name | 教父时代 (Patristic) |
| start / end | 起止年 | Start / end year | 303 / 590 |

## person 人物 / People

| 字段 field | 中文说明 | English | 示例 example |
|---|---|---|---|
| id | 人物编号 | Person ID | `P_origen` |
| era | 所属时代 | Era | `A` |
| name | 中文名：常见译名，括号内为大陆天主教译名 | Chinese name: common form, Catholic form in brackets | 奥利金（奥利振） |
| dates | 生卒（原样） | Life dates as written | 约185–254 |
| born / died | 生年 / 卒年（整数，可空） | Birth / death year (integer, may be empty) | 185 / 254 |
| floruit | 活动年（生卒不详时） | Floruit year when dates unknown | 335 |
| role | 在网络中的角色 | Role in the network | 先驱 |
| place | 主要活动地，`/` 分隔 | Main places, `/`-separated | 亚历山大/凯撒利亚 |
| school | 学派或群体 | School or circle | 亚历山大学派 |
| tradition | 所属思想传统 | Intellectual tradition | 亚历山大与奥利金 |
| works | 代表作 | Principal works | 《论首要原理》 |
| note | 备注 | Note | |
| scholarship | 主要研究文献（简） | Key scholarship (short) | Henri Crouzel, Origen (1985) |
| bio | 生平概述 | Biography | |
| wikidata | 维基数据编号 | Wikidata QID | Q170472 |
| region | 地区（17 个之一） | Region (one of 17) | 埃及 |
| local_church | 收录来源：0 = 思想史主线，1 = 地方教会第一轮，2 = 地方教会第二轮（留下日常运作档案者） | Inclusion layer: 0 = intellectual-history core, 1 = local church round 1, 2 = local church round 2 (authors of routine church records) | 0 |

## event 事件 / Events

| 字段 field | 中文说明 | English | 示例 example |
|---|---|---|---|
| id | 事件编号 | Event ID | A001 |
| era | 时代 | Era | A |
| year | 年份（整数） | Year (integer) | 303 |
| title | 标题 | Title | 戴克里先大迫害开始 |
| category | 类别 | Category | 迫害 |
| place | 地点 | Place | 尼科米底亚/全帝国 |
| summary | 一句话概述 | One-line summary | |
| primary_source | 原典出处 | Primary sources | 拉克坦提乌斯《迫害者之死》12–15 |
| certainty | 可靠性 | Reliability | 确 |
| note | 备注（常为年代争议） | Note (often on dating) | |
| scholarship | 研究文献 | Scholarship | |
| detail | 详述 | Detailed account | |
| region | 地区 | Region | |

## idea_link 人物交往 / Personal connections

> **1.0 起含义改变 / Changed in 1.0**：本表现在只收人物交往（师承、祝圣、庇护、委托、通信、合作、直接论争等，共 512 条）。思想上的接受与批判改由 `idea_strand`（按主题）和 `position` 记录；旧版 1135 条“思想关系”原样存档在 `legacy_idea_link`，并逐条注明去向。
> This table now holds personal connections only (teaching, consecration, patronage, commission, correspondence, collaboration, direct controversy and the like; 512 rows). Intellectual reception and criticism are now recorded per topic in `idea_strand` and `position`; the 1,135 links of earlier versions are archived unchanged in `legacy_idea_link`, each with its outcome.

| 字段 field | 中文说明 | English |
|---|---|---|
| src / dst | 两端人物编号（方向见上） | Person IDs (see direction rule above) |
| relation | 关系类型 | Relation type |
| family | 关系大类 | Relation family |
| topic | 涉及的议题 | Topic |
| certainty | 可靠性 | Reliability |
| era | 时代 | Era |

## 思想主题、传播与立场 / Topics, transmission and positions

这 8 张表由 `workspace/gen/topics.py` 生成，网页用的是 `site/data/TP.json`（同一份数据）。详细规则见 `workspace/主题重构/标注指南.md` 与 `workspace/主题重构/文档/`。
These eight tables are built by `workspace/gen/topics.py`; the web page reads the same data from `site/data/TP.json`. Full rules: `workspace/主题重构/标注指南.md` and `workspace/主题重构/文档/` (Chinese).

### topic_domain 领域 / Domains

| 字段 field | 中文说明 | English |
|---|---|---|
| domain_id | D1–D10 | D1–D10 |
| name_zh / name_en | 领域名（神论、基督论、救恩论、圣事论、教会论、修道与灵修、释经、哲学与知识、伦理与法、政治与社会） | Domain name (God, Christology, soteriology, sacraments, ecclesiology, monasticism and spirituality, exegesis, philosophy and learning, ethics and law, politics and society) |

### topic 主题 / Topics

| 字段 field | 中文说明 | English |
|---|---|---|
| topic_id | `TP_` 开头的稳定编号 | Stable ID beginning `TP_` |
| name_zh / name_en / name_original | 中文名、英文名、原文术语（拉丁、希腊等） | Chinese, English and original-language term |
| domain_id | 所属领域 | Domain |
| aliases | 别名，以“｜”分隔 | Aliases, separated by “｜” |
| description | 用问题或中性语言说明主题 | Neutral description, often as a question |
| scope_note | 使用范围；提示把后世术语用于早期人物的风险 | Scope; warns against applying later terms to earlier figures |
| core_question | 核心问题（1.2 起，可空） | Core question (from 1.2; may be empty) |
| facets | 同一主题下的分问题，以“｜”分隔 | Sub-questions within the topic, separated by “｜” |
| boundary_note | 边界说明 | Boundary note |

### topic_relation 主题之间 / Relations between topics

| 字段 field | 中文说明 | English |
|---|---|---|
| rel_id | 编号 | ID |
| topic_a / topic_b | 两个主题 | The two topics |
| rel_type | `上位`（a 是 b 的上位）或 `相关` | `上位` (a is broader than b) or `相关` (related) |
| evidence_id / status | 证据与状态（预留） | Evidence and status (reserved) |

### idea_strand 思想传播 / Lines of intellectual transmission

| 字段 field | 中文说明 | English |
|---|---|---|
| strand_id | 编号 `ST…` | ID |
| source_person_id → target_person_id | target 在该主题上怎样接受 source 的思想 | How the target received the source’s thought on this topic |
| topic_id | 主题 | Topic |
| relation_type | 继承、发展、修正、批判、援引、接受未明 | inherits, develops, revises, criticizes, cites, reception unclear |
| transmission_type | direct / indirect / inferred / unknown | Direct, indirect, inferred or unknown |
| description | 中性描述 | Neutral description |
| date_start / date_end / date_precision | 年代及精度（year、circa、decade、century、unknown） | Dates and precision |
| source_position_id / target_position_id | 连接立场（预留，不由程序推出） | Linked positions (reserved; never inferred automatically) |
| interpretation_tags | 综合、重新诠释、选择性接受、疑似误读、有争议的影响说 | Synthesis, reinterpretation, selective reception, possible misreading, disputed influence |
| legacy_link_id | 来自哪条旧记录 | Source record in `legacy_idea_link` |
| package | 产出的整理包 | Work package that produced it |
| position_link_basis | 连接立场的依据 | Basis for the linked positions |
| evidence_strength | 证据强度（1.2 起）：文本依据、研究支持、研究线索 | Strength of evidence (from 1.2): text-based, scholarship-supported, research lead |
| src_ref | 稳定引用键 `包名:包内编号`（strand_id 重建后可能变） | Stable reference key `package:item`; strand_id may change on rebuild |

### position 立场 / Positions

| 字段 field | 中文说明 | English |
|---|---|---|
| position_id | 编号 | ID |
| person_id / topic_id | 人物与主题 | Person and topic |
| short_label | 立场简称（≤15 字） | Short label |
| statement | 立场说明（50–200 字） | Statement of the position |
| date_start / date_end / date_precision | 年代及精度 | Dates and precision |
| context_note | 背景说明 | Context |
| work_id / work_title | 依据的著作（库内编号或库外书名） | Work the position is drawn from (ID, or title if not in the database) |
| package | 产出的整理包 | Work package |
| facet | 回答的是“核心问题”还是某个分问题（空 = 核心问题） | Whether it answers the core question or a sub-question (empty = core question) |
| also_topics | 同时回答的其他主题，以“｜”分隔 | Other topics it also answers, separated by “｜” |
| src_ref | 稳定引用键 | Stable reference key |

立场相近不等于有影响：没有接受证据的，只并列立场，不建 `idea_strand`。
Similar positions do not imply influence: without evidence of reception, positions are only set side by side and no `idea_strand` is created.

### evidence 证据 / Evidence

| 字段 field | 中文说明 | English |
|---|---|---|
| evidence_id | 编号 | ID |
| source_type | 原典或研究 | Primary source or scholarship |
| work_id / bibliographic_reference / locator | 书目与卷章页 | Bibliographic reference and locator |
| quotation / translation | 引文及译文 | Quotation and translation |
| url | 在线文本 | Online text |
| verification_status | 核验状态（见下） | Verification status (see below) |
| verification_note / checked_date | 核验说明与日期 | Note and date of check |
| package | 产出的整理包 | Work package |
| source_tier | 来源等级（1.2 起）：原典、学术研究、学术工具书、一般参考。一般参考只作研究线索 | Source tier (from 1.2): primary source, scholarship, reference work, general reference; general references are research leads only |
| src_ref | 稳定引用键 | Stable reference key |

**核验状态 / verification_status**：人工核对原典、人工核对研究文献、AI辅助核对、仅完成出处定位、尚未独立核验、核验发现问题。目前没有人工核对的记录（AI辅助核对 852 条、仅完成出处定位 218 条、尚未独立核验 3 条）。“AI辅助核对”表示 AI 读到了原文或可靠译文的相应段落并对上了内容，**不等于人工核验**。人工核对状态只能来自 `workspace/主题重构/人工核验/*.tsv` 中有审阅人署名的登记。
Statuses: human-checked against the primary source, human-checked against scholarship, AI-assisted check, reference located only, not independently verified, problem found. No record has yet been checked by a person (852 AI-assisted, 218 reference located only, 3 not verified). “AI辅助核对” means an AI read the relevant passage of the original or a reliable translation and matched the content; **it is not a human check**. A human-checked status can only come from a signed entry in `workspace/主题重构/人工核验/*.tsv`.

### evidence_link 证据连接 / Evidence links

| 字段 field | 中文说明 | English |
|---|---|---|
| evidence_id | 证据 | Evidence |
| target_type / target_id | 所证对象（strand、position、idea_link） | What it supports |
| purpose | 接触发生、接受方式、立场、背景、现代解释、反证 | Contact, mode of reception, position, background, modern interpretation, counter-evidence |
| evidence_nature | 直接历史证据、间接历史证据、现代学术研究、编者推断 | Direct historical, indirect historical, modern scholarship, editor’s inference |
| interpretation_status | 学界基本公认、存在学术争议、暂定解释、无法确定 | Broadly accepted, disputed, provisional, cannot be determined |

### legacy_idea_link 旧版思想关系存档 / Archive of earlier intellectual links

| 字段 field | 中文说明 | English |
|---|---|---|
| legacy_id, era, source, target, relation, topic_text, note, reliability, data_version | 旧记录原样（只读） | The earlier record, unchanged |
| status | 去向：已迁移 604、拆分迁移 129、合并迁移 6、转入其他数据系统 140、待补充证据 76、存在争议 21、经核验排除 159 | Outcome: migrated, split, merged, moved to another table, awaiting evidence, disputed, excluded after checking |
| status_note | 说明 | Note |
| strand_ids | 迁移后对应的思想传播 | Resulting `idea_strand` rows |
| idea_link_keep | 保留为人物交往时的类型与方向（JSON；`reverse: true` 表示方向与旧记录相反） | Kept as a personal connection: type and direction (JSON) |
| merged_into / package | 并入的记录、整理包 | Merged into; work package |

## event_link 事件关系 / Event-to-event links

| 字段 field | 中文说明 | English |
|---|---|---|
| src / dst | 前事 / 后事编号 | Earlier / later event ID |
| relation | 关系类型 | Relation type |
| family | 关系大类 | Relation family |
| note | 说明 | Note |
| certainty | 可靠性 | Reliability |
| era | 时代 | Era |

## person_event 人物参与事件 / People in events

| 字段 field | 中文说明 | English |
|---|---|---|
| person | 人物编号 | Person ID |
| event | 事件编号 | Event ID |
| role | 在事件中的角色 | Role in the event |

## stage 思想与生平阶段 / Life and thought stages

| 字段 field | 中文说明 | English |
|---|---|---|
| person, seq | 人物编号、序号 | Person ID, order |
| years | 年代 | Years |
| title | 阶段标题 | Stage title |
| detail | 说明 | Detail |
| source | 出处；“〔出处待核〕”表示审核者认为可信但未见原文 | Source; "〔出处待核〕" = judged credible but not seen in the original |
| place | 地点 | Place |

## person_lit 研究文献 / Scholarship per person

| 字段 field | 中文说明 | English |
|---|---|---|
| person, seq | 人物编号、序号 | Person ID, order |
| reference | 书目著录 | Bibliographic reference |
| argument | 该书论点概述（本项目自撰） | Summary of the argument (paraphrased by this project) |

## document 档案 / Records left by a person

| 字段 field | 中文说明 | English |
|---|---|---|
| person | 人物编号 | Person ID |
| title | 档案名 | Title |
| type | 类型（巡视录、教规集、审讯记录……） | Type (visitation record, canon collection, inquisition register…) |
| years | 年代 | Years |
| edition | 校勘本 | Edition |
| content | 内容概述 | Content summary |

## work 书 / Works

| 字段 field | 中文说明 | English |
|---|---|---|
| id | 书编号 | Work ID |
| title | 中文书名 | Chinese title |
| author | 作者编号（库内人物） | Author ID (if in the database) |
| author_name | 作者名（库外人物） | Author name (if not in the database) |
| year | 成书年（负数为公元前） | Year written (negative = BC) |
| genre | 体裁 | Genre |
| language | 语言 | Language |
| note | 说明 | Note |

## reader 群体与机构读者 / Group and institutional readers

| 字段 field | 中文说明 | English |
|---|---|---|
| id | 读者编号（`G_` 群体，`I_` 机构） | Reader ID (`G_` group, `I_` institution) |
| name | 名称 | Name |
| kind | 群体 / 机构 / 个人 | Group / institution / individual |
| place | 地点 | Place |
| years | 年代 | Years |
| note | 说明 | Note |

已知问题：少数记录的 `kind` 误写为地名，待修。Known issue: a few rows have a place name in `kind`.

## reading 阅读记录 / Reading records

一条记录 = 某读者在某年以某种方式接触某部书。One row = a reader engaging with a work in a given year in a given way.

| 字段 field | 中文说明 | English |
|---|---|---|
| reader | 读者编号（人物、群体或机构） | Reader ID (person, group or institution) |
| work | 书编号 | Work ID |
| year | 年份 | Year |
| mode | 方式（读、抄、注、译、教、藏、禁……） | Mode (read, copy, comment, translate, teach, own, ban…) |
| family | 接受 / 对立 | Reception / opposition |
| note | 说明 | Note |
| source | 出处 | Source |
| certainty | 可靠性 | Reliability |
| evidence | 证据类型 | Type of evidence |
| scale | 读者规模 | Reader scale |
| quantity | 数量（如“2 部”） | Quantity (e.g. "2 copies") |

## circulation 流通量 / Circulation of works

| 字段 field | 中文说明 | English |
|---|---|---|
| work | 书编号 | Work ID |
| manuscripts / mss_source | 现存抄本数及来源 | Surviving manuscripts and source |
| incunabula / inc_source | 1500 年前印本数及来源 | Incunabula editions and source |
| vernacular / vern_source | 早期俗语译本及来源 | Early vernacular translations and source |
| peak | 流通高峰 | Peak of circulation |
| note | 说明 | Note |

## place 地点 / Places

| 字段 field | 中文说明 | English |
|---|---|---|
| name | 中文地名 | Chinese place name |
| lat / lon | 纬度 / 经度（WGS84） | Latitude / longitude (WGS84) |
| level | 城镇 / 地区示意（地区的大致中心） | Town / region (approximate centre) |

## portrait 画像 / Portraits

见 `data/portraits.csv`（逐幅含作者、许可、Commons 链接）。原 `portrait.csv` 的 `commons_file` 栏格式为“Commons: 文件名；许可｜说明”。
See `data/portraits.csv` (author, license and Commons link for each image). The original `portrait.csv` column `commons_file` reads "Commons: file name；license｜caption".

## 网页数据 / Web data (`site/data/`)

`A.json`–`E.json` 按时代存人物、事件、关系、书与阅读；`R.json` 阅读史；`S.json` 思想阶段；`T.json` 行迹（每人按年代的地点序列）；`TP.json` 主题、思想传播、立场与证据（思想网的连线由它生成）；`G.json` 地名坐标；`map.json` 底图；`img.json` 画像清单。这些是网页用的格式，分析请用 CSV 或 SQLite。
`A.json`–`E.json` hold people, events, links, works and readings by era; `R.json` reading history; `S.json` stages; `T.json` itineraries; `TP.json` topics, transmission, positions and evidence (the intellectual network’s lines are drawn from it); `G.json` gazetteer; `map.json` base map; `img.json` portrait list. These are page formats; use the CSV or SQLite for analysis.
