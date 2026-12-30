# CTF-Base Dashboard

> Obsidian 主页。数据来自 `knowledge/` 下各条目的 frontmatter（需启用 Dataview 插件）。

## 全部条目

```dataview
TABLE type AS "类型", category AS "方向", status AS "状态", last_updated AS "更新"
FROM "knowledge"
SORT category ASC, file.name ASC
```

## 待验证（draft）

```dataview
TABLE category AS "方向", type AS "类型", file.name AS "条目"
FROM "knowledge"
WHERE status = "draft"
SORT file.name ASC
```

## 已入库（verified）

```dataview
LIST
FROM "knowledge"
WHERE status = "verified"
```

## 技能

```dataview
TABLE description AS "触发说明"
FROM "skills"
```

## 模板

- [[templates/writeup|写题解]]
- [[templates/technique|技巧条目]]
- [[templates/tool|工具条目]]
- [[templates/env|环境条目]]
- [[templates/state|中间状态]]
- [[templates/skill|技能包]]
