# 更新记录 / Changelog

## 1.2 · 2026-12-10

- 证据分级：`evidence` 新增 `source_tier`（原典、学术研究、学术工具书、一般参考；一般参考只作研究线索）；`idea_strand` 新增 `evidence_strength`（文本依据、研究支持、研究线索）。思想网里只靠研究线索相连的人物画成淡色虚线，图例加“仅研究线索”。
- 证据改成可展开的卡片：摘要行显示来源等级、证据用途、性质、解释状态、核验状态和出处；展开后有完整书目、原文摘录、中译、核验说明与日期。
- 立场比较按分问题分表：`topic` 新增 `core_question`、`facets`、`boundary_note`，`position` 新增 `facet`、`also_topics`；主题面板列出“也属于本主题的立场”，相关主题的立场可展开查看。`position`、`idea_strand`、`evidence` 新增稳定引用键 `src_ref`。
- 数据：思想传播 416 条（新增 25、删去 8）、人物交往 512、事件 845、书 1027、阅读记录 3311；证据 1073 条（AI辅助核对 852、仅完成出处定位 218、尚未独立核验 3，人工核对 0）。
- 英文：新增的思想传播、人物交往、书名、事件标题、界面文字都已有英文（机器初译，标 MT）。

Evidence is now graded by source tier and each line of transmission by strength of evidence; lines resting only on research leads are drawn dashed. Evidence opens as a card with the full citation, quoted original, translation and verification note. Position comparison can be split by sub-question (`core_question`, `facets`, `facet`, `also_topics`), and `src_ref` gives stable reference keys. New and changed entries have English (MT).

## 1.1 · 2026-12-10

- 首页：第一次打开时显示入口页（从一个人、一个问题、时代和地方开始，或跟着导览走）；顶部加“导览”按钮。新增 `site/data/tours.json`（3 条导览）。
- 思想传播接上立场：`idea_strand` 新增 `source_position_id`、`target_position_id`、`position_link_basis`；思想传播条目显示“A 的立场 → B 的立场”。
- 思想传播接上阅读史：新增 `strand_reading.csv`（接受者读过源头人物的哪部书，248 条）；书目面板新增“与这本书相关的思想传播”。`legacy_idea_link.csv` 新增 `moved_to` 列。
- 英文：主题说明与范围注、399 条思想传播说明、667 条立场（标签、陈述、背景）、500 条人物交往说明已有英文（机器初译，逐条标 MT，待审）；主题面板、立场、思想传播、证据标注、首页、导览界面接上英文。导览正文、人物生平、事件叙述暂为中文。译文与中文原文的对应存在 `data/en/translation.csv`（带中文摘要哈希，`i18n.py --check` 查过期）。

Landing page with four ways in and three guided tours; lines of transmission now link to the positions on both ends and to matching reading records (`strand_reading.csv`); `legacy_idea_link` gains `moved_to`. English for topic descriptions, all 399 lines of transmission, all 667 positions and all 500 personal connections (machine-translated, each marked MT until reviewed), and for the new interface parts; tour text, biographies and event accounts are still Chinese.

## 1.0 · 2026-12-09

**思想主题重构 / Topic restructuring**

- 人物之间的思想关系拆成三类：人物交往（`idea_link`，500 条）、按主题的思想传播（`idea_strand`，399 条）、立场（`position`，278 人 667 条）。新增主题 119 个、10 个领域。
- 新增 8 张表：`topic_domain`、`topic`、`topic_relation`、`idea_strand`、`position`、`evidence`、`evidence_link`、`legacy_idea_link`；网页数据新增 `site/data/TP.json`；生成流程新增 `workspace/gen/topics.py`，原料在 `workspace/主题重构/`。
- **不兼容改动**：`idea_link.csv` 现在只含人物交往。旧版 1135 条思想关系原样存进 `legacy_idea_link`，每条注明去向（已迁移 604、拆分 129、合并 6、转入其他数据系统 140、待补充证据 76、存在争议 21、经核验排除 159）。
- 证据分开标注证据性质、学界解释状态和核验状态。目前人工核对 0 条，AI辅助核对 816 条，仅完成出处定位 200 条。
- 网页：思想网可按主题筛选，连线按关系类型着色（继承·发展 绿、修正 黄、批判 红虚线、援引·未明 灰、人物交往 浅灰点线），悬停看说明；新增主题面板（定义、上下位、立场比较、思想传播、争议）；人物面板新增“思想主题与立场”“思想传播”“人物交往”。谱系思维导图顶部加“按主题看”，连线标“关系·主题”，选定主题后卡片显示该人在此主题上的立场。
- 文档：`docs/schema.md`、`docs/vocabulary.md`、`docs/method.md` 增补相应说明。

Intellectual relations are split into personal connections, topic-based lines of transmission and positions (119 topics in 10 domains), with evidence and verification status for each. **Breaking change:** `idea_link.csv` now holds personal connections only; the 1,135 earlier links are archived in `legacy_idea_link` with their outcomes. No record has yet been checked by a person. The page gains a topic filter, topic panels, position comparison and topic-aware lineage mind maps.

**英文界面（试行） / English interface (beta)**


- 顶部加“中文 / English / 中 / EN”切换（也可用 `?lang=en`）。858 个人名、1000 个书名（附原文书名）、1484 个地名、402 个读者、247 份档案、834 个事件标题、891 个词表值以及身份、学派都有英文；正文仍为中文。新增 `data/en/`、`workspace/gen/i18n.py`、`docs/translation.md`。
  English interface (beta) with a language switch; English names, titles, places, vocabulary and event titles; running text still Chinese. Adds `data/en/`, `workspace/gen/i18n.py`, `docs/translation.md`.

## 0.9 · 2026-12-09

首次发布到 GitHub。数据为三轮全量审查与补核之后的版本：858 人、834 事件、1135 条人际关系、872 条事件关系、1000 部书、3309 条阅读记录、897 幅画像。
First GitHub release, after the three-round review and re-checking.
