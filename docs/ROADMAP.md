# My-Agent 构建路线

本文件记录从 Phase 1 知识模型到完整系统的分步计划。每一步都有明确交付物与验收标准，**未通过验收不进入下一步**。

来源基准：`d:\知识元分析\INFO-Agnet\knowledge-distillation-workflow`（v5.3.0）。
移植原则：只搬运行机制，不搬信息图表史领域假设；每搬一个组件，先列出它对源项目数据的依赖。

---

## 总览

```text
Step 0  ✅ 知识模型（Phase 1）
Step 1  ✅ 入口、边界与路线
Step 2  ✅ 事件路由 + 领域层
Step 3  ⬜ ingest：覆盖证明 + 候选
Step 4  ⬜ 候选决策 + 类型化写回
Step 5  ⬜ verify：collect → evidence → apply
Step 6  ⬜ query：带证据边界的回答
────────────────────────────  Phase 2 完成
Step 7  ⬜ 质量层：lint / audit-confidence / reconcile
Step 8  ⬜ 成长层：enrich / synthesize / build-hierarchy / evolve-hierarchy
────────────────────────────  Phase 3 完成
Step 9  ⬜ 客户端适配 + guards + 测试
Step 10 ⬜ 全量验收 + 评测集 + 发布门禁
────────────────────────────  Phase 4 完成
```

---

## Step 0 — 知识模型（已完成）

**交付物**

- [01-rules/01-taxonomy.md](../01-rules/01-taxonomy.md)
- [01-rules/02-fields.md](../01-rules/02-fields.md)
- [01-rules/03-content.md](../01-rules/03-content.md)
- [01-rules/ku.schema.json](../01-rules/ku.schema.json)

**验收**

- 三层模型、15 类知识元、4 类结构节点边界清晰。
- 公共字段分核心/条件/兼容三层，受控词表完整。
- schema 覆盖全部核心必填字段。

---

## Step 1 — 入口、边界与路线（已完成）

**交付物**

- 重写 [AGENTS.md](../AGENTS.md) v0.2：运行模式、阶段边界、权威顺序、最小闭环、不变量。
- [CLAUDE.md](../CLAUDE.md)：Claude Code 薄适配。
- [docs/ROADMAP.md](ROADMAP.md)：本文件。
- 目录骨架：`01-domain` … `04-processing/runtime`、`.agents`、`scripts`、`tests`。

**验收**

- `AGENTS.md` 能独立回答：系统做什么、当前做到哪、规则冲突听谁的。
- 不变量与 Phase 1 模型文档无冲突。
- 目录存在且职责单一。

---

## Step 2 — 事件路由 + 领域层（已完成）

**目标**：让"什么事件走什么路径"有权威落点，让通用个人知识库有一个最小可用的领域配置。

**交付物**

- `.agents/pipeline.md`：三条循环、事件路由表、候选状态、类型化写回入口、并发/串行规则。
- `01-rules/domain/index.md`：当前研究领域声明（初始可为"个人研究总库"，随材料生长）。
- `01-rules/domain/taxonomy-activation.md`：15 类中本领域实际启用哪些（第 1 章使用 10 类）。
- `01-rules/domain/naming.md`：id、文件名、slug 与命名规则。
- `03-knowledge/README.md`、`04-processing/runtime/README.md`：目录职责与状态边界。
- 各数据目录放 `.gitkeep` 与最小 README。

**验收**

- 任一输入事件都能在路由表中查到唯一主 Skill。
- 路由目标均指向已声明或即将建立的 Skill，无悬空引用。
- 领域配置能明确回答"这条资料算不算本库的范围"。

**源映射**

| My-Agent | INFO-Agnet |
|---|---|
| `.agents/pipeline.md` | `.agents/pipeline.md` |
| `01-rules/domain/*` | `01-rules/domain/*`（去领域化后重写） |

---

## Step 3 — ingest：覆盖证明 + 候选

**目标**：用一篇真实来源跑通 compact-v4，产出可校验的覆盖证明与候选账本。

**交付物**

- `.agents/skills/01-intake/ingest/SKILL.md`：五步流程（Register / Read and map / Semantic units / Candidates / Closeout）。
- `references/`：`distillation-system-contract.md`、`knowledge-unit-field-contract.md`（从源系统精简，去掉 8 类/33 Theme 假设）、`source-identity.md`。
- `05-scripts/validate_processing_package.py`：机械校验覆盖、跨度、候选筛查字段。
- `05-scripts/_source_fingerprint.py`：来源指纹（CRLF→LF 规范化）。
- `04-processing/<doc-id>/` 五类工件：`source-map.jsonl`、`semantic-units.jsonl`、`candidate-ledger.jsonl`、`manifest.json`、`summary.md`。

**验收**

- 用真实来源跑出一个包：source block 覆盖率 100%，`unread = 0`。
- 每个 source block 关联 candidate 或具体 `no_candidate_reason`。
- 每个候选都有 `knowledge_match`（novel / existing_target / potential_duplicate / potential_conflict / undetermined）。
- `validate_processing_package.py` 通过。
- Agent 语义验收单独记录：来源版本、遗漏数、验收边界。

**源映射**：`01-intake/ingest/`、`04-processing/README.md`、`05-scripts/validate_processing_package.py`、`05-scripts/_source_fingerprint.py`。

---

## Step 4 — 候选决策 + 类型化写回

**目标**：把 `approved` 候选写成合格知识元，且每一步可反查。

**交付物**

- `05-scripts/validate_ku.py`：按 `01-rules/ku.schema.json` 校验单个知识元。
- `05-scripts/build_ku_index.py`：生成 KU 索引（只读派生，不裁决）。
- 写回规则：只有 `approved` 且 `knowledge_match` 已裁决的候选可写；`undetermined` 不得写回。
- 至少 1 个真实示例 KU，含完整 `sources` / `topic_memberships` / 正文。

**验收**

- 示例 KU 通过 schema 校验与人工检查清单。
- 候选 → KU 可反查：candidate id、decision、evidence、写入路径。
- 每张卡只有 14 项元数据；`sources[]` 每条含 `citation / location / doc_id`；`03-knowledge/evidence/<type>/<stem>.md` 存在且 9 列完整。
- 没有为凑字段编造 ISBN、坐标、引文或日期。

**源映射**：`ingest` 第 5 步、`05-quality/lint/references/claim-evidence-governance.md`、`knowledge-unit-field-contract.md`。

---

## Step 5 — verify：collect → evidence → apply

**目标**：外部证据与知识写回解耦。

**交付物**

- `.agents/skills/03-verification/verify/SKILL.md`：级联顺序 L1–L7、强制规则、多来源交叉验证。
- `05-scripts/verify_apply_evidence.py`：唯一验证写回入口，整批预检、原子提交。
- `05-scripts/_evidence_policy.py`：L1/L2/L3 风险分级。
- 至少一个 collector（先做不需要 API key 的：Wikipedia REST 或 Open Library；其次 Wikidata）。
- `evidence.jsonl` 与 `verification-log.md` 格式。

**验收**

- 为示例 KU 收集 ≥2 条独立证据，写出 `source_independence_group`。
- `--dry-run` 列出全部将变更字段；`--apply` 只改允许字段。
- 重复执行幂等；失败不产生 `completed`，不留 `.bak`。
- 单条身份证据不把 `confidence` 提升到 `high`。

**源映射**：`03-verification/verify/`、`05-scripts/verify_apply_evidence.py`、`05-scripts/_evidence_policy.py`、`05-scripts/verify_collect_*.py`。

---

## Step 6 — query：带证据边界的回答

**目标**：查询不修改知识事实，回答必须带来源与不确定性。

**交付物**

- `.agents/skills/07-output/query/SKILL.md`：检索范围、证据边界、禁止编造。
- 输出模板：回答 / 依据 / 不确定性 / 未覆盖范围 / 来源定位。
- `04-processing/runtime/eval/query-eval-set.jsonl`：初始 5–10 条真实问题与期望边界。

**验收**

- 回答中的每个事实都能指回 KU 或 evidence。
- 库内无答案时明确说"无覆盖"，不用模型知识冒充库内知识。
- 查询前后知识目录哈希不变。

**Phase 2 完成标准**：一篇真实来源从 `02-sources` 进入，经 ingest、审批、写回、verify，最终能用 query 回答，全程可反查。

---

## Step 7 — 质量层

**交付物**：`lint`、`audit-confidence`、`reconcile` 三个 Skill 及对应只读审计脚本。
**验收**：lint 能发现 schema/链接/关系结构错误但不裁决置信度；audit-confidence 输出队列不改状态；reconcile 只在真实冲突时运行。

---

## Step 8 — 成长层

**交付物**：`enrich`、`synthesize`、`build-hierarchy`、`evolve-hierarchy`。
**验收**：结构变更必须记录 evidence、boundary test、层级影响与未解决项；Cluster 不自动晋升。

---

## Step 9 — 客户端与门禁

**交付物**

- `.claude/settings.json` + 可用的 Skill 入口（Windows 用目录联接或真实目录）。
- `.codex/hooks.json` 改写为 PowerShell 可执行命令。
- `05-scripts/agent_guard.py`：硬阻断（保护 `02-sources`、阻止未授权 commit/push 等）。
- `05-scripts/tests/`：核心回归测试；`pyproject.toml`。

**验收**

- 两个客户端都能发现 Skill。
- 只读允许事件通过、模拟拒绝事件被阻断。
- 测试全绿；Hook 未加载时不得声称门禁生效。

---

## Step 10 — 全量验收

**交付物**

- `05-scripts/run_sync_closure.py`（精简版）：结构检查 + 派生文件 `--check-generated`。
- `04-processing/runtime/state/current-health.json`（幂等派生）。
- 发布检查清单。

**验收**

- 在真实数据上跑通完整 closure。
- 健康分数只作信号，不作为知识裁决。
- 交付总结写明已验证范围与未验证项。

---

## 移植检查表（每步执行）

1. 这个组件在源系统依赖哪些具体文件、Theme、Topic 或数据？
2. 去掉领域数据后，逻辑是否仍成立？
3. 规则是否需要同步改代码和测试？只改名字不算适配。
4. 是否新增了第二套权威说法？
5. 验收是可运行的命令，还是只是"看起来对"？
