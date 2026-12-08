"""一次跑完一个章节工作包的机械检查。

用法：
    python -X utf8 -B 05-scripts/check_chapter.py \
        --ledger docs/第1章知识元内容细分-v2.md \
        --source "D:/文献仓库/.../full.md"

检查项（全部 L0，不做语义裁决）：
1. 账本结构：编号、id、sub_type、行号
2. 账本对来源的非空行覆盖
3. 卡片 ↔ 账本：id 存在、sub_type 一致
4. 卡片契约：14 项元数据、五节正文、链接可解析
5. 证据文件：9 列、枚举、ku_id、引文与 source_span 一致

退出码：全部通过为 0，否则为 1。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_coverage import run as coverage_run  # noqa: E402
from test_chapter_ledger import ROW as LEDGER_ROW  # noqa: E402
from test_chapter_ledger import run as ledger_run  # noqa: E402
from validate_evidence import run as evidence_run  # noqa: E402
from validate_units import run as units_run  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def card_ledger_check(units_dir: Path, ledger_path: Path) -> dict:
    ledger_text = Path(ledger_path).read_text(encoding="utf-8")
    ledger: dict[str, str] = {}
    for line in ledger_text.splitlines():
        m = LEDGER_ROW.match(line.strip())
        if m:
            ledger[m.group(2)] = m.group(3)

    cards: dict[str, str | None] = {}
    for path in sorted(Path(units_dir).rglob("*.md")):
        if path.name == "README.md":
            continue
        front = yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1])
        cards[path.stem] = front.get("sub_type")

    errors = []
    for kid, sub in ledger.items():
        if kid not in cards:
            errors.append(f"账本有、卡片无: {kid}")
        elif cards[kid] != sub:
            errors.append(f"{kid}: 账本 sub_type={sub}，卡片={cards[kid]}")
    extra = sorted(kid for kid in cards if kid not in ledger)

    return {
        "ledger_items": len(ledger),
        "cards": len(cards),
        "extra_cards_outside_ledger": len(extra),
        "errors": errors,
        "passed": not errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--units", type=Path, default=ROOT / "03-knowledge" / "units")
    parser.add_argument("--evidence", type=Path, default=ROOT / "03-knowledge" / "evidence")
    args = parser.parse_args()

    max_line = len(args.source.read_text(encoding="utf-8").splitlines())
    checks = {
        "ledger": ledger_run(args.ledger, max_line),
        "coverage": coverage_run(args.ledger, args.source),
        "cards_ledger": card_ledger_check(args.units, args.ledger),
        "units": units_run(args.units),
        "evidence": evidence_run(args.units, args.evidence, args.source),
    }
    report = {
        "ledger": str(args.ledger),
        "source": str(args.source),
        "checks": checks,
        "passed": all(c["passed"] for c in checks.values()),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
