# 英文层 / English layer

库的正文是中文。英文层分两步做：先做界面、受控词表和专名（人名、书名、地名、读者名、档案题名、事件标题），再做正文。本文件说明英文写法的标准、文件放在哪里、怎么标注审读状态。

The database is written in Chinese. The English layer comes in two steps: first the interface, controlled vocabulary and names (people, works, places, readers, records, event titles); the running text comes later. This file sets out the English conventions, where the files live and how review status is recorded.

## 现状 / Status (2026-12-09)

| 层 / layer | 覆盖 / coverage | 来源 / source | 审读 / review |
|---|---|---|---|
| 界面 / interface | 全部 / all | 编者 + AI | 未审 / unreviewed |
| 受控词表 / vocabulary | 891 个值 / values | AI，对齐 `docs/vocabulary.md` | 未审 |
| 人名 / people | 858 / 858 | 644 取英文维基百科或维基数据，214 人工指定 / 644 from English Wikipedia or Wikidata, 214 set by hand | 未审 |
| 书名 / works | 1000 / 1000 | AI | 未审 |
| 地名 / places | 1484 / 1484 | 742 维基数据，742 AI 或人工 / 742 Wikidata, 742 AI or hand | 未审 |
| 读者、档案题名 / readers, records | 402 + 247 | AI | 未审 |
| 事件标题 / event titles | 834 / 834 | AI | 未审 |
| 身份、学派、作者名 / roles, schools, author names | 全部 / all | AI | 未审 |
| 正文（生平、经过、注释、出处、关系主题）/ running text | 0 | — | — |

网页的英文模式（`?lang=en`）里，凡是机器初译、还没审过的条目都在标题旁标 **MT**；来自维基百科或维基数据标签的人名、地名不标。正文没有英文时显示中文，灰色。

In the English page (`?lang=en`), entries whose English is an unreviewed AI draft carry **MT** next to the title; names taken from Wikipedia or Wikidata labels are not marked. Running text without English is shown in Chinese, in gray.

## 写法标准 / Conventions

1. **人名**用英语学界通行写法，以《牛津基督教会辞典》（ODCC）、英文维基百科条目名为准：Augustine of Hippo、John Wyclif、Hrabanus Maurus、Gregory the Great。本族语写法、拉丁写法放进“又名”（`alias_en`）。不按“名从主人”改英文名。
   **People**: the form usual in English scholarship (ODCC, English Wikipedia article titles). Vernacular and Latin forms go in `alias_en`.
   - 教宗写 “Pope X”，惯称例外（Gregory the Great、Leo the Great）；科普特牧首不加 Pope。 / Popes as “Pope X”, except customary names; Coptic patriarchs without “Pope”.
   - 去掉 Saint、St.、Blessed 等敬称。 / No honorifics.
2. **书名**给英文译名（`title_en`），另存原文书名（`title_orig`）。学界习惯直接引原文书名的（*Summa theologiae*、*Dictatus papae*、*Unam sanctam*），英文栏也用原文。
   **Works**: an English title plus the original title; where scholars cite the original (*Summa theologiae*), the English field uses it too.
3. **地名**用英语通行形式（Cologne、Kiev、Constantinople、Chang’an）；古地名用古典形式（Nicomedia、Ctesiphon）。
   **Places**: usual English forms; classical forms for ancient places.
4. **拼写与格式**：美式拼写，体例依《芝加哥手册》（Chicago Manual of Style）。弯引号与撇号（’ “ ”）。
   **Spelling and style**: American spelling, Chicago style, curly quotes.
5. **关系词**的方向：库里 a→b 表示“b 怎样对待 a”，页面显示为 “A [关系] B”，所以英文多用被动或 “of”：teacher of、criticized by、inherited by、opposed by。
   **Relations**: a→b means how b treats a; the page shows “A [relation] B”, hence “teacher of”, “criticized by”.
6. **固定标记 / fixed markers**

   | 中文 | English |
   |---|---|
   | 〔存疑〕 | [uncertain] |
   | 〔章次存疑〕 | [chapter reference uncertain] |
   | 〔出处待核〕 | [source to be verified] |
   | 确 / 有争议 / 推测 / 史料 | established / disputed / conjectural / attested |
   | 约 | c. |
   | 活跃 | fl. |

## 文件 / Files

| 文件 / file | 内容 / contents | 主键 / key |
|---|---|---|
| `data/en/vocab_en.csv` | 受控词表，按字段分开（同一个中文词在不同字段英文可能不同） / vocabulary by field | `field` + `zh` |
| `data/en/person_en.csv` | 人名、又名、维基数据编号与标签 / names, aliases, Wikidata | `id` |
| `data/en/work_en.csv` | 书名、原文书名 / titles, original titles | `id` |
| `data/en/place_en.csv` | 地名、维基数据编号 / place names, Wikidata | `name_zh` |
| `data/en/reader_en.csv` | 群体与机构读者 / group and institutional readers | `id` |
| `data/en/document_en.csv` | 地方教会档案题名 / record titles | `person` + `title_zh` |
| `data/en/label_en.csv` | 身份、学派、作者名、参与事件的角色 / roles, schools, author names, roles in events | `kind` + `zh` |
| `data/en/translation.csv` | 正文译文（目前只有事件标题） / running text (event titles so far) | `table` + `row_id` + `field` |

`translation.csv` 每行记下中文原文的指纹 `zh_hash`（SHA-1 前 10 位）。中文改了而英文没跟上，指纹就对不上，这条英文自动不上页面，页面退回中文，等重译。

Each row of `translation.csv` stores `zh_hash`, a fingerprint of the Chinese source. When the Chinese changes, the fingerprint no longer matches, the English is withheld from the page and the entry waits for retranslation.

### 两个状态栏 / Two status columns

- `method`（怎么来的 / origin）：`wd` 维基数据或维基百科；`ref` 参考书；`ai` AI 初译；`human` 人工翻译；人名表里的 `basis` 用 `WP` / `WD` / `manual`。
- `review`（审到哪一步 / review）：`未审` unreviewed；`抽检批次` passed batch sampling；`已审` reviewed；`待重译` to be retranslated。**“已审”只由编者 Hirobumichen 标。**
  “已审” (reviewed) is set only by the editor.

审读分层：名字与词表全部过目；核心约 150 人、150 个事件全部过目；其余按批次抽 5%。
Review tiers: all names and vocabulary; all of about 150 core people and 150 core events; 5% batch samples for the rest.

## 生成 / Build

```sh
python3 workspace/gen/i18n.py          # 合成 site/data/en.json，打印覆盖率 / build en.json, print coverage
python3 workspace/gen/i18n.py --check  # 只检查；有过期译文时退出码非零 / check only; non-zero exit on stale entries
```

`site/data/en.json` 由脚本生成，不要手改。改英文请改 `data/en/*.csv`。
`site/data/en.json` is generated; edit `data/en/*.csv` instead.

## 参与 / Contributing

欢迎指出不通行或错误的英文写法：在网页详情底部点 “Report an error or add to this entry”，或开 issue，选 “英文译文 / English translation”。请附依据（参考书、学界常用写法的出处）。意见由编者审过才采纳。

Corrections to English forms are welcome via the report link or an issue (choose “英文译文 / English translation”). Please cite a reference work or scholarly usage. The editor reviews every suggestion before adopting it.
