# 04-processing/runtime — 运行层

本目录只保存当前派生状态、可追溯工作包与评测用例，不定义知识蒸馏流程。
权威顺序是 `AGENTS.md → Skill → direct reference`。

---

## 结构

```text
04-processing/runtime/
├── state/                 可重建投影（health、索引、候选索引、清单）
├── governance/            治理待办、升级日志、迁移映射
├── automation/            工作包与运行批次索引
└── eval/                  查询评测集
```

## 边界

1. `state/` 是可重建投影；health、backlog 和 candidate index 不是语义裁决。
2. 长任务状态只位于当前 work package 的 `runner-state.json`，不存在仓库级全局运行状态。
3. `automation/` 保留 evidence、decision、plan、manifest、result 和 summary；一次性 writer 不作为现行执行器保留。
4. 生成式投影必须由 provenance manifest 明确列出且输出哈希匹配；未列出或哈希不符时按原始工件保留。
5. 审计报告默认输出到终端或当前 work package，不在根运行层堆积日期版本快照。
6. 系统升级只写入 `governance/system-upgrade-log.md`。

## 入口（随 Step 3 之后建立）

```text
python 05-scripts/build_runtime_index.py
python 05-scripts/write_current_health.py
python 05-scripts/run_sync_closure.py --check-generated
```
