"""对第 1 章知识元细分账本做机械检查。

用法：
    python -X utf8 -B 05-scripts/test_chapter_ledger.py docs/第1章知识元内容细分.md 114

检查项：
1. 条目数量与编号连续
2. id 唯一且前缀与 type 一致
3. sub_type 在受控表内
4. 来源行号在源文件范围内，起止不倒置
5. 每个条目都有"只写 / 不写 / 来源"三段
6. 按类型统计
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ALLOWED = {
    "person": {"archaeologist", "theorist", "author"},
    "family": set(),
    "institution": {"museum", "heritage_program", "digital_platform"},
    "political-entity": set(),
    "civilization": set(),
    "culture": {"archaeological_culture", "art_form", "tradition", "movement"},
    "place": {"archaeological_site", "cave", "region"},
    "building": set(),
    "work": {"tool", "weapon", "vessel", "cave_painting", "rock_art"},
    "publication": {"source_book", "monograph", "reference_work"},
    "archive": set(),
    "term": {
        "abstract_term", "period", "taxon", "technology_mode", "tool_type",
        "vessel_type", "artifact_type", "writing_system",
    },
    "concept": {"theory", "system"},
    "procedure": {"knapping", "grinding", "hafting", "ceramic", "woodworking", "painting"},
    "event": {"discovery", "migration"},
}

ROW = re.compile(r"^(\d{3})\. `([^`]+)`（([^）]+)）｜(.+?)｜(.+?)｜(.+)$")
ID = re.compile(r"^(person|family|institution|political-entity|civilization|culture|place|building|work|publication|archive|term|concept|event|procedure)--[a-z0-9][a-z0-9-]*$")
SRC = re.compile(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?")


def run(ledger: Path, max_line: int = 114) -> dict:
    text = Path(ledger).read_text(encoding="utf-8")

    items: list[dict] = []
    errors: list[str] = []

    for raw in text.splitlines():
        line = raw.strip()
        m = ROW.match(line)
        if not m:
            continue
        num, kid, sub, own, not_own, src = (g.strip() for g in m.groups())
        m_id = ID.match(kid)
        if not m_id:
            errors.append(f"{num}: id 格式非法 {kid}")
            continue
        kid_type = kid.split("--", 1)[0]
        if sub not in ALLOWED.get(kid_type, set()):
            errors.append(f"{num}: {kid_type} 不允许 sub_type={sub}")
        refs = []
        for s, e in SRC.findall(src):
            start = int(s)
            end = int(e) if e else start
            refs.append((start, end))
            if start < 1 or end > max_line:
                errors.append(f"{num}: 来源越界 L{start}–L{end}")
            if start > end:
                errors.append(f"{num}: 来源倒置 L{start}–L{end}")
        if not refs:
            errors.append(f"{num}: 无来源行号")
        if not own or not not_own:
            errors.append(f"{num}: 只写/不写 为空")
        items.append({
            "num": num, "id": kid, "type": kid_type, "sub_type": sub,
            "sources": refs, "own": own, "not_own": not_own,
        })

    nums = [int(i["num"]) for i in items]
    duplicate_ids = [k for k, v in Counter(i["id"] for i in items).items() if v > 1]
    gaps = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []

    if duplicate_ids:
        errors.append(f"重复 id: {duplicate_ids}")
    if gaps:
        errors.append(f"编号缺口: {gaps}")

    by_type = Counter(i["type"] for i in items)
    by_sub = Counter(f'{i["type"]}.{i["sub_type"]}' for i in items)

    return {
        "ledger": str(ledger),
        "items": len(items),
        "number_range": [min(nums), max(nums)] if nums else None,
        "by_type": dict(sorted(by_type.items())),
        "by_sub_type": dict(sorted(by_sub.items())),
        "errors": errors,
        "passed": not errors,
    }


def main() -> int:
    ledger = Path(sys.argv[1])
    max_line = int(sys.argv[2]) if len(sys.argv) > 2 else 114
    report = run(ledger, max_line)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
