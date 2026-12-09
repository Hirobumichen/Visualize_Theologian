# 参与纠错与补充 / Contributing

谢谢你愿意帮忙。本库最需要的是**带出处的纠错**。
Thank you for helping. What this dataset needs most is **corrections with sources**.

## 怎么提 / How to report

1. **针对某一条记录**：在网页详情页底部点“对这一条报错或补充”，或在 Issues 里选“纠错”模板。编号会自动填好。
   **About one record**: click the report link at the bottom of the detail panel, or open an Issue with the *Correction* template.
2. **建议新增**人物、事件、关系、阅读记录或书目：选“新增条目建议”模板。
   **Suggest a new record**: use the *Suggest a new record* template.
3. **大问题**（收录原则、译名规则、分期、分类）：请到 Discussions。
   **General questions** (scope, naming, periodisation): use Discussions.

先看一下 [已知问题](docs/known-issues.md)，避免重复。 / Please check [known issues](docs/known-issues.md) first.

## 什么样的意见最好处理 / What makes a report useful

- **写明依据**：原典给书名和卷章（如“优西比乌《教会史》6.2”），研究给作者、书名、页码。有在线链接最好。
  **Give a source**: book and chapter for primary texts, author/title/page for scholarship; a link helps.
- **一条意见只说一件事**，方便逐条裁定。 / **One issue per report.**
- 关系有方向：`src → dst` 表示 dst 如何对待 src（师 → 徒，被批判者 → 批判者），提“方向反了”之前请先对照这条规则。
  Links are directed (teacher → pupil, criticised → critic); please check this rule before reporting a reversed link.

## 意见怎么处理 / How reports are handled

1. 编者核对依据，决定采纳、部分采纳、存疑或不采纳，并在 Issue 里说明理由。
2. 采纳的意见写成裁定文件（`workspace/` 下），生成时自动套用，可以追溯、可以撤回，和本库历次审查的做法一样。
3. 每次更新发布一个新版本，在 `CHANGELOG.md` 里列出改动并致谢提出者（用 GitHub 用户名；不想署名请在 Issue 里说明）。

The editor checks the source and accepts, partly accepts, marks as disputed or declines, giving reasons in the Issue. Accepted changes are written as ruling files under `workspace/` and applied at build time. Each release lists changes in `CHANGELOG.md` and thanks contributors by GitHub username (say so if you prefer not to be named).

## 许可 / License

提交的内容将按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 并入本数据库。请不要提交受版权保护的大段原文，概述或简短引用即可。
Contributions are incorporated under CC BY 4.0. Please do not paste long copyrighted passages; summarise or quote briefly.

## 交流规范 / Conduct

就事论事，尊重不同的学术观点和宗教立场。库中“异端”“分裂”等用语是历史上教会的判定，不代表编者立场。
Keep discussion factual and respectful of different scholarly views and religious positions. Terms such as "heresy" or "schism" record historical church judgements, not the editor's position.
