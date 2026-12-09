# 数据与文档许可 / Data and documentation license

## 1. 本项目的数据与文档 / Data and documentation of this project

以下内容采用 **知识共享 署名 4.0 国际许可协议（CC BY 4.0）**：
<https://creativecommons.org/licenses/by/4.0/deed.zh-hans>

- `data/csv/*.csv`、`data/church_history.sqlite`
- `site/data/*.json`（`img.json` 中的画像文件本身除外，见第 2 节）
- `workspace/` 下的数据、裁定文件与说明文档（`workspace/gen/` 下的代码除外，代码用 MIT，见 `LICENSE`）
- `README.md`、`README.en_us.md`、`docs/` 下的全部文档

The following are licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**:
<https://creativecommons.org/licenses/by/4.0/>
the CSV files and SQLite database under `data/`, the JSON files under `site/data/` (except the portrait images themselves, see section 2), the data, rulings and notes under `workspace/` (except code under `workspace/gen/`, which is MIT), `README.md` and everything under `docs/`.

署名方式 / Attribution: 请按 `CITATION.cff` 引用，至少写明“教会史网络（约 200–1530）/ Church History Network, c. 200–1530”、作者和仓库地址。
Please cite as given in `CITATION.cff`; at minimum name the dataset, the author and the repository URL.

这里许可的是本项目整理、撰写的内容：条目的选取与编排、关系的判定、中文概述与说明、书目著录。史实本身和古代原典不受版权保护；研究文献条目只著录书目并用自己的话概述论点，不复制原书文字。
What is licensed is this project's own work: selection and arrangement, relationship judgements, Chinese summaries and notes, and bibliographic descriptions. Historical facts and ancient source texts are not subject to copyright; the scholarship entries give bibliographic data and a paraphrase of the argument, not text copied from the works cited.

## 2. 画像不在上述许可之内 / Portraits are NOT covered by the above

`site/img/` 下的画像均来自维基共享资源（Wikimedia Commons），版权与许可属于各自的作者或权利人，**每幅沿用 Commons 上的原许可**。逐幅的作者、许可与原始链接见 `data/portraits.csv` 和 `docs/portraits.md`。

- 公有领域（含 PD-Art、PD-old 等）：可自由使用，建议仍注明出处。PD-Art 指对公有领域平面艺术品的忠实翻拍，在美国不产生新版权，个别国家可能不同。
- CC BY / CC BY-SA / GFDL / FAL 等自由许可：再使用时必须署作者名、注明许可并链接原文件页；CC BY-SA 和 GFDL 的图片如经修改，须以相同许可发布。
- 许可无法核实的画像不放进本仓库。

The portraits in `site/img/` come from Wikimedia Commons. Copyright belongs to their respective authors or rights holders, and **each image keeps its original Commons license**. Author, license and source link for every image are listed in `data/portraits.csv` and `docs/portraits.md`. Public-domain images (including PD-Art) may be reused freely; images under CC BY, CC BY-SA, GFDL, FAL etc. require attribution to the author, the license name and a link to the file page, and share-alike terms where applicable. Images whose license could not be verified are not included.

## 3. 其他第三方数据 / Other third-party data

| 内容 | 来源 | 许可 |
|---|---|---|
| 人物的维基数据编号（`person.wikidata`） | Wikidata | CC0 |
| 地图底图（`workspace/gen/land50.json`、`lakes.json`、`rivers.json`，以及由此生成的 `site/data/map.json`） | Natural Earth 1:50m | 公有领域 / Public domain |
| 地点坐标（`place.csv`） | 本项目整理，参考各类历史地图与地名表 | CC BY 4.0 |

## 4. 免责 / Disclaimer

本数据由 AI 协助起草、经多轮审查与人工裁定整理而成，仍可能有错误，详见 `docs/method.md`。引用具体史实请以原典和研究文献为准。
This dataset was drafted with AI assistance and then reviewed in several rounds with human rulings; errors remain possible (see `docs/method.md`). For any specific fact, rely on the primary sources and scholarship cited.
