# 证据模型 v0.1

本文件定义证据层、claim_scope、独立性分组与状态派生。9 列记录格式见 `05-evidence-record.md`。

---

## 一、证据层的位置

```text
Layer 2b  断言与证据
          claim / source / citation / evidence
```

- `claim` 是可判断真假的陈述，不是知识元；存 `03-knowledge/evidence/claim-registry.yml`。
- `evidence` 是支持或反驳 claim / 关系的可回访记录；正文证据存 `03-knowledge/evidence/<type>/<stem>.md`。
- 证据不足必须保留不确定状态，不得用脚本分数、来源数量或字段完整度补齐。

---

## 二、claim 类型

```text
factual_claim
interpretive_claim
synthetic_claim
evaluative_claim
contested_claim
historiographic_claim
```

claim 的 `status` 只用 `tentative / supported / disputed / superseded`；脚本不得裁决真伪。

---

## 三、claim_scope 五级

| 级别 | 能证明什么 |
|---|---|
| `entity_identity_only` | 只证明对象存在或身份 |
| `basic_fact` | 一个基本事实（生卒、地点、年代） |
| `bibliographic_fact` | 书目信息 |
| `source_claim` | 来源里这样说了，不代表事实为真 |
| `interpretive_claim` | 解释性主张 |

**单源一律封顶 `source_backed`**，不能越级到 `partially_verified` 或 `externally_verified`。

---

## 四、独立性分组

| 分组 | 成员 |
|---|---|
| `wikimedia` | Wikipedia、Wikidata（互相派生，不算独立） |
| `book_<doc_id>` | 某本原书；同书不同章节同组 |
| `authority_record` | 权威规范档（GND、DBI、BnF） |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |

**同组不算独立第二来源。** 分组不同也不自动证明独立，须 `independence_reviewed` + 具体依据。

---

## 五、状态派生

```text
逐陈述 claim → 证据 → 字段状态 → 整卡取最低
```

| 条件 | evidence_status |
|---|---|
| 缺证据／支持待核／仅模型推断 | `unverified` |
| 有可回访来源，支持关系已显式核准，无独立印证 | `source_backed` |
| 同一陈述有 ≥2 个独立分组支持，无未决冲突 | `partially_verified` |
| 完整独立核实 | `externally_verified`（仅人工，脚本不自动赋值） |

`confidence`：

- 有缺口 → `low`；
- 全有支持但仍有单源 → `medium`；
- 全部独立印证且无冲突 → `high`。

**书目型字段**（研究文献、评价）整体不参与核验与状态派生。

---

## 六、语义判读三件套

| 文件 | 粒度 | 存什么 |
|---|---|---|
| `03-knowledge/evidence/_review.yml` | 证据行级 | evidence_id → claim_ids / stance / support_review |
| `03-knowledge/evidence/_claim_reviews.jsonl` | 陈述句级 | claim_id → outcome（supported / partial / unsupported / unverifiable） |
| `03-knowledge/evidence/_support_bundles.yml` | 组合级 | claim_id → 多证据合证 + 各自角色 |

**审阅完成 ≠ 支持成立。** `partial / unsupported / unverifiable` 仍须修订或补证。

---

## 七、写回与日志

```text
collect → evidence JSONL → dry-run → apply
```

- collect 只产出证据，不写知识事实。
- apply 才允许更新 `updated`、`evidence_status`、`confidence`、`conflicts` 与卡片 `## 来源语境`。
- 整批预检、原子提交；失败或阻断不得记 `completed`。
- `verification-log.md` 只记录成功提交的批次；blocked / failed 不进入成功日志。

---

## 八、禁止事项

1. 不造引文、页码、行号、ISBN、坐标或日期。
2. 不把摘要反译成原文引文。
3. 不用来源数量自动提升 `confidence` 或 `evidence_status`。
4. 不把同一本书的不同章节当作独立第二来源。
5. 不让脚本裁决 claim 真伪或 relation 类型。

---

## 九、版本

- v0.1（2026-12-06）：首版；按手册第 6 章与源系统 claim/evidence 契约整理。
