"""校验知识元关系区（L0 机械检查）。

用法：
    python -X utf8 -B 05-scripts/validate_relations.py

检查：
1. 关系行可解析（`- [目标](相对路径)：标签 | predicate: P | status: S | source_span: Lx-Ly`）
2. 目标卡片存在（无悬空边），相对路径与实际目录一致
3. 谓词取自 01-rules/predicates.yml 的正向表，或是某谓词的合法反向名（backlink）
4. domain / range 匹配（backlink 按其正向谓词的换向判断）
5. 同一 (源, 谓词, 目标) 不重复
6. status 只能为 supported / needs_evidence / disputed；needs_evidence 且无谓词者记为“谓词缺口”，单独统计而不判失败
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
RULES = ROOT / "01-rules" / "predicates.yml"

LINK = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)[：:]\s*(.*)$")
FIELD = re.compile(r"predicate:\s*([a-z_]+)")
STATUS = re.compile(r"status:\s*([a-z_]+)")
SPAN = re.compile(r"source_span:\s*L(\d+)(?:-L(\d+))?")
ALLOWED_STATUS = {"supported", "needs_evidence", "disputed"}


def main() -> int:
    spec = yaml.safe_load(RULES.read_text(encoding="utf-8"))
    table = {t["type"]: t for t in spec["types"]}
    inverse = {}
    for t in spec["types"]:
        if t.get("inverse"):
            inverse.setdefault(t["inverse"], []).append(t["type"])

    cards = {}
    for p in sorted(UNITS.rglob("*.md")):
        if p.name == "README.md" or p.name.startswith("_"):
            continue
        text = p.read_text(encoding="utf-8")
        front = yaml.safe_load(text.split("---", 2)[1])
        cards[p.stem] = {"type": front.get("type"), "path": p, "body": text.split("---", 2)[2]}

    errors = []
    gaps = []
    edges = []
    status_cnt = Counter()
    pred_cnt = Counter()

    for kid, card in cards.items():
        m = re.search(r"## 关系\s*(.*)$", card["body"], re.S)
        if not m:
            errors.append(f"{kid}: 缺关系区")
            continue
        seen = set()
        for line in m.group(1).splitlines():
            line = line.strip()
            if not line.startswith("- "):
                continue
            if line.startswith("- claim-"):
                continue
            lm = LINK.match(line)
            if not lm:
                errors.append(f"{kid}: 关系行无法解析 {line[:60]}")
                continue
            target, path, rest = lm.group(1), lm.group(2), lm.group(3)
            pr = FIELD.search(rest)
            st = STATUS.search(rest)
            sp = SPAN.search(rest)
            if not st or st.group(1) not in ALLOWED_STATUS:
                errors.append(f"{kid}->{target}: status 缺失或非法")
            else:
                status_cnt[st.group(1)] += 1
            if not sp:
                errors.append(f"{kid}->{target}: 缺 source_span")
            if target not in cards:
                errors.append(f"{kid}->{target}: 目标卡片不存在")
                continue
            resolved = (card["path"].parent / path).resolve()
            if not resolved.exists() or resolved.stem != target:
                errors.append(f"{kid}->{target}: 相对路径不符 {path}")
            if not pr:
                gaps.append(f"{kid}->{target}: 无谓词（status={st.group(1) if st else '?'}）")
                continue
            p = pr.group(1)
            s_type, o_type = card["type"], cards[target]["type"]
            ok = False
            if p in table:
                t = table[p]
                ok = s_type in t["domain"] and o_type in t["range"]
            for fwd in inverse.get(p, []):
                t = table[fwd]
                ok = ok or (o_type in t["domain"] and s_type in t["range"])
            if p not in table and p not in inverse:
                errors.append(f"{kid}->{target}: 谓词 {p} 不在受控表内")
                continue
            if not ok:
                errors.append(f"{kid}->{target}: domain/range 不符（{s_type} {p} {o_type}）")
            key = (kid, p, target)
            if key in seen:
                errors.append(f"{kid}->{target}: 重复关系 {p}")
            seen.add(key)
            pred_cnt[p] += 1
            edges.append(key)

    report = {
        "cards": len(cards),
        "relations": len(edges),
        "predicates_used": len(pred_cnt),
        "status": dict(status_cnt),
        "predicate_gaps": len(gaps),
        "errors": errors,
        "passed": not errors,
    }
    if gaps:
        report["gap_samples"] = gaps[:10]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
