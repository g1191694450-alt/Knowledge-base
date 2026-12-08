"""转写检查：full.md 的编码、换行、行数与收尾。

用法：
    python -X utf8 -B 05-scripts/verify_fullmd.py <full.md> [--max-line N]

检查（L0）：
1. UTF-8 可解码，无 BOM
2. 仅 LF，无 CRLF
3. 非空行数、标题数、首尾非空行
4. 末行不像是被截断的半句（启发式，只警告）
5. 可选：行号不超过 max-line

退出码：硬错误为 1，仅警告为 0。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^#{1,4} ")
ENDS = ("。", "！", "？", ".", "”", "」", "』", ")", "）", "]", "】")


def run(path: Path, max_line: int | None = None) -> dict:
    raw = Path(path).read_bytes()
    errors: list[str] = []
    warnings: list[str] = []

    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append("文件带 UTF-8 BOM")
    if b"\r\n" in raw:
        errors.append("文件含 CRLF 换行")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return {
            "file": str(path), "errors": [f"UTF-8 解码失败: {exc}"],
            "warnings": [], "passed": False,
        }

    lines = text.split("\n")
    nonempty = [line for line in lines if line.strip()]
    headings = [line for line in lines if HEADING.match(line)]
    first = nonempty[0].strip() if nonempty else ""
    last = nonempty[-1].strip() if nonempty else ""

    if not nonempty:
        errors.append("文件为空")
    if last and not last.endswith(ENDS):
        warnings.append(f"末行未以常见收尾标点结束，可能截断: {last[:60]}")
    if max_line is not None and len(lines) > max_line:
        errors.append(f"行数 {len(lines)} 超过 max-line {max_line}")

    return {
        "file": str(path),
        "bytes": len(raw),
        "lines": len(lines),
        "non_empty": len(nonempty),
        "headings": len(headings),
        "first_line": first[:80],
        "last_line": last[:80],
        "errors": errors,
        "warnings": warnings,
        "passed": not errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--max-line", type=int, default=None)
    args = parser.parse_args()
    report = run(args.file, args.max_line)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
