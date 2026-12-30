---
id: rev-hint-me-maybe
type: writeup
title: Hint Me Maybe
category: rev
tags: [ttf, hinting, spn, subleq, reverse]
difficulty: medium
source: { event: HintMeMaybe, year: 2026 }
status: draft
last_updated: 2026-12-30
related: []
tools: [fonttools, freetype, python, gdb]
env: environments/by-challenge/hint
skill: skills/rev-ttf-hinting
states: [states/hint/]
reuse_count: 0
---

# Hint Me Maybe · Writeup

> 目标：由 `checker` + `challenge.ttf` 还原 24 位 hex secret / flag。
> 原始完整 WP：`hint/HintMeMaybe_WP.md`

## 0. TL;DR

把一套 4-bit SPN 编译进 TrueType hinting（`prep`/`glyf` 指令）。`checker` 读取 24 个
hex 字符作为可变字体 24 根轴的 design coordinates；两套 glyph（ABCDEFGHI / JKLMNOPQR）
构成两条流水线，前 8 个 glyph 各做 4 层 `SubBytes → 线性层`，第 9 个 glyph 逐位比较
16 个结果。把 hinting 还原成 Python Subleq 解释器后可精确复现 FreeType 结果，再对
S-box、XOR 线性层、输入仿射映射求逆，反推 16 个 nibble 的 seed。

## 1. 信息收集

- `strings checker` 定位：`ABCDEFGHI`、`JKLMNOPQR`、`pipeline_block=%d marker_y=%ld`、`accepted`、`rejected`。
- 关键环境变量：`HINT_FONT`、`HINT_PEDANTIC`、`HINT_TRACE`。

## 2. 关键步骤

1. 静态分析 checker，确认 24 hex → 24 轴坐标。
2. 提取 TTF hinting 指令，还原为 Subleq 解释器。
3. 复现 FreeType 执行结果并校准。
4. 对 S-box / XOR 线性层 / 输入仿射映射求逆。
5. 两条流水线分别反推，中间 8 个 nibble 重合，拼接 secret。

## 3. 中间状态

- `states/hint/`（待补：sbox.json、仿射矩阵、解释器脚本）

## 4. 复现命令

```bash
python states/hint/solver.py
```

## 5. 可复用提炼

- technique: `rev-ttf-hinting-spn`（待写）
- tool: `fonttools`（待写）
