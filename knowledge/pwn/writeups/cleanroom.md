---
id: pwn-cleanroom
type: writeup
title: clean-room
category: pwn
tags: [heap, asan, seccomp, record-manager]
difficulty: hard
source: { event: CTF, year: 2026 }
status: draft
last_updated: 2026-12-30
related: []
tools: [gdb, pwntools]
env: environments/by-challenge/cleanroom
skill: ""
states: []
reuse_count: 0
---

# clean-room · Writeup

> 目标：通过 record manager 的读写接口读取 `/answers/flag`。
> Flag：`<后续填写>`

## 0. TL;DR

TCP 菜单式 record manager；核心是带限制的 buffer edit 接口（select 可 retarget、
ASan shadow 可写、但 GOT/BSS/libc 被拒），在严格预算（78 条命令 / 26 次分配 /
0x1B8 总写入 / 6 次 shadow 写）内完成利用，最终走 open/read/write 读 flag。
不存在 shell，execve/socket/mprotect 均被 seccomp 拒绝。

## 1. 信息收集

- 二进制带 ASan + UBSan + `_FORTIFY_SOURCE=3` + `-fstack-protector-all` + full RELRO。
- seccomp 白名单：`fstat, munmap, madvise, exit_group, read, write, openat, mmap(无 PROT_EXEC)`。
- `select` 对 buffer record 可指定非零目标地址 retarget；`edit` 同时是读/写路径。
- 预算：每条命令配额、不能连续同命令、总写 0x1B8、总回显 0x1D8。

## 2. 关键步骤

1. 分析菜单与结构体布局（text record / buffer record 双类型）。
2. 利用 `edit` 的回显做读、写，配合 ASan shadow 写入做受限原语。
3. 在预算内构造 open/read/write 链读 `/answers/flag`。

## 3. 中间状态

- `states/cleanroom/`（后续补充：越界读 dump、地址布局、payload 脚本）

## 4. 复现命令

```bash
python exploit.py
```

## 5. 可复用提炼

- technique: <待抽>
- tool: <待抽>
