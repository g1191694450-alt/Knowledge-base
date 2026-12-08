# 类型启用配置 v0.2

本文件决定 `01-rules/01-taxonomy.md` 中的 15 类知识元，哪些在本库正式启用。
启用不等于必须填满；它只表示该类型可以写入 `03-knowledge/units/`。

---

## 一、当前启用

按 KDS 手册 15 类全部启用。第 1 章试点实际使用其中 10 类；未使用的类型不建空卡。

| type | 中文 | 状态 | 第 1 章实际使用 |
|---|---|---|---|
| `person` | 人物 | 启用 | 13 |
| `family` | 家族 | 启用 | 0 |
| `institution` | 机构 | 启用 | 4 |
| `political-entity` | 政治主体 | 启用 | 0 |
| `civilization` | 文明 | 启用 | 0 |
| `culture` | 文化 | 启用 | 7 |
| `place` | 地点 | 启用 | 19 |
| `building` | 建筑 | 启用 | 0 |
| `work` | 作品 | 启用 | 9 |
| `publication` | 出版物 | 启用 | 6 |
| `archive` | 档案 | 启用 | 0 |
| `term` | 术语 | 启用 | 30 |
| `concept` | 观念 | 启用 | 3 |
| `event` | 事件 | 启用 | 3 |
| `procedure` | 工序 | 启用 | 8 |

第 1 章合计 102 张卡。类型分布以 `04-processing/reports/verification-log.md` 的记录为准。

---

## 二、启用流程

新增类型（15 类之外）仍按下述流程；15 类之内启用某类不需要再走候选：

1. 在 `03-knowledge/structure/taxonomy/type-candidates.md` 登记候选（Step 3 建立）。
2. 至少用 3 个真实对象证明现有类型无法清晰表达。
3. 通过 boundary test，写清与相邻类型的边界。
4. 更新 `01-rules/01-taxonomy.md`、本文件、`01-rules/ku.schema.json` 与校验脚本。

---

## 三、禁止的扩张

- 15 类之外不再新增知识元类型；`technique / case / idea` 分别归入 `procedure / event 或 topic / concept 或 claim`。
- `theme` 永远是结构节点。
- `claim` 永远属于断言层，不建 `claims/` 知识元目录。
- 不可为“模板完整”而给用不到的类型建空卡或空目录内容。

---

## 四、sub_type 优先

同一类型内部的细分优先用 `sub_type`，不因细分再立新类型：

| 细分 | 表达方式 |
|---|---|
| 考古学文化 | `culture.sub_type = archaeological_culture` |
| 艺术形态 | `culture.sub_type = art_form` |
| 理论／体系 | `concept.sub_type = theory / system` |
| 图书馆 / 博物馆 | `institution.sub_type = library / museum` |
| 系列作品 | `work.sub_type = series` |
| 期刊论文 | `publication.sub_type = article` |
| 书信 | `archive.sub_type = letter` |

---

## 五、版本

- v0.2（2026-12-06）：按 KDS 手册改为 15 类全部启用，记录第 1 章实际使用 10 类。
- v0.1（2026-11-11）：7 类核心 + 3 类按需。
