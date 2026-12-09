# 编纂方法、AI 参与与审查 / Method, use of AI and review

## 1. 编纂方式 / How the data was compiled

- 范围：约 200–1530 年的拉丁教会与东方诸教会，核心为 303–1517 年的五个时代；人物选取以思想史主线为骨干，再补地方教会建立者和留下日常运作档案（巡视录、教规、告解手册、审讯记录等）的人。
- 每条事件、关系、阶段、阅读记录都尽量给出原典出处（书名与卷章）和研究文献；可靠性见 [vocabulary.md](vocabulary.md)。
- 人名译法：中文学界常见名在前，括号内为大陆天主教译名，例如“奥古斯丁（奥斯定）”；非英语人物尽量名从主人。
- 所有修改都写成裁定文件（`workspace/修订/`、`workspace/三轮审查/裁定/` 等），生成时自动套用，可以逐条追溯和撤回。

Scope: Latin and Eastern churches, c. 200–1530, with five core eras 303–1517. The core is intellectual history, extended to founders of local churches and authors of routine church records. Each record carries primary-source references and scholarship where possible. Every correction is stored as a ruling file and applied at build time, so changes are traceable and reversible.

## 2. AI 参与 / Use of AI

本库由人工智能（Anthropic 的 Claude）在项目发起人指导下起草：条目、关系、概述、出处定位和书目著录的初稿由 AI 依据原典和研究文献写出；收录原则、译名规则、存疑条目的去留由发起人决定。之后经过多轮审查（见下）。AI 起草的内容可能有“看起来合理但不存在”的出处或细节，审查的重点就是排除这类错误；补核后仍找不到证据的条目已删除。

The data was drafted by an AI system (Anthropic's Claude) under the direction of the project's author: draft entries, links, summaries, source references and bibliographic data were written by the AI from primary sources and scholarship; inclusion rules, naming conventions and decisions on doubtful entries were made by the author. The data then went through several review rounds. AI drafting can produce plausible but non-existent references or details; the reviews targeted exactly this, and entries for which no evidence could be found on re-checking were deleted.

## 3. 审查 / Review

| 轮次 | 做法 | 规模 | 结果 |
|---|---|---|---|
| 盲审（第二轮审校） | 审核者不看库，独立查人物、事件的基本事实，再与库比对 | 约 220 人、80 事件 | 裁定见 `workspace/盲审材料/第二轮/` |
| 三轮全量审查·第一轮 | 事实盲审：640 人、762 事件的生卒、任职、年份、地点 | 1402 条 | 不合 70 处，另查出地区、重复、身份混淆 |
| 第二轮 | 对照原典逐条审：阶段、行迹、关系、事件参与、研究文献、档案、阅读 | 约 18,700 条 | 1082 条有问题（约 5.8%） |
| 第三轮 | 争议条目交第三方盲审；全库一致性比对；分时代语言通读 | 争议 602 条 | 维持 62、改 482、删 34、存疑 24 |
| 补核 | 对仍无证据的条目联网补查，查不到就删除 | — | 删关系 4、阅读 6、文献 1 等 |

详见 `workspace/三轮审查/总报告.md`。审查本身也大量由 AI 执行（不同会话、互不知道对方答案），最终裁定由发起人确认。

Review details are in `workspace/三轮审查/总报告.md`. The reviews were themselves largely carried out by separate AI sessions blind to each other's answers, with final rulings confirmed by the author.

## 4. 思想主题重构（1.0）/ Topic restructuring (1.0)

旧版把人物之间的思想关系写成一条条笼统的“影响”“继承”“批判”，不分主题，也不分证据强弱。1.0 把它拆成三类记录：

- **人物交往**（`idea_link`）：师承、祝圣、通信、直接论争等可以直接证明的交往。
- **思想传播**（`idea_strand`）：某人在某个主题上如何接受、发展、修正或批判另一人的思想，并标出直接、间接还是推测。
- **立场**（`position`）：某人在某个主题上持什么看法。立场相近不等于有影响，没有接受证据的只并列立场，不画传播线。

主题共 119 个，分 10 个领域。每条思想传播和立场都附证据（`evidence`），并分开标明三件事：证据性质（直接历史证据、间接历史证据、现代学术研究、编者推断）、学界解释状态（公认、有争议、暂定、无法确定）和核验状态。旧版 1135 条思想关系逐条处理，去向记在 `legacy_idea_link`：已迁移 604、拆分迁移 129、合并迁移 6、转入其他数据系统 140、待补充证据 76、存在争议 21、经核验排除 159。

**核验状态要分清**：证据条目中“AI辅助核对”852 条，表示 AI 读到了原文或可靠译文中的相应段落并对上了内容；“仅完成出处定位”218 条，只确认出处存在；“尚未独立核验”3 条。**目前没有任何一条经过人工核对**，“AI辅助核对”不是人工核验。人工核对状态只能由有审阅人署名的登记（`workspace/主题重构/人工核验/*.tsv`）写入，整理线程自己填写的“人工核对”在合并时一律降为“尚未独立核验”。

**来源等级与证据强度**（1.2 起）：证据按来源分为四级（`evidence.source_tier`）：原典（含译本）717 条、学术研究 212 条、学术工具书 71 条、一般参考（维基百科、1907–14 年版《天主教百科全书》、展览说明等）73 条。一般参考只作研究线索，不单独证明思想传播。每条思想传播据其证据定为三档（`idea_strand.evidence_strength`）：文本依据（原典中有接触或接受的证据）、研究支持（有学术研究或原典支持，但没有直接的接触证据）、研究线索（只有一般参考或推断，作研究假说看待）；只有研究线索的人物之间，思想网画成淡色虚线。

标注规则见 `workspace/主题重构/标注指南.md`，迁移统计与字段说明见 `workspace/主题重构/文档/`。

Earlier versions recorded intellectual relations between people as undifferentiated “influence”, “inheritance” or “criticism”, without topic or strength of evidence. Version 1.0 splits them into three kinds of record: personal connections (`idea_link`), topic-based lines of transmission (`idea_strand`, marked direct, indirect or inferred) and positions (`position`). Similar positions do not imply influence; without evidence of reception they are only set side by side. There are 119 topics in 10 domains. Every line and position carries evidence, with separate marks for the nature of the evidence, the state of scholarly interpretation and the verification status. Each of the 1,135 earlier links was processed, and its outcome is recorded in `legacy_idea_link`.

**Verification status**: 852 evidence records are “AI-assisted check” (an AI read the relevant passage of the original or a reliable translation and matched the content), 218 are “reference located only” and 3 are “not independently verified”. **No record has yet been checked by a person**; an AI-assisted check is not human verification. A human-checked status can only be written from a signed entry in `workspace/主题重构/人工核验/*.tsv`.

**Source tiers and strength of evidence** (from 1.2): evidence is graded by source in four tiers (`evidence.source_tier`): primary sources, including translations (717); scholarship (212); reference works (71); and general references such as Wikipedia, the 1907–14 *Catholic Encyclopedia* and exhibition texts (73). General references serve only as research leads and never by themselves prove transmission. Each line of transmission is rated in one of three grades (`idea_strand.evidence_strength`): text-based (primary sources attest contact or reception), scholarship-supported (supported by scholarship or primary sources, but with no direct evidence of contact) and research lead (only general references or inference; a hypothesis). Pairs of people linked only by research leads are drawn with faint dashed lines in the thinker network.

## 5. 已知局限 / Known limitations

- 综述层而非史料穷尽：深度不及 PASE、PBW、Germania Sacra 等专门人物志。This is a survey layer, not an exhaustive source-by-source prosopography.
- 研究文献多据既有知识著录，书目存在与主题已核，内容未逐本核对。Scholarship entries were checked for existence and topic, not read in full.
- 很多章次出处未对照校勘本页码，已用〔章次存疑〕〔出处待核〕标出。Many chapter references are not checked against critical editions and are flagged.
- 人物选取有主观性；东方诸教会和非拉丁地区仍偏少。Selection is subjective; Eastern and non-Latin churches are under-represented.
- 正文只有中文。Content is in Chinese only.

## 6. 纠错 / Corrections

欢迎在 Issues 中指出错误，请附出处（原典卷章或研究文献页码）。
Please report errors in Issues, with a source (primary text reference or page in a scholarly work).
