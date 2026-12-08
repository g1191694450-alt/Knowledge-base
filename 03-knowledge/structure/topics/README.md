# Topic 文件格式 v0.1

Topic 是结构节点，不是知识元。一个 Topic 围绕一个可研究、可回答的问题组织 ≥2 个 KU。

## 文件

```text
03-knowledge/structure/topics/topic--<slug>.md
```

## 最小 frontmatter

```yaml
---
id: topic--<slug>
title: "<研究问题>"
status: active            # active / dormant；候选不建文件
created: "YYYY-MM-DD"
updated:
  - date: "YYYY-MM-DD"
    note: "<变更摘要>"
ku_ids: []                # ≥2 个知识元 id
claim_ids: []             # 有对应 claim 时填，不虚构
---
```

## 正文

```markdown
## 研究问题
## 为什么这是一个 Topic
## 知识元与角色
## 关联断言
## 证据边界
## 待补缺口
```

## 边界

1. Topic 不写进 `units/`，不是 KU。
2. KU 的 14 项元数据不增加 `topic_memberships`；成员关系以本文件的 `ku_ids` 为准。
3. 一个 KU 可属于多个 Topic；本文件只登记本 Topic 的成员。
4. `status: active` 才表示已转正；候选留在 `docs/` 的发现报告里，不建文件。
5. Topic 不裁决 claim 真伪，只组织问题与材料。
