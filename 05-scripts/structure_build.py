"""重建结构索引（派生）。

用法：
    python -X utf8 -B 05-scripts/structure_build.py

输出：03-knowledge/structure/_index.json
校验：topic 的 ku_ids 必须存在；缺失项报错但不改结构文件。
"""
from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
STRUCT = ROOT / "03-knowledge" / "structure"
TOPICS = STRUCT / "topics"


def main() -> int:
    ids = {p.stem for p in UNITS.rglob("*.md") if p.name != "README.md"}
    topics = []
    errors = []
    for p in sorted(TOPICS.glob("topic--*.md")):
        fm = yaml.safe_load(p.read_text(encoding="utf-8").split("---", 2)[1])
        ku_ids = fm.get("ku_ids") or []
        missing = [k for k in ku_ids if k not in ids]
        if missing:
            errors.append(f"{fm['id']}: missing {missing}")
        topics.append({
            "id": fm["id"],
            "title": fm.get("title"),
            "status": fm.get("status"),
            "ku_count": len(ku_ids),
            "ku_ids": ku_ids,
            "path": p.relative_to(ROOT).as_posix(),
        })

    out = STRUCT / "_index.json"
    out.write_text(
        json.dumps({
            "generated": "05-scripts/structure_build.py",
            "topics": topics,
            "errors": errors,
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )
    print(f"structure: {len(topics)} topics, errors={len(errors)}")
    for e in errors:
        print("  ", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
