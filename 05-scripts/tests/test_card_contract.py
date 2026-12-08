"""卡片契约与证据文件的机械检查回归测试。

运行：
    python -X utf8 -B -m unittest discover -s 05-scripts/tests
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "05-scripts"))

from validate_evidence import run as evidence_run  # noqa: E402
from validate_units import run as units_run  # noqa: E402

CARD = """---
title: 测试人物
name_en: Test Person
type: person
sources:
  - citation: "Test Source, 2026."
    location: "full.md L1"
    doc_id: "2026-test-source"
created: "2026-01-01"
updated:
  - date: "2026-01-01"
    note: "建卡与初稿"
evidence_status: source_backed
confidence: medium
---

## 描述

**中文：** 测试对象。

**English:** A test object.

## 知识主体

| 项目 | 内容 | 证据 |
|---|---|---|
| 身份 | 测试 | L1 |

## 来源语境

只核对 L1。

## 关系

（暂无）
"""

EVIDENCE = """# 证据：测试人物

- ku_id：`units/persons/person--test`
- 来源：Test Source, 2026.

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-person--test-001 | units/persons/person--test | 描述 | 2026-test-source | L1 | 测试原文 | basic_fact | test-group | — |
"""


class CardContractTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.units = self.root / "units"
        self.evidence = self.root / "evidence"
        (self.units / "persons").mkdir(parents=True)
        (self.evidence / "person").mkdir(parents=True)
        self.card = self.units / "persons" / "person--test.md"
        self.card.write_text(CARD, encoding="utf-8")
        (self.evidence / "person" / "person--test.md").write_text(EVIDENCE, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_card_and_evidence_pass(self):
        self.assertTrue(units_run(self.units)["passed"])
        self.assertTrue(evidence_run(self.units, self.evidence)["passed"])

    def test_extra_metadata_field_fails(self):
        self.card.write_text(
            CARD.replace('type: person\n', 'type: person\nconsensus: confirmed\n'),
            encoding="utf-8",
        )
        report = units_run(self.units)
        self.assertFalse(report["passed"])
        self.assertTrue(any("手册外元数据" in e for e in report["errors"]))

    def test_missing_section_fails(self):
        self.card.write_text(CARD.replace("## 关系", "## 相关知识元"), encoding="utf-8")
        report = units_run(self.units)
        self.assertFalse(report["passed"])
        self.assertTrue(any("缺正文节" in e or "残留旧节" in e for e in report["errors"]))

    def test_missing_evidence_fails(self):
        (self.evidence / "person" / "person--test.md").unlink()
        report = evidence_run(self.units, self.evidence)
        self.assertFalse(report["passed"])
        self.assertTrue(any("缺证据文件" in e for e in report["errors"]))

    def test_wrong_column_count_fails(self):
        (self.evidence / "person" / "person--test.md").write_text(
            EVIDENCE.replace(" | basic_fact | test-group | — |", " | basic_fact |"),
            encoding="utf-8",
        )
        report = evidence_run(self.units, self.evidence)
        self.assertFalse(report["passed"])
        self.assertTrue(any("列数" in e for e in report["errors"]))


if __name__ == "__main__":
    unittest.main()
