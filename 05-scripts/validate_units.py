"""校验 03-knowledge/units 下的知识元卡片。

用法：
    python -X utf8 -B 05-scripts/validate_units.py [units_dir]

检查（L0 机械检查，不做语义裁决）：
1. frontmatter 可解析，且通过 01-rules/ku.schema.json
2. 文件名（去掉 .md）是稳定 id，前缀与 type 一致，目录与 type 一致
3. 只允许手册规定的 14 项元数据
4. sources 每条含 citation / location / doc_id
5. updated 为“日期 + 摘要”条目数组
6. 正文含 描述 / 知识主体 / 来源语境 / 关系 四节；无旧结构节
7. 卡片内相对 .md 链接可解析
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "01-rules" / "ku.schema.json"

METADATA_KEYS = {
    "title", "name_en", "type", "sources", "created", "updated", "aliases",
    "sub_type", "status", "conflicts", "evidence_status", "confidence",
    "links", "location",
}

TYPE_DIRS = {
    "person": "persons",
    "family": "families",
    "institution": "institutions",
    "political-entity": "political-entities",
    "civilization": "civilizations",
    "culture": "cultures",
    "place": "places",
    "building": "buildings",
    "work": "works",
    "publication": "publications",
    "archive": "archives",
    "term": "terms",
    "concept": "concepts",
    "event": "events",
    "procedure": "procedures",
}

REQUIRED_SECTIONS = {"## 描述", "## 知识主体", "## 来源语境", "## 关系"}
LEGACY_SECTIONS = {
    "## 内容", "## 参考文献", "## 验证状态", "## 验证历史",
    "## 在层级体系中的位置", "## 相关知识元",
}

LINK = re.compile(r"\]\(([^)#]+\.md)\)")


def split_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        raise ValueError("缺少 frontmatter 起始标记")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("frontmatter 未闭合")
    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise ValueError("frontmatter 不是对象")
    return data, parts[2]


def run(units_dir: Path | None = None) -> dict:
    units_dir = Path(units_dir) if units_dir else ROOT / "03-knowledge" / "units"
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)

    results = []
    errors = []
    files = sorted(units_dir.rglob("*.md"))
    for path in files:
        if path.name == "README.md":
            continue
        rel = path.relative_to(units_dir).as_posix()
        try:
            front, body = split_frontmatter(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: frontmatter 解析失败: {exc}")
            continue

        for err in sorted(validator.iter_errors(front), key=lambda e: list(e.path)):
            loc = "/".join(str(p) for p in err.path) or "<root>"
            errors.append(f"{rel}: schema {loc}: {err.message}")

        kid = path.stem
        kid_type = front.get("type")
        extra = sorted(set(front) - METADATA_KEYS)
        if extra:
            errors.append(f"{rel}: 出现手册外元数据字段 {extra}")
        if not kid.startswith(f"{kid_type}--"):
            errors.append(f"{rel}: 文件名前缀与 type 不一致")
        expected_dir = TYPE_DIRS.get(kid_type)
        if expected_dir and path.parent.name != expected_dir:
            errors.append(f"{rel}: 目录应为 {expected_dir}/，实际 {path.parent.name}/")

        if isinstance(front.get("sources"), list):
            for i, src in enumerate(front["sources"], 1):
                for key in ("citation", "location", "doc_id"):
                    if not src.get(key):
                        errors.append(f"{rel}: sources[{i}] 缺少 {key}")

        updated = front.get("updated")
        if not isinstance(updated, list):
            errors.append(f"{rel}: updated 应为“日期 + 摘要”条目数组")
        else:
            for i, entry in enumerate(updated, 1):
                if not isinstance(entry, dict) or not entry.get("date") or not entry.get("note"):
                    errors.append(f"{rel}: updated[{i}] 缺少 date 或 note")

        body_lines = {line.strip() for line in body.splitlines()}
        for section in sorted(REQUIRED_SECTIONS - body_lines):
            errors.append(f"{rel}: 缺正文节 {section}")
        for section in sorted(LEGACY_SECTIONS & body_lines):
            errors.append(f"{rel}: 残留旧节 {section}")

        for m in LINK.finditer(body):
            target = (path.parent / m.group(1)).resolve()
            if not target.exists():
                errors.append(f"{rel}: 死链 {m.group(1)}")

        results.append({"file": rel, "id": kid, "type": kid_type})

    by_type: dict[str, int] = {}
    for row in results:
        by_type[row["type"]] = by_type.get(row["type"], 0) + 1

    return {
        "units_dir": str(units_dir),
        "files": len(results),
        "by_type": by_type,
        "errors": errors,
        "passed": not errors,
    }


def main() -> int:
    units_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    report = run(units_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
