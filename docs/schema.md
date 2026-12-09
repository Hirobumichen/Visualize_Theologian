# 字段说明 / Data schema

所有 CSV 为 UTF-8（带 BOM，便于 Excel 直接打开），表头为英文。`data/church_history.sqlite` 含同名的表，另有三个视图（`v_reading`、`v_event_chain`、`v_idea_chain`）。受控取值的中英对照见 [vocabulary.md](vocabulary.md)。

All CSV files are UTF-8 (with BOM, so Excel opens them correctly) with English headers. `data/church_history.sqlite` contains the same tables plus three views (`v_reading`, `v_event_chain`, `v_idea_chain`). Controlled values are glossed in [vocabulary.md](vocabulary.md).

**编号规则 / ID conventions**：人物 `P_…`，事件 `A001`–`E…`（首字母为时代），书 `W_…`，群体读者 `G_…`，机构读者 `I_…`。People `P_…`; events start with their era letter (`A001`); works `W_…`; group readers `G_…`; institutional readers `I_…`.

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

## idea_link 人际与思想关系 / Person-to-person intellectual links

| 字段 field | 中文说明 | English |
|---|---|---|
| src / dst | 两端人物编号（方向见上） | Person IDs (see direction rule above) |
| relation | 关系类型 | Relation type |
| family | 关系大类 | Relation family |
| topic | 涉及的议题 | Topic |
| certainty | 可靠性 | Reliability |
| era | 时代 | Era |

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

`A.json`–`E.json` 按时代存人物、事件、关系、书与阅读；`R.json` 阅读史；`S.json` 思想阶段；`T.json` 行迹（每人按年代的地点序列）；`G.json` 地名坐标；`map.json` 底图；`img.json` 画像清单。这些是网页用的格式，分析请用 CSV 或 SQLite。
`A.json`–`E.json` hold people, events, links, works and readings by era; `R.json` reading history; `S.json` stages; `T.json` itineraries; `G.json` gazetteer; `map.json` base map; `img.json` portrait list. These are page formats; use the CSV or SQLite for analysis.
