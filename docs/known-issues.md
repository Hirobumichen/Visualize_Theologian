# 已知问题 / Known issues

以下是编者已经知道、尚未处理的问题。提意见前可以先看一眼，避免重复；也欢迎针对这些问题提供依据。
Issues the editor already knows about. Please check before reporting; sources that help resolve them are welcome.

（统计截至 2026-12-09 / as of 2026-12-09）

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

## 数据格式 / Data format

- `reader.kind`：18 条把地名写进了“类型”栏，应为“机构/群体/个人”。 / 18 rows have a place name in `kind`.
- `work.language`：同一语言有多种写法（拉丁 / 拉丁语 / 拉丁文），待统一。 / Inconsistent language labels.
- 13 位人物没有维基数据编号；事件和书目尚未挂外部编号（如 CPL、BHL、Pleiades）。 / 13 people lack a Wikidata QID; events and works have no external IDs yet.
- 正文只有中文，英文名称层尚未做。 / No English names yet.

## 画像 / Portraits

- 古代和中世纪早期人物的画像大多是后世想象，图注已注明“后世想象”。 / Most early portraits are later imaginings, labelled as such.
- 巴西略（P_basil）的一幅抄本插图因 Commons 上查不到许可，未收入。 / One image excluded for lack of license information.

## 生成脚本 / Build scripts

- `workspace/gen/` 里的脚本写的是原工作区的绝对路径，克隆后需要先改路径才能重跑，见 `workspace/README.md`。 / Scripts use absolute paths; see `workspace/README.md`.
