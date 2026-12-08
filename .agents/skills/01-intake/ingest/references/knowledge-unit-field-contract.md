# Knowledge Unit 字段与存储契约 v0.2（本仓库版）

> 本文件已从源系统 8 类旧契约改写为 My-Agent 的 15 类 / 14 项元数据契约。
> 冲突时以 `01-rules/02-fields.md`、`01-rules/03-content.md` 与 `01-rules/ku.schema.json` 为准。

本文件说明 ingest 建卡时的字段与落点。`id` 由文件名派生，不写入 YAML。

## 一、15 类

```text
person / family / institution / political-entity / civilization
culture / place / building / work / publication / archive
term / concept / event / procedure
```

目录与命名见 `01-rules/domain/naming.md`。

## 二、元数据 14 项

```yaml
title: 中文名（English Name）
name_en: English Name
type: <15 类之一>
sources:
  - citation: <可引用书目串>
    location: <章节/印刷页/PDF 页/行段/网页小节>
    doc_id: <来源标识>
created: YYYY-MM-DD
updated:
  - date: YYYY-MM-DD
    note: <本次实质更新摘要>
aliases: []
sub_type: <受控子类，可省略>
status: active
conflicts: []
evidence_status: unverified | source_backed | partially_verified | externally_verified | model_supported
confidence: low | medium | high
links: {}
location: <对象所在地点，主要用于 event>
```

硬规则：

1. 不得新增元数据字段；类型专有信息写 `## 知识主体`。
2. `id` 不写入 YAML，由文件名 `<type>--<slug>.md` 派生。
3. `sources[]` 每条必须有 `citation / location / doc_id`。
4. `updated` 是 `{date, note}` 条目数组，不是单个日期。
5. `status` 只用 `active / superseded`；废弃不删除。

## 三、内容五节

```markdown
## 描述
**中文：** ...
**English:** ...

## 知识主体
<类型专有信息；单值用散文，多条目用表格>

## 来源语境
<来源、语境、核对范围、边界>

## 评价与争议
<可选；无内容整节省略>

## 关系
### <目标类型>
- [<target-id>](<相对路径>)：<关系说明>
```

## 四、证据

证据不写进卡片正文；每张卡在 `03-knowledge/evidence/<type>/<stem>.md` 有一份 9 列证据表：

```text
evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date
```

详见 `01-rules/05-evidence.md` 与 `01-rules/05-evidence-record.md`。

## 五、状态

- `evidence_status` 与 `confidence` 派生，不因字段填满、来源变多或脚本通过而晋级。
- 单源封顶 `source_backed`；`high` 需独立印证。
- 书目型字段不参与状态派生。

## 六、旧字段处理

源系统的 `consensus / source_count / last_verified / review_due / version` 不再写入 YAML：

- `consensus` → `conflicts` 或 `## 评价与争议`；
- `source_count` → 由 `sources` 派生；
- `last_verified` → `updated` 条目 + `## 来源语境` 的核对范围；
- `version` → 由 `updated` 条目替代。

## 七、版本

- v0.2（2026-12-06）：改写为本仓库 15 类 / 14 项元数据 / 五节 / 9 列证据。
- v2.0（源系统）：8 类旧契约，仅作历史参考。
