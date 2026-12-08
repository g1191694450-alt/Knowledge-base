# 质量门禁 v0.1

本文件定义机械检查项、门禁触发条件与禁止事项。质量检查只报告，不裁决语义。

---

## 一、放行顺序

```text
来源 → 准入与建卡 → 证据 → 状态 → 关系与结构 → 回归
```

前一步未闭合，不进入后一步的写回。机械通过只报“机械通过”，不等于知识成立。

---

## 二、机械检查项

### 2.1 卡片契约

- frontmatter 可解析；
- 必填字段齐全：`title / name_en / type / sources / created / updated / evidence_status / confidence`；
- 只允许 14 项元数据，无类型专有字段；
- 文件名 `<type>--<slug>.md`，前缀与 `type` 一致，目录与类型一致；
- 正文含 `描述 / 知识主体 / 来源语境 / 关系`；旧结构节不得残留；
- 卡内相对 `.md` 链接可解析。

命令：`python -X utf8 -B 05-scripts/validate_units.py`

### 2.2 证据

- 每张卡有且只有一份 9 列证据表；
- 列数 9；`evidence_id` 前缀正确；`ku_id` 指向存在的卡；
- `source_id` 与卡 `sources[].doc_id` 一致；
- `claim_scope` 在五级内；`independence_group` 非空；
- 给出源文件时，`original_quote` 与 `source_span` 逐字一致。

命令：`python -X utf8 -B 05-scripts/validate_evidence.py --source <full.md>`

### 2.3 账本与覆盖

- 账本编号连续、id 唯一、`sub_type` 在受控表内、来源行号不越界；
- 来源非空行覆盖 100%；
- 卡片与账本的 id / `sub_type` 一致；账本外卡片单独计数，不算错误。

命令：

```text
python -X utf8 -B 05-scripts/test_chapter_ledger.py <ledger.md> <max_line>
python -X utf8 -B 05-scripts/check_coverage.py <ledger.md> <source.md>
python -X utf8 -B 05-scripts/check_chapter.py --ledger <ledger.md> --source <full.md>
```

### 2.4 转写

- UTF-8 可解码、无 BOM、无 CRLF；
- 首尾非空行存在；末行不似截断；
- 标题数与行数记录在 manifest。

命令：`python -X utf8 -B 05-scripts/verify_fullmd.py <full.md>`

### 2.5 派生一致性

- `index.py` 的条数等于卡片数；
- `graph.py` 的节点数等于卡片数；边可反查；
- `structure_build.py` 的每个 `ku_ids` 都存在；
- `check_pipeline.py` 汇总通过。

命令：

```text
python -X utf8 -B 05-scripts/index.py
python -X utf8 -B 05-scripts/graph.py
python -X utf8 -B 05-scripts/structure_build.py
python -X utf8 -B 05-scripts/check_pipeline.py
```

### 2.6 回归

- `05-scripts/tests/` 全部通过；
- 回归失败未修复前，不得声称检查通过。

---

## 三、门禁触发条件

| 级别 | 触发 | 处理 |
|---|---|---|
| L0 | 只读检查、索引、覆盖、链接 | 允许全量自动运行 |
| L1 | 已批准的低风险字段修正 | dry-run 后受控批量 apply |
| L2 | 语义审查：类型、claim、relation、结构 | Agent 决策，脚本只收集 |
| L3 | 新建 KU、外部验证、`high`、`externally_verified`、冲突裁决、结构变更 | 专项审查，不自动 apply |

以下情况必须阻断并转人工：

1. 卡片缺必填字段、证据列数不足、`original_quote` 与 `source_span` 不一致；
2. 候选 `knowledge_match: undetermined` 或存在未决冲突；
3. 关系端点不符合 domain/range，或使用未列入 `predicates.yml` 的谓词；
4. 同一本书的不同章节被当作独立第二来源；
5. 脚本试图自动提升 `confidence` / `evidence_status` / `consensus`。

---

## 四、禁止事项

1. 不以目标比例判断知识成熟度。
2. 不自动修改 `confidence`、`evidence_status`、`conflicts`。
3. 不自动触发 `enrich`、`verify`、`retrospect` 或任何知识写回。
4. 不压缩、改写或汇总历史日志。
5. 不把“字段填满 / 来源变多 / 脚本通过”当作事实成立。
6. 不修复任务之外的文件；修复需用户授权后进入相应 Skill。
7. 不把机械检查结果写成“语义已验收”。

---

## 五、报告格式

检查结果分三类，不混写：

| 类别 | 内容 | 处理 |
|---|---|---|
| 确定性问题 | 断链、缺字段、列数错误、覆盖缺口 | 可机械修复 |
| 研究债务 | 薄卡、未 enrich、未裁决冲突 | 进待裁决清单 |
| 语义审查 | 类型、claim、relation、结构 | Agent 决策 |

---

## 六、版本

- v0.1（2026-12-06）：首版；按手册第 8 章与源系统 lint 契约整理。
