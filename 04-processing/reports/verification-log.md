# 验证日志

记录实际做过的核对，不用“已检查”代替范围说明。

---

## 2026-11-11 第 1 批：24 张 term 卡

- **范围**：`03-knowledge/units/terms/` 下 052–059、064–068、079–087、089–090 对应的 24 张卡。
- **来源**：`D:/文献仓库/世界设计史/MinerU解析结果/世界设计史I__5第1章史前时代.pdf/full.md`，114 行。
- **方法**：
  1. 逐卡核对 frontmatter 与正文事实是否落在所引 `L` 行范围内。
  2. `05-scripts/validate_units.py` 对 `01-rules/ku.schema.json` 做 Draft 2020-12 校验。
  3. 检查文件名 = id、id 前缀 = type、`source_count` = `sources` 数量。
  4. 跨卡单归属复核：陶器年代、洞穴壁画解释、三时代传播、文明/石器时代边界。
- **结果**：24/24 通过，0 schema 错误，0 结构错误。
- **边界**：
  - 只核对中文译本，未查 Margolin 英文原书。
  - 未做外部来源核验，`evidence_status` 统一为 `source_backed`，未升级。
  - `claim-C1`–`C4` 仍为 `tentative`，未因本批写回升级。
  - 卡内指向第 2–4 批的链接暂为预期路径，目标文件尚未写入。

---

## 2026-11-11 第 2 批：39 张卡（技术与人）

- **范围**：`03-knowledge/units/` 下 13 person、4 institution、8 procedure、14 term（4 物种 + 10 工具/器物类型）。
- **方法**：同第 1 批；重点做 person ↔ term/procedure 边界与 identity_only 卡划分。
- **单归属复核**：
  - 利基卡只写“发现”，不写奥杜韦定义（→term--oldowan）。
  - 托姆森卡写国籍与生卒，不写三时代定义（→term--three-age-system）。
  - 科恩/米森卡只写“提出假说”，不写假说内容（→claim-C4）。
  - 芒福德卡只写“出处”，不写文明/文化定义（→term--civilization / term--culture）。
  - 9 张 identity_only 卡（5 作者 + 4 机构）不含正文事实。
- **结果**：63/63 通过（含第 1 批 24 张），0 错误。
- **边界**：仍只核对中文译本，未外部核验；`evidence_status` 全部 `source_backed`。

---

## 2026-12-06 第 3 批：28 张卡（地点与器物）

- **范围**：`03-knowledge/units/places/` 19 张、`units/works/` 9 张，对应账本 018–045。
- **来源**：`D:/文献仓库/世界设计史/MinerU解析结果/世界设计史I__5第1章史前时代.pdf/full.md`，114 行。
- **方法**：
  1. 逐卡核对正文事实与所引 `L` 行；图版事实以图注行（L49、L53、L56、L70、L80–L81）为据。
  2. `05-scripts/validate_units.py` 做 Draft 2020-12 校验。
  3. 内部链接解析检查：全部相对链接目标存在。
- **单归属复核**：
  - 地点只写本章给出的位置、年代与命名关系；文化定义归 term。
  - `place--vallon-pont-darc` 按账本 R1 标 `disputed`，只记录原文表述，未据外部资料改写。
  - `work--langdale-greenstone-axe` 不把 L75 扁斧用途移作本件斧子用途，已在该卡“比较与研究问题”中写明。
  - `work--melka-kunture-chopper` 的拼写照录图注 Melka Kunrure，未自行校正。
- **结果**：91/91 通过（含前两批 63 张），0 schema 错误，273 条内部链接 0 缺失。
- **边界**：仍只核对中文译本；未外部核验；`evidence_status` 全部 `source_backed`。

---

## 2026-12-06 第 4 批：11 张卡（文献与事件）

- **范围**：`units/publications/` 6 张、`units/terms/` 2 张（088、091）、`units/events/` 3 张，对应账本 046–051、088、091、100–102。
- **方法**：同第 3 批。
- **单归属复核**：
  - 出版物只登记本章参考文献可核对的书目；出版年、出版社、ISBN 本章未载者写“本章未载”，不补造。
  - `publication--transformations-of-man` 只写书名、作者与本章转述的文明／文化区分，不补出版信息。
  - 事件卡的时间按本章原表述写成区间或世纪，不把只有年份的日期补成具体日。
  - `term--rock-art` 与 `term--jomon-culture` 只写类别与年代，具体作品归 work，工艺归 procedure。
- **结果**：102/102 通过，0 schema 错误；按类型：person 13、institution 4、place 19、work 9、publication 6、term 40、procedure 8、event 3。
- **边界**：`claim-C1`–`C4` 仍为 `tentative`；未外部核验；未升级 `confidence` / `evidence_status`。

---

## 2026-12-06 路径更正

- **问题**：第 1、2 批卡片及本日志中的 `evidence_ref.source_file` 写作 `D:/知识元分析/文献仓库/...`，该路径不存在。
- **核实**：实际来源文件为 `D:/文献仓库/世界设计史/MinerU解析结果/世界设计史I__5第1章史前时代.pdf/full.md`。
- **处理**：全库 64 个 Markdown 文件中的该前缀批量更正为 `D:/文献仓库/`；`source_file_status: present` 因此成立。
- **未做**：未改动任何知识陈述与引文。

---

## 2026-12-06 类型迁移：10 类 → 15 类

- **依据**：`知识蒸馏系统搭建手册` §4.1 十五类与 §4.2 判定顺序；用户决定“按手册 15 类重判并改卡”。
- **范围**：第 1 章 102 张卡中的 10 张；其余 92 张类型与 ID 不变。
- **迁移**：
  - `term--oldowan / acheulean / mousterian / aurignacian / jomon-culture` → `culture--*`（`archaeological_culture`）。
  - `term--rock-art / cave-painting` → `culture--*`（`art_form`）。
  - `term--out-of-africa / multiregional-hypothesis` → `concept--*`（`theory`）。
  - `term--three-age-system` → `concept--three-age-system`（`system`）。
- **同步**：
  - 新目录 `units/cultures/`、`units/concepts/`；旧 `term--*` 文件已移动，未保留重复卡。
  - 全库单元卡引用、`related_units`、正文链接改为新 ID/路径；旧→新映射存 `04-processing/reports/type-migration.yml`。
  - `01-rules/ku.schema.json`、`01-rules/01-taxonomy.md`、`01-rules/02-fields.md`、`01-rules/03-content.md`、`01-rules/domain/taxonomy-activation.md`、`01-rules/domain/naming.md`、`AGENTS.md`、账本 v2、测试报告 v2 同步为 15 类。
- **结果**：102 张卡类型分布 person 13、institution 4、place 19、work 9、publication 6、term 30、culture 7、concept 3、procedure 8、event 3；schema 102/102 通过。
- **边界**：
  - 迁移只改类型归属、ID、目录与引用，不改任何来源事实、正文证据和 `evidence_status`；`claim-C1`–`C4` 仍为 `tentative`。
  - 3 张具体岩面图像卡（`work--lascaux-cave-paintings`、`work--altamira-cave-paintings`、`work--tassili-rock-art`）不满足 `work` 的“可移动”测试，但也不是建筑或地点；按 `01-rules/01-taxonomy.md` 第三节第 6 条例外保留为 `work`，并在 `instance_boundary` 注明不可移动性。
  - `term--design / tool / language / civilization / culture / visual-representation` 等 6 张抽象词卡保留为 `term`，`sub_type` 由 `concept` 改为 `abstract_term`，避免与 `concept` 类型同名。

---

## 2026-12-06 卡结构适配：102 张卡改为手册契约

- **依据**：`知识蒸馏系统搭建手册` 的卡片模型；用户决定“全部按手册卡结构改造”。
- **范围**：第 1 章全部 102 张卡，不改事实、来源与引文。
- **元数据**：
  - 只保留 14 项：`title / name_en / type / sources / created / updated / aliases / sub_type / status / conflicts / evidence_status / confidence / links / location`。
  - 删除 `id / consensus / source_count / last_verified / version / migrated_from`；`id` 改由文件名派生。
  - `updated` 改为 `{date, note}` 条目数组；`sources[]` 每条补 `doc_id`；`consensus: disputed` 的 6 张卡把争议入口写入 `conflicts`。
- **内容**：
  - 正文统一为 `## 描述`、`## 知识主体`、`## 来源语境`、`## 评价与争议`（有内容才写）、`## 关系`。
  - 旧 `## 内容 / ## 验证状态 / ## 在层级体系中的位置 / ## 相关知识元 / ## 参考文献` 不再作为独立节；验证范围并入“来源语境”，引用并入 `sources`。
  - 类型专有 YAML 字段移入 `知识主体`（“类型专有字段”表）；边界类字段移入“来源语境·边界”；创作者、委托、作者、成员、发现者等移入卡末 `## 关系`，按目标类型分组。
- **证据层**：新增 `03-knowledge/evidence/<type>/<stem>.md`，共 102 份；固定 9 列，`original_quote` 为 `full.md` 对应 `source_span` 的逐字摘录，`independence_group` 统一为 `book_2015-margolin-world-design-history`。
- **同步**：`01-rules/ku.schema.json` v0.3、`05-scripts/validate_units.py`、`01-rules/02-fields.md` v0.3、`01-rules/03-content.md` v0.3、`03-knowledge/README.md`、`AGENTS.md` 目录索引。
- **结果**：schema 102/102、账本 102/102、覆盖 63/63 非空行、卡↔账本 102/102、证据 102 份且引文与行号一致；卡片内相对链接全部可解析。
- **边界**：本次只改结构与字段位置，不新增解释、不补外部资料；`evidence_status`/`confidence` 沿用原值，未因结构改造晋级。

---

## 2026-12-06 工作流自动化调整

- **依据**：手册卡片契约与 `.agents/pipeline.md` 的写回/验收边界；用户要求“自动化适配第一章工作流”。
- **新增/调整脚本**：
  - `05-scripts/validate_units.py`：增加五节正文、旧节残留、目录与类型一致、卡内链接可解析检查。
  - `05-scripts/validate_evidence.py`：新增 9 列证据检查（列数、枚举、`ku_id`、`evidence_id`、`original_quote` 与 `source_span` 逐字一致）。
  - `05-scripts/check_chapter.py`：章节工作包总检，串联账本、覆盖、卡↔账本、卡片契约、证据五项。
  - `05-scripts/test_chapter_ledger.py`、`05-scripts/check_coverage.py`：拆出可导入的 `run()`，供总检复用。
- **回归测试**：新增 `05-scripts/tests/test_card_contract.py`，覆盖合法卡、额外元数据、缺节、缺证据、证据列数错误五种情形；5/5 通过。
- **文档同步**：`.agents/pipeline.md` v0.2、`AGENTS.md` §5.7、`docs/ROADMAP.md`、`01-rules/01-taxonomy.md`、`README.md` 移除旧字段说法，写明总检入口。
- **第 1 章结果**：`check_chapter.py` 五项全过（账本 102、覆盖 63/63、卡↔账本 102、卡片 102、证据 102 行）。

---

## 2026-12-06 第 1 章类型边界审查

- **依据**：手册 4.1 十五类、4.2 判定顺序、4.3 子类、4.4 角色、4.5 准入四问。
- **范围**：第 1 章 102 张卡全量；报告见 `docs/第1章类型边界审查.md`。
- **结论**：
  - 类型判定 97/102 直接成立；3 张岩面图像按已登记例外保留，2 张工序待定；无顶层类型误判。
  - 8 张卡按 4.4 属 `apparatus`（5 张书目作者 person、3 张图片版权 institution），建议判 `reject`，未自动删除。
  - 3 张岩面图像 `work` 不满足“可移动”测试，维持已登记例外；其中 3 张同时是图像合集，列为边界待裁决。
  - 2 张 `procedure` 无步骤（`cave-painting-technique` 为方式枚举、`pottery-making` 明说无步骤），列为弱拟合。
  - 4 张分类单元名以 `term.sub_type = taxon` 承载，登记为领域扩展。
- **修正**：`term--history`、`term--prehistoric` 的 `sub_type` 由 `period` 改为 `abstract_term`；`term--microlith` 由 `technology_mode` 改为 `tool_type`；账本同步。
- **新增**：`01-rules/01-sub-types.md` 受控子类登记表；`01-rules/01-taxonomy.md` 子类链接指向该文件。
- **未改**：任何事实、来源、引文、证据；未删除、未降级卡片。
- **复检**：`check_chapter.py` 五项仍全过（账本、覆盖、卡↔账本、卡片、证据）。

---

## 2026-12-06 第 1 章收口：D1、状态派生、语义判读、知识发现、来源登记

- **D1**：8 张角色为 `apparatus` 的卡（5 张书目作者、3 张图片版权机构）标 `status: superseded`，不删除；关系指向替代的出版物／作品卡。
- **状态派生**：按手册 6.4 机械派生，57 张调整——52 张 `high → medium`（单源），4 张 `medium → low`（未决冲突），1 张 `high → low`（未决冲突）；`evidence_status` 无变化；报告见 `04-processing/reports/status-derivation-2026-12-06.md`。
- **语义判读**：新建 `04-processing/2015-margolin-world-design-history/` 三件套——`_review.yml`（102 条证据，`source_span_verified`）、`_claim_reviews.jsonl`（claim-C1–C4 均 `partial`）、`_support_bundles.yml`（单源、单独立性分组）；摘要见同目录 `summary.md`。
- **知识发现**：提出 6 个 Topic 候选，未晋升为结构节点；见 `docs/第1章知识发现-主题候选.md`。
- **来源登记**：`02-sources/2015-margolin-world-design-history/` 写入 `full.md`、原始 PDF 与 `manifest.json`（SHA-256）；`02-sources/registry.yml` 登记 doc-id；卡片现有 `source_file` 仍指仓库外原路径，登记副本作为系统内权威副本。
- **复检**：`check_chapter.py` 五项全过（来源改用本地登记副本后仍 63/63 覆盖、102 条证据引文一致）。
- **路径收口**：102 张卡的 `evidence_ref.source_file` 由仓库外绝对路径改为 `02-sources/2015-margolin-world-design-history/full.md`；manifest 同步说明。
- **R1 复核**：`place--vallon-pont-darc` 的 L89 原文如此，无独立来源可裁决；维持 `conflicts` + `confidence: low`，不改写事实，标为待外部核实。
- **Topic 转正**：定义 `03-knowledge/structure/topics/README.md` 格式；候选 1、3、4 转为 `active` Topic（工具与设计、图像与文字、起源与分期）；候选 2、5、6 保留为候选，不建文件。
- **路径复核**：102 张卡 `source_file` 全部解析到 `02-sources/2015-margolin-world-design-history/full.md`，坏路径 0。

---

## 2026-12-06 第 2 章启动

- **来源**：同一 doc-id `2015-margolin-world-design-history` 下新增 `full-ch02.md`（54,589 字节，SHA-256 `c788d894…`）与原始 PDF；`manifest.json`、`registry.yml` 增加 `ch02` 条目。章节是不同定位记录，不构成独立第二来源。
- **转写检查**：新增 `05-scripts/verify_fullmd.py`；第 1 章 114 行 / 63 非空行，第 2 章 278 行 / 149 非空行，均无 BOM、无 CRLF、收尾正常。
- **切分**：`04-processing/2015-margolin-world-design-history/ch2/source-map.jsonl` 生成 15 个 block，覆盖 L1–L278，`read_status: pending`；`manifest.json` 状态 `outlined`；`summary.md` 记录五个工件状态。
- **边界**：只完成登记、转写检查与切分；尚未阅读提炼、未生成 semantic unit、未提候选、未建第 2 章卡片。

### 第 2 章第一批阅读（b02 简介 + b03 美索不达米亚）

- **范围**：L5–L73，69 行。
- **语义单元**：20 个（`semantic-units.jsonl`），覆盖该范围全部非空段落。
- **候选**：40 个（`candidate-ledger.jsonl`）——`admit` 34、`pending` 2（灌溉、造船）、`reject` 4（阿卡德人/巴比伦人仅提及、图像权威属 claim、城市被文明/城邦覆盖）。
- **既有卡补足**：5 个候选指向第 1 章卡（civilization / pottery / composite-tool / writing-system / pottery-making），只补内容，不新建重复卡。
- **校验**：20 个 unit 与 40 个候选双向引用一致；所有 proposed_id 前缀与类型一致；b02/b03 标 `read`，其余 13 个 block 仍 `pending`。
- **未写回**：本轮只到候选层，未创建任何第 2 章卡片、未写证据、未改现有卡。

### 第 2 章第二批阅读（b04 腓尼基）

- **范围**：L74–L98，25 行。
- **语义单元**：9 个（u21–u29）。
- **候选**：新增 21 个——15 admit、3 pending（吹制玻璃、多排桨战船、北闪米特字母）、4 reject（殖民、字母文字、黎巴嫩、金属加工）；另将旧候选 `cand-ch2-034` 造船由 pending 升级为 admit（b04 给出船体、装配与机械知识）。
- **累计**：29 个 unit、61 个候选（49 admit / 4 pending / 8 reject）；b02–b04 已读，b05–b15 共 12 个 block 待读。
- **校验**：unit ↔ candidate 双向引用一致，proposed_id 前缀与类型一致，read 状态与 block 对应。
- **未写回**：仍未创建第 2 章卡片或证据。

### 第 2 章第三批阅读（b05 埃及）

- **范围**：L99–L135，37 行。
- **语义单元**：16 个（u30–u45）。
- **候选**：新增 41 个——29 admit、4 pending（玻璃制造、家具制作、神庙、皇家工坊）、8 reject（书、椅、桌、床、奴隶制、地理埃及、壁画、粮仓等，均已被覆盖或仅提及）。
- **累计**：45 个 unit、102 个候选（78 admit / 8 pending / 16 reject）；b02–b05 已读，b06–b15 共 11 个 block 待读。
- **校验**：unit ↔ candidate 双向引用一致，proposed_id 前缀与类型一致；b05 标 `read`。
- **未写回**：仍未创建第 2 章卡片或证据。

---

## 2026-12-06 目录对齐手册 3.1 六工作区

- **依据**：手册 3.1 目录总览；用户要求“先根据 3.1 修改 My-Agent 目录”。
- **映射**：

| 原路径 | 新路径 |
|---|---|
| `01-知识元分类.md` | `01-rules/01-taxonomy.md` |
| `02-知识元内容字段.md` | `01-rules/02-fields.md` |
| `03-写作模板.md` | `01-rules/03-content.md` |
| `01-domain/sub-types.md` | `01-rules/01-sub-types.md` |
| `01-domain/*`（其余） | `01-rules/domain/*` |
| `schemas/ku.schema.json` | `01-rules/ku.schema.json` |
| `04-knowledge/` | `03-knowledge/` |
| `03-processing/` | `04-processing/` |
| `scripts/` | `05-scripts/` |
| `tests/` | `05-scripts/tests/` |
| `05-outputs/` | `06-ui-preview/` |
| `06-runtime/` | `04-processing/runtime/` |

- **文件归位**：`_review.yml`、`_claim_reviews.jsonl`、`_support_bundles.yml`、`claim-registry.yml` → `03-knowledge/evidence/`；`verification-log.md`、`type-migration.yml`、状态派生报告 → `04-processing/reports/`；`04-processing/{catalog,pools,reports,runtime}` 建立；`03-knowledge/external/` 建立。
- **同步**：所有 Markdown 相对链接按新位置重算；脚本默认路径改为 `03-knowledge/units`、`03-knowledge/evidence`、`01-rules/ku.schema.json`；测试导入路径改为 `05-scripts`。
- **复检**：`validate_units.py` 102/102、`validate_evidence.py` 102 行、`check_chapter.py` 五项全过、回归测试 5/5、`verify_fullmd.py` 第 2 章通过；Markdown 链接仅剩证据引文中 1 个来源图片链接（原文内容，不是文档链接）。
- **备份**：`C:\Users\liu\AppData\Local\Temp\My-Agent-backup-20261206`。

---

## 2026-12-06 第 2 章第四批阅读（b06 爱琴海）

- **范围**：L136–L147，12 行。
- **语义单元**：4 个（u46–u49）。
- **候选**：新增 28 个——21 admit、4 pending（印章雕刻、克里特象形文字、角状杯、宝剑工坊）、3 reject（希腊、铜、青铜盔甲）。
- **累计**：49 个 unit、130 个候选（99 admit / 12 pending / 19 reject）；b02–b06 已读，b07–b15 共 10 个 block 待读。
- **校验**：unit ↔ candidate 双向引用一致，proposed_id 前缀与类型一致；b06 标 `read`。
- **未写回**：仍未创建第 2 章卡片或证据。

---

## 2026-12-06 第 2 章全流程完成

- **阅读**：b02–b15 全部处理；13 个 block `read`，2 个 `no_candidate`（章节题名、参考文献总标题），0 pending。
- **语义单元**：78 个；**候选** 239 个（181 admit / 27 pending / 31 reject）。
- **写回**：181 个 admit 全部 applied——172 个 novel 生成新卡与证据；9 个 `existing_target` 追加“第 2 章补足”小节、第二条来源与证据行（既有卡不重建）。27 个 pending、31 个 reject 未写卡。
- **卡片**：总数 274（第 1 章 102 + 第 2 章 172）；类型分布 building 4、civilization 6、concept 8、culture 22、event 6、institution 4、person 22、place 44、political-entity 9、procedure 14、publication 16、term 93、work 26。
- **质量边界**：第 2 章卡片为**第一遍写回**——描述用候选依据句，知识主体只有“本章表述”一行，关系暂空，`confidence: low`，待 `enrich`；不是终稿。
- **判读**：`03-knowledge/evidence/_review.yml` 扩展到 274 条，全部 `source_span_verified`。
- **发现**：`docs/第2章知识发现-主题候选.md` 提出 6 个 Topic 候选，未转正。
- **校验**：`validate_units.py` 274/274；`validate_evidence.py` 274 行（按 `source_file` 区分 ch01/ch02）。
- **备份**：`C:\Users\liu\AppData\Local\Temp\ch2-writeback-backup-20261206`。

### 第 2 章核心卡 enrich（第一批）

- **范围**：10 张核心卡——6 张文明卡（苏美尔、埃及、印度河流域、爱琴海、米诺斯、迈锡尼）+ 4 张文字卡（楔形文字、象形文字、腓尼基字母、甲骨文）。
- **补写**：中文/英文描述、类型专有内容表（位置、时间、政治形态、文字、工艺、边界）、按目标类型分组的关系链接。
- **状态**：`confidence` 由 `low` 提升为 `medium`（单源、内容已补足，仍未独立核实）；`updated` 追加 enrich 记录。
- **校验**：`validate_units.py` 274/274；文档链接 0 断链。
- **未做**：其余 162 张第 2 章卡仍为第一遍薄卡；`existing_target` 补足内容尚未 enrich。

### 第 2 章核心卡 enrich（第二批）

- **范围**：金属 7 张（bronze、iron、piece-mold-casting、iron-smithing、ding、gui、bronze-square-ding）+ 城市 3 张（city-state、great-pyramid、mohenjo-daro）+ 器物 3 张（ubaid-bowl、indus-seal、tutankhamen-throne）。
- **补写**：双语描述、类型专有表、边界与关系；`confidence: low → medium`。
- **子类登记**：`01-rules/01-sub-types.md` 新增 `building.monument`、`work.seal`、`work.furniture`、`procedure.metalworking`；`term.artifact_type` 的使用扩大到青铜、铁、鼎、簋。
- **累计 enrich**：23 张（第一批 10 + 第二批 13）。
- **校验**：`validate_units.py` 274/274；`validate_evidence.py` 283 行；文档链接 0 断链。

### 第 2 章核心卡 enrich（第三批）

- **范围**：家具 5 张（furniture、hetepheres-furniture、tutankhamen-folding-chair、folding-chair、headrest）+ 建筑 3 张（palace-of-knossos、pyramid、obelisk）+ 爱琴海器物 4 张（harvester-vase、kamares-ware、mycenae-dagger、linear-b）。
- **子类登记**：新增 `building.palace`。
- **累计 enrich**：35 张（10 + 13 + 12）；仍为薄卡 137 张。
- **校验**：`validate_units.py` 274/274；文档链接 0 断链。

### 第 2 章四步收尾

- **既有卡补足**：8 张卡的“第 2 章补足”表改写为多行具体内容（civilization、pottery、composite-tool、writing-system、pottery-making、ground-stone-technology、jomon-culture、japan）。
- **状态派生**：报告 `04-processing/reports/status-derivation-ch2-2026-12-06.md`；第 2 章来源卡 180 张，`medium` 56、`low` 124、`high` 0。
- **第四批 enrich**：14 张（papyrus、scroll、Book of the Dead、hieratic、demotic、pharaoh、cylinder-seal、sumerian-cylinder-seal、coin、lydian-coin、trireme、ahiram-sarcophagus、indus-script、stamp-seal）。
- **Topic 转正**：6 个候选全部转为 `active` Topic：early-civilizations、writing-and-records、metal-technology、objects-identity-afterlife、cities-and-architecture、craft-specialization。
- **累计 enrich**：49 张；仍为薄卡 123 张。
- **校验**：`validate_units.py` 274/274；`validate_evidence.py` 283 行；Topic `ku_ids` 全部存在；文档链接 0 断链。

### 第 2 章 claim 与派生层

- **claim**：登记 `claim-C5`–`claim-C12`（铁器年代、非洲冶铁起源、夏朝争议、范铸法归属、奥尔梅克文字、吹制玻璃、印章权威、印度河衰落），全部 `tentative`；`_claim_reviews.jsonl` 与 `_support_bundles.yml` 同步为 `partial`。
- **派生脚本**：新增 `05-scripts/index.py`（`units/_index.json`）、`graph.py`（`relations.json` + `graph.json`）、`structure_build.py`（`structure/_index.json`）、`check_pipeline.py`（统一检查）。
- **结果**：274 节点、495 条关系、9 个 Topic 索引；`check_pipeline.py` 通过。
- **边界**：派生文件只读，不写回卡片；Topic 成员关系仍以 Topic 文件 `ku_ids` 为准。

### ingest 契约收口 + 第 2 章包迁 compact-v4

- **references 收口**：`knowledge-unit-field-contract.md` 改写为本仓库 15 类 / 14 项元数据 / 五节 / 9 列证据；`taxonomy.md`、`body-template.md`、`distillation-system-contract.md` 加“源系统历史契约”横幅并指向 `01-rules/`。
- **第 2 章包迁移**：`source-map.jsonl` 补 `source_file`、`line_start/end`、`semantic_unit_refs`、`candidate_refs`；`semantic-units.jsonl` 补 `semantic_unit_id`；`candidate-ledger.jsonl` 补 compact-v4 envelope（origin、payload、knowledge_match、evidence_refs、state、decision、时间戳）；`manifest.json` 补 `processing_profile / fingerprint_mode / source_assets / processing_scope / input_fingerprint / coverage / output_hashes`，状态 `coverage_complete`。
- **结果**：`validate_processing_package.py` 对 `04-processing/2015-.../ch2` 返回 `valid: true`；`check_pipeline.py` 通过；`check_chapter.py` 五项全过；文档链接 0 断链。
- **未做**：第 2 章包未声明 `semantic_acceptance`，因此状态是 `coverage_complete`，不是 `completed`。
- **补充（同日）**：已写入 `semantic_acceptance`（`accepted_with_findings`、`omission_count: 0`、reviewer `claude-code`、`source_version` 对齐 `input_fingerprint`），状态升为 `completed`；`validate_processing_package.py` 返回 `valid: true`。验收边界明确：只确认覆盖与候选召回，不确认陈述真伪；123 张薄卡与 27 个 pending 候选仍在边界内。

### 第 2 章核心卡 enrich（第五批）

- **范围**：政治主体 9（assyria、carthage、hittites、lydia、persia、qin、shang、xia、zhou）+ 埃及王朝 5（bureaucracy、early-dynastic、old-kingdom、middle-kingdom、new-kingdom）+ 莎拉·艾兰 1。
- **累计 enrich**：64 张；仍为薄卡 108 张。
- **状态派生**：第 2 章来源卡 180 张，`medium` 71、`low` 109、`high` 0。
- **校验**：`validate_units.py` 274/274；文档链接 0 断链。

### 第一卷关系越界修复（2026-12-08）

- **范围**：`validate_relations.py` 原有 11 条 domain/range 越界，其中 10 条改用合法谓词（`created_by`、`authored_by`、`contributor_to`、`associated_institution`），1 条删除反向重复边（publication--bulletin → person--jf-archibald，保留人物卡上的 creator_of）。
- **派生层**：重跑 `05-scripts/graph.py`，`relations.json` / `graph.json` 已重建（2,560 节点、1,590 边、9 claim_refs）。
- **校验**：`validate_units.py` passed、`validate_evidence.py` passed、`validate_relations.py` passed（0 errors，138 条 needs_evidence 谓词缺口仅提示不判失败）。

### 第二卷 ch21–ch25 逐块核查与批次收尾（2026-12-08）

- **写回**：ch21 新增 245、ch22 新增 208、ch23 新增 246、ch24 新增 530、ch25 新增 432 张卡与同数证据；五章合计 1,661 张。逐块 AUDIT 覆盖全部 163 个区块（25+21+20+45+52），他章重复对象共 233 条 REJECTS，新增关系 0 条。
- **单章校验**：ch21–ch25 五个处理包均 `valid: true`；`validate_evidence.py --source full-chNN.md` 五章全部通过，引文逐行可定位。
- **状态同步**：`02-sources/registry.yml` 与第二卷来源 `manifest.json` 中 ch21–ch25 已由 `registered` 升为 `processed`。
- **全库收尾**：重跑 `graph.py`（4,387 节点、1,590 边、9 claim refs）；`validate_units.py` 4,387/4,387 passed，`validate_evidence.py` 4,387 卡/4,493 行 passed，`validate_relations.py` 0 errors passed；第一卷 19 包 + 第二卷 18 包共 37 个处理包全部 `valid: true`。

### 第二卷 ch26–ch37 逐块核查与批次收尾（2026-12-08）

- **写回**：ch26 新增 229、ch27 新增 344、ch28 新增 527、ch29 新增 600、ch30 新增 511、ch31 新增 710、ch32 新增 422、ch33 新增 332、ch34 新增 167、ch35 新增 210、ch36 新增 307、ch37 新增 458 张卡与同数证据；十二章合计 4,817 张。逐块 AUDIT 覆盖 428 个区块，去重拒收 500 条（多为他章已有的设计师、机构与期刊），新增关系 0 条。
- **单章校验**：ch26–ch37 十二个处理包均 `valid: true`；`validate_evidence.py --source full-chNN.md` 逐章复核通过，引文逐行可定位。
- **状态同步**：`02-sources/registry.yml` 与第二卷来源 `manifest.json` 中 ch26–ch37 已由 `registered` 升为 `processed`，第二卷 18/18 全部完成。
- **全库收尾**：重跑 `graph.py`（9,204 节点、1,590 边、9 claim refs）；`validate_units.py` 9,204/9,204 passed，`validate_evidence.py` 9,204 卡/9,310 行 passed，`validate_relations.py` 1,452 关系/52 谓词/0 errors passed（138 条 needs_evidence 缺口仅提示）；复核第一卷 19 包 + 第二卷 18 包共 37 个处理包全部 `valid: true`。两卷蒸馏完成。


## 全库数据正确性审查与修复（2026-12-08）

在官方三项校验全绿之后，另做一次独立交叉审查（不复用 validate_*.py），查出五类脚本盲点问题并全部修复：

1. **跨卡重复 13 组**：validate_units 只校验单卡结构、不比较跨卡名称。第一轮合并 10 组（马里内蒂、林顿、布鲁内尔 3 张、穆罕默德·阿里沙、Gerd Arntz、利比亚旅游业与酒店协会、海报之友协会、瓦拉赫兄弟、维也纳工作室、比德迈风格，删 11 张），末次独立审查又发现 3 组（威治伍德、千利休、引札，删 3 张），合计 13 组、删除 14 张重复卡。合并时保留证据更全/关系更多的卡，sources、updated、描述、知识主体、证据行与出边全部并入，全局重定向引用（3 条入边）。
2. **32 条证据来源错配**：20 条 ch13 引文挂到了只登记 ch10/ch12 来源的卡上（validate_evidence 不带 --source 不核对引文，带 --source 又跳过多来源卡），已为 15 张卡补登 ch13 来源；12 条 term 卡为合法的句子级引文（早期第一卷取证口径），已补全 span 文件名前缀。
3. **4 条空引文**：佩里叩关、锁国法令、澳大利亚玻璃公司、《神奈川条约》的 original_quote 为空且 span 指向空行，已定位真实行号（行号偏移 1 行）、填入逐字引文并修正 accessed_date。
4. **42 处 frontmatter 首行  连写**：校验脚本因 startswith("---") 误判通过，已规范化为独立起始行。
5. **1 个 slug 前导空格**： 重命名为 （与波斯国王区分）。

修复后：全库 **9,190 张卡 / 9,190 份证据 / 9,307 行引文**； 重建为 9,190 节点、1,589 边、9 claim refs；三项全库校验全绿（relations 1,449 条、0 errors，138 条谓词缺口仅提示）；37 个处理包全部 ；独立审查（子串口径）引文错配 0、空引文 0、悬空边 0、派生边差异 0、manifest 哈希/指纹失配 0。备份保留在 。

