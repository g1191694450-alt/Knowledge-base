# Workflow Router — 事件路由契约 v0.1

> 本文件只定义跨 Skill 路由、状态边界和全局不变量。
> Skill 负责阶段内部流程，Agent 负责语义判断，脚本负责确定性重复工作。
> 本文件不是线性状态机，也不要求每项任务经过全部路由。

---

## 一、三条工作循环

```text
生产循环：source → 语义处理 → 候选决策 → 类型化写回 → knowledge
成长循环：knowledge/output/外部信号 → 发现 → 候选 → 类型化写回
治理循环：定向检查 → 风险门禁 → 收尾
```

当前阶段（Phase 2）只启用生产循环的最小闭环；成长循环和治理循环在 Phase 3/4 建立，路由表中标为"预留"。

---

## 二、事件路由

| 输入事件 | 主 Skill | 主要产物 | 下一路由 | 状态 |
|---|---|---|---|---|
| 新来源或未处理来源包 | `ingest` | 覆盖证明、semantic units、候选账本 | 候选决策、写回或 defer | Phase 2 |
| 已有 KU 需要补足 | `enrich` | 补写内容与来源 | `verify` | Phase 3 预留 |
| 已有 KU 需要外部验证 | `verify` | evidence、apply 计划 | 类型化写回 | Phase 2 |
| 同一对象或断言出现冲突 | `reconcile` | 裁决结论与变更集 | 类型化写回 | Phase 3 预留 |
| 库内变化或外部研究产生新信号 | `synthesize` | discovery candidates | 证据绑定或 defer | Phase 3 预留 |
| 查询或写作请求 | `query` | 带证据边界的回答 | 输出或 file-back 候选 | Phase 2 |
| 输出产生新发现 | `retrospect` | file-back 候选 | 候选账本 | Phase 3 预留 |
| 状态、规则或发布收尾 | `inspector` / `system-review` | 定向检查、审查结论 | 完成或明确 blocked | Phase 4 预留 |

路由由当前对象状态触发，不按固定 P0–P13 顺序推进。

**候选决策**是每个候选的轻量必检项：检索现有 KU、claim、relation，识别重复与冲突。完整 `reconcile` 只在存在可复现冲突时触发，不是生产循环的固定阶段。

---

## 三、统一候选边界

来源内发现、库内发现、关系图发现、外部研究和 output file-back 都先进入候选账本。

```text
candidate
needs_evidence
ready_for_review
approved
applied
no_delta
deferred
rejected
blocked
```

规则：

1. 候选不得直接等同于正式 KU、claim、relation、theme 或 hierarchy 变更。
2. 只有 `approved` 进入类型化写回。
3. `undetermined` 的重复/冲突筛查结果不得写回。
4. `deferred` 只在输入或证据变化后重新进入队列。
5. 零候选输出标记 `reviewed_no_candidates`，不得标记为已写回。

候选 envelope 与 work package 契约在 Step 3 建立。

---

## 四、类型化写回

| 目标状态 | 权威入口 |
|---|---|
| KU 创建 / 合并 | `ingest` 的已批准 exact change-set |
| KU 补足 | `enrich`（Phase 3） |
| verification：`updated` 条目、`evidence_status` / `confidence` / `conflicts`、`## 来源语境` 核对范围、9 列证据文件 | `verify → verify_apply_evidence.py` |
| claim | claim/evidence 治理规则下的已批准 change-set |
| relation | relation 治理规则下的受控 apply 入口 |
| theme / topic / hierarchy | `synthesize` → `evolve-hierarchy`（Phase 3） |

不得建立自动决定语义的通用 writer。高频机械写回可以使用 map-driven 执行器，但决策必须先完成。

KU 的写回单位是“卡片 + 证据文件”：每张卡在 `03-knowledge/evidence/<type>/<stem>.md` 有且只有一份 9 列证据表；卡片只保留 14 项元数据，类型专有信息进 `## 知识主体`，创作者/委托/成员等进 `## 关系`。

章节工作包收尾统一跑一次机械检查：

```text
python -X utf8 -B 05-scripts/check_chapter.py --ledger <账本.md> --source <full.md>
```

单跑入口：`validate_units.py`（卡片契约）、`validate_evidence.py`（9 列证据与引文）、`test_chapter_ledger.py`（账本）、`check_coverage.py`（来源覆盖）。全部为 L0，只报告，不写回。

验证写回必须整批预检、原子提交知识与成功日志；恢复时先核对输入指纹。失败或阻断不产生 `completed` 状态。

---

## 五、自动化与风险

```text
L0 机械检查/索引：允许全量自动化
L1 已批准的低风险现有对象写回：dry-run 后允许受控批量 apply
L2 语义审查：自动收集和整理，Agent 决策
L3 冲突、建模和结构变化：专项审查，不自动 apply
```

允许并发：网络 collect、只读扫描、互不依赖的审计。
必须串行：同一文件写回、正式 relation/hierarchy 变更、生成投影发布。

主要风险语义：

- 新建 KU、`externally_verified`、`high`、自动改 `evidence_status` / `confidence`、裁定 `conflicts`、显式阻断原因，一律按 L3 处理。
- `L1` 只适用于已存在 KU、受控低风险 claim_scope、匹配质量为 strong/medium 的有限更新。

---

## 六、工作包与收尾

一个用户目标原则上对应一个 work package；checkpoint 留在同一工作包内，不另建微批次。

最小工件按需使用：

```text
manifest.json
candidate-ledger.jsonl
evidence.jsonl
apply-plan.jsonl
summary.md
runner-state.json   # 仅长任务或可恢复写回
```

中间步骤运行最近邻定向检查；完整闭包每个工作包最多执行一次。

---

## 七、全局不变量

1. `02-sources/` 只追加，不改写、不删除。
2. collect 只产出 evidence，不直接写知识事实。
3. 证据不足必须保留不确定状态。
4. 脚本不得裁决 KU 类型、claim、relation、theme 成熟度或 hierarchy placement。
5. output 不是知识权威源；新发现必须先回到候选账本。
6. health、backlog、Hook 和脚本结果只是运行信号。
7. 历史运行工件默认原地保留；投影使用基线引用与增量，不重复复制全量状态。
8. Git 提交与推送必须由用户当次明确授权。
9. 用户级指令和自动记忆不属于项目权威状态。

---

## 八、验收

- 路由目标 Skill 均存在且名称唯一；预留路由必须在 Skill 建立后才从"预留"转正。
- 活跃执行阅读深度最多为 `AGENTS → SKILL → direct reference`；reference 不得隐藏未由 Skill 直接登记的必读规则。
- 正式写回可反查 candidate、decision、evidence 和 apply 结果。
- 完整发布验收不以 health 分数或文件存在性单独判定。

---

## 九、版本

- v0.2（2026-12-06）：按手册卡契约调整写回与验收：14 项元数据 + 五节正文 + 9 列证据；新增 `check_chapter.py` 章节级机械检查入口；移除 `source_count` / `consensus` / `verification_level` 等旧字段说法。
- v0.1（2026-11-11）：首版，最小闭环路由；成长与治理路由标为预留。
