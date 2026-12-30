# ctf-base

CTF 解题知识库：把解题经验、步骤、工具、中间状态提炼成可复用、可维护的结构化资产。

> 新同学请看：[GUIDE.md](GUIDE.md)（访问仓库、安装 Obsidian、用 DSH 一键搭建） · [GUIDE.docx](GUIDE.docx)（Word 版）

## 目录

| 目录 | 作用 |
|---|---|
| `knowledge/<方向>/{techniques,writeups,tools}/` | 技巧条目、题解、工具条目 |
| `skills/` | 可被 agent 加载的技能包（触发条件 + 步骤 + 校验） |
| `environments/` | 沙箱环境预构建（Dockerfile / compose / bootstrap） |
| `states/` | 中间状态产物（payload、内存布局、求解脚本） |
| `raw/` | 原始解题记录（时间线、命令历史），不整理先全记 |
| `templates/` | 各类条目的 frontmatter + 正文模板 |
| `scripts/` | 索引构建、校验等脚本 |

## 流程

1. 解题时按 `raw/` 模板记录时间线。
2. 赛后套 `templates/writeup.md` 写题解，并至少提炼一条 `technique` 与一条 `tool`。
3. 复现验证后把 `status` 从 `draft` 改为 `verified`。
4. 运行 `python scripts/build_index.py` 重建 `index.json`。
5. `git add . && git commit && git push`。

## 约定

- 每条知识都有 frontmatter（见 `templates/`），`type` 取 `technique|writeup|tool|env|state`。
- `status: draft` 的条目不进 skill 的推荐路径，只有 `verified` 才算资产。
- 每条 writeup 必须至少抽出一条可复用的 technique / tool。
- 中间状态存 `states/`，带一键复现命令。
