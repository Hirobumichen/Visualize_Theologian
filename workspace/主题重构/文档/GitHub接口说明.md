# 给 GitHub 发布线程的接口说明（主题重构，2026-12-09）

## 新增与变化的文件
- `page/data/TP.json`（新）：主题、思想线、立场、证据、旧关系去向。网页加载它后，**思想网的连线全部由它生成**，A–E.json 里的 ideaLinks 已不再用于画图（仍保留在文件里）。
- `page/index.html`：新增主题筛选（思想网工具栏）、主题面板（定义、上下位、立场比较、思想传播、争议）、人物面板“思想主题与立场”“思想传播”“人物交往”三节，连线按关系类型着色（继承·发展 绿、修正 黄、批判 红虚线、援引·未明 灰、仅人物交往 浅灰），连线悬停提示。
- `page/db/` 新增 8 个 CSV：topic_domain、topic、topic_relation、idea_strand、position、evidence、evidence_link、legacy_idea_link。
- `page/db/idea_link.csv`：**含义变了**，现在只含人物交往（500 条），旧的 1135 条在 legacy_idea_link.csv。
- SQLite 同步新增上述表。

## 生成流程
`gen/make.sh` 在 r3apply 之后、build_db 之前新增 `python3 topics.py`。源文件在 `主题重构/`：topic.csv 等词表、`结果/结果-*.py`（联网线程产出）、`人工核验/*.tsv`（真人核验登记）、`合并修订.json`。`gen/tp_qa.py` 生成 `主题重构/质检报告.md`。

## 建议放进仓库的文档
- `主题重构/文档/字段说明.md` → docs/schema 增补
- `主题重构/标注指南.md` → docs/method 增补（含核验状态规则）
- `主题重构/文档/迁移统计.md`
- 核验状态说明：人工核对目前为 0；“AI辅助核对”不是人工核验，仓库 README 与网页说明里不要写成“已核实”。

## 公开版
公开版尚未同步，等 Hirobumichen 审阅工作版后再同步。
