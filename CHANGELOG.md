# 更新记录 / Changelog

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
