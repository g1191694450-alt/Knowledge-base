"""重建关系与图谱（派生）。

用法：
    python -X utf8 -B 05-scripts/graph.py

输出：
    03-knowledge/relations.json
    03-knowledge/graph.json
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
LINK = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)[：:]\s*(.*)$")
CLAIM = re.compile(r"^- (claim-C\d+)[：:]\s*(.*)$")


def main() -> int:
    nodes = {}
    edges = []
    claims = []
    for p in sorted(UNITS.rglob("*.md")):
        if p.name == "README.md":
            continue
        text = p.read_text(encoding="utf-8")
        fm = yaml.safe_load(text.split("---", 2)[1])
        kid = p.stem
        nodes[kid] = {"id": kid, "type": fm.get("type"), "title": fm.get("title")}
        body = text.split("---", 2)[2]
        m = re.search(r"## 关系\s*(.*)$", body, re.S)
        if not m:
            continue
        for line in m.group(1).splitlines():
            line = line.strip()
            lm = LINK.match(line)
            if lm:
                edges.append({
                    "source": kid,
                    "target": Path(lm.group(2)).stem,
                    "target_label": lm.group(1),
                    "note": lm.group(3).strip(),
                    "path": lm.group(2),
                })
                continue
            cm = CLAIM.match(line)
            if cm:
                # claim 引用不进入实体边表：claim-C* 不是知识元节点，计入会造成悬空边
                claims.append({"source": kid, "claim": cm.group(1), "note": cm.group(2).strip()})

    relations = {"generated": "05-scripts/graph.py", "count": len(edges),
                 "claim_refs": len(claims), "relations": edges}
    (ROOT / "03-knowledge" / "relations.json").write_text(
        json.dumps(relations, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )
    graph = {
        "generated": "05-scripts/graph.py",
        "nodes": sorted(nodes.values(), key=lambda x: x["id"]),
        "edges": edges,
        "claim_refs": claims,
    }
    (ROOT / "03-knowledge" / "graph.json").write_text(
        json.dumps(graph, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n",
    )
    print(f"graph: {len(nodes)} nodes, {len(edges)} edges, {len(claims)} claim refs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
