# My-Agent — 个人知识元系统

## 任务一 · 新艺术运动专题

- [任务一建设报告](新艺术运动专题/任务一－新艺术运动专题知识库建设报告.docx)
- [网页源文件](新艺术运动专题/网页)与[完整网页压缩包](新艺术运动专题/新艺术运动知识库网页.zip)

### 在线入口（GitHub Pages）

| 入口 | 地址 |
| --- | --- |
| 知识库首页 | [https://g1191694450-alt.github.io/Knowledge-base/](https://g1191694450-alt.github.io/Knowledge-base/) |
| 知识图谱 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge-graph.html](https://g1191694450-alt.github.io/Knowledge-base/knowledge-graph.html) |
| 概念表 | [https://g1191694450-alt.github.io/Knowledge-base/concept-table.html](https://g1191694450-alt.github.io/Knowledge-base/concept-table.html) |
| 知识元索引 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge/index.html](https://g1191694450-alt.github.io/Knowledge-base/knowledge/index.html) |
| 层级总览 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge/hierarchy/](https://g1191694450-alt.github.io/Knowledge-base/knowledge/hierarchy/) |

本目录存放调试后的个人知识系统。目标不是复制某个现成工作流，而是保留有用的运行机制，换成自己的知识模型与领域。

> 仓库地址：<https://github.com/g1191694450-alt/Knowledge-base>
>
> 本仓库是《设计史论》课程任务一（知识库建设报告）的交付底本。报告所引的每一处原文，都可用
> 「章 + 行号」在本仓库 `02-sources/2015-margolin-world-design-history/full-chNN.md` 中逐条复核。

## 知识库快照（2026-12-07）

| 指标 | 数值 | 取法 |
|---|---:|---|
| 知识元（KU） | **600** | `03-knowledge/units/*/*.md` 计数 |
| 证据行 | **621** | 9 列证据表数据行计数 |
| 实体关系 | **1,235**（1,097 条带受控谓词 + 138 条早期批次无谓词边） | `05-scripts/graph.py`、`validate_relations.py` |
| 纳入来源 | 1 部著作 / 5 章 | 第 1、2、9、10、12 章 |
| 转写文本 | 6,524 行 / 409,574 字节 | `full*.md` |
| 候选账本 | 599 条（准入 519 / 拒绝 80 / 待决 0） | 4 个 v4 处理包 |
| 实体类型 | 启用 13 类 / 子类 168 种 | `type` 与 `sub_type` 实测 |
| 关系谓词 | 受控 44 正向 + 31 反向名 / 出现 49 / 表外 0 / domain-range 越界 0 | `validate_relations.py` |
| evidence_status | 600 张全部 `source_backed` | 单源封顶 |

类型分布：人物 149、术语 97、作品 67、机构 63、出版物 59、地点 50、观念 27、文化 22、
事件 19、建筑 18、工序 14、政治主体 9、文明 6。

专项报告与发现：`docs/第9-10-12章知识发现-核心发现清单.md`；批次摘要见
`04-processing/2015-margolin-world-design-history/{ch09,ch10,ch12}/summary.md`。

## 当前状态

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 1 | 知识模型（分类 / 字段 / 模板 / schema） | ✅ 完成 |
| Phase 2 | 最小闭环（ingest → 写回 → verify → query） | 🚧 进行中 |
| Phase 3 | 质量与成长层 | ⬜ 未开始 |
| Phase 4 | 客户端、门禁与全量验收 | ⬜ 未开始 |

详细步骤与验收标准见 [docs/ROADMAP.md](docs/ROADMAP.md)。

## 先看哪里

| 想知道 | 读 |
|---|---|
| 系统原则、阶段边界、权威顺序 | [AGENTS.md](AGENTS.md) |
| 一个对象算哪类知识元 | [01-rules/01-taxonomy.md](01-rules/01-taxonomy.md) |
| 字段含义与受控词表 | [01-rules/02-fields.md](01-rules/02-fields.md) |
| 怎么写一张卡 | [01-rules/03-content.md](01-rules/03-content.md) |
| 机器校验规则 | [01-rules/ku.schema.json](01-rules/ku.schema.json) |
| 分步构建计划 | [docs/ROADMAP.md](docs/ROADMAP.md) |
| 第 1 章试点账本（v2，102 项） | [docs/第1章知识元内容细分-v2.md](docs/第1章知识元内容细分-v2.md) |
| 第 1 章 v2 测试结果 | [docs/第1章细分结果测试报告-v2.md](docs/第1章细分结果测试报告-v2.md) |
| 事件怎么路由（Step 2 建立） | `.agents/pipeline.md` |
| 当前运行状态（Step 2 建立） | `04-processing/runtime/README.md` |

## 目录

```text
My-Agent/
├── AGENTS.md                     权威总纲
├── CLAUDE.md                     Claude Code 薄适配
│
├── 01-rules/                     规则（静态契约）
│   ├── 01-taxonomy.md            15 类与结构节点
│   ├── 01-sub-types.md           受控子类
│   ├── 02-fields.md              元数据 14 项与内容字段
│   ├── 03-content.md             卡片写作骨架
│   ├── ku.schema.json            机器可读约束
│   └── domain/                   领域配置
│
├── 02-sources/                   来源原文与登记（只追加）
│   └── <doc-id>/                 manifest / full.md / original
│
├── 03-knowledge/                 知识交接物
│   ├── units/                    15 类知识卡
│   ├── evidence/                 9 列证据 + 判读文件
│   ├── structure/                topics / themes / dimensions / domains
│   └── external/                 外部全文缓存
│
├── 04-processing/                过程与审计
│   ├── <doc-id>/                 覆盖、语义单元、候选
│   ├── catalog/ pools/ reports/
│   └── runtime/                  运行状态与治理
│
├── 05-scripts/                   受控机械执行器
│   └── tests/                    回归测试
│
├── 06-ui-preview/                静态输出与可视化原型
├── .agents/ .claude/ .codex/     Skill 根与客户端适配
└── docs/                         路线图与批次报告
```

## 使用顺序

1. 先读 [AGENTS.md](AGENTS.md)，确认阶段边界与权威顺序。
2. 新增或修改知识元前，用 [01-rules/01-taxonomy.md](01-rules/01-taxonomy.md) 判断类型。
3. 写作按 [01-rules/03-content.md](01-rules/03-content.md) 组织，字段含义查 [01-rules/02-fields.md](01-rules/02-fields.md)。
4. 机器校验以 [01-rules/ku.schema.json](01-rules/ku.schema.json) 为准；文档与 schema 冲突时，先修文档再改 schema。
5. 执行工作流时，按 `.agents/pipeline.md` 的事件路由进入对应 Skill。
6. 章节工作包收尾跑一次总检：

```powershell
python -X utf8 -B 05-scripts/check_chapter.py --ledger docs/第1章知识元内容细分-v2.md --source "<full.md 路径>"
```

单跑：`05-scripts/validate_units.py`、`05-scripts/validate_evidence.py`、`05-scripts/test_chapter_ledger.py`、`05-scripts/check_coverage.py`。

## 下一步

当前停在 **Step 3：ingest（覆盖证明 + 候选）**。

已完成：

- 目录已按手册 3.1 对齐为六工作区：`01-rules / 02-sources / 03-knowledge / 04-processing / 05-scripts / 06-ui-preview`；规则、知识、处理、脚本、输出各自归位。
- 第 1 章内容细分 v2（102 项），机械检查 102/102、内容覆盖 63/63、归属 0 硬冲突，见 [测试报告](docs/第1章细分结果测试报告-v2.md)。
- 第 1 批 24 张概念骨架卡已写入 `03-knowledge/units/terms/`，`validate_units.py` 24/24 通过。
- 第 2 批 39 张卡（13 person + 4 institution + 8 procedure + 14 term）已写入，`validate_units.py` 63/63 通过。
- 第 3 批 28 张卡（19 place + 9 work）已写入，`validate_units.py` 91/91 通过。
- 第 4 批 11 张卡（6 publication + 2 term + 3 event）已写入，`validate_units.py` 102/102 通过；账本 102 项全部写回。
- 4 条 claim 已登记到 `03-knowledge/evidence/claim-registry.yml`。
- 全库 `evidence_ref.source_file` 已改为仓库内登记副本 `02-sources/2015-margolin-world-design-history/full.md`。
- 知识元类型已按 KDS 手册对齐为 15 类；第 1 章 10 张卡完成重判迁移（5 张考古学文化 + 2 张艺术形态 → `culture`，3 张理论/体系 → `concept`），映射见 `04-processing/reports/type-migration.yml`。
- 第 1 章 102 张卡已按手册卡契约改造：14 项元数据 + 五节正文 + 卡末关系区，并生成 102 份 9 列证据文件；`check_chapter.py` 全项通过。
- 第 1 章类型边界审查已完成：97 张直接成立 + 3 张岩面图像例外 + 2 张工序待定；3 处 `sub_type` 修正；8 张 `apparatus` 卡已标 `superseded`（D1 已执行）；见 [边界审查](docs/第1章类型边界审查.md)。子类受控表见 [sub-types.md](01-rules/01-sub-types.md)。
- 状态派生已完成：57 张按手册 6.4 调整置信度（单源不再标 `high`），报告见 [status-derivation-2026-12-06.md](04-processing/reports/status-derivation-2026-12-06.md)。
- 语义判读三件套已建立：`04-processing/2015-margolin-world-design-history/`，102 条证据 `source_span_verified`，claim-C1–C4 均 `partial`。
- 知识发现已提出 6 个 Topic 候选，其中 3 个已转正：工具与设计、图像与文字、起源与分期；见 [知识发现](docs/第1章知识发现-主题候选.md) 与 [topics/](03-knowledge/structure/topics/)。
- 来源已登记：`02-sources/2015-margolin-world-design-history/`（full.md + 原始 PDF + manifest SHA-256）与 `02-sources/registry.yml`。
- 102 张卡的 `evidence_ref.source_file` 已改为仓库内相对路径，不再依赖仓库外文件。
- 第 2 章 claim-C5–C12 已登记；`05-scripts/index.py`、`graph.py`、`structure_build.py`、`check_pipeline.py` 已建立并跑通（274 节点、495 条关系、9 个 Topic）。

还需要：

- 人工裁决 `place--vallon-pont-darc` 的地点归属（账本 R1）——目前保留 `conflicts` 与 `low`，未改写
- 候选 2、5、6 是否转正；候选 2 需先补制陶步骤
- 第 2 章全流程跑完：15 个 block（13 read + 2 no_candidate）、78 个 semantic unit、239 个候选（181 admit / 27 pending / 31 reject）；181 个 admit 全部 applied（172 张新卡 + 9 张既有卡补足），证据 283 行；49 张核心卡已 enrich，6 个 Topic 全部转正。
- `.agents/skills/01-intake/ingest/SKILL.md` 与精简后的 references
- `05-scripts/validate_processing_package.py`、`05-scripts/_source_fingerprint.py`
- 用一篇真实来源跑出 compact-v4 包并通过机械校验
- Agent 语义验收记录（来源版本、遗漏数、验收边界）

## 设计来源

本系统从以下来源抽取并重新对齐，不直接复制任何一套：

| 来源 | 提供 |
|---|---|
| `INFO-Agnet`（信息图表史工作流 v5.3.0） | 三层架构、结构节点与 KU 边界、断言/证据分离、事件路由、候选账本、两阶段验证、状态诚实 |
| `INFO-KU`（8 类、1,665 个知识元） | 8 类字段字典、写作示范、来源定位粒度 |
| `PNP-KU`（9 类、3,367 个知识元） | family / archive 两类、履历与条目组格式、建筑子类 |

移植原则：只搬运行机制，不搬领域假设；每搬一个组件，先确认它不依赖源项目的具体 Theme、Topic 或数据。
