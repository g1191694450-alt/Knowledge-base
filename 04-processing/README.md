# 04-processing — 处理层

把只读来源转换为可审计的语义单元与候选。它证明阅读覆盖和候选召回，**不直接宣布知识成立**。

---

## 当前处理链

```text
source block → semantic unit → candidate → 重复/冲突筛查 → 类型化写回或 defer
```

## 目录

```text
04-processing/
├── <doc-id>/               来源处理包（五类工件）
├── catalog/                分类账（逐对象 admit/reject/pending）
├── pools/                  Other / 候选关系 / 字段候选池
├── reports/                验证日志、状态派生、类型迁移
└── runtime/                运行状态、治理、工作包与评测
```

## compact-v4 五类工件

```text
04-processing/<doc-id>/
  source-map.jsonl         逐 block 的跨度、类型、读取状态、连续性
  semantic-units.jsonl     跨页/跨段的语义压缩，反查 source block
  candidate-ledger.jsonl   统一候选 + 现有知识筛查结果
  manifest.json            指纹、覆盖计数、状态、输出哈希
  summary.md               覆盖、候选、写回/延迟、未解决项
```

不按章节固定生成 reading ledger、continuity map、chunk、coverage matrix 等重复文件。
只有规模、并发审查或故障恢复确有需要时，才把同一种 JSONL 分片，并在 manifest 记录顺序与哈希。

## 完成边界

1. Agent 完整阅读正文、标题、图注、表格、脚注、参考文献和必要图片；脚本不得替代语义阅读。
2. 每个 source block 必须关联 semantic unit，并关联候选或具体 `no_candidate_reason`。
3. `processing_scope` 中每个资产必须由 source-map 的跨度并集逐行无缺口覆盖；块数不能代替全文覆盖。
4. 每个候选必须检索现有 KU、claim、relation 与权威索引，记录 `knowledge_match`。
5. `potential_conflict` 才路由 `reconcile`；没有冲突信号时不运行完整冲突裁决。
6. `status = completed` 只表示覆盖证明闭合，不表示候选已写入知识库。

## 机械校验

```text
python 05-scripts/validate_processing_package.py 04-processing/<doc-id>
```

校验覆盖、跨度、候选筛查字段与输出哈希；不替代 Agent 语义验收。
