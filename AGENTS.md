# My-Agent 总纲 v0.3

本文件是系统权威入口，只定义目标、架构边界、运行模式、权威顺序和目录索引。
知识分类、字段、模板下沉到根目录模型文档；流程细节下沉到 `.agents/skills/`；运行状态只由 `04-processing/runtime/` 记录。

---

## 一、目标

建立一个**以知识元为中心**的个人知识系统：

1. 每个知识元保存"关于对象的知识"，不是保存来源摘录。
2. 知识元之间、知识元与结构节点之间建立可追溯关系。
3. 字段完整不等于事实成立；证据不足必须保留不确定状态。
4. 结构（Domain / Dimension / Theme / Topic）从材料中生长，不预设、不强行填满。

---

## 二、阶段与当前状态

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 1 | 知识模型：分类、字段、模板、schema | ✅ 已完成（v0.1） |
| Phase 2 | 最小闭环：ingest → 候选 → 类型化写回 → verify → query | 🚧 进行中 |
| Phase 3 | 质量与成长：lint / audit-confidence / reconcile / enrich / synthesize | ⬜ 未开始 |
| Phase 4 | 治理与全量验收：guards / hooks / CI / closure | ⬜ 未开始 |

完整步骤、交付物与验收标准见 [docs/ROADMAP.md](docs/ROADMAP.md)。

**阶段边界**：Phase 2 只实施最小闭环。不得提前引入成长循环的全套 Skill、图谱展示或发布门禁；每新增一个组件，必须先有真实用例。

---

## 三、权威顺序

1. `AGENTS.md`（本文件）
2. `01-rules/01-taxonomy.md`
3. `01-rules/02-fields.md`
4. `01-rules/03-content.md`
5. `01-rules/ku.schema.json`
6. `01-rules/predicates.yml`（唯一机器谓词表）
7. `01-rules/04-relations.md`
8. `01-rules/05-evidence.md`
9. `01-rules/05-evidence-record.md`
10. `01-rules/08-quality.md`
11. `01-rules/domain/`（当前研究领域的类型启用、维度与命名覆盖）
12. `.agents/pipeline.md`（事件路由与全局不变量）
13. 对应 Skill 的 `SKILL.md`
14. 对应 Skill 的直接 `references/`
15. `04-processing/runtime/README.md`、`README.md`

**冲突处理**：上表靠前者优先。文档与 schema 冲突时先改文档再同步 schema；领域覆盖与通用规则冲突时按本表判定，并触发 `system-upgrade` 收口，不得长期保留两套活跃说法。

---

## 四、三层知识模型

```text
Layer 3  结构节点  domain / dimension / theme / topic
Layer 2a 知识元    person / family / institution / political-entity
                   civilization / culture / place / building / work
                   publication / archive / term / concept / event / procedure
Layer 2b 断言与证据 claim / source / citation / evidence
```

边界：

- 能自然容纳多个知识元的对象 → 结构节点。
- 描述单个可独立识别对象 → 知识元。
- 描述一个可判断真假的命题 → `claim`，不是知识元。
- 共现、聚类、相似性 → 发现候选（cluster），不是结构节点。
- `theme` 永远是结构节点；`claim` 永远属于断言层。

层级主轴：`domain → dimension → theme → topic → KU`。
最小可用层级：`domain → theme → topic → KU`（省略 dimension）。
KU 通过多对多 `topic_memberships` 挂到 Topic。

详见 [01-rules/01-taxonomy.md](01-rules/01-taxonomy.md)。

---

## 五、运行模式

### 5.1 workflow-first

系统的中心是 **Agent + Skill 契约 + 事件路由 + 状态诚实**，不是脚本集合。

- **Agent 负责语义**：阅读、类型判断、命名、合并、冲突裁决、层级挂载。
- **脚本负责机械**：登记、指纹、覆盖校验、索引、dry-run、已批准的批量写回。
- **脚本不得裁决** KU 类型、claim 真伪、relation 类型、theme 成熟度或 hierarchy 归属。

### 5.2 三条工作循环

```text
生产循环：source → 语义处理 → 候选决策 → 类型化写回 → knowledge
成长循环：knowledge/output/外部信号 → 发现 → 候选 → 类型化写回
治理循环：定向检查 → 风险门禁 → 收尾
```

治理是侧面控制，不是每条知识都必须经过的阶段。

### 5.3 事件路由，不按固定流水线

任务按当前对象状态进入相关 Skill，不要求依次跑完全部阶段：

| 输入事件 | 主 Skill | 主要产物 |
|---|---|---|
| 新来源 | `ingest` | 覆盖证明、semantic units、候选账本 |
| 已有 KU 需验证 | `verify` | evidence、apply 计划 |
| 查询 / 输出 | `query` | 带证据边界的回答 |

完整路由见 [.agents/pipeline.md](.agents/pipeline.md)。

### 5.4 统一候选边界

所有来源内发现、库内发现和输出回流都先进入候选账本：

```text
candidate → needs_evidence → ready_for_review → approved → applied
                                             ↘ deferred / rejected / blocked
```

候选不得直接等同于正式 KU、claim、relation 或结构变更。只有 `approved` 进入类型化写回。

### 5.5 自动化风险分级

```text
L0 机械检查/索引：允许全量自动化
L1 已批准的低风险现有对象写回：dry-run 后受控批量 apply
L2 语义审查：自动收集整理，Agent 决策
L3 冲突、建模和结构变化：专项审查，不自动 apply
```

允许并发：只读扫描、网络 collect、互不依赖的审计。
必须串行：同一文件写回、正式关系/层级变更、生成投影发布。

### 5.6 工作包

一个用户目标对应一个 work package，checkpoint 留在包内。
最小工件按需使用：

```text
manifest.json
candidate-ledger.jsonl
evidence.jsonl
apply-plan.jsonl
summary.md
runner-state.json   # 仅长任务或可恢复写回
```

### 5.7 验证两阶段

```text
collect → evidence JSONL → verify_apply_evidence.py --dry-run → --apply
```

- collect 只产出证据，不写知识事实。
- apply 才允许追加 `updated` 条目、更新 `evidence_status` / `confidence` / `conflicts`，并同步卡片 `## 来源语境` 的核对范围与 `03-knowledge/evidence/<type>/<stem>.md` 的 9 列证据。
- 整批预检、原子提交；失败或阻断不得记 `completed`。
- 证据不足保留 `needs_evidence` / `deferred`，不得伪装成已确认。

---

## 六、Phase 2 最小闭环

```text
02-sources/<doc-id>/source
  → ingest：登记 / 覆盖证明 / semantic units / 候选
  → 候选决策：检索现有知识、判重、判冲突
  → 类型化写回：KU / claim / relation
  → verify：collect → evidence → dry-run → apply
  → query：带来源与不确定性的回答
```

本阶段只建立三个 Skill：`ingest`、`verify`、`query`。
对应执行器、测试和客户端适配随 Skill 一起落地，不先建空框架。

数据落点：

| 阶段 | 目录 |
|---|---|
| 来源 | `02-sources/<doc-id>/` |
| 覆盖证明与候选 | `04-processing/<doc-id>/` |
| 知识本体 | `03-knowledge/{units,evidence,structure}/` |
| 输出 | `06-ui-preview/` |
| 运行状态 | `04-processing/runtime/` |

---

## 七、目录索引

```text
My-Agent/
├── AGENTS.md                     本总纲
├── CLAUDE.md                     Claude Code 薄适配
├── README.md                     使用说明与进度
│
├── 01-rules/                     规则（静态契约）
│   ├── 01-taxonomy.md            15 类与结构节点
│   ├── 01-sub-types.md           受控子类登记表
│   ├── 02-fields.md              元数据 14 项与内容字段
│   ├── 03-content.md             卡片写作骨架
│   ├── ku.schema.json            机器可读最小约束
│   └── domain/                   领域配置（类型启用、维度、命名）
│
├── 02-sources/                   来源原文与登记（只追加）
│   ├── registry.yml
│   └── <doc-id>/                 manifest.json / full.md / original/
│
├── 03-knowledge/                 知识交接物
│   ├── units/                    15 类知识卡
│   ├── evidence/                 9 列证据 + _review/_claim_reviews/_support_bundles
│   ├── structure/                topics / themes / dimensions / domains
│   └── external/                 外部全文缓存
│
├── 04-processing/                过程与审计（下游不读）
│   ├── <doc-id>/                 source-map / semantic-units / candidate-ledger
│   ├── catalog/                  分类账
│   ├── pools/                    候选池
│   ├── reports/                  验证日志、状态派生、类型迁移
│   └── runtime/                  运行状态、治理、工作包
│
├── 05-scripts/                   受控机械执行器
│   ├── validate_units.py
│   ├── validate_evidence.py
│   ├── check_chapter.py
│   ├── check_pipeline.py
│   ├── index.py / graph.py / structure_build.py
│   ├── verify_fullmd.py
│   └── tests/                    回归测试
│
├── 06-ui-preview/                静态输出与可视化原型
│
├── .agents/                      Skill 语义根与事件路由
├── .claude/ .codex/              客户端薄适配
└── docs/                         路线图与批次报告
```

---

## 八、全局不变量

1. `02-sources/` 只追加，不改写、不删除。
2. collect 只产出 evidence，不直接写知识事实。
3. 证据不足必须保留不确定状态。
4. 脚本不得裁决 KU 类型、claim、relation、theme 成熟度或 hierarchy placement。
5. output 不是知识权威源；新发现必须先回到候选账本。
6. health、backlog、Hook 和脚本结果只是运行信号，不是知识裁决本体。
7. 字段填满、来源变多、脚本通过，都不自动提升 `confidence` / `evidence_status`。
8. 同一事实只维护一处；其他位置用引用，不复制。
9. 正式关系必须有证据；共现、同标签、同来源不构成关系。
10. 文档与 schema 不一致时，先修文档，再同步 schema。
11. 新增字段、类型或流程必须先有真实用例，不能为模板完整而扩张。
12. Git 提交与推送必须有用户当次明确授权，不属于知识批次执行器的职责。
13. 用户级指令和自动记忆只作非权威背景；可变事实以当前磁盘与实时检查为准。

---

## 九、客户端与执行边界

- 仓库内唯一 Skill 语义根是 `.agents/skills/`。
- `.claude/`、`.codex/` 只放薄适配：客户端入口、Hook、链接或启动命令，不存第二套语义规则。
- 可执行硬门禁统一调用 `05-scripts/agent_guard.py`；Markdown 规则只解释边界。
- 只有客户端实际识别并信任 Hook 后，才可声称门禁已生效。
- Windows 下符号链接可能被物化为文本占位；检查通过只证明目标声明有效，不证明客户端已加载。

---

## 十、版本

- 当前版本：v0.4（2026-12-06）
- 本版范围：目录对齐 KDS 手册 3.1 六工作区（`01-rules / 02-sources / 03-knowledge / 04-processing / 05-scripts / 06-ui-preview`）；规则文件迁入 `01-rules/`，知识本体改为 `03-knowledge/`，证据判读文件归入 `03-knowledge/evidence/`，运行层并入 `04-processing/runtime/`。
- 上一版：v0.3（2026-12-06），知识元类型对齐 15 类。
- 上一版：v0.2（2026-11-11），确立运行模式、最小闭环边界、目录索引与全局不变量。
