# 知识元分类 v0.2

本文件定义知识元类型、结构节点与断言/证据层的边界。领域可替换，分类骨架保持稳定。

---

## 一、三层知识模型

```text
Layer 3  结构节点 (Structure Nodes)
         domain / dimension / theme / topic
         用来组织多个知识元，本身不是知识元

Layer 2a 知识元 (Knowledge Units)
         person / family / institution / political-entity
         civilization / culture / place / building / work
         publication / archive / term / concept / event / procedure
         描述一个可独立识别的对象（15 类，见第二节）

Layer 2b 断言与证据 (Assertion & Evidence)
         claim / source / citation / evidence
         描述“某句话是否成立、依据是什么”
```

判定边界：

- 能自然容纳多个知识元的对象 → 结构节点。
- 描述单个可独立识别对象 → 知识元。
- 描述某个命题、判断或主张 → `claim`，不是知识元。
- 共现、聚类、相似性 → 发现候选（cluster），不是结构节点。

---

## 二、知识元类型（15 类）

类型体系对齐《知识蒸馏系统搭建手册》4.1 节。15 类全部可用；具体领域实际启用哪些，由 [`01-rules/domain/taxonomy-activation.md`](domain/taxonomy-activation.md) 决定。

### 2.1 类型表

| # | type | 中文 | 判定测试 | 典型误判 |
|---:|---|---|---|---|
| 1 | `person` | 人物 | 可指认到单个自然人，且来源有实质陈述 | 把机构、家族写成人物 |
| 2 | `family` | 家族 | 成员资格由血缘／婚姻／收养决定 | 把一般亲属关系写成家族卡 |
| 3 | `institution` | 机构 | 成员资格由章程／职务／加入程序决定，不行使公共权力 | 把政府、政党写成机构 |
| 4 | `political-entity` | 政治主体 | 可立法／征税／司法／外交／行政强制 | 把普通社团写成政治主体 |
| 5 | `civilization` | 文明 | 已进入国家阶段的最大社会文化单位 | 把考古学文化写成文明 |
| 6 | `culture` | 文化 | 弥散共享的实践／形态／传统／运动，无固定组织边界 | 把具体作品或机构写成文化 |
| 7 | `place` | 地点 | 可说“在……之内”的地理实体 | 把建筑写成地点 |
| 8 | `building` | 建筑 | 被建造、不可移动、可进入 | 把洞穴、遗址写成建筑 |
| 9 | `work` | 作品 | 被制作、可移动、可观看／触摸 | 把出版物、档案当成普通作品 |
| 10 | `publication` | 出版物 | 经刊行、具书目身份 | 把未刊手稿写成出版物 |
| 11 | `archive` | 档案 | 未刊、文献形态 | 把已刊图书写成档案 |
| 12 | `term` | 术语 | 可下定义，指向一个具体词 | 用一个实例代替类别的定义 |
| 13 | `concept` | 观念 | 需一个以上术语才能说清的思想整体 | 把单词释义写成观念 |
| 14 | `event` | 事件 | 一次性、有起止时间与参与者 | 把长期制度或趋势写成事件 |
| 15 | `procedure` | 工序 | 可重复、有角色与步骤 | 把一次具体事件写成工序 |

### 2.2 判定顺序

```text
① 一个词可下定义？              → term
② 多个术语构成的思想整体？        → concept
③ 可重复、有角色步骤的操作？      → procedure
④ 一次性、有起止时间的发生？      → event
⑤ 是集体？
     a. 亲缘维系？              → family
     b. 章程/职务维系？          → institution
     c. 行使公共权力？           → political-entity
     d. 已进入国家阶段的最大单位？→ civilization
     e. 弥散共享的文化形态？      → culture
⑥ 地理实体？                    → place
⑦ 不可移动、可进入的建造物？      → building
⑧ 可移动、可观看的造物？          → work
⑨ 文本？已刊 → publication；未刊 → archive
⑩ 单个自然人？                  → person
```

①–④ 是知识种类判断，先于 ⑤–⑩ 的对象种类判断。一个对象若同时像“词”和“文化形态”，先问它是不是仅仅在给一个词下定义；若是，归 `term`；若指向弥散共享的实践或形态本身，归 `culture`。

### 2.3 启用原则

- 15 类不是要求每章都用满；没有对象就不建该类目录内容。
- 类型数量不是目标。**能用 `sub_type` 表达的问题，不晋升为新类型。**
- 新增类型之外的细分，优先用 `sub_type`；受控值写入 [`01-rules/01-sub-types.md`](01-sub-types.md)，未登记值非法。

### 2.4 启用矩阵

| 领域特征 | 推荐配置 |
|---|---|
| 书籍、图集、期刊是主要对象 | 核心类 + `publication` |
| 手稿、书信、档案是主要对象 | 核心类 + `archive` |
| 两者并重 | 核心类 + `publication` + `archive` |
| 家族、联姻、继承是核心问题 | 追加 `family` |
| 国家、王朝、政权是核心问题 | 追加 `political-entity`、`civilization` |
| 考古学、艺术史、设计史 | 追加 `culture`、`building`、`concept` |

---

## 三、类型判定规则

1. **先问“这个对象能否自然包含多个其他对象”**
   - 能 → 结构节点（domain / dimension / theme / topic）。
   - 不能 → 知识元。

2. **再问“这个对象是实体还是说法”**
   - 实体 → 知识元。
   - 说法/判断/主张 → `claim`。

3. **再问“它是一次发生，还是可重复的规则”**
   - 一次发生 → `event`。
   - 可重复的做法 → `procedure`。
   - 可下定义的具体词 → `term`。
   - 需多个术语说清的思想整体 → `concept`。

4. **最后用 `sub_type` 吸收细分**
   - 大学图书馆 → `institution.sub_type = library`
   - 系列作品 → `work.sub_type = series`
   - 期刊论文 → `publication.sub_type = article`
   - 考古学文化 → `culture.sub_type = archaeological_culture`

5. **不允许的类型扩张**
   - 15 类之外不再新增知识元类型；`technique / case / idea` 分别归入 `procedure / event 或 topic / concept 或 claim`。
   - `theme` 永远是结构节点，不是知识元。
   - `claim` 永远属于断言层，不是知识元。
   - 可下定义的具体词不因“看起来抽象”而升级为 `concept`。

6. **已知边界例外：不可移动的岩面图像**
   - 具体洞壁／岩面图像群（如拉斯科、阿尔塔米拉、阿杰尔高原）不满足 `work` 的“可移动”测试，也不是 `building`（非建造物）或 `place`（图像本体不是地理实体）。
   - 来源以具体作品／图版呈现时，仍按 `work` 登记，`sub_type` 用 `cave_painting` 或 `rock_art`，并在 `instance_boundary` 写明其不可移动性；类别层面归 `culture`。

---

## 四、结构节点

### 4.1 四类节点

| node_type | 层级 | 角色 | 是否必需 |
|---|---|---|---|
| `domain` | L1 | 总问题域 | 是（至少 1 个） |
| `dimension` | L2 | 分析维度 | 可裁剪 |
| `theme` | L3 | 稳定问题群 | 是 |
| `topic` | L4 | 可研究、可回答的具体问题 | 是 |

最小可用层级：`domain → theme → topic → KU`（省略 dimension）。
完整层级：`domain → dimension → theme → topic → KU`。

### 4.2 结构节点规则

1. 结构节点不是知识元，不写入 `03-knowledge/units/`。
2. 一个知识元可属于多个 topic（多对多），通过 `topic_memberships` 表达。
3. `theme` 是稳定问题群，不是标签集合；`topic` 是具体研究问题，不是分类目录。
4. 新维度至少需要 5 个无法归入现有结构的知识元，或 2 个长期跨主题且现有结构无法解释的成熟 theme。
5. Cluster 只是发现候选，可作用于任意层级，但**不得自动晋升**为结构节点。

---

## 五、断言与证据层

| 元素 | 角色 | 存储建议 |
|---|---|---|
| `claim` | 一条可判断真假的陈述 | `quality/claim-registry.yml` |
| `source` | 来源身份与版本 | 嵌入知识元 `sources[]`，或独立登记 |
| `citation` | 可引用书目串 | 嵌入 `sources[].citation`，默认 Chicago 17 |
| `evidence` | 支持/反驳某条 claim 或关系的证据 | JSONL / 独立证据文件 |

规则：

1. `claim` 不是知识元，不建 `claims/` 知识元目录。
2. 一个来源可以支持多个 claim；一条 claim 可以由多个来源支持。
3. 来源数增加不自动提升 `confidence` 或 `evidence_status`。
4. 同一本书的不同章节是不同定位记录，但不是独立来源。
5. 模型内部知识只能标记为 `model_supported`，不等于外部验证。

---

## 六、历史类型兼容映射

若迁移旧库，按下表转换，不保留旧类型目录：

| 旧类型 | 新类型 |
|---|---|
| `concept`（仅给一个词下定义） | `term` |
| `concept`（需多个术语说清的思想整体／理论／体系） | `concept` |
| `technique` | `procedure` |
| `case` | `event` 或 `topic`（结构节点） |
| `idea` | `concept` 或 `claim` |
| `theme` | 结构节点 `theme` |
| `conflict` | 知识元 `conflicts` 字段或证据层 |
| `institution`（政府、政党等行使公共权力者） | `political-entity` |
| `place`（被建造、不可移动、可进入者） | `building` |
| `publication`（旧 8 类库） | 保留为 `publication` |
| `archive`（旧 9 类库） | 保留为 `archive` |

---

## 七、版本

- v0.2（2026-12-06）：按 KDS 手册改为 15 类，补 `political-entity / civilization / culture / building / concept`；恢复 `concept` 为知识元类型；旧 10 类映射见第六节。
- v0.1（2026-11-11）：首版，7 核心 + 3 按需，四类结构节点，断言层与知识元分离。
