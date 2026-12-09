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

## 4. 已知局限 / Known limitations

- 综述层而非史料穷尽：深度不及 PASE、PBW、Germania Sacra 等专门人物志。This is a survey layer, not an exhaustive source-by-source prosopography.
- 研究文献多据既有知识著录，书目存在与主题已核，内容未逐本核对。Scholarship entries were checked for existence and topic, not read in full.
- 很多章次出处未对照校勘本页码，已用〔章次存疑〕〔出处待核〕标出。Many chapter references are not checked against critical editions and are flagged.
- 人物选取有主观性；东方诸教会和非拉丁地区仍偏少。Selection is subjective; Eastern and non-Latin churches are under-represented.
- 正文只有中文。Content is in Chinese only.

## 5. 纠错 / Corrections

欢迎在 Issues 中指出错误，请附出处（原典卷章或研究文献页码）。
Please report errors in Issues, with a source (primary text reference or page in a scholarly work).
