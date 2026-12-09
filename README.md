# 教会史网络（约 200–1530）

**简体中文** | [English](README.en_us.md)

> 因为高强度的ai参与内容，本项目中有大量ai言ai语，笔者正以人力筛选并广泛定位的方式对内容进行修正。

一个可检索的教会史资料库：把约 200 年到 1530 年间拉丁教会与东方诸教会的**人物、事件、思想关系和阅读史**连成一张网，每条记录标出原典出处、研究文献和可靠性。

> 正文为中文；结构、字段说明和词表为中英对照。

## 规模

| | 数量 |
|---|---|
| 人物 | 858（843 位带维基数据编号） |
| 事件 | 845 |
| 人物交往 | 512 |
| 思想主题 | 119（10 个领域） |
| 按主题的思想传播 | 416 |
| 立场 | 667（278 人，113 个主题） |
| 思想传播与立场的证据 | 1,073（人工核对 0） |
| 事件关系 | 875 |
| 人物参与事件 | 1,011 |
| 生平与思想阶段 | 3,588 |
| 行迹点 | 5,402 |
| 书 | 1,027 |
| 群体与机构读者 | 403 |
| 阅读记录 | 3,311 |
| 档案 | 247 |
| 研究文献 | 3,018 |
| 地点 | 1,486 |
| 画像 | 897（471 人） |

五个时代：教父时代（303–590）· 修道时代（590–1050）· 改革与教权时代（1050–1300）· 危机时代（1300–1450）· 改革前夜（1450–1517）。

## 在线浏览

打开 [GitHub Pages 网页](https://hirobumichen.github.io/Visualize_Theologian/)，或本地的 `site/index.html`。顶部切换事件网、思想网、阅读史；看法有全景时间轴、谱系（思维导图，可沉浸阅读）、传统之间、地图、数据表。思想网可按主题筛选，点主题能看到定义、各人立场的比较和思想传播。右上角“设置”可让页眉自动隐藏、详情改为弹出浮窗。

**英文界面（试行）**：顶部可切换“中文 / English / 中 / EN”，也可直接打开[英文页](https://hirobumichen.github.io/Visualize_Theologian/site/?lang=en)。人名、书名、地名、类别、关系和事件标题已有英文，生平、经过、出处等正文仍是中文（灰色显示）。英文大多是 AI 初译、尚未审读，标 **MT**。写法标准与文件见 [docs/translation.md](docs/translation.md)。

本地预览：在仓库根目录运行 `python3 -m http.server`，再打开 <http://localhost:8000/site/>。

## 数据

| 路径 | 内容 |
|---|---|
| `data/csv/` | 15 张表，UTF-8 CSV，表头英文 |
| `data/church_history.sqlite` | 同样的表加三个视图 |
| `data/en/` | 英文名称层（人名、书名、地名、词表、事件标题）及审读状态 |
| `data/portraits.csv` | 画像清单：作者、许可、Commons 链接 |
| `site/` | 网页与网页用 JSON、画像图片 |
| `workspace/` | 生成数据的原料、裁定文件与脚本 |
| `docs/` | 字段说明、词表、方法、画像来源 |

- 字段说明：[docs/schema.md](docs/schema.md)
- 词表：[docs/vocabulary.md](docs/vocabulary.md)
- 方法、AI 参与与审查：[docs/method.md](docs/method.md)
- 画像来源与许可：[docs/portraits.md](docs/portraits.md)
- 英文层：[docs/translation.md](docs/translation.md)

示例查询（SQLite）：谁读过波爱修斯《哲学的慰藉》

```sql
SELECT r.year, r.mode, COALESCE(p.name, rd.name) AS reader, r.source
FROM reading r
JOIN work w ON w.id = r.work
LEFT JOIN person p ON p.id = r.reader
LEFT JOIN reader rd ON rd.id = r.reader
WHERE w.title LIKE '%哲学的慰藉%'
ORDER BY r.year;
```

## 可靠性

- 每条记录尽量给出原典出处（书名与卷章）和研究文献。
- 可靠性（字段 `certainty`）分四级：确、史料、有争议、推测。正文中的〔出处待核〕〔章次存疑〕表示出处尚未对照原文。
- 关系有方向：`src → dst` 表示 dst 如何对待 src（师 → 徒，被批判者 → 批判者）。
- 思想网分三类记录：人物交往、按主题的思想传播（继承、发展、修正、批判、援引）和各人的立场。立场相近不等于有影响，没有接受证据的只并列立场。
- 思想传播和立场的每条证据都标出核验状态。**目前没有人工核对过的记录**：“AI辅助核对”（852 条）表示 AI 读到了原文或可靠译文的相应段落并对上了内容，不等于人工核验；“仅完成出处定位”（218 条）只确认出处存在。详见 [docs/method.md](docs/method.md)。
- 经过盲审和三轮全量审查（约 2,500 条裁定），补核后仍无证据的条目已删除。

## AI 参与

本库由 AI（Anthropic 的 Claude）在编者指导下起草，审查也大量由彼此独立的 AI 会话完成，收录原则、译名规则和存疑条目的去留由编者决定。仍可能有错误，引用具体史实请以原典和研究为准。详见 [docs/method.md](docs/method.md)。

## 相关项目

本库是综述与索引层，深度不及专门人物志；人物带维基数据编号，便于和专门库对接，如
[PASE](https://pase.ac.uk)、[PBW](https://db.pbw.kcl.ac.uk)、Germania Sacra、[RAG](https://rag.badw.de)、[Cult of Saints in Late Antiquity](https://www.sds.ox.ac.uk/cult-saints-late-antiquity)、[Syriaca.org](https://syriaca.org)、[Mapping Manuscript Migrations](https://repository.upenn.edu/mss_sims/vol6/iss1/5)、Schoenberg Database of Manuscripts、[Clavis Clavium](https://about.brepolis.net/2025/03/12/clavis-clavium-has-been-updated/)。

## 许可

| 对象 | 许可 |
|---|---|
| 数据与文档 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，见 [LICENSE-DATA.md](LICENSE-DATA.md) |
| 代码（`workspace/gen/`、`site/index.html`） | MIT，见 [LICENSE](LICENSE) |
| 画像 | 每幅沿用 Wikimedia Commons 原许可，见 [docs/portraits.md](docs/portraits.md) |
| 地图底图 | Natural Earth，公有领域 |
| 维基数据编号 | CC0 |

## 引用

见 [CITATION.cff](CITATION.cff)。例：

> Hirobumichen.《教会史网络（约 200–1530）》. Version 1.0, 2026. https://github.com/Hirobumichen/Visualize_Theologian

## 纠错与建议

欢迎指出错误或建议补充：网页每条记录底部有“对这一条报错或补充”，也可以直接在 [Issues](https://github.com/Hirobumichen/Visualize_Theologian/issues) 里选模板提交。请附出处（原典卷章或研究文献页码）。做法见 [CONTRIBUTING.md](CONTRIBUTING.md)，已知问题见 [docs/known-issues.md](docs/known-issues.md)，更新记录见 [CHANGELOG.md](CHANGELOG.md)。
