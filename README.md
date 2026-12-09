# 教会史网络（约 200–1530）<br>Church History Network, c. 200–1530

> 因为高强度的ai参与内容，本项目中有大量ai言ai语，笔者正以人力筛选并广泛定位的方式对内容进行修正。

一个可检索的教会史资料库：把约 200 年到 1530 年间拉丁教会与东方诸教会的**人物、事件、思想关系和阅读史**连成一张网，每条记录标出原典出处、研究文献和可靠性。

A searchable network of **people, events, intellectual relations and reading history** in the Latin and Eastern churches, c. 200–1530, with primary sources, scholarship and a reliability rating for every record.

> 正文为中文；结构、字段说明和词表为中英对照。<br>
> Content is in Chinese; structure, field descriptions and controlled vocabularies are bilingual (Chinese / English).

## 规模 / At a glance

| | 数量 count |
|---|---|
| 人物 people | 858（843 位带维基数据编号 / with Wikidata QID） |
| 事件 events | 834 |
| 人际与思想关系 person-to-person links | 1,135 |
| 事件关系 event-to-event links | 872 |
| 人物参与事件 people in events | 988 |
| 生平与思想阶段 life/thought stages | 3,588 |
| 行迹点 itinerary points | 5,402 |
| 书 works | 1,000 |
| 群体与机构读者 group & institutional readers | 402 |
| 阅读记录 reading records | 3,309 |
| 档案 records left by persons | 247 |
| 研究文献 scholarship entries | 3,018 |
| 地点 places | 1,484 |
| 画像 portraits | 897（471 人 / people） |

五个时代 / Five eras: 教父时代 Patristic (303–590) · 修道时代 Monastic (590–1050) · 改革与教权时代 Reform and papal power (1050–1300) · 危机时代 Crisis (1300–1450) · 改革前夜 Eve of the Reformation (1450–1517)。

## 在线浏览 / Browse

打开 `site/index.html`（或本仓库的 GitHub Pages）。顶部切换事件网、思想网、阅读史；看法有全景时间轴、谱系、传统之间、地图、数据表。
Open `site/index.html` (or the GitHub Pages site). Switch between the event network, the intellectual network and reading history; views include timeline, genealogy, between-traditions matrix, map and table.

本地预览 / Local preview: `python3 -m http.server` in the repository root, then open <http://localhost:8000/site/>.

## 数据 / Data

| 路径 path | 内容 contents |
|---|---|
| `data/csv/` | 15 张表，UTF-8 CSV，表头英文 / 15 tables, UTF-8, English headers |
| `data/church_history.sqlite` | 同样的表加三个视图 / same tables plus three views |
| `data/portraits.csv` | 画像清单：作者、许可、Commons 链接 / portrait list with author, license, Commons link |
| `site/` | 网页与网页用 JSON、画像图片 / web page, page JSON, portrait images |
| `workspace/` | 生成数据的原料、裁定文件与脚本 / build sources, rulings and scripts |
| `docs/` | 字段说明、词表、方法、画像来源 / schema, vocabulary, method, portrait credits |

- 字段说明 / Schema: [docs/schema.md](docs/schema.md)
- 词表 / Vocabulary: [docs/vocabulary.md](docs/vocabulary.md)
- 方法、AI 参与与审查 / Method, use of AI and review: [docs/method.md](docs/method.md)
- 画像来源与许可 / Portrait credits: [docs/portraits.md](docs/portraits.md)

示例查询 / Example query (SQLite) — 谁读过波爱修斯《哲学的慰藉》/ who read Boethius' *Consolation*:

```sql
SELECT r.year, r.mode, COALESCE(p.name, rd.name) AS reader, r.source
FROM reading r
JOIN work w ON w.id = r.work
LEFT JOIN person p ON p.id = r.reader
LEFT JOIN reader rd ON rd.id = r.reader
WHERE w.title LIKE '%哲学的慰藉%'
ORDER BY r.year;
```

## 可靠性 / Reliability

- 每条记录尽量给出原典出处（书名与卷章）和研究文献。Each record gives primary-source references and scholarship where possible.
- 可靠性 / reliability（字段 `certainty`）：确 established · 史料 attested · 有争议 disputed · 推测 conjectural。正文中的〔出处待核〕〔章次存疑〕表示出处尚未对照原文。Inline markers flag references not yet checked against the original.
- 关系有方向：`src → dst` 表示 dst 如何对待 src（师 → 徒，被批判者 → 批判者）。Links are directed: teacher → pupil, criticised → critic.
- 经过盲审和三轮全量审查（约 2,500 条裁定），补核后仍无证据的条目已删除。The data went through blind review and a three-round full review (about 2,500 rulings); entries still lacking evidence after re-checking were deleted.

## AI 参与 / Use of AI

本库由 AI（Anthropic 的 Claude）在编者指导下起草，审查也大量由彼此独立的 AI 会话完成，收录原则、译名规则和存疑条目的去留由编者决定。仍可能有错误，引用具体史实请以原典和研究为准。详见 [docs/method.md](docs/method.md)。

The data was drafted by an AI system (Anthropic's Claude) under the editor's direction, and largely reviewed by independent AI sessions; inclusion rules, naming conventions and decisions on doubtful entries were made by the editor. Errors remain possible; for any specific fact rely on the sources cited. See [docs/method.md](docs/method.md).

## 相关项目 / Related projects

本库是综述与索引层，深度不及专门人物志；人物带维基数据编号，便于和专门库对接。This is a survey and index layer, not an exhaustive prosopography; Wikidata QIDs allow linking to specialist resources such as
[PASE](https://pase.ac.uk), [PBW](https://db.pbw.kcl.ac.uk), Germania Sacra, [RAG](https://rag.badw.de), [Cult of Saints in Late Antiquity](https://www.sds.ox.ac.uk/cult-saints-late-antiquity), [Syriaca.org](https://syriaca.org), [Mapping Manuscript Migrations](https://repository.upenn.edu/mss_sims/vol6/iss1/5), Schoenberg Database of Manuscripts, and [Clavis Clavium](https://about.brepolis.net/2025/03/12/clavis-clavium-has-been-updated/).

## 许可 / Licenses

| 对象 | 许可 |
|---|---|
| 数据与文档 data & docs | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — 见 [LICENSE-DATA.md](LICENSE-DATA.md) |
| 代码（`workspace/gen/`、`site/index.html`） code | MIT — 见 [LICENSE](LICENSE) |
| 画像 portraits | 每幅沿用 Wikimedia Commons 原许可 / each keeps its Commons license — 见 [docs/portraits.md](docs/portraits.md) |
| 地图底图 base map | Natural Earth，公有领域 / public domain |
| 维基数据编号 Wikidata IDs | CC0 |

## 引用 / How to cite

见 [CITATION.cff](CITATION.cff)。例 / e.g.:

> Hirobumichen. 《教会史网络（约 200–1530）》/ *Church History Network, c. 200–1530*. Version 0.9, 2026. https://github.com/Hirobumichen/Visualize_Theologian

## 纠错与建议 / Corrections and suggestions

欢迎指出错误或建议补充：网页每条记录底部有“对这一条报错或补充”，也可以直接在 [Issues](https://github.com/Hirobumichen/Visualize_Theologian/issues) 里选模板提交。请附出处（原典卷章或研究文献页码）。做法见 [CONTRIBUTING.md](CONTRIBUTING.md)，已知问题见 [docs/known-issues.md](docs/known-issues.md)，更新记录见 [CHANGELOG.md](CHANGELOG.md)。

Corrections and suggestions are welcome: use the report link at the bottom of each record on the page, or open an [Issue](https://github.com/Hirobumichen/Visualize_Theologian/issues) with a template. Please include a source. See [CONTRIBUTING.md](CONTRIBUTING.md), [known issues](docs/known-issues.md) and the [changelog](CHANGELOG.md).
