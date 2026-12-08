# 第 1 章语义判读摘要

- 日期：2026-12-06
- 来源：`2015-margolin-world-design-history` 第 1 章
- 范围：102 张卡、102 条证据
- 层级：证据定位审阅，不是陈述真伪审阅

## 本轮做了什么

1. 每条证据与 `source_span` 逐字核对（由 `validate_evidence.py` 机械完成）。
2. `_review.yml` 登记 evidence_id → ku_id / fields / claim_ids / stance。
3. `_claim_reviews.jsonl` 对 4 条 claim 给出审阅结论。
4. `_support_bundles.yml` 登记每条 claim 的证据组合与独立性。

## 结论

- 102 条证据全部 `source_span_verified`，没有定位失败。
- 4 条 claim 全部 `partial`：均由本章单源转述，未独立核实；不升级。
- 本轮不判定卡片陈述真伪；`supported / unsupported` 仍待逐句语义审阅。

## 未完成

- 逐陈述（claim sentence）级审阅：把卡片正文切成陈述句，逐句给出
  `supported / partial / unsupported / unverifiable`。
- 这一步需要人工或 Agent 逐句阅读，脚本只提供脚手架。
