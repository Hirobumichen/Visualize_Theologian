# 已知问题 / Known issues

以下是编者已经知道、尚未处理的问题。提意见前可以先看一眼，避免重复；也欢迎针对这些问题提供依据。
Issues the editor already knows about. Please check before reporting; sources that help resolve them are welcome.

（统计截至 2026-12-09，1.0 / as of 2026-12-09, version 1.0）

## 出处 / Sources

- **〔出处待核〕25 处**：审核者认为出处可信，但没有在线看到原文。 / 25 references judged credible but not seen in the original.
- **〔章次存疑〕16 处**：书名可靠，卷章号未对照校勘本，多见于地方教会人物的圣徒传。 / 16 chapter references not checked against critical editions, mostly saints' Lives.
- **“未能核对” 41 处**（阶段 38、事件 3）：史料原文无法查到。 / 41 places where the source text could not be located.
- **研究文献**多据既有知识著录，书目存在与主题已核，内容未逐本核对；270 位人物没有简要研究文献栏（`person.scholarship`），但大多在 `person_lit` 里有条目。 / Scholarship entries were checked for existence and topic, not read in full.

## 内容 / Content

- **〔存疑〕约 330 处**：紧跟在具体说法之后，表示史料有分歧或只有孤证。这是有意保留的标记，不是错误；但如果你有能定案的依据，欢迎提出。 / About 330 inline "disputed" markers, kept deliberately; decisive evidence is welcome.
- **覆盖不均**：以拉丁西方为主，东方诸教会（叙利亚、亚美尼亚、格鲁吉亚、科普特、埃塞俄比亚、罗斯等）和北非、中亚偏少。 / Coverage is weighted to the Latin West; Eastern churches, North Africa and Central Asia are thin.
- **人物选取**以思想史为主干，再补地方教会；收谁不收谁有主观性，欢迎到讨论区提。 / Selection is subjective; please discuss in Discussions.
- **译名**：常见名加括注天主教译名、非英语人物名从主人，是本库的规则；个别自拟音译可能不通行。 / Some transliterations are the editor's own.

## 思想主题与立场 / Topics and positions

- **尚无人工核对**：思想传播与立场的 1018 条证据中，AI辅助核对 816、仅完成出处定位 200、尚未独立核验 2，人工核对 0。 / None of the 1,018 evidence records has been checked by a person.
- **旧关系未落实 237 条**：待补充证据 76、存在争议 21、转入其他数据系统 140（多数应补进阅读史，少数应进事件表或任职记录）。清单见 `workspace/主题重构/待补充与排除清单.csv`。 / 237 earlier links still await evidence, are disputed, or are to be moved to other tables.
- **立场覆盖**：目前 278 人有立场记录，计划约 300 人；119 个主题中有 6 个尚无立场。 / Positions cover 278 people so far; 6 of 119 topics have none.
- **英文界面**：主题名有英文，主题面板和人物面板中的立场、传播说明仍为中文。 / In the English interface, topic names are in English but panel texts are still Chinese.

## 数据格式 / Data format

- `reader.kind`：18 条把地名写进了“类型”栏，应为“机构/群体/个人”。 / 18 rows have a place name in `kind`.
- `work.language`：同一语言有多种写法（拉丁 / 拉丁语 / 拉丁文），待统一。 / Inconsistent language labels.
- 13 位人物没有维基数据编号；事件和书目尚未挂外部编号（如 CPL、BHL、Pleiades）。 / 13 people lack a Wikidata QID; events and works have no external IDs yet.

## 英文层 / English layer

- 英文界面是试行版：专名、词表、事件标题都有英文，但大多是 AI 初译，尚未审读（网页上标 MT）。正文（生平、经过、出处、关系主题）还没有英文。 / The English interface is a beta: names, vocabulary and event titles are mostly unreviewed AI drafts (marked MT); running text is not yet translated.
- 214 个人名是人工指定的英文形式（维基百科条目名不合适时），待编者逐条确认。 / 214 English personal names were set by hand and await review.
- 约 40 个地名是音译或比定未核，`place_en.csv` 的备注栏写着“存疑”。 / About 40 place names are transliterations or unverified identifications.
- 21 处行迹、事件或人物的地点栏写的是说明文字（如“不详（可能在阿维尼翁）”“圣灵修院（坐标应为约 48.50, 3.55）”），英文页只能部分翻译，待清理成规范地名。 / 21 place fields contain notes instead of place names.

## 画像 / Portraits

- 古代和中世纪早期人物的画像大多是后世想象，图注已注明“后世想象”。 / Most early portraits are later imaginings, labelled as such.
- 巴西略（P_basil）的一幅抄本插图因 Commons 上查不到许可，未收入。 / One image excluded for lack of license information.

## 生成脚本 / Build scripts

- `workspace/gen/` 里的脚本写的是原工作区的绝对路径，克隆后需要先改路径才能重跑，见 `workspace/README.md`。 / Scripts use absolute paths; see `workspace/README.md`.
