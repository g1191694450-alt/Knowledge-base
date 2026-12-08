"""校验 03-knowledge/evidence 下的 9 列证据文件。

用法：
    python -X utf8 -B 05-scripts/validate_evidence.py --source <full.md>

不传 --source 时只检查结构、枚举与 ku_id，不核对引文原文。

检查（L0 机械检查）：
1. 每张卡都有对应证据文件，路径为 evidence/<type>/<stem>.md
2. 每行 9 列：evidence_id | ku_id | field | source_id | source_span |
   original_quote | claim_scope | independence_group | accessed_date
3. evidence_id 前缀正确，ku_id 指向存在的卡
4. claim_scope 在五级表内
5. 给出 --source 时，original_quote 必须等于 source_span 行的逐字拼接
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
UNITS = ROOT / "03-knowledge" / "units"
EVIDENCE = ROOT / "03-knowledge" / "evidence"

COLUMNS = [
    "evidence_id", "ku_id", "field", "source_id", "source_span",
    "original_quote", "claim_scope", "independence_group", "accessed_date",
]
CLAIM_SCOPES = {
    "entity_identity_only", "basic_fact", "bibliographic_fact",
    "source_claim", "interpretive_claim",
}
SPAN = re.compile(r"L(\d+)(?:\s*[-–]\s*L?(\d+))?")
SPLIT_ROW = re.compile(r"(?<!\\)\|")


def parse_cards(units_dir: Path) -> dict[str, dict]:
    cards = {}
    for path in sorted(units_dir.rglob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        front = yaml.safe_load(text.split("---", 2)[1])
        srcs = front.get("sources") or []
        files = {
            (s.get("evidence_ref") or {}).get("source_file", "")
            for s in srcs
        }
        files.discard("")
        cards[path.stem] = {
            "type": front.get("type"),
            "path": path,
            "ku_id": "units/" + path.relative_to(units_dir).as_posix()[:-3],
            "source_file": (srcs[0].get("evidence_ref") or {}).get("source_file", "") if srcs else "",
            "source_files": files,
        }
    return cards


def expected_quote(span: str, source_lines: list[str]) -> str | None:
    nums: set[int] = set()
    for m in SPAN.finditer(span):
        start = int(m.group(1))
        end = int(m.group(2) or start)
        nums.update(range(start, end + 1))
    if not nums:
        return None
    return "<br>".join(
        source_lines[n - 1].strip() for n in sorted(nums)
        if 1 <= n <= len(source_lines) and source_lines[n - 1].strip()
    ).replace("|", "\\|")


def run(units_dir: Path | None = None,
        evidence_dir: Path | None = None,
        source_path: Path | None = None) -> dict:
    units_dir = Path(units_dir) if units_dir else UNITS
    evidence_dir = Path(evidence_dir) if evidence_dir else EVIDENCE
    cards = parse_cards(units_dir)
    source_lines = (
        Path(source_path).read_text(encoding="utf-8").splitlines()
        if source_path else []
    )

    errors = []
    rows_checked = 0
    seen_evidence_stems = set()

    for kid, card in cards.items():
        ev_path = evidence_dir / str(card["type"]) / f"{kid}.md"
        if not ev_path.exists():
            errors.append(f"{kid}: 缺证据文件 {card['type']}/{kid}.md")
            continue
        seen_evidence_stems.add(kid)
        text = ev_path.read_text(encoding="utf-8")

        data_rows = [line for line in text.splitlines() if line.startswith("| evd-")]
        if not data_rows:
            errors.append(f"{ev_path.name}: 无证据行")
        for line in data_rows:
            rows_checked += 1
            cols = [c.strip() for c in SPLIT_ROW.split(line.strip().strip("|"))]
            if len(cols) != len(COLUMNS):
                errors.append(f"{ev_path.name}: 列数 {len(cols)} != {len(COLUMNS)}")
                continue
            row = dict(zip(COLUMNS, cols))
            if not row["evidence_id"].startswith(f"evd-{kid}-"):
                errors.append(f"{ev_path.name}: evidence_id 前缀错误 {row['evidence_id']}")
            if row["ku_id"] != card["ku_id"]:
                errors.append(
                    f"{ev_path.name}: ku_id {row['ku_id']} != {card['ku_id']}")
            if not row["source_id"]:
                errors.append(f"{ev_path.name}: source_id 为空")
            if row["claim_scope"] not in CLAIM_SCOPES:
                errors.append(f"{ev_path.name}: claim_scope 非法 {row['claim_scope']}")
            if not row["independence_group"]:
                errors.append(f"{ev_path.name}: independence_group 为空")
            source_files = card.get("source_files") or set()
            card_source = Path(card["source_file"]).name if card["source_file"] else ""
            # Mixed-source cards cannot be quote-checked against a single file.
            if source_path and len(source_files) > 1:
                continue
            if source_path and card_source and card_source != Path(source_path).name:
                continue
            if source_path:
                expected = expected_quote(row["source_span"], source_lines)
                if expected is None:
                    errors.append(f"{ev_path.name}: source_span 无法解析 {row['source_span']}")
                elif row["original_quote"] != expected:
                    errors.append(
                        f"{ev_path.name}: 引文与 {row['source_span']} 不一致")

    for ev_path in sorted(evidence_dir.rglob("*.md")):
        if ev_path.stem not in cards:
            rel = ev_path.relative_to(evidence_dir).as_posix()
            errors.append(f"evidence/{rel}: 无对应卡片")

    return {
        "units_dir": str(units_dir),
        "evidence_dir": str(evidence_dir),
        "source": str(source_path) if source_path else None,
        "cards": len(cards),
        "evidence_files": len(seen_evidence_stems),
        "rows_checked": rows_checked,
        "errors": errors,
        "passed": not errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--units", type=Path, default=None)
    parser.add_argument("--evidence", type=Path, default=None)
    parser.add_argument("--source", type=Path, default=None)
    args = parser.parse_args()
    report = run(args.units, args.evidence, args.source)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
