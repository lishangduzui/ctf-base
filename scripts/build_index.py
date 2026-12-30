#!/usr/bin/env python3
"""扫描 knowledge/ 下所有 markdown 的 frontmatter，生成 index.json。

用法：python scripts/build_index.py
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None
    raw = m.group(1)
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw) or {}
        return data if isinstance(data, dict) else None
    except Exception:
        pass
    data = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            data[k] = [x.strip().strip("'\"") for x in inner.split(",") if x.strip()] if inner else []
        elif v.startswith("{") and v.endswith("}"):
            data[k] = v  # 复杂结构保持原样字符串
        else:
            data[k] = v.strip("'\"")
    return data


def main():
    entries = []
    if KNOWLEDGE.exists():
        for md in sorted(KNOWLEDGE.rglob("*.md")):
            fm = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
            if not fm:
                continue
            entries.append(
                {
                    "id": fm.get("id") or md.stem,
                    "type": fm.get("type"),
                    "title": fm.get("title"),
                    "category": fm.get("category"),
                    "tags": fm.get("tags") or [],
                    "status": fm.get("status"),
                    "difficulty": fm.get("difficulty"),
                    "source": fm.get("source"),
                    "skill": fm.get("skill"),
                    "path": md.relative_to(ROOT).as_posix(),
                    "last_updated": fm.get("last_updated"),
                }
            )
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "count": len(entries),
        "entries": sorted(entries, key=lambda e: (str(e.get("category") or ""), str(e.get("id") or ""))),
    }
    target = ROOT / "index.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"indexed {out['count']} entries -> {target}")


if __name__ == "__main__":
    sys.exit(main())
