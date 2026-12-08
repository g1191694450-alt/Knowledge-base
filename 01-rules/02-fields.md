# 知识元内容字段 v0.3

本文件定义知识元卡的结构：元数据 14 项、内容五节、关系区，以及各类型在“知识主体”中应覆盖的内容项。

---

## 一、字段分层

| 层 | 含义 | 处理方式 |
|---|---|---|
| **元数据** | YAML 固定 14 项 | 不得增删字段；类型专有信息写内容 |
| **内容** | 正文五节 | 描述 / 知识主体 / 来源语境 / 评价与争议 / 关系 |
| **证据** | 独立 9 列文件 | 不塞进卡片，见 §2.6 |

字段名一律使用 `snake_case`。中英文名称只是说明，不作为字段名。

---

## 二、卡结构（手册契约）

一张卡 = **元数据（YAML 14 项） + 内容（五节） + 关系（卡末）**。三者缺一不可。

### 2.1 元数据 14 项

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `title` | 是 | string | 中文主标题；有同名对象时保留消歧信息 |
| `name_en` | 是 | string | 有依据的英文名；描述性翻译须注明，不从文件名猜 |
| `type` | 是 | enum | 15 类之一 |
| `sources` | 是 | object[] | 至少一条，格式见 2.2 |
| `created` | 是 | date | 记录创建日期；修订时不得重置 |
| `updated` | 是 | object[] | 每次实质更新一行 `{date, note}` |
| `aliases` | 否 | string[] | 有依据的异名、旧名、译名 |
| `sub_type` | 否 | string | 类型内细分，须在受控表内 |
| `status` | 否 | enum | `active / superseded`，默认 `active` |
| `conflicts` | 否 | string[] | 争议入口；争议不写进 `consensus` 一类自定义字段 |
| `evidence_status` | 是 | enum | 派生值，见 2.5 |
| `confidence` | 是 | enum | `low / medium / high`，派生值 |
| `links` | 否 | object | 外部标识或投影链接，键值均为字符串 |
| `location` | 否 | string | 对象自身的地理位置（主要用于 event 等类型） |

硬规则：

1. **不得新增元数据字段。** 类型专有信息一律写进内容，不写进 YAML。
2. **`id` 不写入 YAML**，由文件名派生：`<type>--<slug>.md`。
3. 文件夹与类型的对应见 `01-rules/domain/naming.md`。

### 2.2 `sources` 每条

| 字段 | 必填 | 说明 |
|---|---|---|
| `citation` | 是 | 可引用书目串，默认 Chicago 17 |
| `location` | 是 | 章节、印刷页、PDF 页、行段或网页小节 |
| `doc_id` | 是 | 来源标识，与 `02-sources/<doc-id>/` 一致 |
| `sentence_summary` | 否 | 来源对本条内容的句意转述 |
| `url` | 否 | 具体来源页面；有链接不等于当次访问成功 |
| `original_quotes` | 否 | 仅有原文直接出处时启用，含 `source_span` / `text` |
| `evidence_ref` | 否 | 本地可追溯定位：`doc_id / source_file / source_span / source_file_status` |

### 2.3 `updated` 条目

```yaml
updated:
  - date: "2026-11-11"
    note: "建卡与初稿"
  - date: "2026-12-06"
    note: "类型迁移与卡结构适配"
```

只记实质更新；格式调整、错字修正不必新增行。

### 2.4 内容五节

| 节 | 是否必需 | 写什么 |
|---|---|---|
| `## 描述` | 是 | 中英双语的对象描述；只写对象是什么 |
| `## 知识主体` | 是 | 该类型的专有信息：定义、特征、参数、步骤、书目信息等 |
| `## 来源语境` | 是 | 来源、本章语境、证据边界、核对范围 |
| `## 评价与争议` | 否 | 历史意义、比较、争议；无内容则整节省略 |
| `## 关系` | 是 | 按目标类型分组，链到其他卡；无关系写“（暂无）” |

关系层硬规则：

- 亲缘、师承、创作者、委托人、成员、收藏、发现者——**一律进关系层**，不在 `知识主体` 重复叙述。
- 关系条目格式：`- [<target-id>](<相对路径>)：<关系说明>`。
- 断言关系写 `- claim-xxx：说明`，不伪装成知识元链接。

### 2.5 派生状态

`evidence_status` 与 `confidence` 由证据状况推导，不因“字段填满 / 来源变多 / 脚本通过”自动提升。

| 情形 | evidence_status 上限 |
|---|---|
| 只有一条来源 | `source_backed` |
| 有独立外部来源核对 | `partially_verified` 或 `externally_verified` |
| 仅模型知识 | `model_supported` |
| 未核对 | `unverified` |

`confidence` 另行判断，不等同于来源数量。

### 2.6 证据层（独立文件）

证据不塞进卡片，写在 `03-knowledge/evidence/<type>/<stem>.md`，固定 9 列：

```text
evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date
```

- `evidence_id`：`evd-<stem>-001`
- `ku_id`：`units/<dir>/<stem>`
- `claim_scope`：`entity_identity_only / basic_fact / bibliographic_fact / source_claim / interpretive_claim`
- `original_quote`：对应 `source_span` 的逐字摘录，不改写、不翻译


## 三、受控词表

### 3.1 evidence_status

| 值 | 含义 |
|---|---|
| `unverified` | 尚未核对 |
| `source_backed` | 有来源明确支持 |
| `partially_verified` | 部分方面已核对 |
| `externally_verified` | 经独立外部来源核对 |
| `model_supported` | 仅模型内部知识支持，不等于外部验证 |

### 3.2 核验方法分级（参考，不作为卡字段）

| 级别 | 入口 | 限制 |
|---|---|---|
| `L1` | Wikipedia REST API | 身份命中不能验证全部内容 |
| `L2` | Wikidata API | 标识/属性不等于全文证据 |
| `L3` | 浏览器/开放网页核验 | 须说明读到哪一页、哪一部分 |
| `L4` | 搜索入口 | 摘要不等于原文核读 |
| `L5` | Scholar / CrossRef 等学术索引 | 书目命中不等于论证核对 |
| `L6` | 图书/档案站点 | 区分目录、影像、全文及实际范围 |
| `L7` | 模型内部知识兜底 | 不等于外部验证 |

### 3.3 关系谓词（最小集）

按端点类型选择，不凭语感造词：

| 谓词 | 方向 | 端点 |
|---|---|---|
| `creator_of` | 人/机构 → 作品/出版物 | 创作、设计 |
| `commissioned` | 人/机构 → 作品/建筑 | 委托 |
| `member_of` | 人 → 机构/家族 | 成员 |
| `employed_by` | 人 → 机构 | 任职 |
| `founded` | 人/机构 → 机构 | 创立 |
| `located_in` | 机构/作品/事件 → 地点 | 空间归属 |
| `part_of` | 任意 → 任意 | 部分/整体 |
| `succeeded_by` / `preceded_by` | 机构/职位 | 继承 |
| `influenced` | 人/作品 → 人/作品 | 有据影响 |
| `depicts` | 作品 → 人/地点/事件 | 表现对象 |
| `documents` | 出版物/档案 → 任意 | 记录对象 |
| `about` | 出版物/档案/作品 → 任意 | 主题 |
| `participated_in` | 人/机构 → 事件 | 参与 |

扩展谓词必须先写入本表，再使用。

### 3.4 时间精度标记

日期字段统一用 ISO 字符串，必要时附精度：

- `2026-11-11`：日级
- `2026-11`：月级
- `2026`：年级
- `c. 1850`：约年
- `1850/1851`：跨年区间
- `1850-01-01/1850-12-31`：区间

不得把只有年份的日期补成 `1850-01-01`。

---

## 四、类型专有内容项

以下各项是 **`## 知识主体` 内应覆盖的内容项**，不是 YAML 元数据字段；卡片的元数据始终只有 §2.1 的 14 项。未列出的细项可用 `sub_type` 或正文条目组表达。

其中涉及人物、机构、地点、作品等**其他知识元**的项（如 `teachers`、`members`、`associated_institutions`、`creator`、`commissioner`），按 §2.4 写入卡末 `## 关系`，不在 `知识主体` 重复。

### 4.1 person 人物

| 分组 | 字段 |
|---|---|
| 生卒 | `birth_date`、`death_date`、`birth_death`、`birthplace`、`deathplace`、`birth_death_note` |
| 身份 | `nationality`、`cultural_affiliation`、`occupation`、`identities`、`period`、`domain` |
| 教育 | `education`、`teachers`、`associated_institutions` |
| 履历 | `career`（时间/活动/机构/地点/证据） |
| 贡献 | `contribution_scope`、`major_contributions`、`representative_works`、`key_publications` |
| 影响 | `influenced_by`、`influences` |
| 荣誉 | `awards`（奖项/授予机构/年份） |
| 亲缘 | `family_relations`（对象/关系性质/时间/证据）、`family_memberships` |
| 边界 | `research_boundary` |

### 4.2 family 家族

| 分组 | 字段 |
|---|---|
| 名称 | `family_type`、`historical_names` |
| 基本信息 | `origin_place`、`earliest_activity`、`end_time`、`main_regions` |
| 起源与支系 | `origin_narrative`、`parent_family`、`branches` |
| 成员 | `members`（人物/角色/支系/时期/依据） |
| 联姻 | `marriages`（时间/双方/家族/证据） |
| 称号与继承 | `titles`、`inheritances` |
| 赞助 | `patronage`（时间/行动者/受助者/作品/证据） |
| 财产收藏 | `properties`、`collections` |
| 沿革 | `family_history` |
| 评价研究 | `reception`、`research_literature` |

### 4.3 institution 机构

> 行使公共权力的统治实体归 `political-entity`（见 4.11），不归本类。

| 分组 | 字段 |
|---|---|
| 名称 | `official_name`、`historical_names`、`abbreviations` |
| 性质 | `institution_type`、`parent_institution`、`jurisdiction` |
| 时间 | `founding_year`、`active_period`、`dissolution_year` |
| 地点 | `location`、`addresses`、`relocations` |
| 职能 | `functions` |
| 组织 | `founders`、`predecessors`、`successors`、`subunits`、`leaders`、`members` |
| 活动 | `changes`（成立/合并/拆分/制度调整） |
| 收藏 | `collections`、`representative_holdings`、`catalogue_identifiers` |
| 出版 | `publishing_roles` |
| 访问 | `access_conditions`、`digital_access` |
| 关联 | `associated_persons`、`associated_works`、`preservation_role` |
| 边界 | `geographic_boundary`、`academic_significance` |

### 4.4 place 地点与建筑空间

| 分组 | 字段 |
|---|---|
| 名称 | `modern_name`、`historical_names`、`place_type` |
| 空间 | `country`、`coordinates`、`spatial_scope`、`administrative_context`、`subregions` |
| 分期 | `period_affiliations` |
| 历史 | `historical_context`、`historical_roles`、`spatial_evolution` |
| 活动 | `related_events` |
| 数据语境 | `data_context`、`map_boundary` |
| 边界 | `academic_significance` |

> 被建造、不可移动、可进入的对象归 `building`（见 4.14）。`place.sub_type: building` 只是旧库兼容写法，不再新建。

### 4.5 work 作品与设计对象

| 分组 | 字段 |
|---|---|
| 题名 | `title_original`、`title_type` |
| 基本信息 | `work_type`、`medium`、`material`、`technique`、`subject`、`description` |
| 尺寸 | `dimensions`（项目/数值/单位/测量范围/证据） |
| 创作者 | `creator`、`creators`（角色/部位/时期/归属状态） |
| 委托 | `commissioner`、`patron`、`funder`、`commission_terms` |
| 创作过程 | `commission_date`、`creation_start`、`creation_end`、`creation_place`、`process_steps` |
| 版本 | `versions`、`completion_status`、`existence_status` |
| 所有权 | `provenance` |
| 保管 | `custody` |
| 视觉分析 | `visual_features`、`encoding`、`depicted_subject`、`intended_audience`、`cultural_context`、`design_analysis` |
| 评价 | `critiques`、`academic_significance` |
| 边界 | `instance_boundary` |

### 4.6 publication 出版物

| 分组 | 字段 |
|---|---|
| 书目 | `publication_type`、`title_original`、`author`、`editor`、`publisher`、`publication_place`、`publication_year`、`edition`、`language`、`volume_issue`、`pages`、`isbn`、`doi`、`worldcat`、`archive_url` |
| 内容 | `contents`、`core_arguments`、`methodology`、`key_concepts_introduced` |
| 影响 | `impact`、`citation_count`（注明平台/日期/口径） |
| 引用 | `chicago_citation`、`apa_citation` |
| 边界 | `bibliographic_boundary`、`chapter_contributor`、`journal` |

### 4.7 archive 文献与档案

| 分组 | 字段 |
|---|---|
| 题名 | `archive_type`、`title_original`、`title_type` |
| 责任者 | `creator`、`author`、`recipient`、`contributors` |
| 时间 | `date_range`、`date_precision` |
| 载体 | `material`、`format`、`extent`、`language` |
| 收藏 | `holding_institution`、`collection`、`catalogue_id`、`shelfmark` |
| 内容 | `scope_content`、`summary`、`key_entities` |
| 版本 | `version_status`（original / copy / transcription / edition / excerpt）、`related_versions` |
| 出版 | `publication_info`（若已刊布） |
| 数字化 | `digital_access`、`digitized_scope` |
| 关联 | `related_ku` |
| 边界 | `archive_boundary` |

### 4.8 term 术语与概念

| 分组 | 字段 |
|---|---|
| 名称 | `term_original`、`term_original_language`、`term_zh`、`term_zh_variants`、`academic_translation_status`、`avoid_translations` |
| 定义 | `definition`、`scope_note`、`characteristics` |
| 语境 | `domain`、`usage_context` |
| 源流 | `proposed_by`、`proposed_period`、`etymology`、`usage_history` |
| 近邻 | `related_units`（可指向任意类型知识元）、`contrasts`、`examples` |
| 边界 | `term_boundary` |

### 4.9 procedure 程序、机制与惯例

| 分组 | 字段 |
|---|---|
| 名称 | `procedure_type` |
| 目的 | `purpose`、`outputs` |
| 材料工具 | `materials`、`tools`、`equipment` |
| 步骤 | `steps`（序号/动作/条件/产物/证据） |
| 条件参数 | `conditions`、`parameters`、`constraints` |
| 变体 | `variants` |
| 沿革 | `history`、`practitioners` |
| 实例 | `examples` |
| 边界 | `procedure_boundary` |

### 4.10 event 事件

| 分组 | 字段 |
|---|---|
| 名称 | `event_type` |
| 时间 | `start_date`、`end_date`、`date_precision`、`duration_note` |
| 地点 | `location`、`locations` |
| 参与者 | `actors`（对象/角色/参与方式/证据） |
| 起因 | `causes`、`background` |
| 过程 | `phases` |
| 结果 | `outcomes`、`aftermath` |
| 记载 | `documentation`、`commemoration` |
| 边界 | `event_boundary`（计划/尝试/取消/实际发生） |

### 4.11 political-entity 政治主体

| 分组 | 字段 |
|---|---|
| 名称 | `official_name`、`historical_names`、`abbreviations` |
| 性质 | `polity_type`、`sovereignty_status` |
| 时空 | `founding_year`、`dissolution_year`、`active_period`、`capital`、`territory` |
| 统治 | `governing_bodies`、`heads`、`succession`、`jurisdiction` |
| 制度 | `legal_basis`、`taxation`、`military`、`diplomacy` |
| 关联 | `predecessors`、`successors`、`related_events`、`related_persons` |
| 边界 | `recognition_status`、`polity_boundary` |

### 4.12 civilization 文明

| 分组 | 字段 |
|---|---|
| 名称 | `civilization_name`、`historical_names` |
| 时空 | `period`、`core_region`、`extent` |
| 标志 | `urbanism`、`writing`、`state_formation`、`technology`、`belief_system` |
| 内部 | `cultures`、`polities`、`key_sites` |
| 关联 | `predecessors`、`successors`、`interactions` |
| 研究 | `historiography`、`periodization_disputes` |
| 边界 | `civilization_boundary` |

### 4.13 culture 文化

| 分组 | 字段 |
|---|---|
| 名称 | `culture_name`、`alternative_names` |
| 时空 | `period`、`region`、`distribution` |
| 形态 | `practices`、`forms`、`traditions`、`material_assemblage` |
| 载体 | `representative_sites`、`representative_works`、`associated_peoples` |
| 内部 | `phases`、`variants` |
| 关系 | `predecessors`、`successors`、`interacts_with` |
| 边界 | `attribution_status`、`culture_boundary` |

### 4.14 building 建筑

| 分组 | 字段 |
|---|---|
| 名称 | `building_name`、`historical_names` |
| 类型 | `building_type`、`architectural_style`、`function` |
| 位置 | `location`、`address`、`coordinates` |
| 建造 | `construction_start`、`construction_end`、`builders`、`patrons`、`construction_history` |
| 形制 | `plan`、`structure`、`materials`、`dimensions`、`internal_spaces` |
| 使用 | `original_use`、`current_status`、`ownership_history` |
| 关联 | `associated_persons`、`associated_events`、`related_works` |
| 边界 | `building_boundary` |

### 4.15 concept 观念

| 分组 | 字段 |
|---|---|
| 名称 | `concept_name`、`concept_original`、`concept_zh_variants` |
| 内容 | `definition`、`propositions`、`components`、`scope` |
| 结构 | `constituent_terms`、`related_concepts`、`contrasts` |
| 源流 | `proposed_by`、`proposed_period`、`intellectual_context`、`usage_history` |
| 论证 | `supporting_claims`、`debates`、`evidence_note` |
| 边界 | `concept_boundary` |

> 4.11–4.15 是手册 15 类的起始内容项，按第 1 章实际出现的对象建立；手册字段文档落地后以其为准校准，不据此扩张元数据字段。

---

## 五、填写规则

1. **有信息才填**：没有依据的字段留空，不写“暂无”“待补”凑数。
2. **区分四种空**：
   - `unknown`：尚未查清
   - `not_yet_researched`：尚未研究
   - `not_applicable`：对象本身不适用，须写原因
   - 缺失：确实没有该字段
3. **不造值**：没有 ISBN 不生成 ISBN；没有坐标不补经纬度；没有原文不造引文。
4. **来源与事实分离**：`sources` 记录“哪本书哪一页”，正文记录“书里说了什么、外部补了什么”。
5. **状态不自动晋级**：字段填满、来源变多、脚本通过，都不自动提升 `confidence` / `evidence_status`。
6. **同一事实只写一次**：人物履历中的任职不在机构卡重复；用关系引用。
7. **关系必须有证据**：共现、同标签、同来源不构成正式关系。
8. **历史字段不删值**：迁移旧库时，旧字段值保留在兼容字段或正文，不以“新模板没列”为删除理由。

---

## 六、版本

- v0.3（2026-12-06）：按手册改为“元数据 14 项 + 内容五节 + 卡末关系区”；类型专有字段降为 `知识主体` 内容项；`updated` 改为 `{date, note}` 条目；新增 9 列证据层约定。
- v0.2（2026-12-06）：按 KDS 手册扩为 15 类字段组；新增 political-entity / civilization / culture / building / concept；`related_terms` 改名为 `related_units`。
- v0.1（2026-11-11）：首版，公共字段 + 十类专有字段 + 受控词表。
