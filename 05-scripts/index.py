"""重建知识元索引。

用法：
    python -X utf8 -B 05-scripts/index.py

输出：03-knowledge/units/_index.json（派生，不写回卡片）。
"""
from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
TOPICS = ROOT / "03-knowledge" / "structure" / "topics"


def main() -> int:
    topic_of: dict[str, list[str]] = {}
    for p in sorted(TOPICS.glob("topic--*.md")):
        fm = yaml.safe_load(p.read_text(encoding="utf-8").split("---", 2)[1])
        for kid in fm.get("ku_ids") or []:
            topic_of.setdefault(kid, []).append(fm["id"])

    rows = []
    for p in sorted(UNITS.rglob("*.md")):
        if p.name in {"README.md", "_index.json"}:
            continue
        fm = yaml.safe_load(p.read_text(encoding="utf-8").split("---", 2)[1])
        kid = p.stem
        rows.append({
            "id": kid,
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "type": fm.get("type"),
            "sub_type": fm.get("sub_type"),
            "status": fm.get("status"),
            "confidence": fm.get("confidence"),
            "evidence_status": fm.get("evidence_status"),
            "path": p.relative_to(ROOT).as_posix(),
            "topics": sorted(topic_of.get(kid, [])),
        })

    out = UNITS / "_index.json"
    out.write_text(
        json.dumps({"generated": "05-scripts/index.py", "count": len(rows), "units": rows},
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )
    print(f"index: {len(rows)} units -> {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
