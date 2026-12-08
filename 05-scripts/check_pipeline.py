"""统一只读检查（手册 §8.3 第 8 步）。

用法：
    python -X utf8 -B 05-scripts/check_pipeline.py

检查：卡片契约、证据 9 列、索引/图谱/结构派生是否与卡片数一致。
只报告，不写回。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate_evidence import run as evidence_run  # noqa: E402
from validate_units import run as units_run  # noqa: E402

UNITS = ROOT / "03-knowledge" / "units"


def source_files() -> list[Path]:
    reg = yaml.safe_load((ROOT / "02-sources" / "registry.yml").read_text(encoding="utf-8"))
    files = []
    for src in reg.get("sources", []):
        base = ROOT / src["path"]
        for ch in src.get("chapters", []):
            files.append(base / ch["full_md"])
    return files


def main() -> int:
    checks = {}
    errors = []

    units = units_run()
    checks["units"] = units
    errors += units["errors"]

    for src in source_files():
        rep = evidence_run(source_path=src)
        checks[f"evidence:{src.name}"] = rep
        errors += rep["errors"]

    idx = ROOT / "03-knowledge" / "units" / "_index.json"
    graph = ROOT / "03-knowledge" / "graph.json"
    struct = ROOT / "03-knowledge" / "structure" / "_index.json"
    for label, path in (("index", idx), ("graph", graph), ("structure", struct)):
        if not path.exists():
            errors.append(f"缺少派生文件 {path.relative_to(ROOT)}")
    if idx.exists():
        data = json.loads(idx.read_text(encoding="utf-8"))
        if data.get("count") != units["files"]:
            errors.append(f"索引 {data.get('count')} != 卡片 {units['files']}")
    if graph.exists():
        data = json.loads(graph.read_text(encoding="utf-8"))
        if len(data.get("nodes", [])) != units["files"]:
            errors.append(f"图谱节点 {len(data.get('nodes', []))} != 卡片 {units['files']}")
    if struct.exists():
        data = json.loads(struct.read_text(encoding="utf-8"))
        if data.get("errors"):
            errors += data["errors"]

    report = {"checks": checks, "errors": errors, "passed": not errors}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
