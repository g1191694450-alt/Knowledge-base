# 证据记录 9 列 v0.1

证据表固定 9 列，一行一条证据。位置：`03-knowledge/evidence/<type>/<stem>.md`。

---

## 一、表头

```text
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

| 列 | 要求 |
|---|---|
| `evidence_id` | 全局唯一，`evd-<slug>-<NNN>` |
| `ku_id` | `units/<type>/<stem>`；必须指向存在的卡 |
| `field` | 该证据支持的字段或正文节，如 `描述；知识主体` |
| `source_id` | 精确等于卡 `sources[].doc_id` |
| `source_span` | 可回访粒度：章 / 印刷页 / 行段；网页用小节 + 访问日期 |
| `original_quote` | 原书来源必填逐字；外部网页按需摘引；不得改写或翻译 |
| `claim_scope` | 五级之一：`entity_identity_only / basic_fact / bibliographic_fact / source_claim / interpretive_claim` |
| `independence_group` | 独立性分组，如 `book_2015-margolin-world-design-history` |
| `accessed_date` | 外部来源必填；本地来源用 `—` |

---

## 二、逐列规则

### 2.1 evidence_id

- 格式：`evd-<slug>-<NNN>`，NNN 从 001 起。
- 一张卡多条证据时递增；不重复使用已废弃编号。
- 同一证据被多个字段引用时只存一行，`field` 写多个字段。

### 2.2 ku_id

- 使用 `units/<目录>/<stem>`，与卡文件相对 `03-knowledge/` 的路径一致。
- 不写绝对路径，不写文件名后缀 `.md`。

### 2.3 field

- 写字段名或正文节名，不写“整卡”。
- 一条证据支持多个字段时用 `；` 分隔。

### 2.4 source_id / source_span

- `source_id` 与卡 `sources[].doc_id` 完全一致。
- `source_span` 使用 `L37`、`L37-L39`、`L103, L114` 等可回访格式。
- 不同章节使用各自 `full-*.md` 的行号；不得混用。

### 2.5 original_quote

- 原书来源必须逐字；不改标点、不补省略、不翻译。
- 表格中的 `|` 转义为 `\|`；多行用 `<br>` 连接。
- 找不到原文时写 `（本章未载）`，不得编造。

### 2.6 claim_scope

- 只证明身份 → `entity_identity_only`
- 一个基本事实 → `basic_fact`
- 书目信息 → `bibliographic_fact`
- 来源里这样说 → `source_claim`
- 解释性主张 → `interpretive_claim`

### 2.7 independence_group

- 同一本书所有章节共用 `book_<doc_id>`。
- Wikipedia 与 Wikidata 同属 `wikimedia`。
- 分组不同不等于独立，仍需 `independence_reviewed`。

### 2.8 accessed_date

- 外部网页必填 `YYYY-MM-DD`。
- 本地文件用 `—`。

---

## 三、示例

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-work--lascaux-cave-paintings-001 | units/works/work--lascaux-cave-paintings | 描述；知识主体 | 2015-margolin-world-design-history | L89-L91 | 拉斯科（Lascaux）…… | basic_fact | book_2015-margolin-world-design-history | — |
```

---

## 四、校验

- 每张卡至少一行证据；列数必须为 9。
- `source_id` 非空；`claim_scope` 在五级内；`independence_group` 非空。
- 给出源文件时，`original_quote` 必须等于 `source_span` 行的逐字拼接。
- 混合来源卡（一张卡有多个 `source_file`）不按单一源文件做逐字校验，需人工复核。

---

## 五、版本

- v0.1（2026-12-06）：首版；固定 9 列与逐列规则。
