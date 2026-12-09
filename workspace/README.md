# workspace：生成数据的原料与脚本 / Build sources

这里是生成 `data/` 和 `site/data/` 的全部原料：各时代底稿（`gen/A.py`–`E.py` 等）、补充包（地方教会、人物深化、行迹重建、阅读史）、审查意见与裁定文件，以及生成脚本。目录结构与原工作区一致。

This folder holds everything used to build `data/` and `site/data/`: era drafts, supplementary packages, review opinions, ruling files and the build scripts, in the original workspace layout.

## 主要目录 / Main folders

| 目录 | 内容 |
|---|---|
| `gen/` | 生成脚本；`make.sh` 为全流程入口，`check.py` 做一致性校验 |
| `data/` | 中间数据（各时代 JSON、地名表、路线） |
| `修订/` | 裁定文件（`裁定-*.json`）、译名核对（`译名/`） |
| `三轮审查/` | 三轮全量审查的方案、总报告与全部裁定（`裁定/`） |
| `盲审材料/第二轮/` | 第二轮盲审裁定与报告 |
| `审查/`、`文献核对/` | 早期审查意见与书目核对结果 |
| `地方教会/`、`人物深化/`、`行迹重建/`、`阅读史/` | 各补充包 |
| `画像/`、`调研增强/` | 画像编号补充与新增画像清单 |
| `主题重构/` | 思想主题词表、思想传播与立场的联网整理结果（`结果/`）、合并修订、人工核验登记（`人工核验/`）、质检报告与文档；由 `gen/topics.py` 合并 |

## 重新生成 / Rebuilding

脚本写的是原工作区的绝对路径 `/mnt/project-files/史实网络/`。要重跑，把本目录链接到该路径（或批量替换路径），然后运行 `sh gen/make.sh`。注意：
- 裁定类脚本（`errata*`、`r3apply.py` 等）**不幂等**，只能从头随 `make.sh` 跑，不能单独重复运行。
- 生成画像图包（`pack.py`）只用于 Claude 网页版，GitHub 版不需要，可以跳过。

The scripts use the absolute path `/mnt/project-files/史实网络/`. To rebuild, link this folder to that path (or replace the path), then run `sh gen/make.sh`. Ruling scripts are not idempotent; always run the full pipeline. `pack.py` (image packs) is only needed for the Claude-hosted page and can be skipped.

### 英文层 / English layer

英文写在 `data/en/*.csv`，由 `gen/i18n.py` 合成网页用的 `site/data/en.json`（路径相对仓库，不依赖原工作区）。改了中文正文后跑 `python3 workspace/gen/i18n.py --check`，看有没有译文过期。见 `docs/translation.md`。
English forms live in `data/en/*.csv`; `gen/i18n.py` builds `site/data/en.json` (repository-relative paths). See `docs/translation.md`.

## 许可 / License

`gen/` 下的代码为 MIT；其余数据与文档为 CC BY 4.0。`gen/land50.json`、`lakes.json`、`rivers.json` 来自 Natural Earth（公有领域）。
Code in `gen/` is MIT; everything else is CC BY 4.0. Natural Earth base-map files are public domain.
