# 03-knowledge — 知识本体

本目录保存正式知识。只有通过候选决策并完成类型化写回的对象才能进入。

---

## 结构

```text
03-knowledge/
├── units/                  知识元，按类型分目录（15 类）
│   ├── persons/
│   ├── families/
│   ├── institutions/
│   ├── political-entities/
│   ├── civilizations/
│   ├── cultures/
│   ├── places/
│   ├── buildings/
│   ├── works/
│   ├── publications/
│   ├── archives/
│   ├── terms/
│   ├── concepts/
│   ├── procedures/
│   └── events/
├── evidence/               证据与判读
│   ├── <type>/<stem>.md    9 列证据文件
│   ├── _review.yml         证据行级判读
│   ├── _claim_reviews.jsonl
│   ├── _support_bundles.yml
│   └── claim-registry.yml  断言登记
├── structure/              结构节点
│   ├── domains/
│   ├── dimensions/
│   ├── themes/
│   ├── topics/
│   ├── hierarchy/
│   └── taxonomy/           类型候选观察队列
└── external/               外部全文缓存
```

## 边界

1. 知识元不是结构节点；结构节点只组织对象，不写入 `units/`。
2. `claim` 属于断言层，存 `evidence/claim-registry.yml`，不建知识元目录。
3. 正式关系必须逐项判断类型、方向、端点与证据；共现、同标签、同来源不构成关系。
4. 一个 KU 可属于多个 Topic；成员关系登记在 `structure/topics/topic--*.md` 的 `ku_ids`，不增加卡片元数据。
5. 结构变更（新增/合并 Theme、Topic、Domain）必须走 `evolve-hierarchy`，不得手工扩张。
6. 文件命名与 id 见 `01-rules/domain/naming.md`。
7. 证据不写进卡片正文；每张卡在 `evidence/<type>/<stem>.md` 有一份 9 列证据表，列名固定。

## 派生

索引、健康状态、图谱数据是派生结果，输出到 `04-processing/runtime/state/` 或 `06-ui-preview/`，不写回本目录成为第二套事实。
