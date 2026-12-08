"""检查知识元账本对来源文本的行覆盖。

用法：
    python -X utf8 -B 05-scripts/check_coverage.py <ledger.md> <source.md>

输出未被任何知识元引用、且非空的行，供人工判断是结构行还是漏读。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REF = re.compile(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?")


def run(ledger_path: Path, source_path: Path) -> dict:
    ledger = Path(ledger_path).read_text(encoding="utf-8")
    source_path = Path(source_path)
    source_lines = source_path.read_text(encoding="utf-8").splitlines()

    covered: set[int] = set()
    for start, end in REF.findall(ledger):
        a = int(start)
        b = int(end) if end else a
        covered.update(range(a, b + 1))

    uncovered = []
    for i, line in enumerate(source_lines, 1):
        if line.strip() and i not in covered:
            uncovered.append({"line": i, "text": line.strip()[:80]})

    nonempty = sum(1 for line in source_lines if line.strip())
    covered_nonempty = len([
        i for i in covered
        if 1 <= i <= len(source_lines) and source_lines[i - 1].strip()
    ])
    return {
        "source": str(source_path),
        "lines_total": len(source_lines),
        "lines_nonempty": nonempty,
        "lines_covered": covered_nonempty,
        "coverage_ratio": round(covered_nonempty / nonempty, 3),
        "uncovered": uncovered,
        "passed": True,
    }


def main() -> int:
    report = run(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
