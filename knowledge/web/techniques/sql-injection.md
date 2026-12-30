---
id: web-sqli-methodology
type: technique
title: SQL 注入方法论
category: web
tags: [sqli, mysql, 注入, 速查]
status: draft
last_updated: 2026-12-30
related: []
---

# SQL 注入方法论

> 完整速查表见工作区 `sql_injection_cheatsheet.md`。

## 适用场景

Web 题目里存在可控参数进入 SQL 语句的迹象（报错、布尔差异、时间延迟）。

## 原理

先建分类模型再选技术，不要一上来 sqlmap 梭哈：

| 维度 | 取值 | 影响 |
|---|---|---|
| 位置 | GET/POST 参数、Cookie、Header、JSON/XML body、路径段 | payload 怎么送 |
| 类型 | 数字型 / 字符型 / 搜索型(like) / 括号型 | 闭合方式 |
| 反馈 | 回显（联合）/ 报错 / 布尔差异 / 时间延迟 / 带外 DNS | 选哪种注入 |
| 权限 | 普通用户 / DBA / FILE 权限 / 可堆叠 | 能否读写文件、起命令 |

## 步骤

1. 探测：三次请求对照——原值、`and 1=1`、`and 1=2`，只有稳定差异才下结论。
   - 字符型：`1'` 报错、`1' and '1'='1` 正常、`1' and '1'='2'` 异常。
   - 搜索型：注意两个 `%`；括号型：`1) and 1=1 -- -`。
2. 联合注入（有回显）：`order by N` 定列数 → `-1' union select 1,2,3 -- -` 找回显位 →
   `information_schema` 取库表列。
3. 报错注入：主键重复把数据拼进错误信息（~32 字符，配合 `substr` 分段）。
4. 盲注：布尔差异或 `sleep()` 时间延迟，按位二分。
5. 无回显：DNS 外带。

## 关键细节

- `-- -` 后面必须留空格；`#` 某些环境被吃掉。
- `0x...` 十六进制字符串可绕过引号过滤。
- 廉价探针：`1'"`、`1\`、`1 and sleep(3) -- -`、`PARAM[]=1`、`1%' and 1=1 --`。

## 常见坑

- 单次报错可能只是 WAF 拦截，不等于注入点。
- 未确认类型与反馈就套复杂 payload，容易白费。
