# 关系契约 v0.1

本文件定义知识元关系的方向、端点与审查边界。**受控谓词表以同目录 `predicates.yml` 为唯一机器事实源**。

---

## 一、44 个正向谓词

`predicates.yml` 的 `forward_count` 为 44。**未列入的谓词不得使用**；`related_to`、`associated_with` 等泛关联一律禁止。

| 谓词 | domain | range | inverse |
|---|---|---|---|
| `associated_institution` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | institution | `—` |
| `associated_person` | institution, event, work, place | person | `—` |
| `associated_work` | person, institution, place, event | work | `—` |
| `author_of` | person, institution | publication, archive, work | `authored_by` |
| `challenges_claim` | person, institution, publication, concept, term | claim | `challenged_by` |
| `cites` | publication, archive, work | publication, archive, work, concept, term | `cited_by` |
| `commentator_on` | person, publication | work, publication, concept, term, event | `commentary_by` |
| `commissioner_of` | person, institution, political-entity | work, building, publication | `commissioned_by` |
| `compiler_of` | person, institution | publication, archive, work | `compiled_by` |
| `contains` | place, building, institution, publication, archive, work | place, building, work, archive, publication, term | `member_of` |
| `contributor_to` | person, institution | publication, work, building, event | `contributed_by` |
| `creator_of` | person, family, institution, culture | work, building, publication, procedure | `created_by` |
| `derived_from` | work, publication, concept, term, procedure | work, publication, concept, term, procedure, event | `source_of` |
| `disambiguates` | term, concept, person, place | term, concept, person, place | `—` |
| `has_subject` | work, publication, archive | person, place, event, concept, term, work | `subject_of` |
| `host_of` | place, building, institution | event, work, institution | `hosted_by` |
| `illustrator_of` | person | publication, work | `illustrated_by` |
| `includes_unit` | publication, archive, topic | work, term, concept, event, procedure, person, place | `member_of` |
| `influenced` | person, institution, work, concept, culture | person, institution, work, concept, culture | `influenced_by` |
| `instantiates` | work, event, person, institution | concept, term, culture, procedure | `exemplified_by` |
| `introducer_of` | person, institution, publication | concept, term, procedure, work | `introduced_by` |
| `located_at` | institution, building, work, event, person, archive | place | `location_of` |
| `member_of` | person, family, institution, political-entity | family, institution, political-entity, culture | `contains` |
| `merged_into` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | `—` |
| `name_authority_for` | publication, archive, institution | person, place, institution, term | `—` |
| `occurred_at` | event | place, building | `scene_of` |
| `operates` | person, institution, political-entity | institution, work, procedure, place | `operated_by` |
| `operationalizes` | procedure, institution, work | concept, term, procedure | `operationalized_by` |
| `part_of` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | `contains` |
| `popularizer_of` | person, institution, publication | concept, term, procedure, work | `popularized_by` |
| `predecessor_of` | institution, political-entity, culture, work, publication, concept, procedure, person | institution, political-entity, culture, work, publication, concept, procedure, person | `successor_of` |
| `publisher_of` | institution, person | publication | `published_by` |
| `renamed_from` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | `—` |
| `replaces` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | `—` |
| `same_as` | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | person, family, institution, political-entity, civilization, culture, place, building, work, publication, archive, term, concept, event, procedure | `—` |
| `scene_of` | place, building | event, work | `occurred_at` |
| `successor_of` | institution, political-entity, culture, work, publication, concept, procedure, person | institution, political-entity, culture, work, publication, concept, procedure, person | `predecessor_of` |
| `supports_claim` | publication, archive, work, event, person, institution | claim | `supported_by` |
| `text_author_of` | person | publication, archive | `text_authored_by` |
| `translation_of` | publication, archive, work | publication, archive, work | `—` |
| `uses_procedure` | person, institution, work, event | procedure | `procedure_used_by` |
| `variant_of` | work, publication, concept, term, culture, procedure | work, publication, concept, term, culture, procedure | `—` |
| `visualized_in` | concept, term, event, person, place, procedure | work, publication | `visualizes` |
| `visualizes` | work, publication, archive | concept, term, event, person, place, procedure | `visualized_in` |

> inverse 中的对应谓词只用于生成 backlink，不进入正向表；同一条关系存一条边。

---

## 二、域与值域

1. domain / range 是强制表，不是建议。`member_of` 只允许 person → family/institution 等表内组合；不符的关系不建。
2. 端点必须是已存在的 KU；不得指向未建卡的对象，也不得指向 claim 以外的非知识元。
3. claim 关系只允许 `challenges_claim`、`supports_claim`，方向为 KU → claim。
4. `contains` / `part_of`、`predecessor_of` / `successor_of` 等成对谓词必须按方向使用。
5. `same_as` 只用于同一对象的合并候选，不用于“相似”。

---

## 三、关系区写法

```markdown
## 关系

### 人物

- [<target-id>](<相对路径>)：关系说明

### 地点

- [<target-id>](<相对路径>)：关系说明
```

规则：

1. 每条一行，谓词受控，链接指向对方卡。
2. 双向关系两侧都写；机器去重后只存一条边。
3. 关系必须有证据：`relation_source` 为 `explicit` 才可进入正式关系；`inferred_by_model` / `inferred_by_rule` 只作候选。
4. 共现、同标签、同来源、同章不构成关系。

---

## 四、审查门禁

正式边必须经 `03-knowledge/evidence/_relation_reviews.jsonl` 显式判读放行：

- `verdict: supported` + `reviewed: true`，并写方法、依据与理由；
- 断言指纹匹配；卡片内容或来源变化后旧判读失效；
- 证据不足保持 `pending`，不因带引注自动转正；
- `review_status` 使用 `evidence_backed_relation / needs_evidence / weak_inference / conflict`。

---

## 五、变更流程

新增或修改谓词时：

1. 先改 `predicates.yml`；
2. 再改本文件的表；
3. 运行关系一致性检查；
4. 类型、方向与强度仍由 Agent 裁决，脚本只校验受控值、端点和 inverse。

---

## 六、版本

- v0.1（2026-12-06）：首版；从源系统 `relation-types.yml` 收敛为 44 个正向谓词，补 domain/range 与审查门禁。
