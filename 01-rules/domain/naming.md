# 命名规范 v0.2

命名是稳定标识的一部分。发布后不改名；需要变更时保留旧 ID 映射。

---

## 一、知识元 id

格式：

```text
<type>--<slug>
```

- `type`：15 类之一，小写英文；多词类型用单个连字符（`political-entity`）。
- 分隔符：两个连字符 `--`。
- `slug`：小写 ASCII，单词用单个连字符连接。
- 中文、西里尔、日文等非拉丁名称先做转写，不直接使用原文；转写方案写入 `name_latinized`。

示例：

```text
person--georgy-voronoy
term--information-graphic
place--lascaux-cave
event--world-war-ii
```

规则：

1. `id` 一经写入 `03-knowledge/units/` 不再修改。
2. 同名对象用出生年、机构名或领域做消歧，不用 `-2`、`-new`。
3. `id` 与 `type` 必须一致；改类型时新建新 ID 的卡、删除旧卡，并在 `04-processing/reports/type-migration.yml` 保留旧→新映射。
4. 迁移后全库引用（`related_units`、正文链接、`relations[].target`）必须同步改为新 ID，不保留指向旧路径的活链接。

---

## 二、文件名

```text
03-knowledge/units/<复数目录>/<id>.md
```

- 人物：`units/persons/person--xxx.md`
- 家族：`units/families/family--xxx.md`
- 机构：`units/institutions/institution--xxx.md`
- 政治主体：`units/political-entities/political-entity--xxx.md`
- 文明：`units/civilizations/civilization--xxx.md`
- 文化：`units/cultures/culture--xxx.md`
- 地点：`units/places/place--xxx.md`
- 建筑：`units/buildings/building--xxx.md`
- 作品：`units/works/work--xxx.md`
- 出版物：`units/publications/publication--xxx.md`
- 档案：`units/archives/archive--xxx.md`
- 术语：`units/terms/term--xxx.md`
- 观念：`units/concepts/concept--xxx.md`
- 事件：`units/events/event--xxx.md`
- 工序：`units/procedures/procedure--xxx.md`

文件名必须与 `id` 完全一致，扩展名 `.md`。

---

## 三、来源 doc-id

```text
本地文档：YYYY-author-keyword
网页捕获：web-YYYY-keyword
个人笔记：note-YYYY-keyword
```

规则：

1. 年份取来源出版年或首次可考年份；未知时取登记年，并在 manifest 标注。
2. `author` 用姓氏小写 ASCII；多作者取第一作者。
3. `keyword` 2–4 个单词，能区分同类来源。
4. 同一来源只登记一次；新版本用新 doc-id 或在 manifest 记录版本，不覆盖旧包。

示例：

```text
2015-margolin-world-design-history
web-2026-visual-grammar
note-2026-reading-log
```

---

## 四、结构节点

| 节点 | 命名 |
|---|---|
| domain | 小写 slug，如 `personal-research` |
| dimension | 大写字母代码 A–E（启用时） |
| theme | `<dimension>.<n>`，如 `A.1`；无 dimension 时用 `T.<n>` |
| topic | `topic--<slug>`，文件 `03-knowledge/structure/topics/topic--<slug>.md` |

主题代码一旦分配给某个问题群，不再复用给其他主题。

---

## 五、禁止

- 不用中文、空格、大写字母作 slug。
- 不用 `final`、`new`、`copy`、`v2` 作 ID 消歧。
- 不把来源文件名直接当 doc-id。
- 不在文件名中重复目录已经表达的类型（`persons/person--x.md` 可以，`persons/person-person--x.md` 不行）。

---

## 六、版本

- v0.2（2026-12-06）：目录与类型扩为 15 类；改类型时必须写 `type-migration.yml` 并同步全库引用。
- v0.1（2026-11-11）：首版。
