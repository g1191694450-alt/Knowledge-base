# 第 1 章状态派生报告

- 日期：2026-12-06
- 依据：手册 6.4 状态派生
- 卡片：102 张；置信度调整 57 张；evidence_status 调整 0 张

## 派生规则

| 条件 | confidence |
|---|---|
| 缺来源或存在未决冲突 | `low` |
| 单源，全部字段有支持 | `medium` |
| ≥2 个独立来源且无冲突 | `high` |

> 第 1 章全部卡片只有 1 条来源，因此没有任何卡满足 `high`。`externally_verified` 未自动赋值。

## 调整明细

| 卡 | 类型 | 来源数 | 冲突 | 原 confidence | 新 confidence | 理由 |
|---|---|---:|---:|---|---|---|
| `concept--multiregional-hypothesis` | concept | 1 | 1 | medium | low | 存在未决冲突 |
| `concept--out-of-africa` | concept | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `concept--three-age-system` | concept | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `culture--acheulean` | culture | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `culture--aurignacian` | culture | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `culture--cave-painting` | culture | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `culture--mousterian` | culture | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `culture--oldowan` | culture | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `institution--british-museum` | institution | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `institution--national-museum-denmark` | institution | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `institution--portable-antiquities-scheme` | institution | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `institution--wikimedia-commons` | institution | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--christian-jurgensen-thomsen` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--christopher-stringer` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--clive-ponting` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--daniel-wilson` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--hugh-honour` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--jm-roberts` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--john-fleming` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--lewis-mumford` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--louis-leakey` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--marek-kohn` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--marilyn-stokstad` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--milford-wolpoff` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `person--steven-mithen` | person | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `procedure--acheulean-bifacial-shaping` | procedure | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `procedure--bow-making` | procedure | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `procedure--ground-stone-technology` | procedure | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `procedure--hafting` | procedure | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `procedure--oldowan-flaking` | procedure | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `publication--art-history` | publication | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `publication--history-of-the-world` | publication | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `publication--visual-arts-a-history` | publication | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `publication--world-history-new-perspective` | publication | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `publication--world-history-of-design-vol1` | publication | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--adze` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--biface` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--chopper` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--civilization` | term | 1 | 1 | medium | low | 存在未决冲突 |
| `term--composite-tool` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--flake` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--hammerstone` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--handaxe` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--history` | term | 1 | 1 | medium | low | 存在未决冲突 |
| `term--homo-habilis` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--homo-sapiens` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--language` | term | 1 | 1 | medium | low | 存在未决冲突 |
| `term--mesolithic` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--microlith` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--neanderthal` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--neolithic` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--paleolithic` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--pottery` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--prehistory` | term | 1 | 1 | high | low | 存在未决冲突 |
| `term--sickle` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--stone-age` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |
| `term--writing-system` | term | 1 | 0 | high | medium | 单源，全部字段有支持 |

未调整：45 张（派生值与现值一致）。

## 说明

- 本次为机械派生，未做逐陈述语义判读；语义判读（手册 6.5）仍是后续步骤。
- `evidence_status` 全部为 `source_backed`，无变化。
