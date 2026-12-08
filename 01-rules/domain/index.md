# 领域配置总入口

本目录保存当前研究领域的可替换配置。通用规则仍以 `AGENTS.md` 与根目录模型文档为权威；本目录只定义"这个库研究什么、启用哪些类型、怎么命名"。

---

## 一、当前配置

- **系统定位**：通用个人知识库
- **初始 Domain**：`personal-research`（个人研究总库，bootstrap 容器）
- **类型启用**：15 类全部可用（person / family / institution / political-entity / civilization / culture / place / building / work / publication / archive / term / concept / event / procedure）
- **第 1 章实际使用**：10 类（person / institution / culture / place / work / publication / term / concept / procedure / event）
- **层级**：domain → theme → topic → KU；dimension 按需启用

初始 Domain 只是容器，不是永久分类。首批材料进入后，按实际研究问题拆分 Theme / Topic；当知识规模足以支撑独立问题域时，再考虑拆分 Domain。

---

## 二、配置文件

| 文件 | 职责 |
|---|---|
| `index.md` | 本文件：领域定位与配置索引 |
| `domain-registry.md` | Domain 注册、演化条件与生命周期 |
| `taxonomy-activation.md` | 15 类知识元在本库的启用状态与启用条件 |
| `naming.md` | id、slug、文件名与来源 doc-id 规则 |

---

## 三、执行约束

1. 不直接新增正式类型。新类型先进入候选观察队列。
2. 不直接新增 Dimension。新维度至少需要 5 个无法归入现有结构的 KU，或 2 个长期跨 Theme 的成熟 Theme。
3. 能用 `sub_type` 表达的问题，不晋升为新 `type`。
4. 能用 Topic 或 Theme 解决的问题，不晋升为 Dimension。
5. 类型或维度晋升必须记录 evidence、boundary test、hierarchy impact 和 unresolved items。
6. 若领域配置与通用规则冲突，按 `AGENTS.md` 权威顺序解释并触发 `system-upgrade`，不得长期保留两套活跃规则。

---

## 四、状态快照

当前领域规模以实际磁盘扫描为准，不以本文件中的描述数字为准。
健康状态、候选队列与索引在 Step 3 之后由脚本派生到 `04-processing/runtime/state/`。
