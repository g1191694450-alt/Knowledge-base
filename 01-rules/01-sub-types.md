# 子类登记表 v0.1

本文件是 `sub_type` 的受控词表。手册 4.3 只给出机构类的示例值；其余类型的值由本领域登记，**未登记的值一律非法**。

规则：

1. `sub_type` 只吸收类型内部的细分，不改变 `type`。
2. 新增值先登记本表，再写入卡片与账本；脚本检查表与 `05-scripts/test_chapter_ledger.py` 的 `ALLOWED` 同步。
3. 值用小写 ASCII 与下划线；一个对象只取一个 `sub_type`。
4. 来源列标 `手册` 的是手册示例；标 `领域` 的是本领域登记值。

---

## 一、登记表

### person 人物

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `archaeologist` | 考古学家 | 领域 | 3 |
| `theorist` | 理论提出者 | 领域 | 4 |
| `author` | 书目作者 | 领域 | 6 |

> `author` 仅表示书目身份；按手册 4.4，纯书目作者属 `apparatus`，不应单独建卡。该值保留给确有实质陈述的作者。

### institution 机构

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `museum` | 博物馆 | 手册 | 2 |
| `heritage_program` | 遗产项目 | 领域 | 1 |
| `digital_platform` | 数字平台 | 领域 | 1 |
| `other` | 其他 | 手册 | 0 |

> 手册还列有 `academy / library / archive / university / school / religious-order / confraternity / society / club / publisher / newspaper / firm / bank / research-institute / foundation / salon`，本领域暂未使用。

### culture 文化

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `archaeological_culture` | 考古学文化／工业 | 领域 | 5 |
| `art_form` | 艺术形态 | 领域 | 2 |
| `tradition` | 传统 | 领域 | 0 |
| `movement` | 运动 | 领域 | 0 |

### place 地点

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `archaeological_site` | 考古遗址 | 领域 | 8 |
| `cave` | 洞穴 | 领域 | 6 |
| `region` | 地区／国家 | 领域 | 5 |

### building 建筑

| sub_type | 中文 | 来源 | 使用 |
|---|---|---|---|
| `monument` | 纪念性建筑 | 领域 | 第2章 1 |
| `palace` | 宫殿 | 领域 | 第2章 1 |

### work 作品

| sub_type | 中文 | 来源 | 使用 |
|---|---|---|---|
| `tool` | 工具 | 领域 | 第1章 4 |
| `weapon` | 武器 | 领域 | 第1章 1 |
| `vessel` | 器皿 | 领域 | 第1章 1、第2章 3 |
| `cave_painting` | 洞穴壁画 | 领域 | 第1章 2 |
| `rock_art` | 岩面图像 | 领域 | 第1章 1 |
| `seal` | 印章 | 领域 | 第2章 2 |
| `furniture` | 家具 | 领域 | 第2章 1 |
| `manuscript` | 写本／卷轴 | 领域 | 第2章 1 |
| `coin` | 钱币 | 领域 | 第2章 1 |
| `monument` | 石刻／石棺 | 领域 | 第2章 1 |

### publication 出版物

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `source_book` | 本库来源书 | 领域 | 1 |
| `monograph` | 专著 | 领域 | 1 |
| `reference_work` | 参考／调查著作 | 领域 | 4 |

### term 术语

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `abstract_term` | 抽象词 | 领域 | 8 |
| `period` | 时段词 | 领域 | 5 |
| `taxon` | 分类单元名 | 领域 | 4 |
| `technology_mode` | 技术模式名 | 领域 | 0 |
| `tool_type` | 工具类型 | 领域 | 9 |
| `vessel_type` | 器皿类型 | 领域 | 1 |
| `artifact_type` | 器物类别 | 领域 | 2 |
| `writing_system` | 书写系统 | 领域 | 1 |

### concept 观念

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `theory` | 理论 | 领域 | 2 |
| `system` | 分类体系 | 领域 | 1 |

### event 事件

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `discovery` | 发现 | 领域 | 2 |
| `migration` | 迁徙 | 领域 | 1 |

### procedure 工序

| sub_type | 中文 | 来源 | 第 1 章使用 |
|---|---|---|---|
| `knapping` | 打制 | 领域 | 3 |
| `grinding` | 磨制 | 领域 | 1 |
| `hafting` | 装柄 | 领域 | 1 |
| `ceramic` | 制陶 | 领域 | 1 |
| `woodworking` | 木作 | 领域 | 1 |
| `painting` | 绘制 | 领域 | 1 |
| `metalworking` | 金属加工 | 领域 | 第2章 2 |

### 未启用类型

`family / political-entity / civilization / archive` 暂无登记值。

---

## 二、变更规则

1. 改 `sub_type` 不改 `id`；同步账本、卡片与统计表。
2. 新值必须能说明“它对应哪组内容字段”；不能用 `sub_type` 代替新类型。
3. 值废弃时保留历史记录，不删行。

---

## 三、版本

- v0.1（2026-12-06）：首版；按手册 4.3 建立受控表，登记第 1 章实际使用的值。
